# put the redrawn pictures (pb/<number>.png) into the finished film by picture number
import subprocess,glob,sys
SZ=1080*1920*3//2;R={}
for f in glob.glob('pb/*.png'):
    R[int(f[3:-4])]=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-f','rawvideo','-'],capture_output=True).stdout
assert all(len(v)==SZ for v in R.values())
M,O='final/mystery-scrape-realistic.mp4','final/mystery-scrape-realistic-v10.mp4'
a=subprocess.Popen(['ffmpeg','-v','error','-i',M,'-map','0:v','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE,bufsize=SZ)
b=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt yuv420p -s 1080x1920 -r 30 -i - -i {M} -map 0:v -map 1:a -c:v libx264 -preset fast -b:v 8M -maxrate 12M -bufsize 16M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a copy -movflags +faststart {O}'.split(),stdin=subprocess.PIPE)
n=0
while len(d:=a.stdout.read(SZ))==SZ:b.stdin.write(R.get(n,d));n+=1
b.stdin.close();print('pictures',n,'swapped',len(R),'exit',b.wait())
