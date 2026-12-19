#!/bin/sh
# Usage: tools/encode.sh <slides_dir> <output_name.mp4>
# Expects <slides_dir>/s0.png ... sN.png (1080x1920). Each slide lasts 7 s with fades.
set -e
DIR="$1"; OUT="$2"; TMP=$(mktemp -d)
N=$(ls "$DIR"/s*.png | wc -l)
i=0
while [ $i -lt $N ]; do
  ffmpeg -y -loglevel error -loop 1 -framerate 30 -t 7 -i "$DIR/s$i.png" \
    -vf "fade=t=in:st=0:d=0.6,fade=t=out:st=6.4:d=0.6,format=yuv420p" \
    -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p "$TMP/c$i.mp4"
  echo "file '$TMP/c$i.mp4'" >> "$TMP/list.txt"; i=$((i+1))
done
ffmpeg -y -loglevel error -f concat -safe 0 -i "$TMP/list.txt" -c copy "$OUT.tmp.mp4"
mv "$OUT.tmp.mp4" "$OUT"
rm -rf "$TMP"
