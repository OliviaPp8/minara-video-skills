#!/usr/bin/env bash
# Append your brand end card (logo + download QR) to a finished film.
#   landscape -> brand kit motion clip  $BRAND_DIR/end-card/landscape.mp4 (keeps its own sound)
#   portrait  -> brand kit static SVG   $BRAND_DIR/end-card/portrait.svg, centred on #141416, held HOLD seconds, 0.3s fade-in
# Orientation comes from the input's width/height. Output keeps the input's size, 60fps, H.264 + AAC.
#
# usage: append_end_card.sh <in.mp4> <out.mp4> [hold_seconds_portrait=3]
# env:   BRAND_DIR         brand kit folder (required unless both END_CARD_* are set)
#        END_CARD_LANDSCAPE / END_CARD_PORTRAIT_SVG   override the two asset paths
#        CRF               x264 CRF (default 16)
set -euo pipefail

IN="${1:?usage: append_end_card.sh <in.mp4> <out.mp4> [hold]}"
OUT="${2:?usage: append_end_card.sh <in.mp4> <out.mp4> [hold]}"
HOLD="${3:-3}"
CRF="${CRF:-16}"
BRAND="${BRAND_DIR:-}"
LAND_CLIP="${END_CARD_LANDSCAPE:-$BRAND/end-card/landscape.mp4}"
PORT_SVG="${END_CARD_PORTRAIT_SVG:-$BRAND/end-card/portrait.svg}"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"

read -r W H < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=s=x:p=0 "$IN" | tr x ' ')
HAS_A=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$IN" | head -1)
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

if [ "$W" -ge "$H" ]; then
  ORI=landscape
  [ -f "$LAND_CLIP" ] || { echo "missing landscape end card: $LAND_CLIP" >&2; exit 2; }
  END_IN=(-i "$LAND_CLIP")
  END_V="[1:v]scale=${W}:${H}:flags=lanczos,fps=60,format=yuv420p,setsar=1[v1]"
  END_A="[1:a]aresample=48000,aformat=channel_layouts=stereo[a1]"
else
  ORI=portrait
  [ -f "$PORT_SVG" ] || { echo "missing portrait end card: $PORT_SVG" >&2; exit 2; }
  [ -x "$CHROME" ] || { echo "Google Chrome not found (set CHROME=...)" >&2; exit 2; }
  cp "$PORT_SVG" "$TMP/end.svg"
  IMG_W=$(( W * 53 / 100 ))
  cat > "$TMP/end.html" <<HTML
<html><body style="margin:0;width:${W}px;height:${H}px;background:#141416;display:flex;align-items:center;justify-content:center"><img src="end.svg" style="width:${IMG_W}px"></body></html>
HTML
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --window-size="${W},${H}" --screenshot="$TMP/end.png" "file://$TMP/end.html" >/dev/null 2>&1
  [ -s "$TMP/end.png" ] || { echo "Chrome did not render the portrait end card" >&2; exit 2; }
  END_IN=(-loop 1 -framerate 60 -t "$HOLD" -i "$TMP/end.png" -f lavfi -t "$HOLD" -i "anullsrc=r=48000:cl=stereo")
  END_V="[1:v]scale=${W}:${H},fps=60,format=yuv420p,setsar=1,fade=t=in:st=0:d=0.3:color=0x141416[v1]"
  END_A="[2:a]anull[a1]"
fi

if [ -n "$HAS_A" ]; then
  A0="[0:a]aresample=48000,aformat=channel_layouts=stereo[a0]"
  A0_IN=()
else
  # silent track for the film part, as its own input after the end-card inputs
  A0_IN=(-f lavfi -t "$DUR" -i "anullsrc=r=48000:cl=stereo")
  IDX=$([ "$ORI" = landscape ] && echo 2 || echo 3)
  A0="[${IDX}:a]anull[a0]"
fi

ffmpeg -v error -y -i "$IN" "${END_IN[@]}" ${A0_IN[@]+"${A0_IN[@]}"} -filter_complex \
  "[0:v]fps=60,format=yuv420p,setsar=1[v0];${A0};${END_V};${END_A};[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf "$CRF" -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart "$OUT"

echo "$ORI end card appended -> $OUT ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")s, was ${DUR}s)"
