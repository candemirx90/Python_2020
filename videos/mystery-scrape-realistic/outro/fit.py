# Fits one recorded track to the film: plays under the story, stops for the crash and for "please don't", restarts on a strong bar for the turn and the ending.
import sys,json,subprocess,numpy as np,librosa
f,out=sys.argv[1:3];sr=48000;e=json.load(open('ev.json'))['ev'];n=int(round(e['END']*30)/30*sr)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(sr),'-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').reshape(-1,2).astype(float)
y=librosa.resample(x.mean(1),orig_sr=sr,target_sr=22050);_,b=librosa.beat.beat_track(y=y,sr=22050,units='time');on=librosa.onset.onset_strength(y=y,sr=22050);ot=librosa.times_like(on,sr=22050)
st=np.array([on[np.searchsorted(ot,t-.05):np.searchsorted(ot,t+.06)+1].max() for t in b]);p=max(range(4),key=lambda k:st[k::4].mean());bars=b[p::4]
rms=lambda t,d:np.sqrt((x[int(t*sr):int((t+d)*sr)]**2).mean()) if t+d<len(x)/sr-1 else 0
def strong(d,avoid=()):return max((t for t in bars if t+d<len(x)/sr-3 and all(abs(t-a)>4 for a in avoid)),key=lambda t:rms(t,d))
o=np.zeros((n,2));gate=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
def put(a,z,src,g,fo=.12):
    k=min(int((z-a)*sr),len(x)-int(src*sr),n-int(a*sr));s=x[int(src*sr):int(src*sr)+k].copy();r=int(.006*sr);s[:r]*=np.linspace(0,1,r)[:,None];r=int(fo*sr);s[-r:]*=np.linspace(1,0,r)[:,None]**1.5;s*=g/max(np.sqrt((s**2).mean()),1e-6);o[int(a*sr):int(a*sr)+k]+=s
T=n/sr;d0=e['HIT']-.3
loud=np.median([rms(t,4) for t in bars if rms(t,4)>0]);s0=next(t for t in bars if rms(t,4)>.7*loud and t+d0<len(x)/sr)
s1=min(bars,key=lambda t:abs(t-(s0+d0+.6)));L1=e['ZOOM']-.3-e['but']
if s1+L1>len(x)/sr-2:s1=max(t for t in bars if t+L1<len(x)/sr-2)
tz=strong(e['dont']-e['ZOOM']);te=strong(81.9-e['take'],(tz,));print('ending from',te,'needs',T-e['take'],'track',len(x)/sr)
put(0,d0,s0,.25);put(e['but'],e['ZOOM']-.3,s1,.20);put(e['ZOOM'],e['dont']-.06,tz,.30);put(e['take'],T,te,.27,1.1)
np.save(out,np.tanh(o).astype('f4'));print(f.split('/')[-1],'bars',len(bars),'story from %.1f, after crash %.1f, turn %.1f, ending %.1f'%(s0,s1,tz,te))
