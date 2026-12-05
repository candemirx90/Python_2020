#!/usr/bin/env bash
# Rebuilds samples/ from the Salamander Grand Piano V3 recordings
# (CC BY 3.0, Alexander Holm) published on npm under @audio-samples/*.
#
#   samples/v4|v8|v12|v16/<note>.js  four velocity layers (soft .. loud), one sample
#                                    every minor third (A0, C1, Ds1, Fs1, A1 ... C8),
#                                    trimmed to 7 s with a fade
#   samples/rel/<key>.js             key-release noises, key 1 (A0) .. 88 (C8)
#
# Each file is a tiny script calling window.__pianoSample(id, base64mp3), so the app
# loads only the samples a melody needs and still works from file://.
set -euo pipefail
cd "$(dirname "$0")/.."
work=$(mktemp -d)
emit() { # id mp3 out.js
  printf 'window.__pianoSample&&window.__pianoSample("%s","%s");\n' "$1" "$(base64 -w0 "$2")" > "$3"
}
rm -rf samples samples.js
for v in 4 8 12 16; do
  (cd "$work" && npm pack --silent "@audio-samples/piano-mp3-velocity$v@1.0.5" >/dev/null && mkdir -p "v$v" && tar xzf ./*velocity$v-*.tgz -C "v$v")
  mkdir -p "samples/v$v"
  for f in "$work/v$v"/package/audio/*v$v.mp3; do
    name=$(basename "$f" "v$v.mp3"); name=${name/\#/s}
    ffmpeg -loglevel error -y -i "$f" -t 7 -af "afade=t=out:st=5:d=2" -ac 2 -b:a 112k "$work/tmp.mp3"
    emit "v$v/$name" "$work/tmp.mp3" "samples/v$v/$name.js"
  done
done
(cd "$work" && npm pack --silent "@audio-samples/piano-mp3-release@1.0.5" >/dev/null && mkdir -p rel && tar xzf ./*release-*.tgz -C rel)
mkdir -p samples/rel
for f in "$work"/rel/package/audio/rel*.mp3; do
  k=$(basename "$f" .mp3); k=${k#rel}
  ffmpeg -loglevel error -y -i "$f" -ac 2 -b:a 96k "$work/tmp.mp3"
  emit "rel/$k" "$work/tmp.mp3" "samples/rel/$k.js"
done
rm -rf "$work"
du -sh samples samples/*
