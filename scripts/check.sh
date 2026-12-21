#!/usr/bin/env bash
# Confirms every tool in the arsenal imports or runs. Generates no media.
set -uo pipefail
cd "$(dirname "$0")/.."
PY=.venv/bin/python
ok(){ printf '  ok    %s\n' "$1"; }; bad(){ printf '  FAIL  %s\n' "$1"; fail=1; }
fail=0
echo "System"
filters=$(ffmpeg -hide_banner -filters 2>/dev/null)
for f in chromakey colorkey despill loudnorm sidechaincompress; do
  grep -qw "$f" <<<"$filters" && ok "ffmpeg $f" || bad "ffmpeg $f"
done
echo "Python"
$PY -c "import skia" 2>/dev/null && ok "skia" || bad "skia (on Linux: sudo apt install libegl1 libgl1)"
for m in numpy scipy uharfbuzz cv2 faster_whisper whisperx rembg pyalex; do
  $PY -c "import $m" 2>/dev/null && ok "$m" || bad "$m"
done
.venv/bin/auto-editor --version >/dev/null 2>&1 && ok "auto-editor" || bad "auto-editor"
.venv/bin/ffmpeg-normalize --version >/dev/null 2>&1 && ok "ffmpeg-normalize" || bad "ffmpeg-normalize"
echo "Cinetic"
$PY .claude/skills/cinetic-studio/scripts/review.py --help >/dev/null 2>&1 && ok "cinetic review.py" || bad "cinetic review.py"
echo "Node"
npx --no-install hyperframes --version >/dev/null 2>&1 && ok "hyperframes" || bad "hyperframes"
exit $fail
