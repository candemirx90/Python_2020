# film + lying dog (frames 1165-1284) + closing scene (243 frames) + new sound
import subprocess
SZ=1080*1920*3//2;A,B=1165,1285;M='final/master-v12.mp4';O='final/mystery-scrape-realistic-v14.mp4'
def rd(f):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-map','0:v','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE,bufsize=SZ)
    while len(x:=p.stdout.read(SZ))==SZ:yield x
import glob,re
D={A+i:x for i,x in enumerate(rd('sdog.mp4'))};assert len(D)==B-A
SEG=sorted((int(re.findall(r'b_(\d+)',f)[0]),f) for f in glob.glob('b_*.mp4'))
NEW=dict()

C='-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart'
w=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt yuv420p -s 1080x1920 -r 30 -i - -i ../outro/snd/final.wav -map 0:v -map 1:a -c:v libx264 -preset fast -b:v 8M -maxrate 12M -bufsize 16M {C} {O}'.split(),stdin=subprocess.PIPE)
n=0
it=iter(SEG);cur=next(it);g=rd(cur[1]);sw=0
def new(k): # the redrawn frame k, or None
    global cur,g
    if cur is None or k<cur[0]:return
    x=next(g,None)
    if x is None:
        cur=next(it,None);g=rd(cur[1]) if cur else None
        return new(k)
    return x
for d in rd(M):
    x=new(n);sw+=x is not None;w.stdin.write(x or D.get(n) or d);n+=1
print('redrawn frames',sw)
assert n==2457 and sw==894,(n,sw)
for i in 0,1,2:
    for d in rd(f'../outro/o3_{i}.mp4'):w.stdin.write(d);n+=1
w.stdin.close();print('frames',n,'exit',w.wait())
