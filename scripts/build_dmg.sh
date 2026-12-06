#!/usr/bin/env bash
# Build dist/Clipdown.app and package it as an interactive drag-to-Applications DMG.
# Requires: .venv with `pip install -e '.[build]'`, and `brew install create-dmg`.
set -euo pipefail
cd "$(dirname "$0")/.."

VERSION=$(.venv/bin/python - <<'PY'
import tomllib
print(tomllib.load(open("pyproject.toml", "rb"))["project"]["version"])
PY
)
DMG="dist/Clipdown-${VERSION}-arm64.dmg"

.venv/bin/pyinstaller --noconfirm Clipdown.spec

QT_QPA_PLATFORM=offscreen .venv/bin/python scripts/make_dmg_background.py docs/dmg-background.png

rm -f "$DMG"
# Window is 660x432 so the content area under the title bar is 660x400, matching the background.
# Stage only the app so the DMG contains nothing else
STAGE=$(mktemp -d)
cp -R dist/Clipdown.app "$STAGE/"

create-dmg \
  --volname "Clipdown" \
  --background docs/dmg-background.png \
  --window-pos 200 120 \
  --window-size 660 432 \
  --icon-size 128 \
  --icon "Clipdown.app" 180 190 \
  --hide-extension "Clipdown.app" \
  --app-drop-link 480 190 \
  "$DMG" "$STAGE"

rm -rf "$STAGE"
echo "Built $DMG"
