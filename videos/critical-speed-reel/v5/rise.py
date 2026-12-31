"""Question intonation on "right?": the voice always lets it fall, so its pitch is redrawn to rise (WORLD vocoder). Same words, same voice."""
import numpy as np,pyworld as pw
from scipy.interpolate import PchipInterpolator
def rise(x,sr,a=.69,top=195,slow=1.35):
    x=x.astype(float);f,t=pw.harvest(x,sr,f0_floor=60,f0_ceil=350,frame_period=5);f=pw.stonemask(x,f,t,sr);sp=pw.cheaptrick(x,f,t,sr);ap=pw.d4c(x,f,t,sr)
    v=np.where((f>0)&(t>=a)&(t<.96))[0];i0,i1=v[0],v[-1]
    b=f[i0];c=PchipInterpolator([0,.35,.6,1],[b,b*.95,b*1.12,top]);f=f.copy();f[i0:i1+1]=c(np.linspace(0,1,i1-i0+1));f[i1+1:]=0
    m=int((i1-i0+1)*slow);ix=np.concatenate([np.arange(i0),np.linspace(i0,i1,m),np.arange(i1+1,len(f))]);j=np.round(ix).astype(int)
    y=pw.synthesize(f[j].copy(order='C'),sp[j].copy(order='C'),ap[j].copy(order='C'),sr,5)
    n=int(t[i0]*sr);w=int(.012*sr);y=y*np.sqrt((x[n:n+4800]**2).mean()/(y[n:n+4800]**2).mean())
    # line the new word up with the old wave before the crossfade
    s=max(range(-150,151),key=lambda s:(x[n-w:n+w]*y[n-w+s:n+w+s]).sum());y=y[max(0,s):] if s>=0 else np.pad(y,(-s,0))
    k=np.linspace(0,1,2*w);z=np.concatenate([x[:n-w],x[n-w:n+w]*(1-k)+y[n-w:n+w]*k,y[n+w:]]);z[-1200:]*=np.linspace(1,0,1200)**2
    return z
if __name__=='__main__':
    import pickle,soundfile as sf
    sr,L=pickle.load(open('v.pkl','rb'));x=L[1][1]
    for n,kw in dict(r1=dict(top=165,slow=1.25),r2=dict(top=195,slow=1.35),r3=dict(top=225,slow=1.45)).items():
        z=rise(x,sr,**kw);f,t=pw.harvest(z,sr,f0_floor=60,f0_ceil=350);print(n,round(len(z)/sr,2),'s peak %.2f'%abs(z).max(),[(round(float(a),2),int(b)) for a,b in zip(t[::6],f[::6]) if b>0 and a>.55]);sf.write(f'q/{n}.wav',z,sr)
