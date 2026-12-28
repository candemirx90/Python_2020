#!/bin/bash
# Draws every story piece that is missing.  Move the pieces of the changed scene to old/ first, then: bash redraw.sh
cd "$(dirname "$0")"; mkdir -p log; rm -f log/fail; ../venv/bin/python -m http.server 8123 --bind 127.0.0.1 >/dev/null 2>&1 & S=$!; cd "$(dirname "$0")"; sleep 1
for((i=0;i<60;i++));do echo $((2457*i/60)) $((2457*(i+1)/60));done | while read a b;do [ -f b_$a.mp4 ]||echo $a $b;done | xargs -r -P4 -L1 bash -c '../venv/bin/python render.py $0 $1 b_$0 1 > log/$0.log 2>&1 || echo FAIL $0 >> log/fail'
kill $S; cat log/fail 2>/dev/null; echo RENDERED
