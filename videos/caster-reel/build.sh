#!/bin/bash
# Rebuilds the reel in WORKDIR from this repository. Usage: bash build.sh WORKDIR   (about an hour on 4 cores)
# Needs uv, ffmpeg, Chromium for Playwright, Inter fonts, and access to pypi, github and mixkit.
set -euo pipefail
R=$(cd "$(dirname "$0")" && pwd); G=$(git -C "$R" rev-parse --show-toplevel); mkdir -p "$1"; W=$(cd "$1" && pwd); mkdir -p "$W"/{tts,snd,reel/clip,reel/tex}
cp -r "$R"/*.py "$R/outro" "$W/reel/"
A=origin/claude/tender-thompson-6flt1j; B=origin/claude/exciting-goldberg-q6akrv      # branches with the clip's scene code and the sound files
git -C "$G" fetch origin "${A#origin/}" "${B#origin/}"
git -C "$G" archive $A videos/wheel-tilt | tar x -C "$W"
git -C "$G" archive $B .claude/skills/sound-effects videos/mystery-scrape-sedan/sfx | tar x -C "$W"
git -C "$G" archive $B videos/mystery-scrape-realistic/t/road_b.jpg videos/mystery-scrape-realistic/t/road_r.jpg | tar x -C "$W/reel/tex" --strip-components=3
K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
curl -sSfL $K/kokoro-v1.0.onnx -o "$W/tts/kokoro-v1.0.onnx"; curl -sSfL $K/voices-v1.0.bin -o "$W/tts/voices-v1.0.bin"
curl -sSfL https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-Bold.ttf -o "$W/tts/Poppins-Bold.ttf"; cp "$W/tts/Poppins-Bold.ttf" "$W/reel/outro/"
curl -sSfL https://assets.mixkit.co/music/130/130.mp3 -o "$W/snd/130.mp3"
cd "$W"; uv venv -q -p 3.13 v; uv pip install -q -p v/bin/python bpy pillow; uv venv -q -p 3.13 a; uv pip install -q -p a/bin/python kokoro-onnx soundfile scipy librosa opencv-python-headless pillow playwright==1.63.0
cd reel; ffmpeg -v error -i "$W/videos/wheel-tilt/wheel-tilt-v5.mp4" -start_number 0 -q:v 1 -qmin 1 -pix_fmt yuvj444p clip/%04d.jpg
../a/bin/python narr.py; export PCT=67 THR=2
(SPP=6 ../v/bin/python shots.py N swing side cart) & (SPP=8 ../v/bin/python shots.py N unwind; SPP=8 ../v/bin/python shots.py N price speed; SPP=6 ../v/bin/python shots.py N cart side) & wait
bash "$R/join.sh"
