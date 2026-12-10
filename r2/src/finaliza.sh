#!/usr/bin/env bash
# Acabamento e entrega: matriz limpa -> cor BT.709 -> grão leve -> vinheta muito leve -> H.264 CRF 18 -> junta o áudio.
# Uso: bash src/finaliza.sh <build/master-limpo.mkv> <mix.wav> <saida.mp4>
set -euo pipefail
MASTER="$1"; MIX="$2"; SAIDA="$3"
TMP="$(dirname "$MASTER")/video-sem-audio.mp4"
# grão: ruído na luminância gerado em 1/3 da resolução (grão de ~3 px, como filme), renovado 15x por segundo,
# semente fixa (o resultado é sempre o mesmo); somado por "grainmerge" sobre cinza neutro Y=128 (não muda a cor média)
GRAO="color=c=0x828282:s=360x640:r=15:d=31,format=yuv444p,noise=c0s=7:c0f=t:c0_seed=2026"
ffmpeg -v error -y -i "$MASTER" -f lavfi -i "$GRAO" -filter_complex \
  "[0]scale=out_color_matrix=bt709:out_range=tv,format=yuv444p[m];[1]scale=1080:1920:flags=bicubic,fps=30[g];[m][g]blend=all_mode=grainmerge:shortest=1,vignette=angle=0.22,format=yuv420p[v]" \
  -map "[v]" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -r 30 "$TMP"
ffmpeg -v error -y -i "$TMP" -i "$MIX" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart "$SAIDA"
