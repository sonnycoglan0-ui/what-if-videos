#!/bin/bash
# usage: tools/new_video.sh 76 "What If Volcanoes Were Everywhere"  -> makes videos/v76 with title.txt + props.py
. "$(dirname "$0")/env.sh"; d="$ROOT/videos/v$1"; mkdir -p "$d"; echo "$2" > "$d/title.txt"; cp "$ROOT/engine/props.py" "$d/"
echo "created $d - now write script.json, scenes.py, sfx.py (copy a recent video as a template, e.g. videos/v75)"
