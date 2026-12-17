#!/usr/bin/env bash
# Export a Minara motion poster in the same delivery format as the Minara demo / launch films.
# Usage: export_poster.sh <project-dir> <Name> [cover-frame]
#   Name         file prefix, e.g. Minara-Web-Poster
#   cover-frame  0-based frame index (60fps) of the cover; default = last frame
# Steps: HyperFrames 4K60 master -> cover PNG from the master -> 2560x1440 60fps H.264 (lanczos, CRF 14)
#        with the cover held 0.1s (6 frames) in front -> verify -> delete the master.
# Outputs in <dir>/renders/: <Name>-2K-60fps-cover.mp4 (the only video kept), <Name>-cover-2560x1440.png, _check-strip.png
# Only one video is kept to save disk: the 4K master and a no-cover 2K file are not kept. If the check fails,
# the script stops and leaves the master so nothing has to be re-rendered.
set -euo pipefail
[ $# -ge 2 ] || { sed -n '2,11p' "$0"; exit 2; }
SK="$(cd "$(dirname "$0")/.." && pwd)"; D="$(cd "$1" && pwd)"; N="$2"; LOW="$(echo "$N" | tr '[:upper:]' '[:lower:]')"
R="$D/renders"; mkdir -p "$R"; cd "$D"
npx -y hyperframes@0.8.164 lint . | tail -2
# --workers 1 keeps frame capture small on a nearly full disk
npx -y hyperframes@0.8.164 render . --fps 60 --resolution 4k --quality delivery --workers 1 -o "$R/$LOW-4k60-master.mp4" | tail -3
M="$R/$LOW-4k60-master.mp4"
NF=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$M")
CF="${3:-$((NF-1))}"
ffmpeg -v error -y -i "$M" -vf "select=eq(n\,$CF),scale=2560:1440:flags=lanczos" -frames:v 1 "$R/$N-cover-2560x1440.png"
CRF=14 "$SK/scripts/prepend_cover.sh" "$M" "$R/$N-cover-2560x1440.png" "$R/$N-2K-60fps-cover.mp4" 0.1 2560x1440 >/dev/null
F="$R/$N-2K-60fps-cover.mp4"
echo "master frames: $NF · cover frame: $CF"
printf '%s  ' "$(basename "$F")"
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames:format=duration -of compact=p=0 "$F" | tr '\n' ' '; echo
IFS=, read -r W H FR FN < <(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames -of csv=p=0 "$F")
[ "$W,$H,$FR,$FN" = "2560,1440,60/1,$((NF+6))" ] || { echo "CHECK FAILED: expected 2560,1440,60/1,$((NF+6)); master kept at $M" >&2; exit 1; }
# contact strip: cover frames 0 and 5, first film frame 6, and 1s in
ffmpeg -v error -y -i "$R/$N-2K-60fps-cover.mp4" -vf "select='eq(n\,0)+eq(n\,5)+eq(n\,6)+eq(n\,66)',scale=640:-1,tile=4x1" -frames:v 1 "$R/_check-strip.png"
echo "check strip: $R/_check-strip.png"
rm -f "$M" "$R/$N-2K-60fps.mp4"
echo "kept: $F (master and no-cover file removed)"
