#!/bin/bash
# usage: tools/render_all.sh v76 v77 v78 ...   (renders one after another; safe to re-run, skips finished ones)
. "$(dirname "$0")/env.sh"
for v in "$@"; do t=$(cat "$ROOT/videos/$v/title.txt"); [ -f "$ROOT/videos/$v/$t.mp4" ] && { echo "skip $v"; continue; }; bash "$ROOT/tools/render.sh" $v; done
