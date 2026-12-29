#!/bin/bash
# usage: tools/sheet.sh v76 -> /tmp/cs_v76.jpg : 7 frames from the FINISHED video, for checking
. "$(dirname "$0")/env.sh"; cd "$ROOT/videos/$1"; f="$(cat title.txt).mp4"
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); echo "$f  ${d}s  $(du -m "$f"|cut -f1) MB"
for k in 0 1 2 3 4 5 6; do ffmpeg -nostdin -loglevel error -y -ss $(python3 -c "print($d*($k+.5)/7)") -i "$f" -frames:v 1 -vf scale=270:-1 /tmp/c$k.jpg; done
ffmpeg -nostdin -loglevel error -y $(for k in 0 1 2 3 4 5 6; do echo -i /tmp/c$k.jpg; done) -filter_complex hstack=inputs=7 /tmp/cs_$1.jpg && echo /tmp/cs_$1.jpg
