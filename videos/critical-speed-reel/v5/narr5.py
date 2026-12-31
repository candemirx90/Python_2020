"""Voice, beat-aligned scene times and word-timed captions. Writes b5/ev.json and v5.pkl."""
import numpy as np,json,pickle,re,subprocess,librosa
from scipy.signal import butter,sosfiltfilt
src=open('narr4.py').read();exec(src[:src.index('t=.12;')])
from faster_whisper import WhisperModel
W=WhisperModel('base.en',compute_type='int8')
sr0=48000;m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','snd/130.mp3','-ac','1','-ar','48000','-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').astype(float)
y=librosa.resample(m,orig_sr=48000,target_sr=22050);bpm,b=librosa.beat.beat_track(y=y,sr=22050,units='time')
P=np.polyfit(np.arange(len(b)),b,1);per=P[0]
low=abs(sosfiltfilt(butter(4,120,fs=22050,output='sos'),y));on=np.maximum(0,np.diff(np.convolve(low,np.ones(220)/220,'same')[::110]));ot=np.arange(len(on))*110/22050
phz=np.linspace(0,per,96,endpoint=False);sc=[np.interp(np.arange(p,len(y)/22050-1,per),ot,on).sum() for p in phz];phase=phz[int(np.argmax(sc))]
print('bpm %.2f, fit error %.0f ms, kick phase shift against librosa %.0f ms'%(60/per,1000*np.std(b-np.polyval(P,np.arange(len(b)))),1000*(((phase-P[1])%per+per/2)%per-per/2)))
# music starts on a steady stretch, on a kick
n=54;g0=np.arange(phase,len(y)/22050-n-1,per*4);rms=lambda a:np.sqrt((y[int(a*22050):int((a+5)*22050)]**2).mean());s0=max(g0,key=lambda a:min(rms(a+k) for k in range(0,49,7)))
SNAP={'every','wash','theory','but','early','years','ind','ice','last','OUT'}
t=.12;ev={};lines=[];caps=[]
for key,s,sp,gap in L:
    if key in SNAP:
        lo=t-gap+.12 if lines else t;kk=round(t/per)
        while kk*per<lo:kk+=1
        t=kk*per;t=np.round(t*30)/30
    ev[key]=round(float(t),4)
    if s:
        x,sr=say(s,sp)
        if key=='thick':x=rise(x,sr)
        if key=='thin':x=contrast(x,sr)
        d=len(x)/sr;lines.append((float(t),x))
        if key[0]!='o':
            q=s
            for a,c in SH:q=q.replace(a,c)
            ws=q.split();a16=np.pad(librosa.resample(x.astype(float),orig_sr=sr,target_sr=16000),(4800,8000)).astype('f4')
            nz=lambda u:re.sub(r'[^a-z0-9]','',u.lower());best=None
            for pr in (None,q):
                hw=[w for sg in W.transcribe(a16,word_timestamps=True,initial_prompt=pr)[0] for w in sg.words if w.start-.3<d-.05]
                import difflib
                if len(hw)>=len(ws) and all(difflib.SequenceMatcher(None,nz(x_.word),nz(u)).ratio()>.55 for x_,u in zip(hw,ws)):best=hw[:len(ws)];break
            ok=best is not None;hw=best if ok else hw
            if ok:st0=[max(0,w.start-.3) for w in hw]
            else:
                w=[len(u)+1.2 for u in ws];st0=list(np.concatenate([[0],np.cumsum(w)[:-1]])/sum(w)*(d-.05))
            st0[0]=0;st0=np.maximum.accumulate(st0).tolist()+[d]
            print(f'{t:6.2f} {d:5.2f} {key:7}','timed' if ok else 'ESTIMATED '+str([w.word for w in hw]),[(u,round(float(z),2)) for u,z in zip(ws,st0)])
            j=0
            while j<len(ws):
                n=1
                while n<3 and j+n<len(ws) and ws[j+n]!='did' and ws[j+n-1][-1] not in ',.?:' and len(' '.join(ws[j:j+n+1]))<=15:n+=1
                caps.append(dict(a=round(float(t+st0[j]),3),b=round(float(t+st0[j+n]),3),w=[re.sub(r'[,.:]','',u) for u in ws[j:j+n]],s=[round(float(t+z),3) for z in st0[j:j+n]]));j+=n
        t+=d
    t+=gap
ev['END']=round(ev['OUT']+7.5,4);json.dump(dict(ev=ev,caps=caps,s0=float(s0),per=float(per)),open('b5/ev.json','w'));pickle.dump((sr,lines),open('v5.pkl','wb'));print(s0,ev)
print('cut to beat, ms:',{k:round(1000*(((ev[k]+per/2)%per)-per/2)) for k in SNAP})
