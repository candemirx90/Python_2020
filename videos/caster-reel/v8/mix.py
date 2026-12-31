"""Sound: voice, music (Mixkit 130, not stored in the project), CC0 effects. Writes mix.wav"""
import json,pickle,subprocess,numpy as np,librosa,wave,re
sr=48000;D=json.load(open('ev.json'));e=D['ev'];n=int(round(e['END']*30)/30*sr);fx=np.zeros(n);v=np.zeros(n);SX='../.claude/skills/sound-effects/sfx/';CARS='../videos/mystery-scrape-sedan/sfx/'
import plan as P
def load(f,ch=1,af=None):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(sr)]+(['-af',af] if af else [])+['-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').astype(float);return x.reshape(-1,ch) if ch>1 else x
def smp(f): x=load(SX+f);k=np.argmax(abs(x)>.02*abs(x).max());return x[k:]/abs(x).max()
def add(b,t,x,g=1):
    i=int(t*sr)
    if i<0:x=x[-i:];i=0
    if i<n:x=x[:n-i];b[i:i+len(x)]+=g*x
W=smp('kit/whoosh.ogg');pk=np.argmax(np.convolve(abs(W),np.ones(2400)/2400,'same'))/sr
whoosh=lambda t,g=.4:add(fx,t-pk,W,g)
pop=lambda t,k=0,g=.32:add(fx,t,smp(('kit/pop.ogg','pop/kenney-interface-pluck-001.ogg','pop/kenney-interface-drop-002.ogg')[k%3]),g)
add(fx,.0,smp('impact/kenney-impact-impactpunch-heavy-000.ogg'),.55);pop(.06)
b0=[c[0] for c in D['caps'] if c[2]=='brain'][0];g=smp('glitch/kenney-interface-glitch-002.ogg');add(fx,b0,g,.45);add(fx,b0+.05,smp('glitch/kenney-sci-computernoise-000.ogg')[:int(.7*sr)]*np.linspace(1,0,min(int(.7*sr),len(smp('glitch/kenney-sci-computernoise-000.ogg')))),.22)
whoosh(9.4,.38);pop(10.75,1);whoosh(12.9,.3)
whoosh(e['eclass']-.15,.45)
for i,k in enumerate(('eclass','five','kia')):pop(e[k],i,.34)
S=P.S;whoosh(S['cart'][0]+.02,.42);whoosh(S['flip'][0],.28)
tick=smp('impact/kenney-impact-impactsoft-heavy-000.ogg')[:int(.09*sr)];tick=tick*np.exp(-np.arange(len(tick))/sr/.02);rg=np.random.default_rng(3)     # small wheels over the paving joints
for k in('flip',):
    a,b=S[k];x0=P.cart(k,a)[0]
    for t in np.arange(a,b,1/240):
        x=P.cart(k,t)[0]
        if int(x/.1)>int(x0/.1):add(fx,t,tick,(.16 if k=='cart' else .26)*rg.uniform(.7,1.1))
        x0=x
pop(e['drag']+.3,1);whoosh(e['moment']+.1,.3);pop(e['moment']+.1,0);pop(e['follow']+.05,1);pop(e['follow']+.4,2);pop(e['car']+1.07,1);whoosh(e['too']-.1,.34);pop(e['too']+.45,1);pop([c[0] for c in D['caps'] if c[0]>e['too'] and 'turning' in c[2]][0],0,.4)
whoosh(e['car']-.13,.36);whoosh(P.UN0+1.0,.42);whoosh(S['speed'][0],.4)
x=load(CARS+'241722.wav',af='highpass=f=70');w=sr//3;c=np.cumsum(np.pad(x**2,(1,0)));p=np.argmax(c[w:]-c[:-w])+w//2;a=max(0,p-int(1.2*sr));y=x[a:p+int(1.3*sr)].copy();r=int(.3*sr);y[:r]*=np.linspace(0,1,r);y[-r:]*=np.linspace(1,0,r);add(fx,S['speed'][0]+1.05-(p-a)/sr,y*.11/np.sqrt((x[p-sr//6:p+sr//6]**2).mean()))
whoosh(S['speed'][1],.38);pop(S['speed'][1]+.25,1);whoosh(S['price'][0],.36);add(fx,e['price']+.75,smp('impact/kenney-impact-impactsoft-heavy-001.ogg'),.5)
whoosh(S['price'][1],.3)
T3={c[2]:c[0] for c in D['caps']};pop(T3['Pure mechanics']+.03,0,.4)
for t in(T3['No software']+.28,T3['No actuator']+.28):add(fx,t,smp('kit/click.ogg'),.6)
whoosh(e['last']-.1,.34);whoosh(e['last']+2.3,.34);pop([c[0] for c in D['caps'] if c[2].startswith('what brings')][0],0,.4)
o=e['OUT'];whoosh(o,.5);pop(o+1.85,0);pop(o+4.99,1);pop(o+5.55,2);whoosh(o+6.08,.3)
q,L=pickle.load(open('v.pkl','rb'))
for a,x in L:y=librosa.resample(x.astype(float),orig_sr=q,target_sr=sr);add(v,a,y*(.13/np.sqrt((y**2).mean())))
m=load('../snd/130.mp3',2);y=librosa.resample(m.mean(1),orig_sr=sr,target_sr=22050);_,b=librosa.beat.beat_track(y=y,sr=22050,units='time');on=librosa.onset.onset_strength(y=y,sr=22050);ot=librosa.times_like(on,sr=22050)
st=np.array([on[max(0,np.searchsorted(ot,t-.05)):np.searchsorted(ot,t+.06)+1].max() for t in b]);ph=max(range(4),key=lambda k:st[k::4].mean());bars=b[ph::4];rms=lambda t,d:np.sqrt((m[int(t*sr):int((t+d)*sr)]**2).mean())
cand=[t for t in bars if t+n/sr<len(m)/sr-1];s0=max(cand,key=lambda t:min(rms(t+k,5) for k in range(0,int(n/sr)-5,5))) if cand else bars[0]
mu=np.zeros((n,2));z=m[int(s0*sr):int(s0*sr)+n];mu[:len(z)]=z;mu*=.25/np.sqrt((mu**2).mean());print('music from',round(s0,1),'track',round(len(m)/sr,1),'bpm',round(60/np.median(np.diff(b)),1))
en=np.convolve((abs(v)>.01).astype(float)[::480],np.ones(25)/25,'same');d=1-.42*np.minimum(1,2*np.interp(np.arange(n),np.arange(len(en))*480,en));bed=mu*.36*d[:,None]
out=bed+(fx*.42+v)[:,None];out=np.tanh(out*1.1);out[-int(.7*sr):]*=np.linspace(1,0,int(.7*sr))[:,None]
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);k=abs(v)>.01;print('voice minus music while talking %.1f dB'%(r(v[k])-r(bed[k])))
import soundfile as sf;sf.write('raw.wav',out*.9/abs(out).max(),sr)
