set -eu
if [ "$#" -eq 0 ]; then set -- Degrau Oferta; fi
mkdir -p out
for film in "$@"; do
 npx remotion render src/index.jsx "$film" "out/$film.mp4" --browser-executable=/usr/bin/chromium --concurrency=2 --crf=16 --jpeg-quality=96 --x264-preset=veryfast
done
