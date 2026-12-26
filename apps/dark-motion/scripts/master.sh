#!/usr/bin/env bash
set -eu
mkdir -p out/master
for film in Degrau Oferta; do
  ffmpeg -v error -y -i "out/$film.mp4" -i "public/series/$film.wav" \
    -map 0:v -map 1:a -c:v copy -af 'loudnorm=I=-16:TP=-2:LRA=9,apad' \
    -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart "out/master/$film.mp4"
  node scripts/check-series.mjs "$film"
done
node scripts/captions.mjs
