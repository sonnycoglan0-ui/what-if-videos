#!/bin/bash
# usage: tools/voice.sh v76   -> reads videos/v76/script.json, writes a0..a6.wav + meta.json
. "$(dirname "$0")/env.sh"; cd "$ROOT/videos/$1" && python3 ../../engine/voice_tpl.py
