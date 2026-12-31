"""Voice, music on the beat, CC0 effects and real CC0 recordings (washing machine, jet, car engine). Nothing is generated in code."""
import json,pickle,subprocess,numpy as np,librosa,soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000;D=json.load(open('b5/ev.json'));e=D['ev'];n=int(round(e['END']*30)/30*sr);fx=np.zeros(n);v=np.zeros(n);bed_=np.zeros(n);SX='snd/.claude/skills/sound-effects/sfx/';FS='../sfxr/'
def load(f,ch=1):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(sr),'-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').astype(float);return x.reshape(-1,ch) if ch>1 else x
def smp(f):x=load(SX+f);k=np.argmax(abs(x)>.02*abs(x).max());return x[k:]/abs(x).max()
def add(b,t,x,g=1):
    i=int(t*sr)
    if i<0:x=x[-i:];i=0
    if i<n:x=x[:n-i];b[i:i+len(x)]+=g*x
flt=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
def rec(f,a,d,lo=60,hi=9000,rate=1.0):
    """d seconds of a recording from second a, evened out to rms 1; rate changes speed and pitch, one value or (time,value) pairs"""
    x=load(FS+f+'.mp3');m=int(d*sr);r=np.interp(np.arange(m)/sr,*zip(*rate)) if isinstance(rate,list) else np.full(m,rate);p=a*sr+np.cumsum(r)
    y=flt(np.interp(p%(len(x)-1),np.arange(len(x)),x),lo,hi);return y/np.sqrt((y**2).mean())
env=lambda d,pts:np.interp(np.arange(int(d*sr))/sr,*zip(*pts))
W=smp('kit/whoosh.ogg');pk=np.argmax(np.convolve(abs(W),np.ones(2400)/2400,'same'))/sr;whoosh=lambda t,g=.4:add(fx,t-pk,W,g)
P=[smp(f) for f in('kit/pop.ogg','pop/kenney-interface-pluck-001.ogg','pop/kenney-interface-drop-002.ogg')];pop=lambda t,k=0,g=.34:add(fx,t,P[k],g)
soft=smp('impact/kenney-impact-impactsoft-heavy-000.ogg');punch=smp('impact/kenney-impact-impactpunch-heavy-000.ogg');rise=smp('kit/riser.ogg');rp=np.argmax(np.convolve(abs(rise),np.ones(2400)/2400,'same'))/sr
add(fx,0,punch,.55);pop(.06);pop(e['thick']+.42,1);pop(e['thin']+.1,0);whoosh(e['thin']+.6,.34);pop(e['thin']+1.12,1)
whoosh(e['every'],.4);pop(e['every']+.05,1);add(fx,e['crit']-rp,rise,.22);add(fx,e['crit'],punch,.45);pop(e['crit']+.1,0,.36)
whoosh(e['wash'],.42);pop(e['wash']+.15,1);pop(e['wash']+.35,2);whoosh(e['calm']+.75,.36);pop(e['calm']+.8,0,.4)
whoosh(e['theory'],.42);pop(e['theory']+.25,2);add(fx,e['theory']+2,soft,.6);whoosh(e['but'],.42);pop(e['but']+.2,1);pop(e['but']+1.45,0);whoosh(e['bend']+.1,.34);pop(e['bend']+.4,2)
whoosh(e['early'],.36);whoosh(e['early']+1,.36);pop(e['early']+1.5,1);whoosh(e['pass']+.7,.46);whoosh(e['past']+1.0,.3);pop(e['past']+1.3,1);pop(e['smooth'],0,.42)
whoosh(e['years'],.36);pop(e['years']+.1,1);pop(e['years']+1.35,2,.2);whoosh(e['ind'],.38);pop(e['ind']+.1,1);pop(e['jet'],0);whoosh(e['ice'],.4);pop(e['ice']+.1,0);whoosh(e['last'],.36);pop(e['last']+1.05,0,.4)
o=e['OUT'];whoosh(o,.5);pop(e['oF'],0);pop(e['oS']+1.02,1);pop(e['oH']+.1,2)
# rotor: a real machine recording, slowed down; louder when the picture shakes more
R=[(0,.95),(1.6,.95),(2.3,.16),(e['every']+.2,.05),(e['crit']-.6,.3),(e['crit'],1),(e['wash']-.06,1),(e['wash'],0),(e['theory'],0),(e['theory']+.1,.06),(e['theory']+2.1,.5),(e['but']-.06,.5),(e['but'],.07),(e['pass']+.3,.06),(e['pass']+.75,.55),(e['pass']+1.3,.14),(e['past']+1,.09),(e['ind']-.06,.09),(e['ind'],0),(e['last'],0),(e['last']+.1,.12),(o-.05,.1),(o+.1,0),(99,0)]
tt=np.arange(n)/sr;add(bed_,0,rec('333104',1,n/sr,45,1400,.62)*np.interp(tt,*zip(*R)),.11)
# washing machine: spin recording, speed follows the dial
d=e['theory']-e['wash'];b=e['big']-e['wash'];c=e['calm']-e['wash']
add(bed_,e['wash'],rec('351506',14,d,60,7000,[(0,.5),(b,.62),(c,.72),(c+1.5,1.25),(d,1.25)])*env(d,[(0,0),(.15,.35),(b,.5),(b+1,1.0),(c+.15,1.0),(c+.9,.42),(d-.08,.4),(d,0)]),.062)
kn=smp('impact/kenney-impact-impactsoft-heavy-000.ogg');t=e['big']+.25
while t<e['calm']+.35:add(bed_,t,kn,.13);t+=60/155
d=e['ice']-e['ind'];add(bed_,e['ind'],rec('276295',5.6,d,60,9000,1.0)*env(d,[(0,0),(.3,1),(d-.12,1),(d,0)]),.07)
d=e['last']-e['ice'];add(bed_,e['ice'],rec('141240',39,d,50,6000,1.0)*env(d,[(0,0),(.12,1),(d-.12,1),(d,0)]),.085)
q,L=pickle.load(open('v5.pkl','rb'))
for a,x in L:y=librosa.resample(x.astype(float),orig_sr=q,target_sr=sr);add(v,a,y*(.13/np.sqrt((y**2).mean())))
m=load('snd/130.mp3',2);z=m[int(D['s0']*sr):int(D['s0']*sr)+n];mu=np.zeros((n,2));mu[:len(z)]=z;mu*=.25/np.sqrt((mu**2).mean())
en=np.convolve((abs(v)>.01).astype(float)[::480],np.ones(25)/25,'same');k=np.minimum(1,2*np.interp(np.arange(n),np.arange(len(en))*480,en));bed=mu*.36*(1-.45*k)[:,None];bed_*=1-.5*k
out=np.tanh((bed+(fx*.42+bed_+v)[:,None])*1.1);out[-int(.7*sr):]*=np.linspace(1,0,int(.7*sr))[:,None]
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);k=abs(v)>.01;print('voice above music %.1f dB, above effects %.1f, above machines %.1f'%(r(v[k])-r(bed[k]),r(v[k])-r(fx[k]*.42),r(v[k])-r(bed_[k])))
sg=lambda a,b:round(r(v[int(a*sr):int(b*sr)])-r(bed_[int(a*sr):int(b*sr)]),1);print({'hook':sg(0,1.6),'crit':sg(e['crit'],e['crit']+1),'wash shake':sg(e['big'],e['calm']),'jet':sg(e['ind'],e['ice']-.5),'car':sg(e['ice'],e['ice']+1.2)})
sf.write('raw7.wav',out*.9/abs(out).max(),sr)
