#!/bin/bash
# FILM=name FRDIR=/folder/for/frames bash film_render.sh     (3 Blenders side by side; run it again after a stop: finished frames are skipped)
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.3/blender.exe}"; export FRDIR=${FRDIR:-$FILM/frames}; mkdir -p "$FRDIR"
"$BL" -b --factory-startup -P story.py -- cuts 2>&1 | grep -E "SHOTS|Error"
for k in 0 1 2; do "$BL" -b --factory-startup -P story.py -- frames $k 3 > $FILM/render_$k.log 2>&1 & done; wait
grep -h -E "Error|line [0-9]+, in" $FILM/render_*.log | sort | uniq -c | head; echo "frames: $(ls "$FRDIR" | wc -l)"
