"""Contradiction tone on "Gustaf de Laval made his thinner.": a lift on Laval, low "made his", then a strong high stress on "thinner" that drops sharply (WORLD vocoder). Same words, same voice."""
import numpy as np,pyworld as pw
def contrast(x,sr,top=205,lift=165,gain=1.6,slow=1.3):
    x=x.astype(float);f,t=pw.harvest(x,sr,f0_floor=60,f0_ceil=350,frame_period=5);f=pw.stonemask(x,f,t,sr);sp=pw.cheaptrick(x,f,t,sr);ap=pw.d4c(x,f,t,sr)
    P=[(.55,122),(.68,lift),(.78,140),(.90,116),(1.08,106),(1.17,120),(1.25,top*.93),(1.29,top),(1.36,top*.62),(1.42,95),(1.50,76)]
    c=np.interp(t,*zip(*P));m=(f>0)&(t>=.55)&(t<=1.5);f=np.where(m,c,f)
    g=np.interp(t,[.52,.64,.74,.86,1.10,1.18,1.26,1.42,1.5],[1,1.12,1.12,.9,.9,1.25,gain,gain,1.2]);sp=sp*(g**2)[:,None]
    r=np.interp(t,[1.12,1.2,1.46,1.52],[1,slow,slow,1]);pos=np.concatenate([[0],np.cumsum(r)[:-1]]);ix=np.round(np.interp(np.arange(int(pos[-1])),pos,np.arange(len(t)))).astype(int)
    y=pw.synthesize(f[ix].copy(order='C'),sp[ix].copy(order='C'),ap[ix].copy(order='C'),sr,5)
    y*=np.sqrt((x[:int(.5*sr)]**2).mean()/(y[:int(.5*sr)]**2).mean());y=y/max(1,abs(y).max()/.95);y[-1200:]*=np.linspace(1,0,1200)**2
    return y
if __name__=='__main__':
    import pickle,soundfile as sf
    sr,L=pickle.load(open('v.pkl','rb'));x=L[2][1]
    sf.write('q/c0.wav',x,sr)
    for n,kw in dict(c1=dict(top=180,lift=150,gain=1.4,slow=1.2),c2={},c3=dict(top=235,lift=180,gain=1.8,slow=1.4)).items():
        z=contrast(x,sr,**kw);f,t=pw.harvest(z,sr,f0_floor=60,f0_ceil=350);sf.write(f'q/{n}.wav',z,sr)
        print(n,round(len(z)/sr,2),'peak %.2f'%abs(z).max(),[(round(float(a),2),int(b),round(float(np.sqrt((z[int(a*sr):int(a*sr)+720]**2).mean())),2)) for a,b in zip(t[::8],f[::8]) if a>.55 and b>0])
