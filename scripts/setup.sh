#!/usr/bin/env bash
# One-shot setup for tiktok-studio. Safe to re-run.
# Needs: Python 3.10+, Node 20+, FFmpeg (with ffprobe). uv is used if present.
set -euo pipefail
cd "$(dirname "$0")/.."

for bin in ffmpeg ffprobe node npm python3; do
  command -v "$bin" >/dev/null || { echo "Missing $bin. Install it first."; exit 1; }
done

if command -v uv >/dev/null; then
  uv venv --allow-existing .venv
  # CPU-only PyTorch keeps the install small; drop the index for a GPU machine.
  uv pip install --python .venv --index-strategy unsafe-best-match \
    --extra-index-url https://download.pytorch.org/whl/cpu -r requirements.txt
else
  python3 -m venv .venv
  .venv/bin/pip install --extra-index-url https://download.pytorch.org/whl/cpu -r requirements.txt
fi

npm install

# skia-python on Linux needs EGL/GL system libraries.
if [ "$(uname)" = "Linux" ] && ! ldconfig -p 2>/dev/null | grep -q libEGL.so.1; then
  echo "Installing libegl1/libgl1 for skia-python (needs sudo)"
  sudo apt-get install -y libegl1 libgl1 || echo "Install libegl1 and libgl1 manually."
fi

echo "Done. Activate with: source .venv/bin/activate"
echo "Then check everything with: scripts/check.sh"
