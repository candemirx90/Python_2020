import numpy as np,json,pickle,wave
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
def whoosh(t0,d,g,w=24):
    m=int(d*sr);x=np.convolve(rng.normal(size=m),np.ones(w)/w,'same');add(fx,t0,x*np.sin(np.pi*np.arange(m)/m)**2,g)
def pop(t0,f=700,g=.12):
    t=tt(.09);add(fx,t0,np.sin(2*np.pi*(f*t+3500*t*t))*np.exp(-t/.03),g)
b=60/112;ch=[(43,59,62,67),(40,59,64,67),(48,60,64,67),(50,57,62,66)];i=0
while i*b<T-1.4:
    t=i*b;c=ch[(i//4)%4]
    if not(e['HIT']-.35<t<e['HIT']+.95 or e['ZOOM']-.1<t<e['dont']+.7):
        if i%2==0:add(o,t,kick,.55);add(o,t,bass(hz(c[0])),.38)
        else:add(o,t,noise(.12,.03),.10);add(o,t,bass(hz(c[0]+7)),.22)
        add(o,t+b/2,noise(.05,.012),.05)
        for q,j in((0,1),(.5,3),(.75,2)):add(o,t+q*b,pluck(hz(c[j]+12)),.13)
    i+=1
for j,m in enumerate((55,67,71,74)):add(o,T-1.2+j*.05,pluck(hz(m),1.1,.45),.2)
for a,d in((e['v1']-.1,3.3),(e['v2']-.3,2.2),(e['v3']-.3,1.9)):whoosh(a+.2,d,.28,40)
def engine(t0,d,f0,f1,g):
    t=tt(d);f=np.linspace(f0,f1,len(t));p=2*np.pi*np.cumsum(f)/sr;add(fx,t0,(np.sin(p)+.6*np.sin(2*p)+.4*np.sin(3*p))*np.sin(np.pi*t/d)**.6,g)
engine(e['follow'],e['HIT']-e['follow'],62,46,.035)
add(fx,e['HIT'],kick,1.0);add(fx,e['HIT'],noise(.5,.13,5),.8);add(fx,e['HIT']+.04,noise(.35,.08),.18)
for j,f in enumerate((523,784,1187)):add(fx,e['HIT'],np.sin(2*np.pi*f*tt(.5))*np.exp(-tt(.5)/.12),.10)
t=tt(1.0);add(fx,e['lift'],np.sin(2*np.pi*(200*t+260*t*t))*np.sin(np.pi*t)**1.5,.07);whoosh(e['lift'],1.0,.5);whoosh(e['drag']-.1,.5,.5)
pop(.05);pop(e['open2'],620);pop(e['dog'],420);pop(e['take']+.9,700);pop(e['take2'],560);pop(e['take3'],880);
for j,q in enumerate((150,120)):t=tt(.16);add(fx,e['dog']+1.95+j*.24,np.sin(2*np.pi*(q*3*t-700*t*t))*np.exp(-t/.05),.16)
pop(e['why'],600);pop(e['steer'],800);pop(e['stuck'],560);pop(e['meet']+1.0,700);pop(e['ack'],820);pop(e['closer']+.1,520);whoosh(e['line']+.1,.9,.4);whoosh(e['closer']+.1,1.2,.4);pop(e['drag']+.7,620)
for j,f in enumerate((784,988,1175,1568)):add(fx,e['miss']+.9+j*.08,pluck(f,.7,.2),.12)
engine(e['ZOOM']-.35,1.0,120,175,.10);engine(e['ZOOM']+.45,3.0,150,110,.06)
sq=tt(2.1);fq=1050+90*np.sin(2*np.pi*7*sq)-160*sq;ph=2*np.pi*np.cumsum(fq)/sr;nz=np.convolve(rng.normal(size=len(sq)),np.ones(6)/6,'same')
add(fx,e['ZOOM']+1.0,(np.sin(ph)+.6*np.sin(1.51*ph)+.35*np.sin(2.03*ph)+1.1*nz)*np.minimum(sq/.06,1)*np.minimum((2.1-sq)/.5,1),.085)
whoosh(e['ZOOM']-.2,.95,2.0,16)
def shutter(t0):
    add(fx,t0,noise(.05,.008),.5);add(fx,t0+.07,noise(.06,.012),.4);pop(t0+.12,520,.08)
shutter(e['snap']+.78);shutter(e['clue']+.98);pop(e['solve']+.05,520);pop(e['solve']+.75,640)
for j,f in enumerate((587,784,988)):add(fx,e['solve']+1.55+j*.09,pluck(f,.7,.2),.12)
q,L=pickle.load(open('v.pkl','rb'))
for a,x in L:
    y=np.interp(np.arange(int(len(x)*sr/q))*q/sr,np.arange(len(x)),x);add(v,a,y*(.13/np.sqrt(np.mean(y**2))))
en=np.convolve((abs(v)>.01).astype(float)[::480],np.ones(25)/25,'same');d=1-.5*np.minimum(1,2*np.interp(np.arange(n),np.arange(len(en))*480,en))
o=o*.42*d+fx*.42+v;o=np.tanh(o*1.1);o*=.9/abs(o).max();o[-sr//3:]*=np.linspace(1,0,sr//3)
w=wave.open('a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.repeat((o*32767).astype('<i2'),2).tobytes())
