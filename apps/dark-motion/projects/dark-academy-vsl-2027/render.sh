set -eu -o pipefail
node captions.mjs
ffmpeg -loglevel error -y -i renders/dark-academy-legendas.srt renders/dark-academy-legendas.vtt
python fx.py
base=renders/dark-academy-vsl
python composition.py | ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -i renders/dark-academy-narracao.wav -i effects.wav -filter_complex '[1:a]volume=1.45[v];[v][2:a]amix=inputs=2:normalize=0,alimiter=limit=0.94:latency=1[a]' -map 0:v -map '[a]' -c:v libx264 -threads 3 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$base-master.mp4"
ffmpeg -loglevel error -y -i "$base-master.mp4" -c:v libx264 -preset veryfast -crf 20 -threads 3 -c:a copy -movflags +faststart "$base-tiktok.mp4"
ffmpeg -loglevel error -y -i "$base-master.mp4" -vf scale=720:1280 -c:v libx264 -preset veryfast -crf 24 -threads 3 -c:a aac -b:a 96k -movflags +faststart "$base-web.mp4"
for i in renders/*.mp4; do node validate.mjs "$i"; done
