#!/bin/bash
# usage: tools/build.sh v126  -> glues engine/hdr7.txt + videos/v126/body.py + engine/tail7.txt into scenes.py
. "$(dirname "$0")/env.sh"; cd "$ROOT/videos/$1" && cat ../../engine/hdr7.txt body.py ../../engine/tail7.txt > scenes.py && echo "built $1/scenes.py"
