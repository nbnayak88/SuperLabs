#!/usr/bin/env bash
# Rebuild the 01-Discover prototype from a local checkout of stratify-paths.
# Usage: ./build.sh /path/to/stratify-paths
set -euo pipefail
SRC="$(cd "$1" && pwd)"
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="$(dirname "$HERE")"
WORK="$(mktemp -d)"
# Copy tracked files only, never .env
git -C "$SRC" ls-files -z | grep -zv '^\.env' | (cd "$SRC" && xargs -0 -I{} cp --parents {} "$WORK")
cp -r "$HERE/overrides/." "$WORK/"
node "$HERE/apply.mjs" "$WORK"
(cd "$WORK" && npm install --no-audit --no-fund --legacy-peer-deps && npx vite build --base=./)
rm -rf "$OUT/assets" "$OUT/data"
mkdir -p "$OUT/data"
cp -r "$WORK/dist/assets" "$OUT/assets"
cp "$WORK/dist/index.html" "$WORK/dist/favicon.ico" "$OUT/"
cp "$WORK/dist/data/pcf-framework.xlsx" "$OUT/data/"
echo "Built into $OUT"
