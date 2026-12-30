"""Voice (Kokoro, am_fenrir), scene times and captions. Writes ev.json and v.pkl."""
import numpy as np,json,pickle,re,os
from kokoro_onnx import Kokoro
M=os.environ.get('KOKORO_DIR','../tts'); k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
# key, text, speed, pause after
L=[('hook',"This wheel isn't broken.",1.04,.35),
('nineties',"If you saw this on a premium car in the nineties, and your brain blue-screened,",1.08,.12),
('foryou',"this one's for you.",1.06,.45),
('leans',"The wheel leans because the steering axis leans too.",1.06,.3),
('caster',"That tilt is called caster angle.",1.04,.45),
('turn',"Turn the wheel around that axis, and it tilts.",1.06,.6),
('eclass',"The E-Class sits near eleven degrees.",1.06,.22),
('five',"The Five Series, near eight.",1.06,.22),
('kia',"The Kia? Just over three.",1.02,.45),
('what',"So what does it do?",1.06,.25),
('cart',"Picture a shopping cart.",1.06,.3),
('drag',"The road drags the wheel straight.",1.04,.22),
('moment',"That's a turning moment.",1.0,.35),
('follow',"Now it follows, behind its pivot.",1.05,.4),
('car',"In your car, the caster angle creates that trail.",1.05,.3),
('too',"So the caster angle creates a turning moment, too.",1.04,.45),
('pull',"Pull away with the wheel turned, and the steering unwinds in your hands.",1.06,.45),
('steady',"It also keeps the car steady at speed,",1.06,.12),
('corner',"and leans the tires in your favor through corners.",1.06,.5),
('price',"The trade-off? Heavier steering.",1.02,.55),
('nosoft',"No software. No actuator. Pure mechanics.",1.0,.3),
('last',"The angle that looked broken is what brings your steering back.",1.03,.7),
('OUT',None,0,.25),
('oC',"Curious about how things work?",1.06,.22),
('oF',"Follow for more technology explained.",1.05,.3),
('oS',"If you liked this one, save it",1.05,.04),
('oH',"and share it with your friends.",1.05,.9)]
SHOW={'nineties':"'90s",'nineties,':"'90s",'Five':'5','blue-screened,':'blue-screened'}
ph=lambda s:k.tokenizer.phonemize(s,'en-us')
def say(s,sp):
    x,sr=k.create(ph(s),voice='am_fenrir',speed=sp,lang='en-us',is_phonemes=True)
    i=np.where(abs(x)>.02)[0];x=x[max(0,i[0]-300):i[-1]+1400].copy();x[:200]*=np.linspace(0,1,200);x[-1200:]*=np.linspace(1,0,1200)**2;return x,sr
PULL1=29.169     # version 1 time; the later shots are shifted by whole frames so their pictures can be reused
t=.12;ev={};lines=[];caps=[]
for key,s,sp,gap in L:
    if key=='pull': t=PULL1+np.ceil((t-PULL1)*30)/30
    if key=='nosoft': t=44.279+np.ceil((t-44.279)*30)/30     # whole-frame shift, so the later pictures and the closing scene stay in step
    if key=='last': t=46.166+np.ceil((t-46.166)*30)/30
    ev[key]=round(t,3)
    if s:
        x,sr=say(s,sp);d=len(x)/sr;lines.append((t,x));ws=s.split();print(f'{t:6.2f} {d:5.2f} {key:9}',ph(s))
        if key[0]!='o':
            w=[len(re.sub(r'[ˈˌ ]','',ph(u)))+1.2+(2.6 if u[-1] in ',.?' else 0) for u in ws];c=np.concatenate([[0],np.cumsum(w)])/sum(w)*(d-.05);j=0
            while j<len(ws):
                n=1
                while n<3 and j+n<len(ws) and ws[j+n-1][-1] not in ',.?' and (len(' '.join(ws[j:j+n+1]))<=13 or ws[j+n] in('trade-off?','mechanics.')):n+=1
                caps.append([round(t+c[j],3),round(t+c[j+n],3),re.sub(r'[,.]','',' '.join(SHOW.get(q,q) for q in ws[j:j+n]))]);j+=n
        t+=d
    t+=gap
ev['END']=round(t,3);json.dump(dict(ev=ev,caps=caps),open('ev.json','w'),indent=0);pickle.dump((sr,lines),open('v.pkl','wb'));print(ev);print([c[2] for c in caps])
