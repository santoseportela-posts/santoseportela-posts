#!/bin/bash
# Deixa um vídeo no padrão aceito pelo Meta Ads (cliente, 19/12/2026):
# MP4 · H.264 High 4.1 · yuv420p · 30 fps constante · BT.709 · AAC-LC estéreo 48 kHz 192 kbps · moov no início.
# Uso: bash kit/ancora/meta.sh entrada.mp4 saida.mp4
set -e
ffmpeg -loglevel error -y -threads 2 -i "$1" \
  -c:v libx264 -preset veryfast -profile:v high -level 4.1 -pix_fmt yuv420p -r 30 -fps_mode cfr \
  -crf 18 -maxrate 8M -bufsize 16M -g 60 -keyint_min 30 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -profile:a aac_low -ac 2 -ar 48000 -b:a 192k \
  -movflags +faststart -brand mp42 "$2"
