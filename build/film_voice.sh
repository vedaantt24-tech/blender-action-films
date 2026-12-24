#!/bin/bash
# FILM=name VPY=venv/Scripts/python.exe bash film_voice.sh     story.txt -> voice.wav + exact time of every word
export PYTHONUTF8=1; V=${VPY:-venv/Scripts/python.exe}; rm -f $FILM/al*.json
for k in 0 1; do "$V" film_voice.py part $k 2 & done; wait; "$V" film_voice.py join || exit 1
ffmpeg -v error -y -i $FILM/voice24.wav -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 -ac 1 $FILM/voice.wav
for k in 0 1; do "$V" film_align.py part $k 2 & done; wait; "$V" film_align.py join 2
