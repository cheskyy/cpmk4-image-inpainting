#!/bin/bash
set -eu
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then uv venv --python 3.11 .venv; fi
uv pip install --python .venv/bin/python -r requirements-demo.txt
mkdir -p models
fetch_model() {
  if [ ! -f "models/$1.onnx" ]; then
    curl -fL --retry 3 "$2" -o "models/$1.part"
    mv "models/$1.part" "models/$1.onnx"
  fi
}
fetch_model lama https://huggingface.co/Carve/LaMa-ONNX/resolve/main/lama_fp32.onnx
fetch_model migan https://huggingface.co/andraniksargsyan/migan/resolve/main/migan_pipeline_v2.onnx
shasum -a 256 -c checksums.txt
.venv/bin/python -m src.quality
