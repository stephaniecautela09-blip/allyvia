#!/usr/bin/env bash
# Monta o R4: mixagem final, faixas em audio/, vídeo final. Uso: montar_video.sh <pasta_temporaria>
set -euo pipefail
R4="$(cd "$(dirname "$0")/.." && pwd)"; TMP="$1"; mkdir -p "$TMP/aud"
DUR=29.8; MASTER=1.8
GANHOS='{"voz":-0.6,"fundo":-8.0,"fita":9.0,"toque":8.0,"carimbo":-5.0}'
python3 "$R4/scripts/editar_locucao.py" "$TMP/aud" 1.05 >/dev/null
python3 "$R4/scripts/mixar_audio.py" "$TMP/aud" $DUR "$GANHOS" >/dev/null
# mistura final: ganho de saída + limitador (pico real abaixo de -1 dBTP)
ffmpeg -hide_banner -loglevel error -y -i "$TMP/aud/mix-pre.wav" \
  -af "volume=${MASTER}dB,alimiter=limit=0.84:attack=3:release=60:level=0:asc=1" -c:a pcm_s24le -ar 48000 "$TMP/aud/mix-final.wav"
# faixas entregues (no nível em que entram na mistura, antes do limitador)
mp3(){ local pan=""; [ "$3" = 1 ] && pan=",pan=mono|c0=c0"; ffmpeg -hide_banner -loglevel error -y -i "$1" -af "volume=${MASTER}dB$pan" -ar 48000 -c:a libmp3lame -b:a 192k "$2"; }
mkdir -p "$R4/audio"
mp3 "$TMP/aud/pista-locucao-r4.wav"            "$R4/audio/locucao-r4.mp3" 1
mp3 "$TMP/aud/pista-fundo-instrumental.wav"    "$R4/audio/fundo-instrumental.mp3" 2
mp3 "$TMP/aud/sfx-fita-embalagem-isolado.wav"  "$R4/audio/sfx-fita-embalagem.mp3" 2
mp3 "$TMP/aud/sfx-toque-protecao-isolado.wav"  "$R4/audio/sfx-toque-protecao.mp3" 2
mp3 "$TMP/aud/sfx-carimbo-fecho-isolado.wav"   "$R4/audio/sfx-carimbo-fecho.mp3" 2
# vídeo: quadros + grão fino (só luz, ~2,7% pico a pico) + áudio
ffmpeg -hide_banner -loglevel error -y -framerate 30 -i "$TMP/quadros/q%04d.png" -i "$TMP/aud/mix-final.wav" \
  -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,noise=c0s=7:c0f=t+u" \
  -c:v libx264 -preset slow -crf 18 -profile:v high -pix_fmt yuv420p -r 30 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv \
  -c:a aac -b:a 192k -ar 48000 -ac 2 -t $DUR -movflags +faststart "$R4/reel-r4-procedencia-9x16.mp4"
echo pronto
