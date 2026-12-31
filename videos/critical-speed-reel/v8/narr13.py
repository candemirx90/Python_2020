"""As narr12.py, only "right?" is shorter: the original word with the same rise, stretched less (rise.py slow 1.35 -> less)."""
import numpy as np,pickle,json,soundfile as sf
src=open('narr4.py').read();exec(src[:src.index('t=.12;')])
sr,L=pickle.load(open('v12.pkl','rb'));sr,L5=pickle.load(open('v5.pkl','rb'));x=L[1][1];old=L5[1][1];CUT=.67
n=len(x)-(len(old)-int(CUT*sr));raw=say("you make it thicker, right?",1.05)[0];w=int(.012*sr);J=[]
snd=lambda b:(lambda l:(l>l.max()-30).sum()*.01)(np.array([20*np.log10(np.sqrt((b[i:i+240]**2).mean())+1e-7) for i in range(0,len(b)-240,240)]))
print('now: %.2f s, sounding %.2f'%((len(x)-n)/sr,snd(x[n:])))
for m,sl in(('a',1.1),('b',.95),('c',.8)):
    o=rise(raw,sr,slow=sl);c=int(CUT*sr);c+=max(range(-300,301),key=lambda s:(x[n-w:n+w]*o[c-w+s:c+w+s]).sum());q=np.linspace(0,1,2*w)
    z=np.concatenate([x[:n-w],x[n-w:n+w]*(1-q)+o[c-w:c+w]*q,o[c+w:]]);sf.write(f'au/q{m}.wav',z,sr);J.append(dict(file=f'q{m}.wav',text="you make it thicker, right?",question=True));print(m,'%.2f s, sounding %.2f'%((len(z)-n)/sr,snd(z[n:])))
json.dump(J,open('au/q.json','w'))
