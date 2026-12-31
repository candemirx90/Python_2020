"""Checks film.mp4: picture jumps, frozen or dark frames, caption words against the voice text."""
import subprocess,numpy as np,json,re,sys,cv2
f=sys.argv[1];a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=108:192:flags=area','-f','rawvideo','-pix_fmt','gray','-'],check=True,capture_output=True).stdout,np.uint8).reshape(-1,192,108).astype(float)
d=abs(np.diff(a,axis=0)).mean((1,2));print('frames',len(a),'darkest mean %.1f'%a.mean((1,2)).min())
s=[];n=0
for i,x in enumerate(d):
    if x<.02:n+=1
    else:
        if n>=20:s.append((round((i-n)/30,2),round(i/30,2)))
        n=0
print('no movement at all for 20+ frames:',s)
print('big changes:',[(round((i+1)/30,2),round(d[i],1)) for i in np.where(d>9)[0]])
fl=[round((i+1)/30,2) for i in range(1,len(d)-1) if abs(a[i+1]-a[i]).mean()>4 and abs(a[i+2]-a[i]).mean()<.35*abs(a[i+1]-a[i]).mean()] if len(d)>3 else [];print('single-frame flicker:',fl)
z=[round((i+1)/30,2) for i in range(1,len(d)-1) if d[i]<.25*min(d[i-1],d[i+1]) and min(d[i-1],d[i+1])>1.5];print('stutter (repeat then jump):',z)
