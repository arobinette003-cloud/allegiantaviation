#!/bin/sh
# Installs what the video kit needs and downloads the open Kokoro voice model.
set -e
cd "$(dirname "$0")"
pip install --break-system-packages -q cairocffi opencv-python-headless kokoro-onnx soundfile scipy numpy
mkdir -p models; B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.int8.onnx voices-v1.0.bin; do [ -s models/$f ] || curl -sfL -o models/$f $B/$f; done
echo ready
