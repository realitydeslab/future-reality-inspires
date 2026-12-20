#!/usr/bin/env bash
# Screenshot a public demo / project page for use as a `screenshot` image.
# Usage: tools/screenshot.sh <url> <name>   → data/shots/<name>.png ; use "url": "local:data/shots/<name>.png" in images
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p data/shots
timeout 90 google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars --window-size=1280,800 \
  --virtual-time-budget=12000 --screenshot="data/shots/$2.png" "$1" 2>/dev/null
echo "data/shots/$2.png"
