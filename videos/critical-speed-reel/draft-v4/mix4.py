"""Voice, music (Mixkit 130, not stored in the project), CC0 effects, made-in-code machine shake. Same recipe and levels as the caster angle reel."""
import json,pickle,subprocess,numpy as np,librosa,soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000;D=json.load(open('b4/ev.json'));e=D['ev'];n=int(round(e['END']*30)/30*sr);fx=np.zeros(n);v=np.zeros(n);SX='snd/.claude/skills/sound-effects/sfx/'
def load(f,ch=1):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(sr),'-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').astype(float);return x.reshape(-1,ch) if ch>1 else x
def smp(f): x=load(SX+f);k=np.argmax(abs(x)>.02*abs(x).max());return x[k:]/abs(x).max()
def add(b,t,x,g=1):
    i=int(t*sr)
    if i<0:x=x[-i:];i=0
    if i<n:x=x[:n-i];b[i:i+len(x)]+=g*x
W=smp('kit/whoosh.ogg');pk=np.argmax(np.convolve(abs(W),np.ones(2400)/2400,'same'))/sr
whoosh=lambda t,g=.4:add(fx,t-pk,W,g)
P=[smp(f) for f in('kit/pop.ogg','pop/kenney-interface-pluck-001.ogg','pop/kenney-interface-drop-002.ogg')]
pop=lambda t,k=0,g=.34:add(fx,t,P[k],g)
soft=smp('impact/kenney-impact-impactsoft-heavy-000.ogg');punch=smp('impact/kenney-impact-impactpunch-heavy-000.ogg')
add(fx,0,punch,.55);pop(.06)
pop(e['thick']+.42,1);whoosh(e['thin']+.6,.36);pop(e['thin']+.5,0);pop(e['thin']+1.05,1)
whoosh(e['every'],.4);pop(e['every']+.05,1);add(fx,e['crit'],punch,.45);pop(e['crit'],0,.4)
whoosh(e['wash'],.42);pop(e['wash']+.15,1);pop(e['wash']+.35,2);whoosh(e['calm']+.7,.4);pop(e['calm']+.75,0,.4);whoosh(e['theory'],.42);pop(e['theory']+.25,2);add(fx,e['theory']+2,soft,.6)
whoosh(e['but'],.42);pop(e['but']+.25,0);pop(e['but']+.5,1);whoosh(e['bend']+.35,.3);pop(e['bend']+.35,2)
whoosh(e['early'],.36);whoosh(e['early']+1,.4);pop(e['early']+1.5,1);whoosh(e['pass']+.7,.46);pop(e['past']+1.2,1);pop(e['smooth']+.05,0,.42)
whoosh(e['years'],.36);pop(e['years']+.1,1);pop(e['years']+1.35,2);whoosh(e['last'],.34);pop(e['last']+.9,0,.4)
whoosh(e['ind'],.36);pop(e['ind']+.1,1);pop(e['jet'],0);whoosh(e['jet']+1.4,.34);pop(e['jet']+1.8,2)
whoosh(e['ice'],.4);pop(e['ice']+.1,0);pop(e['ice']+1.5,1);whoosh(e['rub']+.4,.32);pop(e['rub']+.55,2)
o=e['OUT'];whoosh(o,.5);f0=e['oF']-o;pop(e['oF'],0);pop(e['oS']+1.02,1);pop(e['oH']+.1,2)
# machine shake: low thumps and rumble whose strength follows the wobble on screen
t=np.arange(n)/sr;key=[(0,.9),(1.7,.9),(2.2,.12),(e['every']+.3,.05),(e['crit']-.5,.25),(e['crit'],1),(e['wash']-.05,1),(e['wash'],.12),(e['big'],.2),(e['big']+1,.95),(e['calm']+.15,.95),(e['calm']+.8,.15),(e['theory']-.05,.08),(e['theory'],.05),(e['theory']+2.1,.4),(e['but']-.1,.4),(e['but'],.05),(e['pass']+.3,.05),(e['pass']+.75,.5),(e['pass']+1.2,.1),(e['past'],.03),(e['OUT'],.02),(e['OUT']+.1,0),(99,0)]
env=np.interp(t,*zip(*key));rg=np.random.default_rng(4);noise=sosfilt(butter(4,[45,260],'band',fs=sr,output='sos'),rg.standard_normal(n));noise/=abs(noise).max()
ph=2*np.pi*5*t;thump=np.maximum(0,np.sin(ph))**6;shake=env*(.9*thump*np.sin(2*np.pi*72*t)+1.3*noise*(.35+.65*thump))
hum=np.interp(t,[0,e['past'],e['past']+1.5,e['OUT']-.1,e['OUT']+.2],[0,0,1,1,0])*(np.sin(2*np.pi*110*t)+.4*np.sin(2*np.pi*220*t))
wsp=np.interp(t,[0,e['calm'],e['calm']+1.4,e['theory']-.12,e['theory']],[0,0,1,1,0]);hum=hum+.8*wsp*(np.sin(2*np.pi*165*t)+.4*np.sin(2*np.pi*330*t))
ej=np.interp(t,[0,e['ind']-.05,e['ind']+.4,e['ice']-.15,e['ice']+.05,99],[0,0,1,1,0,0]);ec=np.interp(t,[0,e['ice']-.05,e['ice']+.2,e['rub']+.9,e['rub']+1.6,e['last']-.1,e['last']+.1,99],[0,0,1,1,.5,.5,0,0])
air=sosfilt(butter(3,[500,3200],'band',fs=sr,output='sos'),rg.standard_normal(n));air/=abs(air).max()
whine=ej*(.5*air+.045*np.sin(2*np.pi*1180*t)+.03*np.sin(2*np.pi*1770*t+.4*np.sin(2*np.pi*3*t)))
fire=np.maximum(0,np.sin(2*np.pi*14*t))**4;rum=ec*fire*(.5*np.sin(2*np.pi*58*t)+.3*np.sin(2*np.pi*116*t)+.9*noise)
hum=hum*(1-.8*np.maximum(ej,ec));fx+=.5*shake+.035*hum+.22*whine+.4*rum
q,L=pickle.load(open('v4.pkl','rb'))
for a,x in L:y=librosa.resample(x.astype(float),orig_sr=q,target_sr=sr);add(v,a,y*(.13/np.sqrt((y**2).mean())))
m=load('snd/130.mp3',2);y=librosa.resample(m.mean(1),orig_sr=sr,target_sr=22050);_,b=librosa.beat.beat_track(y=y,sr=22050,units='time');bars=b[::4]
rms=lambda t,d:np.sqrt((m[int(t*sr):int((t+d)*sr)]**2).mean());c=[x for x in bars if x+n/sr<len(m)/sr-1];s0=max(c,key=lambda t:min(rms(t+k,5) for k in range(0,int(n/sr)-5,5))) if c else bars[0]
mu=np.zeros((n,2));z=m[int(s0*sr):int(s0*sr)+n];mu[:len(z)]=z;mu*=.25/np.sqrt((mu**2).mean())
en=np.convolve((abs(v)>.01).astype(float)[::480],np.ones(25)/25,'same');d=1-.42*np.minimum(1,2*np.interp(np.arange(n),np.arange(len(en))*480,en));bed=mu*.36*d[:,None]
out=np.tanh((bed+(fx*.42+v)[:,None])*1.1);out[-int(.7*sr):]*=np.linspace(1,0,int(.7*sr))[:,None]
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);k=abs(v)>.01;print('voice-music %.1f dB, voice-effects %.1f dB'%(r(v[k])-r(bed[k]),r(v[k])-r(fx[k]*.42)),'track',len(m)/sr,'from',s0)
sf.write('raw4.wav',out*.9/abs(out).max(),sr)
