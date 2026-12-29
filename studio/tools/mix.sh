#!/bin/bash
# usage: tools/mix.sh v76 96 calm-pad   (moods: playful-keys bright-pluck calm-pad pulse-drive)
# needs meta.json (run voice.sh first) and sfx.py in the video folder
. "$(dirname "$0")/env.sh"; cd "$ROOT/videos/$1"
D=$(python3 -c "import json; print(sum(m['dur'] for m in json.load(open('meta.json')))+1.5)")
SEC=$(python3 - "$D" "$2" <<'P'
import sys
D, bpm = float(sys.argv[1]), float(sys.argv[2])
parts = ["intro", "build", "drop", "breakdown", "drop", "outro"]; w = [.13, .13, .22, .17, .2, .15]
bar = 4 * 60 / bpm; print(",".join(f"{p}:{max(1, round(D * f / bar))}" for p, f in zip(parts, w)))
P
)
python3 ../../engine/make_music.py --bpm $2 --sections $SEC --mood $3 --out bed.m4a > music.log 2>&1
cp ../../engine/mix_tpl.py mix.py && python3 mix.py > mix.log 2>&1 && echo "mixed $1 -> aud.wav"
