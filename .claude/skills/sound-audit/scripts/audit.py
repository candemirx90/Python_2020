#!/usr/bin/env python3
"""Checks one spoken line at a time, the way a listener would notice faults. Exit code 0 passed, 1 failed, 2 not measured.
audit.py lines.json     lines.json: [{"file":"a.wav","text":"...","stress":["his"],"question":true}]
1 WORDS   the whole line is transcribed without hints and compared with the text
2 STOPS   the line is split at every silence of 0.15 s or more; each part is transcribed ALONE and must hold whole words of the text, in order
3 TONE    a question must rise at its end; a word listed in "stress" must be higher in pitch than the words around it
4 CLICKS  sudden jumps in the wave, and starts or ends at full level"""
import sys,json,re,difflib,argparse,os
import numpy as np
def nz(s):return re.sub(r"[^a-z0-9' ]"," ",s.lower().replace('-',' ')).split()
same=lambda a,b:a==b or difflib.SequenceMatcher(None,a,b).ratio()>=.75
def load(f):
    import librosa;return librosa.load(f,sr=None,mono=True)
def hear(m,x,sr,words=False):
    import librosa
    a=np.pad(librosa.resample(x.astype(float),orig_sr=sr,target_sr=16000),(6000,8000)).astype('f4')
    g=[s for s in m.transcribe(a,language='en',word_timestamps=words,condition_on_previous_text=False)[0]]
    return [(w.word,w.start-.375,w.end-.375) for s in g for w in s.words] if words else ' '.join(s.text for s in g)
def level(x,sr):
    h=int(.01*sr);return np.array([20*np.log10(np.sqrt((x[i:i+h]**2).mean())+1e-7) for i in range(0,len(x)-h,h)])
def parts(x,sr,gap=.15):
    l=level(x,sr);q=l<l.max()-38;out=[];s=0;i=0;n=len(q)
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]:j+=1
            if (j-i)*.01>=gap and i>0 and j<n:out.append((s,i));s=j
            i=j
        else:i+=1
    out.append((s,n));return [(a*.01,b*.01) for a,b in out if (b-a)*.01>.08]
def audit(m,L):
    x,sr=load(L['file']);T=nz(L['text']);bad=[];alias=[(nz(a),nz(b)) for a,b in L.get('aliases',{}).items()]
    def fix(w):
        for a,b in alias:
            i=0
            while i<=len(w)-len(a):
                if w[i:i+len(a)]==a:w[i:i+len(a)]=b;i+=len(b)
                else:i+=1
        return w
    W=fix(nz(hear(m,x,sr)))
    if len(W)!=len(T) or not all(map(same,W,T)):bad.append('WORDS heard "%s"'%' '.join(W))
    P=parts(x,sr);k=0;rep=[]
    if len(P)>1:
        for a,b in P:
            i,j=max(0,int((a-.03)*sr)),int((b+.03)*sr);w=fix(nz(hear(m,x[i:j],sr)));ok=len(w)>0 and k+len(w)<=len(T) and all(map(same,w,T[k:k+len(w)]));rep.append(' '.join(w))
            if not ok:bad.append('STOPS part %.2f-%.2f s alone sounds like "%s", expected words from "%s"'%(a,b,' '.join(w),' '.join(T[k:k+4])))
            k+=len(w)
        if k!=len(T):bad.append('STOPS the parts hold %d words, the text %d'%(k,len(T)))
    import pyworld as pw
    f,t=pw.harvest(x.astype(float),sr,f0_floor=60,f0_ceil=350);l=level(x,sr);lv=np.interp(t,np.arange(len(l))*.01,l);v=(f>0)&(lv>l.max()-30)
    tone=''
    if L.get('question'):
        a,b=P[-1];q=f[v&(t>=a)&(t<=b)]
        if len(P)==1:q=q[-60:]
        if len(q)<20:bad.append('TONE question: too little voice to measure')
        else:
            r=np.median(q[-6:])/q[len(q)//5:-6].min();tone+=' rise x%.2f'%r
            if r<1.25:bad.append('TONE the question does not rise (x%.2f)'%r)
    if L.get('stress'):
        ws=hear(m,x,sr,True);md=np.median(f[v])
        for s in L['stress']:
            c=[w for w in ws if any(same(z,s.lower()) for z in nz(w[0]))]
            if not c:bad.append('TONE stressed word "%s" not found'%s);continue
            z=f[v&(t>=c[-1][1]-.05)&(t<=c[-1][2]+.05)]
            if len(z)<8:bad.append('TONE "%s": too little voice to measure'%s);continue
            r=np.percentile(z,90)/md;tone+=' %s x%.2f'%(s,r)
            if r<1.2:bad.append('TONE "%s" is not stressed (x%.2f of the usual pitch)'%(s,r))
    d=abs(np.diff(x,2));loc=np.convolve(d,np.ones(401)/401,'same')+1e-4;c=np.where((d>.25)&(d/loc>25))[0]
    if len(c):bad.append('CLICKS at %s s'%sorted({round(float(i/sr),2) for i in c})[:5])
    e=int(.006*sr)
    for n,z in(('start',x[:e]),('end',x[-e:])):
        if np.sqrt((z**2).mean())>.12*np.sqrt((x**2).mean())*3:bad.append('CLICKS the %s is cut at full level'%n)
    return bad,'%d part(s)%s%s'%(len(P),' ['+' | '.join(rep)+']' if rep else '',tone)
def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('lines');p.add_argument('--model',default='base.en');a=p.parse_args()
    try:
        from faster_whisper import WhisperModel
        m=WhisperModel(a.model,compute_type='int8')
    except Exception as e:print('NOT MEASURED: no listener,',e);return 2
    J=json.load(open(a.lines));os.chdir(os.path.dirname(os.path.abspath(a.lines)));r=0
    for L in J:
        try:b,i=audit(m,L)
        except Exception as e:print('NOT MEASURED',L['file'],repr(e));r=max(r,2) if r!=1 else 1;continue
        print('FAIL' if b else 'pass',L['file'],'-',i);[print('     ',z) for z in b]
        if b:r=1
    print('RESULT:',['passed','FAILED','NOT MEASURED'][r],'| listened to by a person: not by this script');return r
if __name__=='__main__':sys.exit(main())
