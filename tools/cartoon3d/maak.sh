#!/bin/sh
# sh maak.sh werkmap bundel.js tijden.json geluid.wav  -> werkmap/klaar.mp4 (4 delen tegelijk, dan geluid erbij op -14 LUFS)
set -e; D=$(cd "$(dirname "$0")" && pwd); W=$1; export BUNDEL=$2 TIJDEN=$3; mkdir -p $W/delen
P=""; for i in 0 1 2 3; do node $D/render.js $W/delen/d$i.mp4 --deel $i/4 >$W/delen/log$i 2>&1 & P="$P $!"; done; for p in $P; do wait $p; done
for i in 0 1 2 3; do echo "file 'd$i.mp4'"; done > $W/delen/lijst.txt
ffmpeg -v error -y -f concat -safe 0 -i $W/delen/lijst.txt -i $4 -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.76:level=false:attack=2:release=40 -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart $W/klaar.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $W/klaar.mp4
