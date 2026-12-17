#!/usr/bin/env bash
# Fast review clip of a HyperFrames composition: composition size (1080p), 60fps, draft quality.
# Whole film, or only the part that changed (--start/--end). For review only, never for delivery:
# the 4K master is rendered once, for the whole film, after the operator approves the review cut.
#
# usage: review_cut.sh <project-dir> [start end] [-c composition.html] [-o out.mp4]
#   review_cut.sh .                 # whole film      -> review/<slug>-review-<HHMMSS>.mp4
#   review_cut.sh . 12.5 18         # 12.5s..18s only -> review/<slug>-12.5-18-<HHMMSS>.mp4
# env: HF_VERSION (default 0.9.102: the first pinned version with --start/--end)
#      PAD (default 0.5): seconds added before start and after end, so the change is seen in context
set -euo pipefail

DIR="${1:?usage: review_cut.sh <project-dir> [start end] [-c comp.html] [-o out.mp4]}"; shift
START=""; END=""; COMP=""; OUT=""
if [ $# -ge 2 ] && [[ "$1" =~ ^[0-9.]+$ ]] && [[ "$2" =~ ^[0-9.]+$ ]]; then START="$1"; END="$2"; shift 2; fi
while [ $# -gt 0 ]; do
  case "$1" in
    -c) COMP="$2"; shift 2 ;;
    -o) OUT="$2"; shift 2 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done
HF_VERSION="${HF_VERSION:-0.9.102}"
PAD="${PAD:-0.5}"

cd "$DIR"
SLUG=$(basename "$PWD")
STAMP=$(date +%H%M%S)
mkdir -p review
ARGS=(--fps 60 -q draft --quiet)
[ -n "$COMP" ] && ARGS+=(-c "$COMP")
if [ -n "$START" ]; then
  S=$(python3 -c "print(max(0.0, $START - $PAD))")
  E=$(python3 -c "print($END + $PAD)")
  ARGS+=(--start "$S" --end "$E")
  : "${OUT:=review/${SLUG}-${START}-${END}-${STAMP}.mp4}"
else
  : "${OUT:=review/${SLUG}-review-${STAMP}.mp4}"
fi

T0=$(date +%s)
npx -y "hyperframes@${HF_VERSION}" render . "${ARGS[@]}" -o "$OUT"
T1=$(date +%s)

INFO=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$OUT")
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")
if [ -n "$START" ]; then
  echo "review clip ${S}s-${E}s (change ${START}-${END}, ${PAD}s padding) -> $OUT  [$INFO, ${DUR}s, $((T1-T0))s to render]"
  echo "clip time 0 = film time ${S}s"
else
  echo "review cut -> $OUT  [$INFO, ${DUR}s, $((T1-T0))s to render]"
fi
