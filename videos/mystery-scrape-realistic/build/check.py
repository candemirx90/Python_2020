# Checks a new version against the last one.  Usage, in film10: ../venv/bin/python check.py NEW.mp4 OLD.mp4
import subprocess,sys,re,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
A,B=sys.argv[1:3]
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=108:192','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout,np.uint8).reshape(-1,192,108,3).astype(np.int16)
def snd(f):
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;return re.findall(r'^\s+(?:I|Peak):.*',e,re.M)
with T(3) as t:x,y,s=t.submit(rd,A),t.submit(rd,B),t.submit(snd,A);X,Y,s=x.result(),y.result(),s.result()
print('frames',len(X),len(Y),'(want 2700)');print('sound',[q.strip() for q in s],'(v20: -12.2 LUFS, -1.1 dBFS)')
d=np.abs(X-Y).mean((1,2,3));c=np.where(d>1.5)[0];g=np.split(c,np.where(np.diff(c)>1)[0]+1) if len(c) else []
print('changed frames:',[(int(q[0]),int(q[-1])) for q in g])
jx,jy=[np.abs(np.diff(V,axis=0)).mean((1,2,3)) for V in(X,Y)]
print('new jumps',[i+1 for i in range(len(jx)) if jx[i]>jy[i]*1.8+3]);print('lost cuts',[i+1 for i in range(len(jx)) if jy[i]>jx[i]*1.8+6])
