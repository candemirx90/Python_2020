#!/bin/bash
# draw.sh FRAMES_DIR PYTHON : draws the whole film with three processes; run again to continue
cd "$(dirname "$0")"; mkdir -p "$1"; rm -f "$1"/*.lock "$1"/*.tmp.png
for i in 0 1 2; do PCT=67 SPP=10 "$2" scene.py "$1" $(seq $i 3 608) > "$1/log$i.txt" 2>&1 & done; wait
