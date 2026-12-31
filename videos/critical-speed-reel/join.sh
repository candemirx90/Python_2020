#!/bin/bash
# Run in the work folder when N/ holds all frames and mix.wav exists -> film.mp4
set -euo pipefail
R=${SKILL:-../reel-creation-v2/reel-creation}
v/bin/python $R/scripts/closing.py film closing.mp4 7.5 1.84 5.057 5.59
ffmpeg -v error -y -framerate 30 -i N/%04d.jpg -i closing.mp4 -i mix.wav -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1[a];[1:v]setsar=1[b];[a][b]concat=n=2:v=1[v]" -map "[v]" -map 2:a -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart film.mp4
