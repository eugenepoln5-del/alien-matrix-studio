#!/usr/bin/env bash
# Render a full-length 1080x1920 (9:16) cinema vertical version for TikTok/Reels/Shorts.
# Uses drawtext textfile= + expansion=none so apostrophes/punctuation never break FFmpeg filters.
set -euo pipefail

if [ "$#" -lt 3 ]; then
  echo "Usage: $0 <input_16x9.mp4> <output_9x16.mp4> <title_line1> [title_line2]" >&2
  exit 1
fi

INPUT="$1"
OUTPUT="$2"
LINE1="$3"
LINE2="${4:-}"

if [ ! -f "$INPUT" ]; then
  echo "Input file not found: $INPUT" >&2
  exit 1
fi

TMPDIR="$(mktemp -d)"
trap 'rm -rf "$TMPDIR"' EXIT

printf '%s' "$LINE1" > "$TMPDIR/line1.txt"
FONT_OPT=""
for f in "/System/Library/Fonts/Supplemental/Arial Bold.ttf" \
         "/System/Library/Fonts/Helvetica.ttc" \
         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; do
  if [ -f "$f" ]; then
    FONT_OPT="fontfile=$f:"
    break
  fi
done

FILTER="[0:v]split=2[bg][fg];\
[bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=28:12,eq=brightness=-0.22:saturation=0.75[bgb];\
[fg]scale=1080:-2[fgs];\
[bgb][fgs]overlay=(W-w)/2:(H-h)/2[base];\
[base]drawtext=${FONT_OPT}textfile=$TMPDIR/line1.txt:expansion=none:fontcolor=white:fontsize=64:borderw=4:bordercolor=black@0.85:x=(w-text_w)/2:y=320"

if [ -n "$LINE2" ]; then
  printf '%s' "$LINE2" > "$TMPDIR/line2.txt"
  FILTER="${FILTER},drawtext=${FONT_OPT}textfile=$TMPDIR/line2.txt:expansion=none:fontcolor=#F6A623:fontsize=46:borderw=3:bordercolor=black@0.85:x=(w-text_w)/2:y=406"
fi

FILTER="${FILTER}[outv]"

ffmpeg -y -v error -i "$INPUT" \
  -filter_complex "$FILTER" \
  -map "[outv]" -map "0:a?" \
  -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart \
  "$OUTPUT"

echo "Rendered 9:16 cinema vertical -> $OUTPUT"
