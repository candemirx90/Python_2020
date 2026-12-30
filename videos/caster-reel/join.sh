#!/bin/bash
# Run inside WORKDIR/reel when all pictures in N/ are drawn: puts pictures, closing scene and sound together -> film.mp4
set -euo pipefail
P=../a/bin/python; read S T <<<$($P -c "import json,math;e=json.load(open('ev.json'))['ev'];print(math.ceil(e['OUT']*30),round(e['END']*30))")
[ -f outro.mp4 ] || (cd outro; ../$P r4.py 8432 ../outro.mp4 0 $((T-S)))
rm -f p?.mp4; q=$((S/4)); $P film.py p0.mp4 0 $q & $P film.py p1.mp4 $q $((2*q)) & $P film.py p2.mp4 $((2*q)) $((3*q)) & $P film.py p3.mp4 $((3*q)) $S & wait
[ -f mix.wav ] || { $P mix.py; ffmpeg -v error -y -i raw.wav -af "volume=3.2dB,alimiter=limit=0.84:attack=3:release=60:level=false" -ar 48000 mix.wav; }
ffmpeg -v error -y -i p0.mp4 -i p1.mp4 -i p2.mp4 -i p3.mp4 -i outro.mp4 -i mix.wav -filter_complex "[0:v][1:v][2:v][3:v][4:v]concat=n=5:v=1[v]" -map "[v]" -map 5:a -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart film.mp4
