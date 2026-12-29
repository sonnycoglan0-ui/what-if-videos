#!/bin/bash
# Compiles the C ray tracer (engine/wi2.c -> engine/wirt2, and the older wi.c -> wirt for v1-v15).
set -e; cd "$(dirname "$0")/../engine"
if [ "$(uname)" = "Darwin" ]; then
  CC=$(ls /opt/homebrew/bin/gcc-[0-9]* /usr/local/bin/gcc-[0-9]* 2>/dev/null | head -1)
  [ -z "$CC" ] && { echo "brew install gcc"; exit 1; }
else CC=gcc; fi
$CC -O3 -march=native -ffast-math -fopenmp wi2.c -o wirt2 -lm
$CC -O3 -march=native -ffast-math -fopenmp wi.c -o wirt -lm
echo "renderer built: engine/wirt2"
