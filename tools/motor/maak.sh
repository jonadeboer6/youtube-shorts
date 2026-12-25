#!/bin/bash
# ./maak.sh 11_most_moons 12_...  -> ../../shorts/short_NAAM.mp4 en controleblad in $BLAD
cd "$(dirname "$0")"; for i in "$@"; do node render.js v/$i.js ../../shorts/short_$i.mp4 && ffprobe -v error -show_entries format=duration,size -of csv=p=0 ../../shorts/short_$i.mp4; done; echo ALLES_KLAAR
