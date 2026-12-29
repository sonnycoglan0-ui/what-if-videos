#!/bin/bash
# usage: tools/stills.sh v76 ["0:4 1:4 2:4 3:4 4:4 5:4 6:5"]  -> videos/v76/sheet.jpg (one frame per scene:time)
. "$(dirname "$0")/env.sh"; cd "$ROOT/videos/$1"
P=${2:-"0:4 1:4 2:4 3:4 4:4 5:4 6:5"}
OMP_NUM_THREADS=$NCPU python3 scenes.py still $P && echo "$ROOT/videos/$1/sheet.jpg"
