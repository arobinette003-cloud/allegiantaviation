#!/bin/sh
# Installs what the kit needs, the open Kokoro voice model and the fonts.
set -e
cd "$(dirname "$0")"
pip install --break-system-packages -q cairocffi kokoro-onnx soundfile scipy numpy
mkdir -p models videos ~/.fonts; cp fonts/*.ttf ~/.fonts; fc-cache -f; B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.int8.onnx voices-v1.0.bin; do [ -s models/$f ] || curl -sfL -o models/$f $B/$f; done
echo ready
