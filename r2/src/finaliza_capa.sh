#!/usr/bin/env bash
# Acabamento da capa: o mesmo grão e a mesma vinheta do vídeo, saída em PNG RGB.
# Uso: bash src/finaliza_capa.sh <build/capa-bruta.png> <entrega/reel-r2-capa-3x4.png>
set -euo pipefail
ffmpeg -v error -y -i "$1" -f lavfi -i "color=c=0x828282:s=360x480:d=1,format=yuv444p,noise=c0s=7:c0f=t:c0_seed=2026" -filter_complex \
  "[0]scale=out_color_matrix=bt709:out_range=tv,format=yuv444p[m];[1]scale=1080:1440:flags=bicubic[g];[m][g]blend=all_mode=grainmerge,vignette=angle=0.16,scale=in_color_matrix=bt709:in_range=tv,format=rgb24" \
  -frames:v 1 "$2"
