#!/usr/bin/env bash
set -euo pipefail

# Build a contact sheet of frames from a video file (or image directory) for visual QA.
# Usage:
#   ./scripts/frame_sheet.sh <input.mp4> [output.jpg] [cols] [rows] [interval_sec]
#   ./scripts/frame_sheet.sh ./frames_dir output_sheet.jpg 4 3

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <input.mp4 | frames_dir> [output.jpg] [cols=4] [rows=3] [interval_sec=auto]" >&2
  exit 2
fi

INPUT="$1"
OUTPUT="${2:-frame_sheet.jpg}"
COLS="${3:-4}"
ROWS="${4:-3}"
INTERVAL="${5:-}"
TOTAL_TILES=$((COLS * ROWS))

mkdir -p "$(dirname "$OUTPUT")"

if [[ -d "$INPUT" ]]; then
  echo "Building contact sheet from image directory: $INPUT -> $OUTPUT (${COLS}x${ROWS})"
  python3 - "$INPUT" "$OUTPUT" "$COLS" "$ROWS" <<'PY'
import sys
from pathlib import Path
from PIL import Image, ImageDraw

in_dir = Path(sys.argv[1])
out_path = Path(sys.argv[2])
cols, rows = int(sys.argv[3]), int(sys.argv[4])
imgs = sorted(p for p in in_dir.iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"})
if not imgs:
    print(f"ERROR: No images found in {in_dir}", file=sys.stderr)
    sys.exit(2)

imgs = imgs[: cols * rows]
tw, th = 480, 270
sheet = Image.new("RGB", (cols * tw, rows * th), (18, 16, 26))
draw = ImageDraw.Draw(sheet)

for idx, p in enumerate(imgs):
    r, c = divmod(idx, cols)
    with Image.open(p).convert("RGB") as im:
        im.thumbnail((tw, th))
        ox = c * tw + (tw - im.width) // 2
        oy = r * th + (th - im.height) // 2
        sheet.paste(im, (ox, oy))
        draw.rectangle([c * tw + 6, r * th + 6, c * tw + 210, r * th + 28], fill=(12, 10, 20))
        draw.text((c * tw + 12, r * th + 11), p.name[:26], fill=(255, 224, 178))

sheet.save(out_path, quality=90)
print(f"Saved frame sheet ({len(imgs)} tiles): {out_path}")
PY
  exit 0
fi

if [[ ! -f "$INPUT" ]]; then
  echo "ERROR: input not found: $INPUT" >&2
  exit 2
fi

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "ERROR: ffmpeg is not installed. Install ffmpeg to generate video frame sheets." >&2
  exit 3
fi

if command -v ffprobe >/dev/null 2>&1; then
  echo "=== ffprobe check ==="
  ffprobe -v error -show_entries format=duration,size,bit_rate:stream=codec_name,codec_type,width,height,r_frame_rate,pix_fmt,sample_rate,channels -of default=noprint_wrappers=1 "$INPUT"
  echo "====================="
  DURATION="$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$INPUT" || echo 0)"
else
  DURATION="0"
fi

if [[ -z "$INTERVAL" ]]; then
  INTERVAL="$(python3 - "$DURATION" "$TOTAL_TILES" <<'PY'
import sys
dur = float(sys.argv[1] or 0)
tiles = max(1, int(sys.argv[2]))
print(f"{max(0.25, dur / tiles):.3f}" if dur > 0 else "1.0")
PY
)"
fi

ffmpeg -y -i "$INPUT" \
  -vf "fps=1/${INTERVAL},scale=480:-2,tile=${COLS}x${ROWS}:padding=6:color=0x141220" \
  -frames:v 1 -q:v 3 "$OUTPUT"

echo "Saved contact sheet: $OUTPUT (interval=${INTERVAL}s, grid=${COLS}x${ROWS})"
