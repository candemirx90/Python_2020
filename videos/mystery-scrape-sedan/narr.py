import numpy as np,json,pickle,re,os
from kokoro_onnx import Kokoro
M=os.environ.get('KOKORO_DIR','../tts')
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
BOL=os.environ.get('BOL','bˈɑlˌɑɹd')
# key, text, speed, pause after
L=[('open',"On most cars, the back wheels can't steer.",1.06,.2),
('open2',"Every driver should know what that does on a tight corner.",1.1,.35),
('walk',"You're walking down a narrow little street, when something catches your eye.",1.1,.15),
('v1',"A car rolls past, with a huge scrape, right by the back wheel.",1.1,.2),
('v2',"Weird. Then another car. Same scrape.",1.06,.22),
('v3',"And another one. Same spot.",1.08,.2),
('snap',"So you take a photo.",1.06,.75),
('why',"Because something is eating these cars.",1.03,.3),
('follow',"You follow the next one, to a really tight corner.",1.1,.2),
('clue',"And there it is. A stone gatepost, right on the inside. Covered in paint.",1.04,.65),
('front',"The front wheel goes around it. No problem.",1.1,.2),
('back',"But the back of the car?",1.0,.12),
('HIT',None,0,1.0),
('but',"Got it. But why only the back?",1.04,.25),
('lift',"So you lift the body off, to see.",1.08,.2),
('steer',"The front wheels steer.",1.08,.15),
('stuck',"But the back wheels are stuck, pointing straight ahead.",1.1,.2),
('dog',"They just get dragged along behind, like a dog that won't walk.",1.08,.3),
('line',"Now draw a line out from every wheel.",1.08,.15),
('meet',"They all cross at one point. The turning center.",1.08,.25),
('ack',"That's Ackermann steering geometry.",1.04,.3),
('closer',"The back wheels sit closer to that point, so they turn a tighter circle.",1.1,.25),
('cut',"They can't follow the front. They take a shortcut.",1.1,.2),
('drag',"And that shortcut drags the side of the car, right into the gatepost.",1.1,.3),
('solve',"One gatepost. One scrape. Mystery solved.",1.03,.4),
('fix',"So how do you miss it?",1.08,.15),
('deep',"You drive in deeper, and you turn later.",1.08,.2),
('miss',"Now the shortcut misses.",1.06,.35),
('fast',"Or, you could just take the corner really, really fast.",1.1,.1),
('ZOOM',None,0,.95),
('dont',"Please don't.",.95,.55),
('take',"Just remember Ackermann. The front wheels steer.",1.08,.18),
('take2',"The back wheels only follow, and they cut the corner.",1.08,.22),
('take3',"So give them room.",1.0,1.7)]
def phon(s):return re.sub(r'b[ˈˌ]?\S*l\S*d(?=[ .,]|$)',BOL,k.tokenizer.phonemize(s,'en-us')) if 'bollard' in s else k.tokenizer.phonemize(s,'en-us')
def say_(s,sp):
    x,sr=k.create(phon(s),voice='am_fenrir',speed=sp,lang='en-us',is_phonemes=True)
    i=np.where(abs(x)>.02)[0];x=x[max(0,i[0]-300):i[-1]+1400].copy();x[:200]*=np.linspace(0,1,200);x[-1200:]*=np.linspace(1,0,1200)**2
    return x,sr
if __name__=='__main__':
    t=.15;ev={};lines=[];caps=[]
    for key,s,sp,gap in L:
        ev[key]=round(t,3)
        if s:
            x,sr=say_(s,sp);d=len(x)/sr;lines.append((t,x));ws=s.split()
            w=[len(re.sub(r'[ˈˌ ]','',k.tokenizer.phonemize(u,'en-us')))+1.2+(2.6 if u[-1] in ',.' else 0) for u in ws]
            c=np.concatenate([[0],np.cumsum(w)])/sum(w)*(d-.05);j=0
            while j<len(ws):
                n=1
                if j+1<len(ws) and ws[j][-1] not in ',.?' and len(ws[j])+len(ws[j+1])<=12 and (len(ws[j])<=4 or len(ws[j+1])<=3):n=2
                caps.append([round(t+c[j],3),round(t+c[min(j+n,len(ws))],3),re.sub(r'[,.]','',' '.join(ws[j:j+n])).lower()]);j+=n
            t+=d
        t+=gap
    ev['END']=round(t,3)
    json.dump(dict(ev=ev,caps=caps),open('ev.json','w'));pickle.dump((sr,lines),open('v.pkl','wb'));print(ev)
