#!/usr/bin/env bash
# Exports the looping logo and hanger GIFs into exports/gifs/:
#   exports/gifs/          1080 x 1080, full quality, for editing and big screens
#   exports/gifs/phone/     540 x 540, light enough to open and share on a phone
#
#   scripts/make-gifs.sh              -> blush artwork: on red, and transparent
#   INK=C70301 scripts/make-gifs.sh   -> same motion, transparent only, in another colour
#
# The phone files are squeezed with gifsicle (taken from npm if it is not installed).
# PHONE=720 makes them larger; LOSSY=0 turns the squeeze off.
set -euo pipefail
cd "$(dirname "$0")/.."; mkdir -p exports/gifs/phone
PHONE="${PHONE:-540}"; LOSSY="${LOSSY:-20}"
if command -v gifsicle >/dev/null; then GIFSICLE=(gifsicle); elif command -v npx >/dev/null; then GIFSICLE=(npx --yes gifsicle@7); else GIFSICLE=(); fi
CHROME="${CHROME:-$(command -v google-chrome || command -v chromium || command -v chromium-browser)}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT; export CHROME TMP URL="file://$PWD/src/gifs.html"
shot(){ n=$(printf %03d "$2"); "$CHROME" --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --user-data-dir="$TMP/p$n" \
  --default-background-color=00000000 --window-size=1080,1260 --screenshot="$TMP/$n.png" "$URL?$1&frame=$2" >/dev/null 2>&1; rm -rf "$TMP/p$n"; }
export -f shot
gif(){ # name, query, drawings, drawings per second
  rm -f "$TMP"/*.png; seq 0 $(($3-1)) | xargs -P 8 -I{} bash -c "shot '$2' {}"
  [ "$(ls "$TMP"/*.png | wc -l)" = "$3" ] || { echo "Some frames failed to render" >&2; exit 1; }
  ffmpeg -v error -y -framerate "$4" -i "$TMP/%03d.png" -filter_complex "crop=1080:1080:0:0,split[a][b];[a]palettegen=stats_mode=full:reserve_transparent=1[p];[b][p]paletteuse=dither=none:alpha_threshold=128" -loop 0 "exports/gifs/$1.gif"
  ffmpeg -v error -y -framerate "$4" -i "$TMP/%03d.png" -filter_complex "crop=1080:1080:0:0,scale=$PHONE:$PHONE:flags=lanczos,split[a][b];[a]palettegen=stats_mode=full:reserve_transparent=1[p];[b][p]paletteuse=dither=none:alpha_threshold=128" -loop 0 "$TMP/phone.gif"
  if [ "${#GIFSICLE[@]}" -gt 0 ] && [ "$LOSSY" != 0 ]; then "${GIFSICLE[@]}" -O3 --lossy="$LOSSY" "$TMP/phone.gif" -o "exports/gifs/phone/$1.gif"
  else cp "$TMP/phone.gif" "exports/gifs/phone/$1.gif"; [ "${#GIFSICLE[@]}" -gt 0 ] || echo "  (gifsicle not found: phone GIF left unsqueezed)"; fi
  echo "Wrote exports/gifs/$1.gif  ($(( $(wc -c <"exports/gifs/$1.gif")/1024 )) KB)   phone/$1.gif  ($(( $(wc -c <"exports/gifs/phone/$1.gif")/1024 )) KB)"; }
if [ -n "${INK:-}" ]; then gif "chithram-logo-transparent-$INK" "art=logo&clear&ink=$INK" 80 20; gif "chithram-hanger-transparent-$INK" "art=hanger&clear&ink=$INK" 20 10
else
  gif chithram-logo "art=logo" 80 20;     gif chithram-logo-transparent "art=logo&clear" 80 20
  gif chithram-hanger "art=hanger" 20 10; gif chithram-hanger-transparent "art=hanger&clear" 20 10
fi
