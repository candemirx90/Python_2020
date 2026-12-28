import sys,numpy as np,json,pickle,wave
sr=48000;D=json.load(open('ev.json'));e=D['ev'];T=round(e['END']*30)/30;n=int(T*sr);o=np.zeros(n);fx=np.zeros(n);v=np.zeros(n);rng=np.random.default_rng(4)
def add(b,t,x,g=1):
    i=int(t*sr)
    if 0<=i<n:x=x[:n-i];b[i:i+len(x)]+=g*x
tt=lambda d:np.arange(int(d*sr))/sr
hz=lambda m:440*2**((m-69)/12)
def pluck(f,d=.5,dec=.13):
    t=tt(d);return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*k**.7/dec) for k,a in((1,1),(2,.5),(3,.28),(4,.12)))*np.minimum(t/.003,1)
def bass(f,d=.35):
    t=tt(d);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t/.2)*np.minimum(t/.005,1)
k=tt(.28);kick=np.sin(2*np.pi*(50*k+5*(1-np.exp(-k/.025))))*np.exp(-k/.08)
def noise(d,dec,w=1):
    m=int(d*sr);x=rng.normal(size=m);x=np.convolve(x,np.ones(w)/w,'same') if w>1 else np.diff(x,prepend=0);return x*np.exp(-np.arange(m)/sr/dec)
import subprocess,os
SX=os.environ.get('SFX','/home/user/Python_2020/.claude/skills/sound-effects/sfx/');_c={}
def smp(f):
    if f not in _c:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SX+f,'-ac','1','-ar',str(sr),'-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').astype(float);k=np.argmax(abs(x)>.02*abs(x).max());_c[f]=x[k:]/abs(x).max()
    return _c[f]
def whoosh(t0,d,g,w=24):
    x=smp('kit/whoosh.ogg');pk=np.argmax(np.convolve(abs(x),np.ones(2400)/2400,'same'))/sr;add(fx,max(0,t0+d/2-pk),x,min(.55,.75*g+.12))
def pop(t0,f=700,g=.12):add(fx,t0,smp(('kit/pop.ogg','pop/kenney-interface-pluck-001.ogg','pop/kenney-interface-drop-002.ogg')[int(f)%3]),g*2.6)
# real cars and tyres, all CC0 from Freesound (see SOUND.md)
CAR=os.environ.get('CARS','sfx/')
def car(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',CAR+f+'.wav','-ac','1','-ar',str(sr),'-af','highpass=f=70','-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').astype(float);return x
def passby(f,tp,pre,post,level):
    x=car(f);w=sr//3;c=np.cumsum(np.pad(x**2,(1,0)));p=np.argmax(c[w:]-c[:-w])+w//2;a=max(0,p-int(pre*sr));y=x[a:p+int(post*sr)].copy();r=int(.35*sr);y[:r]*=np.linspace(0,1,r);y[-r:]*=np.linspace(1,0,r);add(fx,tp-(p-a)/sr,y*level/np.sqrt((x[max(0,p-sr//6):p+sr//6]**2).mean()))
for a,d in((e['v1']-.1,3.3),(e['v2']-.3,2.2),(e['v3']-.3,1.9)):passby('241722',a+.2+d/2,d/2,d/2,.13)
def engine(t0,d,f0,f1,g):
    t=tt(d);f=np.linspace(f0,f1,len(t));p=2*np.pi*np.cumsum(f)/sr;add(fx,t0,(np.sin(p)+.6*np.sin(2*p)+.4*np.sin(3*p))*np.sin(np.pi*t/d)**.6,g)
passby('241721',e['follow']+1.2,1.3,2.6,.08)
H=e['HIT'];W=os.environ['CR'];FS='../fs/';OT='../other/'
def rd(f,a=0,z=None,sp=1.0,hp=35):
    # reads a recording, cuts it from a to z seconds, plays it at speed sp (lower = bigger, heavier metal), peak 1
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-af',f'highpass=f={hp}','-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').astype(float)
    x=x[int(a*sr):None if z is None else int(z*sr)];x=np.interp(np.arange(int(len(x)/sp))*sp,np.arange(len(x)),x);return x/abs(x).max()
def env(x,i=.004,o=.4):
    x=x.copy();k=int(i*sr);x[:k]*=np.linspace(0,1,k);k=min(len(x),int(o*sr));x[-k:]*=np.linspace(1,0,k)**1.4;return x
def sat(x,d):return np.tanh(x*d)/np.tanh(d)
if W=='0':
    add(fx,e['HIT'],smp('impact/kenney-impact-impactpunch-heavy-000.ogg'),1.5);add(fx,e['HIT'],smp('kit/impact.ogg'),.9);add(fx,e['HIT'],kick,.5)
    for j,f in enumerate((523,784,1187)):add(fx,e['HIT'],np.sin(2*np.pi*f*tt(.5))*np.exp(-tt(.5)/.12),.10)
else:
    ext=env(rd(FS+'346299.wav',3.615,5.7),.004,1.1);inn=env(rd(FS+'346300.wav',3.62,4.6),.004,.7)
    if W in'12':add(fx,H-.045,sat(ext,2.2),1.55);add(fx,H-.045,inn,.55)
    if W=='2':
        add(fx,H-.33,env(rd(FS+'340608.wav',2.1,2.75,.8,200),.25,.3),.42);add(fx,H+.10,env(rd(FS+'340522.wav',2.55,3.6,.75,150),.03,.7),.5)
    if W=='3':
        cr=np.zeros(n)
        add(cr,H-.045,env(rd(OT+'dull_metal_collision_02_44k_32bit_stereo.wav',.175,None,.8),.004,.3),1.0)
        add(cr,H-.03,sat(env(rd(FS+'340494.wav',1.185,1.7,.7),.004,.4),1.8),1.0);add(cr,H+.13,env(rd(FS+'340494.wav',.12,.5,.62),.004,.3),.55)
        add(cr,H,sat(env(rd(FS+'383450.wav',.635,1.5,.5),.004,.7),2.5),.85);add(cr,H+.05,env(rd(OT+'metal_grit_01_44k_32bit_stereo.wav',0,None,.7),.03,.8),.6)
        add(cr,H-.045,inn,.4)
        fx+=cr*float(os.environ.get('CV','1'))  # crash volume
t=tt(1.0);add(fx,e['lift'],np.sin(2*np.pi*(200*t+260*t*t))*np.sin(np.pi*t)**1.5,.07);whoosh(e['lift'],1.0,.5);whoosh(e['drag']-.1,.5,.5)
pop(.05);pop(e['open2'],620);pop(e['dog'],420);pop(e['take']+.9,700);pop(e['take2'],560);pop(e['take3'],880);
for j,q in enumerate((150,120)):t=tt(.16);add(fx,e['dog']+1.95+j*.24,np.sin(2*np.pi*(q*3*t-700*t*t))*np.exp(-t/.05),.16)
pop(e['why'],600);pop(e['steer'],800);pop(e['stuck'],560);pop(e['meet']+1.0,700);pop(e['ack'],820);pop(e['closer']+.1,520);whoosh(e['line']+.1,.9,.4);whoosh(e['closer']+.1,1.2,.4);pop(e['drag']+.7,620)
for j,f in enumerate((784,988,1175,1568)):add(fx,e['miss']+.9+j*.08,pluck(f,.7,.2),.12)
passby('152660',e['ZOOM']+.25,.9,1.3,.34)
x=car('178889')[int(3.95*sr):int(6.35*sr)].copy();x*=.30/np.sqrt((x**2).mean());r=int(.04*sr);x[:r]*=np.linspace(0,1,r);r=int(.7*sr);x[-r:]*=np.linspace(1,0,r)**1.3;add(fx,e['ZOOM']+1.0,x)

whoosh(e['OUT']-.25,.6,.6);pop(e['oF'],700);pop(e['oS'],560);pop(e['oH'],880);whoosh(e['oH']+.35,.5,.35)
def shutter(t0):
    add(fx,t0,smp('kit/click.ogg'),.7);add(fx,t0+.09,smp('click/kenney-interface-click-001.ogg'),.6)
shutter(e['snap']+.78);shutter(e['clue']+.98);pop(e['solve']+.05,520);pop(e['solve']+.75,640)
for j,f in enumerate((587,784,988)):add(fx,e['solve']+1.55+j*.09,pluck(f,.7,.2),.12)
q,L=pickle.load(open('v.pkl','rb'))
for a,x in L:
    y=np.interp(np.arange(int(len(x)*sr/q))*q/sr,np.arange(len(x)),x);add(v,a,y*(.13/np.sqrt(np.mean(y**2))))
en=np.convolve((abs(v)>.01).astype(float)[::480],np.ones(25)/25,'same');d=1-.5*np.minimum(1,2*np.interp(np.arange(n),np.arange(len(en))*480,en))
m=np.load(sys.argv[1])[:n];d=1-.38*np.minimum(1,2*np.interp(np.arange(n),np.arange(len(en))*480,en))
o=m*.40*d[:,None]+(fx*.42+v)[:,None];o=np.tanh(o*1.1);o*=.9/abs(o).max();o[-sr//4:]*=np.linspace(1,0,sr//4)[:,None]
w=wave.open(sys.argv[2],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes())
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);k=abs(v)>.01;print(sys.argv[2],'voice minus music while talking: %.1f dB'%(r(v[k])-r((m*.40*d[:,None])[k])))
