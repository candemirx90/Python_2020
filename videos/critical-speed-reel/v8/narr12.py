"""Version 7 opening, slower: "If a spinning shaft shakes, you make it thicker," is about a sixth slower. "right?" and the Gustaf sentence keep their sound; the sentence only starts later."""
import numpy as np,json,pickle,soundfile as sf,pyworld as pw
src=open('narr4.py').read();exec(src[:src.index('t=.12;')])
SLOW=1.22;CUT=.67
sr,L=pickle.load(open('v5.pkl','rb'));D=json.load(open('b5/ev.json'));e=D['ev'];old=L[1][1].astype(float);thin0=e['thin'];told=e['thick']
h_,_=k.create(ph("If a spinning shaft shakes,"),voice="am_fenrir",speed=1.05/SLOW,lang="en-us",is_phonemes=True);i=np.where(abs(h_)>.02)[0];hook=h_[max(0,i[0]-1400):i[-1]+1400].copy();hook[:240]*=np.linspace(0,1,240);hook[-1200:]*=np.linspace(1,0,1200)**2
f,t=pw.harvest(old,sr,f0_floor=60,f0_ceil=350,frame_period=5);f=pw.stonemask(old,f,t,sr);sp=pw.cheaptrick(old,f,t,sr);ap=pw.d4c(old,f,t,sr)
r=np.where(t<CUT,SLOW,1.);pos=np.concatenate([[0],np.cumsum(r)[:-1]]);ix=np.round(np.interp(np.arange(int(pos[-1])),pos,np.arange(len(t)))).astype(int)
x=pw.synthesize(f[ix].copy(order='C'),sp[ix].copy(order='C'),ap[ix].copy(order='C'),sr,5);x*=np.sqrt((old**2).mean()/(x**2).mean());mp=lambda a:float(np.interp(a,t,pos*.005))
n=int(mp(CUT)*sr);w=int(.012*sr);o=int(CUT*sr)
s_=max(range(-150,151),key=lambda s:(x[n-w:n+w]*old[o-w+s:o+w+s]).sum());o+=s_;q_=np.linspace(0,1,2*w);x=np.concatenate([x[:n-w],x[n-w:n+w]*(1-q_)+old[o-w:o+w]*q_,old[o+w:]])
L[0]=(.12,hook);t0=round(.12+len(hook)/sr+.1,4);L[1]=(t0,x);e['thick']=t0
e['thin']=round(np.round((t0+len(x)/sr+.33)*30)/30,4);sh=float(e['thin']-thin0);L[2]=(e['thin'],L[2][1]);e['thin']=float(e['thin']);e['word']=round(e['thin']+1.12,4)
for c in D['caps']:
    if c['a']<told-.01:q=len(hook)/sr/1.17;c['s']=[round(.12+(v-.12)*q,3) for v in c['s']];c['a']=c['s'][0];c['b']=round(.12+(c['b']-.12)*q,3)
    elif c['a']<thin0-.01:c['s']=[round(t0+mp(v-told),3) for v in c['s']];c['a']=c['s'][0];c['b']=round(t0+mp(c['b']-told),3)
    elif c['a']<e['every']:c['a']=round(c['a']+sh,3);c['b']=round(c['b']+sh,3);c['s']=[round(v+sh,3) for v in c['s']]
print('line 1: %.2f-%.2f (was 1.17 s, now %.2f) | line 2: %.2f-%.2f (was %.2f s, now %.2f) | Gustaf %.2f-%.2f'%(.12,.12+len(hook)/sr,len(hook)/sr,t0,t0+len(x)/sr,len(old)/sr,len(x)/sr,e['thin'],e['thin']+len(L[2][1])/sr));print([(c['w'],c['a'],c['b']) for c in D['caps'] if c['a']<5.4])
json.dump(D,open('b12/ev.json','w'));pickle.dump((sr,L),open('v12.pkl','wb'));sf.write('au/s0.wav',hook,sr);sf.write('au/s1.wav',x,sr)
json.dump([dict(file='s0.wav',text="If a spinning shaft shakes,"),dict(file='s1.wav',text="you make it thicker, right?",question=True)],open('au/s.json','w'))
