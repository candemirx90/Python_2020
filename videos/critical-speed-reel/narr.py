"""Voice (Kokoro, am_fenrir, as in the caster angle reel), scene times and captions. Writes b/ev.json and v.pkl."""
import numpy as np,json,pickle,re
from kokoro_onnx import Kokoro
k=Kokoro('m/kokoro-v1.0.onnx','m/voices-v1.0.bin')
L=[('hook',"If a spinning shaft shakes,",1.05,.08),('thick',"you make it thicker, right?",1.05,.35),
('thin',"Gustaf de Laval made his thinner.",1.03,.5),
('every',"Every spinning shaft has a speed where it shakes the most:",1.06,.12),('crit',"its critical speed.",1.02,.45),
('wash',"Your washing machine has one too.",1.06,.22),('big',"It's the big shake on the way up to full spin.",1.06,.45),
('theory',"In eighteen sixty-nine, theory said a shaft couldn't run stably past that speed.",1.06,.4),
('but',"But around eighteen eighty-nine, de Laval did it.",1.05,.3),('bend',"He let the shaft bend.",1.0,.5),
('early',"A thin shaft hits its critical speed early.",1.05,.28),('pass',"So you pass it quickly, before the shaking builds.",1.05,.45),
('past',"Past it, the wheel spins around its own center of mass,",1.05,.12),('smooth',"and runs smoothly.",1.0,.5),
('years',"Theory took thirty more years to settle why.",1.05,.45),
('last',"Sometimes, the shaft that bends is the one that survives.",1.02,.7),
('OUT',None,0,.25),('oC',"Curious about how things work?",1.06,.22),('oF',"Follow for more technology explained.",1.05,.3),('oS',"If you liked this one, hit like,",1.05,.04),('oH',"and send it to your friends.",1.05,.9)]
FIX={'Gustaf':'ɡˈʊstɑːf','Laval':'ləvˈɑːl'}
SH=[('eighteen sixty-nine,','1869,'),('eighteen eighty-nine,','1889,')]
def ph(s):
    p=k.tokenizer.phonemize(s,'en-us')
    if 'Laval' in s:
        for w,f in FIX.items():p=p.replace(k.tokenizer.phonemize(w,'en-us').strip(),f)
    return p
def say(s,sp):
    x,sr=k.create(ph(s),voice='am_fenrir',speed=sp,lang='en-us',is_phonemes=True)
    i=np.where(abs(x)>.02)[0];x=x[max(0,i[0]-300):i[-1]+1400].copy();x[:200]*=np.linspace(0,1,200);x[-1200:]*=np.linspace(1,0,1200)**2;return x,sr
t=.12;ev={};lines=[];caps=[]
for key,s,sp,gap in L:
    ev[key]=round(t,3)
    if s:
        x,sr=say(s,sp);d=len(x)/sr;lines.append((t,x));print(f'{t:6.2f} {d:5.2f} {key:7}',ph(s))
        if key[0]!='o':
            q=s
            for a,b in SH:q=q.replace(a,b)
            ws=q.split();w=[(9 if u[:2]=='18' else len(re.sub(r'[ˈˌ ː]','',ph(u))))+1.2+(2.6 if u[-1] in ',.?:' else 0) for u in ws];c=np.concatenate([[0],np.cumsum(w)])/sum(w)*(d-.05);j=0
            while j<len(ws):
                n=1
                while n<3 and j+n<len(ws) and ws[j+n-1][-1] not in ',.?:' and len(' '.join(ws[j:j+n+1]))<=16:n+=1
                caps.append([round(t+c[j],3),round(t+c[j+n],3),re.sub(r'[,.:]','',' '.join(ws[j:j+n]))]);j+=n
        t+=d
    t+=gap
ev['END']=round(t,3);json.dump(dict(ev=ev,caps=caps),open('b/ev.json','w'));pickle.dump((sr,lines),open('v.pkl','wb'));print(ev);print([c[2] for c in caps])
