#!/bin/bash
# ./cta.sh <reel.mp4>: "Follow @intimyra" + "link in bio" buttons over the last 3.2 seconds, above the area Instagram's own caption covers.
# Run once per finished video (make.sh does it). Picture of the buttons: cta.png, drawn from cta.html.
# CTA=cta-youtube ./cta.sh <copy of the video without buttons> makes the YouTube version (Subscribe).
set -e; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); s=$(python3 -c "print(round($d-3.2,2))"); t="${1%.mp4}.tmp.mp4"; h=$(dirname "$0")
ffmpeg -y -v error -threads 2 -i "$1" -loop 1 -framerate 30 -i "$h/${CTA:-cta}.png" -filter_complex "[1]format=rgba,fade=in:st=$s:d=0.25:alpha=1[c];[0][c]overlay=x=105:y='1250+260*pow(max(0,1-(t-$s)/.35),3)':enable='gte(t,$s)':shortest=1,format=yuv420p" -map 0:a -c:a copy -c:v libx264 -preset medium -crf 21 -maxrate 7M -bufsize 14M -movflags +faststart "$t"
mv "$t" "$1"
