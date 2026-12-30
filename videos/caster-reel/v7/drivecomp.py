"""Joins the car body from the wheel-tilt clip with the moving road, the rolling wheel and the leaning spring.
usage: drivecomp.py part parts  -> clip7/ (corrected clip frames) and T/ (driving frames, by film frame)"""
import cv2,numpy as np,functools,drive,json,os,sys
import plan as P
W,H=1080,1920; HR=P.H
def rd(n):
    a=cv2.imread(f'{HR}/R/{n}.png',-1)
    if a is None: raise FileNotFoundError(n)
    return cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
def clip(i): return cv2.imread(f'{HR}/clip/{i:04d}.jpg')
B=lambda a,s:cv2.GaussianBlur(a,(0,0),s); lin=lambda a:(a/255)**2.2
def wheel(i): return np.clip(B(rd(f'W{i}')[...,3].astype(np.float32)/255,1.4)*2.2-1.2,0,1)     # edge pulled in a little, so no background shows around the wheel
@functools.lru_cache(None)
def carmask():
    """where the car body is (it stands still in the picture): the clip differs from the same scene drawn without a body"""
    o=np.zeros((H,W),np.uint8)
    for f in(930,990):
        i=drive.idx(f/30); c=clip(i); s,w=[cv2.resize(cv2.imread(f'{HR}/D/{k}{f}.png',-1),(W,H),interpolation=cv2.INTER_CUBIC) for k in'sw']
        d=np.abs(B(c.astype(np.float32),1.5)-B(s[...,:3].astype(np.float32),1.5)).max(2); o|=((d>16)&(cv2.dilate(w[...,3],np.ones((9,9)))<20)).astype(np.uint8)
    o=cv2.morphologyEx(o,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); o=cv2.morphologyEx(np.pad(o,40,mode='edge'),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))[40:-40,40:-40]
    n,l,st,_=cv2.connectedComponentsWithStats(o); o=(l==1+st[1:,4].argmax()).astype(np.uint8)
    q=np.pad(1-o,1); n,l,st,_=cv2.connectedComponentsWithStats(q,connectivity=4)       # fill holes inside the car
    for i in range(1,n):
        if st[i][4]<40000: q[l==i]=0
    q=1-q[1:-1,1:-1]; q[760:1085,300:690]=1; return q.astype(np.uint8)      # the inside of the wheel arch belongs to the car
def blue(c): c=c.astype(np.int16); return cv2.morphologyEx(((c[...,0]-c[...,2])>38).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))*carmask()
@functools.lru_cache(4)
def spring(i):
    """solid car, camera in front: clip frame with the leaning spring; the wheel itself stays as it is. Also gives the new spring's mask"""
    c=clip(i); cf=c.astype(np.float32); wm=wheel(i); K=carmask(); bl=blue(c); od,nw=rd('O90').astype(np.float32),rd('N90').astype(np.float32)
    box=np.zeros((H,W),np.float32); box[770:1150,240:730]=1; free=box*(1-B(bl.astype(np.float32),.8))*(1-wm)
    a=np.clip(B(cv2.dilate(od[...,3],np.ones((9,9)))/255,1.5),0,1)*free*B(K.astype(np.float32),1); cf=cf*(1-a[...,None])+5*a[...,None]
    a=nw[...,3]/255*free; cf=cf*(1-a[...,None])+nw[...,:3]*a[...,None]; return cf,a,bl,wm
def comp(f,k='m'):
    """film frame f: the car drives"""
    i=drive.idx(f/30); c=clip(i).astype(np.float32); m=rd(f'{k}{f}').astype(np.float32); s=rd(f'S{i}').astype(np.float32); cf,a,bl,wm=spring(i); K=carmask(); wm=wm*(1-B(bl.astype(np.float32),.8))
    def ratio(ref,st,mask,sg): mk=mask.astype(np.float32); n=lambda q:B(lin(q).mean(2)*mk,sg)+1e-4; return np.clip(n(ref)/n(st),.2,2.2)
    rg=ground(); rw=ratio(c,s,(wm>.9)&(s.max(2)>3),5); app=lambda q,r:np.clip(255*(lin(q)*r[...,None])**(1/2.2),0,255)
    k=B(np.maximum(K,(a>.5)).astype(np.float32),1.0)[...,None]; o=cf*k+app(m,rg)*(1-k); o=o*(1-wm[...,None])+app(m,rw)*wm[...,None]; return np.clip(o+.5,0,255).astype(np.uint8)
@functools.lru_cache(None)
def ground():      # shade that the real body throws on the road, compared with the stand-in car
    c,s=clip(90).astype(np.float32),rd('S90').astype(np.float32); g=((1-carmask())*(cv2.dilate(rd('W90')[...,3],np.ones((9,9)))<5)).astype(np.float32); g[:900]=0
    n=lambda q:B(lin(q).mean(2)*g,6)+1e-4; return np.where(B(g,6)>.15,np.clip(n(c)/n(s),.3,2),1).astype(np.float32)
def overlay(c):
    """orange line and white dashes drawn on top of the clip: they stay as they are"""
    c=c.astype(np.int16); b,g,r=c[...,0],c[...,1],c[...,2]; o=((r>200)&(r-b>140)&(g-b>40))|(c.min(2)>225); o=cv2.morphologyEx(o.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); return cv2.dilate(o,np.ones((7,7)))
def fit(c,q,w,sg):
    """locally, clip = part x scene + tint, measured where w is 1; returns the clip colour that scene q would have"""
    g=lambda x:cv2.GaussianBlur(x,(0,0),sigmaX=sg[0],sigmaY=sg[1]); n=g(w)+1e-5; mean=lambda x:g(x*w[...,None])/n[...,None]; mq,mc=mean(q),mean(c)
    k=np.clip((mean(q*c)-mq*mc).sum(2)/((mean(q*q)-mq*mq).sum(2)+15),0,1.05); return k,mc-k[...,None]*mq,n
@functools.lru_cache(1)
def still(): c=clip(219).astype(np.float32); return c,through(219,json.load(open(HR+'/jobs.json'))['src']['219']).astype(np.float32)-c
def side(i):
    """the side view stands still from clip frame 219 to 286: frame 219 has nothing drawn over it, so its change is carried over, weakened where the orange wedge lies on top"""
    c0,e=still(); c=clip(i).astype(np.float32); m0,m1=B(c0,4),B(c,4); k=np.clip((B(c0*c,4)-m0*m1).sum(2)/((B(c0*c0,4)-m0*m0).sum(2)+8),0,1)
    k=np.where(np.abs(m1-m0).max(2)<3,1,k)*(1-B(overlay(clip(i)).astype(np.float32),1)); return np.clip(c+e*k[...,None]+.5,0,255).astype(np.uint8)
def fade(i):
    """front view, standing still, while the body turns solid: the change of clip frame 567 fades out exactly as much as the old spring does in the clip"""
    c,a,z=[clip(q).astype(np.float32) for q in(i,567,591)]; g=glass(567,json.load(open(HR+'/jobs.json'))['src']['567']).astype(np.float32); e=g-a; w=(np.abs(B(e,1)).max(2)>10)[...,None]; hp=lambda q:(q-B(q,9))*w
    p,q=hp(a-z),hp(c-z); k=float(np.clip((p*q).sum()/(p*p).sum(),0,1)); return np.clip(c+e*(0 if k<.03 else k)+.5,0,255).astype(np.uint8)
def through(i,src):
    if 219<i<287: return side(i)
    if 567<i<593: return fade(i)
    w=min(1,max(0,(float(drive.m.ghost(i/30))-.2)/.35)); w=w*w*(3-2*w)      # body still nearly solid: no spring to be seen yet
    return clip(i) if w==0 else np.clip(glass(i,src)*w+clip(i).astype(np.float32)*(1-w)+.5,0,255).astype(np.uint8)
def sheet(k,src):      # scene drawn with old, new or no spring; the strip with the far spring is added where there is one
    a=rd(f'{k}{src}').astype(np.float32); fn=f'{HR}/R/{k.lower()}{src}.png'
    if os.path.exists(fn): b=rd(f'{k.lower()}{src}').astype(np.float32); m=cv2.erode((b.max(2)>1).astype(np.uint8),np.ones((9,9)))[...,None]; a=np.where((m>0),b,a)
    return a
def glass(i,src):
    c=clip(i).astype(np.float32); A,Bn,E=[sheet(k,src) for k in'ABE']; ov=overlay(clip(i)); free=1-B(ov.astype(np.float32),1)
    ins=cv2.erode((cv2.morphologyEx((E.max(2)>1).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))),np.ones((11,11)),borderType=cv2.BORDER_CONSTANT,borderValue=1); v=(ins*(1-ov)).astype(np.float32); el=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
    def mask(s): d=B(np.abs(s-E),.7).max(2)*ins; m=cv2.morphologyEx((d>14).astype(np.uint8),cv2.MORPH_CLOSE,el(5)); return cv2.morphologyEx(m,cv2.MORPH_OPEN,el(3))
    om,nm=mask(A),mask(Bn); wide=cv2.dilate(om,el(13)); k2,b2,_=fit(c,E,v*(1-wide),(13,13)); wall=k2[...,None]*E+b2
    ao=(B((cv2.dilate(om,el(9))*ins).astype(np.float32),1.6)*free)[...,None]
    k1,b1,n=fit(c,A,v*cv2.erode(om,el(3)),(45,16)); q=np.clip(n/.02,0,1)[...,None]; k1=k1[...,None]*q+k2[...,None]*(1-q); b1=b1*q+b2*(1-q)
    # outlines of the glass body: what the clip has more than wall or old spring explain; they stay in front of both
    w0=(v*(1-wide))[...,None]; w1=(v*cv2.erode(om,el(3)))[...,None]*.6; num=((c-wall)*w0+(c-k1*A-b1)*w1).min(2); den=(w0+w1)[...,0]
    f=B(num,1.6)/(B(den,1.6)+.02); edge=np.clip(np.where(wide>0,f,(c-wall).min(2))-B(num,14)/(B(den,14)+.02)-3,0,60)[...,None]
    o=c*(1-ao)+(wall+edge)*ao; an=(B((nm*ins).astype(np.float32),.8)*free)[...,None]; o=o*(1-an)+(k1*Bn+b1+edge)*an; return np.clip(o+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    p,n=int(sys.argv[1]),int(sys.argv[2]); J=json.load(open(HR+'/jobs.json')); T=[('c',i) for i in J['A']]+[('g',i) for i in J['G']]+[('t',f) for f in J['drive']]
    for k,i in T[p::n]:
        fn=f"{HR}/{'T' if k=='t' else 'clip7'}/{i:04d}.png"
        if os.path.exists(fn): continue
        try: o=np.clip(spring(i)[0]+.5,0,255).astype(np.uint8) if k=='c' else through(i,J['src'][str(i)]) if k=='g' else comp(i)
        except FileNotFoundError: continue
        cv2.imwrite(fn,o,[cv2.IMWRITE_PNG_COMPRESSION,2])
    if p==0:
        for q,f in drive.after():
            drive.FORCE=q; k='x' if q=='too' else 'y'; cv2.imwrite(f'{HR}/T/{k}{f:04d}.png',comp(f,k))
