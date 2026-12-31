#!/bin/bash
# Rebuilds the reel in WORKDIR. Usage: bash build.sh WORKDIR  (about 25 minutes on 4 cores)
# Needs uv, npm, ffmpeg, Chromium for Playwright, and access to pypi, npm, github and mixkit.
set -euo pipefail
R=$(cd "$(dirname "$0")" && pwd); G=$(git -C "$R" rev-parse --show-toplevel); mkdir -p "$1"; cd "$1"; mkdir -p b m snd N
cp "$R"/{narr.py,rise.py,contrast.py,mix.py,film.py,join.sh} .; cp "$R"/web/* b/
(cd b; npm init -y >/dev/null; npm i three@0.170)
git -C "$G" fetch origin claude/exciting-goldberg-q6akrv claude/nifty-keller-blf2lv
git -C "$G" archive origin/claude/exciting-goldberg-q6akrv .claude/skills/sound-effects | tar x -C snd
git -C "$G" archive origin/claude/nifty-keller-blf2lv .claude/skills/reel-creation | tar x
export SKILL=.claude/skills/reel-creation
K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
curl -sSfL $K/kokoro-v1.0.onnx -o m/kokoro-v1.0.onnx; curl -sSfL $K/voices-v1.0.bin -o m/voices-v1.0.bin
curl -sSfL https://assets.mixkit.co/music/130/130.mp3 -o snd/130.mp3
uv venv -q -p 3.12 v; uv pip install -q -p v/bin/python playwright pillow numpy
uv venv -q -p 3.13 a; uv pip install -q -p a/bin/python kokoro-onnx soundfile scipy librosa pyworld "setuptools<80"
a/bin/python narr.py; a/bin/python mix.py
ffmpeg -v error -y -i raw.wav -af "volume=3.2dB,alimiter=limit=0.84:attack=3:release=60:level=false" -ar 48000 mix.wav
for k in 0 1 2 3; do v/bin/python film.py $k 1225 4 N & done; wait
bash join.sh
