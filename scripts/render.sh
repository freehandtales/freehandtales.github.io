#!/usr/bin/env bash
# Renders the envelope scene to a 1080x1920, 30 fps, 5 s MP4.
#   scripts/render.sh                                  -> exports/video/katha-before-craft-intro.mp4
#   scripts/render.sh "Episode 2" exports/video/episode-2.mp4      -> custom label and file name
# make-reel.sh reuses this for the opening scene through PAGE, QUERY and FRAMES.
set -euo pipefail
cd "$(dirname "$0")/.."
LABEL="${1:-Founder Series}"; OUT="${2:-exports/video/katha-before-craft-intro.mp4}"; FRAMES="${FRAMES:-50}"
CHROME="${CHROME:-$(command -v google-chrome || command -v chromium || command -v chromium-browser)}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
export CHROME TMP URL="file://$PWD/src/${PAGE:-envelope.html}?label=$(printf %s "$LABEL" | sed 's/ /%20/g')${QUERY:-}"
shot(){ n=$(printf %03d "$1")
  "$CHROME" --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --user-data-dir="$TMP/p$n" \
    --window-size=1080,2100 --screenshot="$TMP/$n.png" "$URL&frame=$1" >/dev/null 2>&1; rm -rf "$TMP/p$n"; }
export -f shot
seq 0 $((FRAMES-1)) | xargs -P 8 -I{} bash -c 'shot {}'
[ "$(ls "$TMP"/*.png | wc -l)" = "$FRAMES" ] || { echo "Some frames failed to render" >&2; exit 1; }
[ -z "${KEEP:-}" ] || { mkdir -p "$KEEP"; cp "$TMP"/*.png "$KEEP"/; }
ffmpeg -v error -y -framerate 10 -i "$TMP/%03d.png" -vf "crop=1080:1920:0:0,scale=out_color_matrix=bt709:out_range=tv,fps=30,format=yuv420p" \
  -c:v libx264 -preset slow -crf 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart "$OUT"
echo "Wrote $OUT"
