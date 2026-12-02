#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT_DIR="${1:-$ROOT/dist}"
BUNDLE_DIR="$OUT_DIR/I Love Vibe Tickets theme"
rm -rf "$BUNDLE_DIR" "$OUT_DIR/I Love Vibe Tickets theme.zip"
mkdir -p "$BUNDLE_DIR"
cp "$ROOT/dist/ilovevibetickets.json" "$BUNDLE_DIR/ilovevibetickets.json"
cp "$ROOT/fonts/Inter-Variable.ttf" "$BUNDLE_DIR/Inter-Variable.ttf"
cp "$ROOT/How to install.txt" "$BUNDLE_DIR/How to install.txt"
(cd "$OUT_DIR" && zip -qr "I Love Vibe Tickets theme.zip" "I Love Vibe Tickets theme" -x '*.DS_Store')
rm -rf "$BUNDLE_DIR"
shasum -a 256 "$ROOT/dist/ilovevibetickets.json" "$OUT_DIR/I Love Vibe Tickets theme.zip"
