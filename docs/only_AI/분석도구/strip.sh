#!/bin/bash
# strip.sh video start dur fps cols rows out
F=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf
ffmpeg -v error -y -ss $2 -t $3 -i "$1" -vf "fps=$4,scale=320:180,drawtext=fontfile=$F:text='%{pts\:hms\:$2}':x=4:y=4:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.7,tile=${5}x${6}:padding=3:color=white" -frames:v 1 "$7"
