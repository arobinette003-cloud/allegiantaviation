#!/bin/sh
# sh sheet.sh <slug>: two stills per line, tiled into sheetN.png to look at. sh sheet.sh <slug> final: contact sheet of the finished video
cd "$(dirname "$0")"; e=episodes/$1; rm -f $e/still_*.png $e/sheet*.png
if [ "$2" = final ]; then ffmpeg -y -loglevel error -i videos/$1.mp4 -vf "fps=1/2,scale=270:-1,tile=7x3" $e/sheet%d.png
else T=$(python3 -c "
import json
T=json.load(open('$e/timing.json'));print(*[round(a+(b-a)*q,2) for a,b,_ in T for q in((.3,.9) if b-a<4 else (.2,.55,.92))])")
set -- $T; n=$(($#/2)); A=$(echo $T|cut -d' ' -f1-$n); B=$(echo $T|cut -d' ' -f$((n+1))-); python3 make.py $e stills $A & python3 make.py $e stills $B; wait
ffmpeg -y -loglevel error -pattern_type glob -i "$e/still_*.png" -vf "scale=360:-1,tile=5x2" $e/sheet%d.png; fi; ls $e/sheet*.png
