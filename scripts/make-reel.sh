#!/usr/bin/env bash
# Builds the opening ("Watch us stitch CHITHRAM from scratch") and joins it to the envelope intro.
#
#   1. Video:      save it as media/clip.mp4         (or .mov / .webm; none = placeholder)
#   2. Voice-over: save it as media/voiceover.mp3    (or .m4a / .wav; none = the clip's own sound)
#   3. Run         scripts/make-reel.sh
#
# The opening lasts 5 s, or longer if the voice-over needs it. A short clip loops.
# Optional:  LENGTH=8               opening length in seconds
#            CLIP_START=2.5         skip the first seconds of the clip
#            CROP_X=0.5 CROP_Y=0.3  which part of the clip to keep (0 = left/top, 1 = right/bottom)
#            VOICE_AT=0.4           when the voice starts, in seconds
#            TOP="..." BOTTOM="..." change the words around the logo (letters and numbers only)
set -euo pipefail
cd "$(dirname "$0")/.."
INTRO=exports/video/katha-before-craft-intro.mp4; OPENING=exports/video/chithram-opening.mp4; OUT=exports/video/katha-before-craft-reel.mp4
VOICE_AT="${VOICE_AT:-0.4}"; LENGTH="${LENGTH:-5}"
first(){ for f in "$@"; do [ -f "$f" ] && { echo "$f"; return; }; done; true; }
dur(){ ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
CLIP="$(first media/clip.{mp4,mov,webm,MP4,MOV})"; VOICE="$(first media/voiceover.{mp3,m4a,wav,aac})"
[ -f "$INTRO" ] || scripts/render.sh
[ -z "$VOICE" ] || LENGTH=$(awk -v l="$(dur "$VOICE")" -v a="$VOICE_AT" -v m="$LENGTH" 'BEGIN{n=l+a+0.4; n=int(n*10+0.999)/10; print (n>m)?n:m}')
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT
words="&top=$(printf %s "${TOP:-Watch us stitch}" | sed 's/ /%20/g')&bottom=$(printf %s "${BOTTOM:-from scratch}" | sed 's/ /%20/g')"
page(){ PAGE=opening.html QUERY="$words&mode=$1" FRAMES=$2 KEEP="$W/$1" scripts/render.sh x "$W/$1.mp4" >/dev/null; }

# the frame is still once the words are in, so only the first 2 s are drawn and the last drawing is held
ENC=(-c:v libx264 -preset slow -crf 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 15360)
END="scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"; HELD="crop=1080:1920:0:0,fps=30,tpad=stop_mode=clone:stop_duration=$LENGTH"
if [ -n "$CLIP" ]; then
  page frame 20; page matte 1
  # window in opening.html: x 234, y 464, 612 x 668 (a few px of bleed on each side)
  ffmpeg -v error -y -framerate 10 -i "$W/frame/%03d.png" -stream_loop -1 -ss "${CLIP_START:-0}" -i "$CLIP" -loop 1 -framerate 30 -i "$W/matte/000.png" -filter_complex "
    [0:v]$HELD[base];
    [1:v]setpts=PTS-STARTPTS,fps=30,scale=632:688:force_original_aspect_ratio=increase,crop=632:688:(iw-632)*${CROP_X:-0.5}:(ih-688)*${CROP_Y:-0.5},setsar=1,format=gbrp,pad=1080:1920:224:454[vid];
    [2:v]crop=1080:1920:0:0,format=gray[m];[vid][m]alphamerge[win];[base][win]overlay=format=gbrp,$END[v]" -map "[v]" -t "$LENGTH" "${ENC[@]}" "$W/o.mp4"
else
  page placeholder 20
  ffmpeg -v error -y -framerate 10 -i "$W/placeholder/%03d.png" -vf "$HELD,$END" -t "$LENGTH" "${ENC[@]}" "$W/o.mp4"
fi
printf "file '%s'\n" "$W/o.mp4" "$PWD/$INTRO" > "$W/list"
ffmpeg -v error -y -f concat -safe 0 -i "$W/list" -c copy "$W/all.mp4"

SOUND=none; IN=()
if [ -n "$VOICE" ]; then SOUND="$VOICE"; IN=(-i "$VOICE"); MS=$(awk -v a="$VOICE_AT" 'BEGIN{print int(a*1000)}')
elif [ -n "$CLIP" ] && [ -n "$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$CLIP")" ]; then SOUND="from the clip"; IN=(-stream_loop -1 -ss "${CLIP_START:-0}" -i "$CLIP"); MS=0; fi
finish(){ if [ "$SOUND" = none ]; then ffmpeg -v error -y -i "$1" -c copy -movflags +faststart "$2"
  else ffmpeg -v error -y -i "$1" "${IN[@]}" -filter_complex "[1:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,adelay=$MS|$MS,atrim=0:$LENGTH,apad[a]" \
    -map 0:v -map "[a]" -t "$(dur "$1")" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$2"; fi; }
finish "$W/o.mp4" "$OPENING"; finish "$W/all.mp4" "$OUT"
echo "Video: ${CLIP:-placeholder}   Sound: $SOUND   Opening: ${LENGTH}s"
echo "Wrote $OPENING and $OUT"
