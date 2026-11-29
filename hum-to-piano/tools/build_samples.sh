#!/usr/bin/env bash
# Rebuilds samples.js from the Salamander Grand Piano V3 samples
# (CC BY 3.0, Alexander Holm) published on npm as @audio-samples/piano-mp3-velocity8.
# Each sample is trimmed to 8 s with a fade, re-encoded and embedded as base64,
# so the app works from file:// and from any static host without fetch().
set -euo pipefail
cd "$(dirname "$0")/.."
work=$(mktemp -d)
(cd "$work" && npm pack --silent @audio-samples/piano-mp3-velocity8@1.0.5 >/dev/null && tar xzf ./*.tgz)
mkdir -p "$work/out"
for f in "$work"/package/audio/*v8.mp3; do
  name=$(basename "$f" v8.mp3); name=${name/\#/s}
  ffmpeg -loglevel error -y -i "$f" -t 8 -af "afade=t=out:st=6:d=2" -ac 2 -b:a 96k "$work/out/$name.mp3"
done
python3 - "$work/out" > samples.js <<'PY'
import base64, os, sys
d = sys.argv[1]
print("// Salamander Grand Piano V3 (CC BY 3.0, Alexander Holm), velocity layer 8, trimmed to 8 s.")
print("window.PIANO_SAMPLES = {")
for f in sorted(os.listdir(d)):
    b = base64.b64encode(open(os.path.join(d, f), "rb").read()).decode()
    print(f'  "{f[:-4]}": "{b}",')
print("};")
PY
rm -rf "$work"
ls -la samples.js
