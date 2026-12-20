#!/usr/bin/env bash
# Rebuild data and serve the site at http://localhost:8941
# (YouTube embeds need http://, they fail from file://)
set -euo pipefail
cd "$(dirname "$0")"
python3 tools/build_data.py "$@"
echo "Open http://localhost:8941"
exec python3 -m http.server 8941 --bind 127.0.0.1
