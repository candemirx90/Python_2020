# Joins the 60 story pieces, the closing scene and the sound.  Usage, in film10: ../venv/bin/python join.py final/NEW.mp4
import subprocess,glob,re,sys,os
SZ=1080*1920*3//2;O=sys.argv[1];assert not os.path.exists(O),'never overwrite a version'
def rd(f):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-map','0:v','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE,bufsize=SZ)
    while len(x:=p.stdout.read(SZ))==SZ:yield x
C='-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart'
w=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt yuv420p -s 1080x1920 -r 30 -i - -i ../crunchsnd/mix/g0.68.wav -map 0:v -map 1:a -c:v libx264 -preset fast -b:v 8M -maxrate 12M -bufsize 16M {C} {O}'.split(),stdin=subprocess.PIPE)
n=0
for a,f in sorted((int(re.findall(r'b_(\d+)',f)[0]),f) for f in glob.glob('b_*.mp4')):
    assert a==n,(a,n)
    for d in rd(f):w.stdin.write(d);n+=1
assert n==2457,n
for i in 0,1,2:
    for d in rd(f'../stem/o4_{i}.mp4'):w.stdin.write(d);n+=1
w.stdin.close();print('frames',n,'exit',w.wait())
