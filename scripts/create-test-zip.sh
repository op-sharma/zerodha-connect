#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ZIP_PATH="${ROOT}/imperial-helpers-mobile-app.zip"

cd "$ROOT"
python3 scripts/generate-assets.py
rm -f "$ZIP_PATH"
zip -r "$ZIP_PATH" \
  App.tsx README.md app.json eas.json package.json tsconfig.json .gitignore \
  assets store-listing scripts \
  -x '*/node_modules/*' '*/.git/*' '*.apk' '*.aab' '*.jks' '*.p8' '*.p12' '*.key'

echo "$ZIP_PATH"
