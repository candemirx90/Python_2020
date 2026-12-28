# Cuts a finished film into its 60 story pieces (b_<start>.mp4) and 3 closing-scene pieces, so only changed scenes need drawing again.
# Usage, in film10: ../venv/bin/python pieces.py FILM.mp4
import subprocess,sys
from concurrent.futures import ThreadPoolExecutor as T
C='-an -c:v libx264 -crf 10 -preset veryfast -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709'.split()
J=[(2457*i//60,2457*(i+1)//60,f'b_{2457*i//60}.mp4') for i in range(60)]+[(2457+81*i,2538+81*i,f'../stem/o4_{i}.mp4') for i in range(3)]
def one(j):
    a,b,o=j;s=max(0,a/30-2);k=a-round(s*30) # seek to a frame boundary shortly before the piece, then count frames
    r=subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{round(s*30)/30-.0001 if s else 0:.5f}','-i',sys.argv[1],'-vf',f'trim=start_frame={k}:end_frame={k+b-a},setpts=PTS-STARTPTS','-frames:v',str(b-a),*C,o]);return r.returncode
with T(4) as t:print('pieces',len(J),'failed',sum(map(bool,t.map(one,J))))
