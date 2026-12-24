#!/bin/bash
# FILM=name FRDIR=... OUTDIR=... bash film_finish.sh      captions -> encode -> join with sound -> small copy -> checks
export FRDIR=${FRDIR:-$FILM/frames} OUTDIR=${OUTDIR:-$FILM/out} PYTHONUTF8=1; mkdir -p "$OUTDIR"; N=$(python -c "import json;print(int((json.load(open('$FILM/dur.json'))+.55)*30))"); T=$(dirname "$OUTDIR")
[ "$(ls "$FRDIR" | wc -l)" -ge "$N" ] || { echo "only $(ls "$FRDIR" | wc -l) of $N frames: run film_render.sh again"; exit 1; }
P=${PARTS:-8}; for ((k=0;k<P;k++)); do python film_post.py $k $P 2>&1 >/dev/null | tail -1 & done; wait; echo "captioned $(ls "$OUTDIR" | wc -l) of $N"
V="scale=out_color_matrix=bt709:out_range=tv"; C="-pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"; q=$(( (N+3)/4 ))
for i in 0 1 2 3; do ffmpeg -v error -y -framerate 30 -start_number $((i*q)) -i "$OUTDIR/%05d.jpg" -frames:v $q -vf $V -c:v libx264 -threads 4 -preset medium -crf 18 $C "$T/${FILM}_seg$i.mp4" & done; wait
for i in 0 1 2 3; do echo "file '${FILM}_seg$i.mp4'"; done > "$T/${FILM}_list.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$T/${FILM}_list.txt" -i $FILM/mix.wav -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest "$FILM/${FILM}_full.mp4"
D=$(python -c "print(int($N/30)+1)"); KB=$(( 27*8192/D-104 )); [ $KB -gt 1400 ] && KB=1400
ffmpeg -v error -y -i "$FILM/${FILM}_full.mp4" -vf scale=540:960:flags=area -c:v libx264 -preset fast -b:v ${KB}k -maxrate $((KB*2))k -bufsize $((KB*4))k -c:a aac -b:a 96k -movflags +faststart "$FILM/${FILM}_small.mp4"
echo "--- checks"; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 "$FILM/${FILM}_full.mp4"
ffmpeg -hide_banner -nostats -i "$FILM/${FILM}_full.mp4" -vf "scale=270:480,blackdetect=d=0.3:pic_th=0.98,freezedetect=n=-55dB:d=0.7" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_start|^ +(I|Peak):" | tail -8; ls -la $FILM/${FILM}_*.mp4 | awk '{print $5/1048576" MiB",$NF}'
