#!/bin/bash
# ./make.sh <episode> <reel id> <cover second>: frames + mix.wav -> social/media/<id>/reel.mp4 and cover.jpg
# (first: python voice.py <episode> && python mix.py <episode>)
# Follow and link-in-bio buttons for the ending come from cta.sh
set -e; cd "$(dirname "$0")"; n=$1 o=../social/media/$2; mkdir -p "$o" "build/$n/frames"; rm -f "build/$n/frames/"*.jpg
EP=$n node render.js
ffmpeg -y -loglevel error -framerate 30 -i "build/$n/frames/%04d.jpg" -i "build/$n/mix.wav" -af "acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,loudnorm=I=-14:TP=-1.5:LRA=9" -ar 48000 -c:v libx264 -preset medium -crf 23 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart "$o/reel.mp4"
./cta.sh "$o/reel.mp4"
cp "build/$n/frames/$(printf %04d "$(python3 -c "print(round($3*30))")").jpg" "$o/cover.jpg"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$o/reel.mp4"
