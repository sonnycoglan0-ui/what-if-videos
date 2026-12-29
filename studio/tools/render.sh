#!/bin/bash
# usage: tools/render.sh v76   -> videos/v76/<title>.mp4 (needs aud.wav from mix.sh)
# Renders the 7 scenes in parallel (one worker per CPU core), skips scenes already done.
. "$(dirname "$0")/env.sh"; cd "$ROOT/videos/$1"; rm -rf .claim tmp*.mp4; mkdir -p .claim
TITLE=$(cat title.txt)
worker() { for i in 0 3 5 1 4 2 6; do [ -f v$i.mp4 ] && continue; mkdir .claim/$i 2>/dev/null || continue
  OMP_NUM_THREADS=1 python3 scenes.py r $i >> w$1.log 2>&1; done; }
for w in $(seq 1 $NCPU); do worker $w & done; wait
[ $(ls v?.mp4 2>/dev/null | wc -l) -ge 7 ] || { echo "a scene failed - see videos/$1/w*.log"; exit 1; }
for i in 0 1 2 3 4 5 6; do echo "file v$i.mp4"; done > v.txt
ffmpeg -nostdin -y -loglevel error -f concat -i v.txt -i aud.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 24 -maxrate 4M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart -metadata comment="Narration: AI-generated voice" tmp_final.mp4 && mv tmp_final.mp4 "$TITLE.mp4" && echo "DONE $ROOT/videos/$1/$TITLE.mp4"
