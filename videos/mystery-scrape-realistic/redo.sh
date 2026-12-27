cd "$(dirname "$0")"; python3 -m http.server 8123 --bind 127.0.0.1 >/dev/null 2>&1 & S=$!; sleep 1; P=
for r in "0 40" "40 80" "80 120" "120 161"; do ../venv/bin/python redo.py $r > /dev/null 2>redo_err_${r% *}.log & P="$P $!"; done; wait $P; kill $S; ls pb | wc -l; ../venv/bin/python join.py; echo DONE
