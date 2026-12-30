#!/bin/bash
# Rebuilds the work folder of the film from this project alone.  Usage: bash build/setup.sh WORKDIR
# Needs: python3, node/npm, ffmpeg, a Chromium that Playwright can start, and access to pypi, npm and raw.githubusercontent.com
set -euo pipefail
R=$(cd "$(dirname "$0")/.." && pwd); mkdir -p "$1"; W=$(cd "$1" && pwd); F=$W/film10
[ -e "$F" ] && { echo "$F exists already, nothing done"; exit 1; }
mkdir -p "$F/final" "$F/v" "$W/film9" "$W/tts" "$W/crunchsnd/mix" "$W/stem"
cp "$R/build/scene-v15.js" "$W/film9/scene.js"
for f in "$R"/*; do case "$f" in *.mp4|*/build|*/techniques|*/outro|*/m|*/anim) ;; *) cp -r "$f" "$F/";; esac; done
cp -r "$R/../mystery-scrape-sedan/m" "$R/../mystery-scrape-sedan/anim" "$F/"
cp "$R"/techniques/*.{py,js} "$R"/build/*.{py,sh} "$F/"
cp "$R"/techniques/new-cars/{mk11,tyre}.py "$F/"; cp "$R"/techniques/new-cars/{murphy,own}.glb "$F/a/"   # the cars since version 21
cp -r "$R/outro/." "$W/stem/"
curl -sfL https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-Bold.ttf -o "$W/tts/Poppins-Bold.ttf"
cp "$W/tts/Poppins-Bold.ttf" "$W/stem/"
sed -i "s#^F='.*#F='$W/tts/Poppins-Bold.ttf'#" "$F/render.py"
ffmpeg -v error -y -i "$R/outro/sound-v16.flac" -c:a pcm_s16le "$W/crunchsnd/mix/g0.68.wav"
(cd "$F" && npm i --silent >/dev/null) &
(python3 -m venv "$W/venv" && "$W/venv/bin/pip" -q install playwright==1.63.0 numpy opencv-python-headless pillow soundfile) &
wait
echo "Ready: $F"
echo "Next: ../venv/bin/python pieces.py $R/mystery-scrape-realistic-v21.mp4   (cuts the finished film into pieces, about 2 minutes)"
