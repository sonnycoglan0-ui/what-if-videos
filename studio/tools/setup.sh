#!/bin/bash
# One-time setup. Works on Ubuntu / WSL (Windows) and macOS.
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"
echo "== Installing system packages"
if command -v apt-get >/dev/null; then
  sudo apt-get update -y && sudo apt-get install -y build-essential ffmpeg python3 python3-pip python3-venv libcairo2 git curl
elif command -v brew >/dev/null; then
  brew install gcc libomp ffmpeg cairo python git
else
  echo "Install gcc, ffmpeg, python3, cairo and git yourself, then re-run."; exit 1
fi
echo "== Python environment (.venv)"
python3 -m venv .venv
. .venv/bin/activate
pip install --upgrade pip
pip install numpy opencv-python-headless cairocffi scipy soundfile kokoro-onnx==0.6.1
echo "== Voice model (Kokoro, free, runs offline)"
mkdir -p engine/models
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f engine/models/kokoro.onnx ] || curl -L -o engine/models/kokoro.onnx $B/kokoro-v1.0.int8.onnx
[ -f engine/models/voices.bin ] || curl -L -o engine/models/voices.bin $B/voices-v1.0.bin
echo "== Building the 3D renderer"
bash tools/build_renderer.sh
echo "== Done. Test with:  bash tools/stills.sh v75"
