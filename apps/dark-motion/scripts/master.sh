#!/usr/bin/env bash
set -eu
mkdir -p out/master
if [ "$#" -eq 0 ]; then set -- Degrau Oferta; fi
for film in "$@"; do
  ffmpeg -v error -y -i "out/$film.mp4" -i "public/series/$film.wav" \
    -map 0:v -map 1:a -vf 'scale=out_range=tv,format=yuv420p' -color_range tv -c:v libx264 -crf 15 -preset veryfast -af 'loudnorm=I=-16:TP=-2:LRA=9,apad' \
    -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart "out/master/$film.mp4"
  node scripts/check-series.mjs "$film"
done
node scripts/captions.mjs
