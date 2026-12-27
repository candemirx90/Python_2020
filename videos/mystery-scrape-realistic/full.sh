cd "$(dirname "$0")"; python3 -m http.server 8123 --bind 127.0.0.1 >/dev/null 2>&1 & S=$!; sleep 1; date
one(){ [ -f r$3.mp4 ] || ../venv/bin/python render.py $1 $2 r$3 1 > r$3.log 2>&1; }; export -f one
for k in 0 1 2 3 4 5 6 7; do a=$((k*307)); b=$((a+307)); [ $k = 7 ] && b=2457; echo "$a $b $k"; done | xargs -P4 -L1 bash -c 'one $0 $1 $2'
kill $S; date; ls -la r?.mp4
for k in 0 1 2 3 4 5 6 7; do echo "file 'r$k.mp4'"; done > list.txt
O=final/mystery-scrape-realistic.mp4; ffmpeg -v error -y -f concat -safe 0 -i list.txt -i ../music/final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $O
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,nb_read_packets,duration,r_frame_rate -of compact $O; echo DONE
