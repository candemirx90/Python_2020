"""Joins the car body from the clip with the moving road and the rolling wheel."""
import cv2,numpy as np,functools,drive
from math import floor
import plan as P
W,H=1080,1920; HR=P.H
def rd(d,k,f): a=cv2.imread(f'{HR}/{d}/{k}{f}.png',-1); return cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC if a.shape[1]<W else cv2.INTER_AREA)
def clip(v): return cv2.imread(f'{HR}/clip/{min(608,floor(v*30+.25)):04d}.jpg')
B=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
@functools.lru_cache(None)
def carmask():
    """where the car body is (it stands still in the picture): the clip differs from the same scene drawn without a body"""
    o=np.zeros((H,W),np.uint8)
    for f in(930,990):
        c,s=clip(drive.vtoo(f/30)),rd('D','s',f)[...,:3]; w=rd('D','w',f)[...,3]
        d=np.abs(B(c.astype(np.float32),1.5)-B(s.astype(np.float32),1.5)).max(2); o|=((d>16)&(cv2.dilate(w,np.ones((9,9)))<20)).astype(np.uint8)
    o=cv2.morphologyEx(o,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); o=cv2.morphologyEx(np.pad(o,40,mode='edge'),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))[40:-40,40:-40]
    n,l,st,_=cv2.connectedComponentsWithStats(o); o=(l==1+st[1:,4].argmax()).astype(np.uint8)
    q=np.pad(1-o,1,constant_values=0); n,l,st,_=cv2.connectedComponentsWithStats(q,connectivity=4)       # fill holes inside the car
    for i in range(1,n):
        x,y,w_,h_,a=st[i]
        if a<40000: q[l==i]=0
    q=1-q[1:-1,1:-1]; q[760:1085,300:690]=1; return q.astype(np.uint8)      # the inside of the wheel arch belongs to the car
def blue(c): c=c.astype(np.int16); return ((c[...,0]-c[...,2])>38).astype(np.uint8)
def comp(f,dm='M',ds='D'):
    c=clip(drive.vtoo(f/30)); m=rd(dm,'m',f)[...,:3].astype(np.float32); s=rd(ds,'s',f)[...,:3].astype(np.float32); w=np.clip(B(rd(ds,'w',f)[...,3].astype(np.float32)/255,1.6)*2.4-1.4,0,1); K=carmask()      # wheel edge pulled in a little, so no background shows around it
    bl=cv2.morphologyEx(blue(c),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))*K; cf=c.astype(np.float32); lin=lambda a:(a/255)**2.2
    def ratio(mask,sg): mk=mask.astype(np.float32); n=lambda a:B(lin(a).mean(2)*mk,sg)+1e-4; return np.clip(n(cf)/n(s),.2,2.2)
    wm=w*(1-B(bl.astype(np.float32),.8)); ground=(1-K)*(w<.02); ground[:900]=0
    rg=ratio(ground,5); rg=np.where(B(ground.astype(np.float32),5)>.15,rg,1); rw=ratio((wm>.9),5)
    app=lambda a,r:np.clip(255*(lin(a)*r[...,None])**(1/2.2),0,255)
    # inside the arch: take the old spring out and put the leaning one in
    inside=np.zeros((H,W),np.float32); inside[770:1150,240:730]=1; inside*=1-B(bl.astype(np.float32),.8); od,nw=rd(ds,'o',f).astype(np.float32),rd(ds,'n',f).astype(np.float32)
    a=B(cv2.dilate(od[...,3],np.ones((9,9)))/255,1.5)*inside*K; cf=cf*(1-a[...,None])+np.array([5,5,5],np.float32)*a[...,None]
    a=nw[...,3]/255*inside; cf=cf*(1-a[...,None])+nw[...,:3]*a[...,None]
    k=np.maximum(K,(a>.5)).astype(np.float32); k=B(k,1.0)[...,None]; o=cf*k+app(m,rg)*(1-k); o=o*(1-wm[...,None])+app(m,rw)*wm[...,None]
    return np.clip(o+.5,0,255).astype(np.uint8)

def side(v,A,Bn):
    """side view: the clip plus the change that the leaning spring makes"""
    c=clip(v).astype(np.float32); a,b=[cv2.resize(cv2.imread(f'{HR}/{p}.png')[...,:3],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32) for p in(A,Bn)]
    d=b-a; g=B((np.abs(B(d,1.2)).max(2)>7).astype(np.float32),3)[...,None]; return np.clip(c+d*np.clip(g*2,0,1)+.5,0,255).astype(np.uint8)
