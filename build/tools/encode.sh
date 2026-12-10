#!/usr/bin/env bash
# Junta os quadros renderizados + grão de filme + mistura final no MP4 de entrega.
set -euo pipefail
B="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$B/../reel-r1-peptideos-9x16.mp4"
# Grão: 2 px (gerado em 540x960 e ampliado), só no brilho, renovado 15 vezes por segundo, semente fixa.
# Medido no arquivo final: ver CONFERENCIA-r1.md (desvio-padrão e amplitude típica = 2 desvios).
# (Grão de 1 px renovado a cada quadro, no CRF 18, deixava o arquivo com 244 MB / 65 Mbps.)
GRAO=12

ffmpeg -v error -y \
  -i "$B/render/video-limpo.mkv" \
  -i "$B/mix/mix-final.wav" \
  -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv444p[a];color=c=0x808080:s=540x960:r=15,format=yuv444p,noise=c0s=${GRAO}:c0f=t+u:all_seed=20261210,scale=1080:1920:flags=bicubic,fps=30[n];[a][n]blend=c0_mode=grainmerge:c1_mode=normal:c2_mode=normal:shortest=1,format=yuv420p[v]" \
  -map "[v]" -map 1:a \
  -c:v libx264 -preset slow -crf 18 -profile:v high -pix_fmt yuv420p -r 30 \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 256k -ar 48000 -ac 2 \
  -frames:v 897 -shortest \
  -movflags +faststart \
  "$OUT"

# capa 3:4 com a mesma textura (grão só no brilho, semente fixa)
python3 - "$B" <<'PY'
import sys, numpy as np
from PIL import Image
B = sys.argv[1]
im = np.asarray(Image.open(sys.argv[1] + '/render/capa-limpa.png').convert('RGB')).astype(np.float32)
rng = np.random.default_rng(20261210)
h, w = im.shape[:2]
n = rng.uniform(-1, 1, (h // 2, w // 2)).astype(np.float32)
n = np.array(Image.fromarray(n, mode='F').resize((w, h), Image.BICUBIC))
n *= (0.0141 * 255) / n.std()          # mesmo desvio do vídeo: 1,41% do brilho
out = np.clip(im + n[..., None], 0, 255).round().astype(np.uint8)
Image.fromarray(out).save(B + '/../reel-r1-capa-3x4.png', optimize=True)
PY
echo "ok: $OUT"
