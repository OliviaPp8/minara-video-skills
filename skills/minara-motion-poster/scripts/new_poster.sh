#!/usr/bin/env bash
# Scaffold a Minara motion poster project.
# Usage: new_poster.sh <project-dir>
# Writes <dir>/index.html (template), <dir>/preview.html (scrubber page), <dir>/assets/ (Geist, GSAP, wordmark, avatar),
# (wordmark/avatar from MINARA_WORDMARK_PATH / MINARA_AVATAR_PATH, else the copies bundled in a local install)
# <dir>/.gitignore (renders/, snapshots/, _prev/). Refuses to overwrite an existing index.html.
set -euo pipefail
[ $# -eq 1 ] || { sed -n '2,5p' "$0"; exit 2; }
SK="$(cd "$(dirname "$0")/.." && pwd)"; D="$1"
[ -e "$D/index.html" ] && { echo "$D/index.html exists, not overwriting"; exit 1; }
mkdir -p "$D/assets" "$D/_prev"
cp "$SK"/assets/base/* "$D/assets/"
# GSAP and CustomEase are not bundled (GreenSock standard license): fetch the pinned version once.
GSAP_VERSION="${GSAP_VERSION:-3.14.2}"
for f in gsap.min.js CustomEase.min.js; do
  [ -s "$D/assets/$f" ] || curl -fsSL "https://cdn.jsdelivr.net/npm/gsap@${GSAP_VERSION}/dist/$f" -o "$D/assets/$f"
done
# Brand images come from the official Minara media kit, not from this repository:
#   MINARA_WORDMARK_PATH  wordmark for light backgrounds (SVG or PNG)  -> assets/minara-wordmark.<ext>
#   MINARA_AVATAR_PATH    Minara avatar (PNG)                          -> assets/avatar.png
brand() { # <env value> <target> <label>
  if [ -n "$1" ]; then [ -f "$1" ] || { echo "$3 not found: $1"; exit 1; }; cp "$1" "$2"
  elif [ ! -f "$2" ]; then echo "Set $3 to the official media-kit file (see SKILL.md)"; exit 1; fi; }
WM="${MINARA_WORDMARK_PATH:-}"; EXT="svg"; [ -n "$WM" ] && EXT="${WM##*.}"
brand "$WM" "$D/assets/minara-wordmark.$EXT" MINARA_WORDMARK_PATH
brand "${MINARA_AVATAR_PATH:-}" "$D/assets/avatar.png" MINARA_AVATAR_PATH
sed "s|assets/minara-wordmark.svg|assets/minara-wordmark.$EXT|" "$SK/assets/poster-template.html" > "$D/index.html"
cp "$SK/assets/preview.html" "$D/preview.html"
printf 'renders/\nsnapshots/\n_prev/\n' > "$D/.gitignore"
echo "Scaffolded $D"; ls "$D" "$D/assets"
