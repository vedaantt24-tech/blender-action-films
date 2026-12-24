#!/bin/bash
# FILM=name bash film_preview.sh strips A B            -> 4 small moments of shots A..B-1, one contact sheet NAME/preview.jpg
# FILM=name bash film_preview.sh big 3 7 12            -> 3 larger moments of the shots you list
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.3/blender.exe}"; mode=$1; shift; mkdir -p $FILM/strip $FILM/stills; rm -f $FILM/log_*.txt
if [ "$mode" = strips ]; then A=$1; B=$2; q=$(( (B-A+2)/3 )); for i in 0 1 2; do a=$((A+i*q)); b=$((a+q)); [ $b -gt $B ] && b=$B; [ $a -lt $b ] && "$BL" -b --factory-startup -P story.py -- strip $a $b > $FILM/log_$i.txt 2>&1 & done; wait
else rm -f $FILM/stills/*; L=("$@"); for w in 0 1 2; do l=""; for ((j=w;j<${#L[@]};j+=3)); do for f in .12 .5 .88; do l="$l,${L[j]}:$f"; done; done; [ -n "$l" ] && "$BL" -b --factory-startup -P story.py -- stills "${l#,}" > $FILM/log_$w.txt 2>&1 & done; wait; fi
grep -h -E "Error|line [0-9]+, in" $FILM/log_*.txt | sort | uniq -c | head
python - "$mode" "$@" <<'P'
import sys,glob,os
from PIL import Image,ImageDraw
F=os.environ['FILM']; m=sys.argv[1]; a=[int(x) for x in sys.argv[2:]]; A=list(range(a[0],a[1])) if m=='strips' else a; n,w,h=(4,100,178) if m=='strips' else (3,190,338); C=5 if m=='strips' else 4
A=[i for i in A if glob.glob(F+('/strip/%03d_*.jpg'%i if m=='strips' else '/stills/s%03d_*.jpg'%i))]; S=Image.new('RGB',(C*(n*w+8),max(1,-(-len(A)//C))*(h+6)),'white'); d=ImageDraw.Draw(S)
for q,i in enumerate(A):
    x,y=q%C*(n*w+8),q//C*(h+6)
    for j,p in enumerate(sorted(glob.glob(F+('/strip/%03d_*.jpg'%i if m=='strips' else '/stills/s%03d_*.jpg'%i)))[:n]): S.paste(Image.open(p).resize((w,h)),(x+j*w,y))
    d.rectangle((x,y,x+24,y+13),fill='black'); d.text((x+2,y+1),str(i),fill='yellow')
S.save(F+'/preview.jpg',quality=91); print(len(A),'shots ->',F+'/preview.jpg')
P
