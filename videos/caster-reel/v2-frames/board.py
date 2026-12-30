import sys,numpy as np,cv2
from math import *
import plan as P,film as F
sys.path.insert(0,F.HR+'/../videos/wheel-tilt'); sys.path.insert(0,F.HR+'/../videos/wheel-tilt'); import motion as m
W,O,I,G=F.WHITE,F.ORG,F.INK,F.GREEN
fr=[int(x) for x in open('ft.txt').readline().split()]
def q(f): return cv2.resize(cv2.imread(f'Q/{f:04d}.png')[:,:,::-1],(1080,1920),interpolation=cv2.INTER_LANCZOS4)
def curve(p,pts,c,w=20):
    pts=np.array(pts); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; h=w*2.7; k=np.searchsorted(L,L[-1]-h*.8); u=pts[-1]-pts[k-1]; u/=np.linalg.norm(u); n=np.array([-u[1],u[0]]); p.used=True; Q=F.Q; b=pts[-1]
    for col,g in((I+(255,),6),(c+(255,),0)):
        r=(w/2+g)*Q; B=pts[:k]; dense=np.array([np.interp(np.linspace(0,L[k-1],400),L[:k],B[:,j]) for j in(0,1)]).T
        for x,y in dense: p.d.ellipse([x*Q-r,y*Q-r,x*Q+r,y*Q+r],fill=col)
        p.d.polygon([tuple(z*Q) for z in(b+u*g*1.9,b-u*(h+g)+n*(h*.72+g*1.4),b-u*(h+g)-n*(h*.72+g*1.4))],fill=col)
def cap(p,t): p.big(540,1560,t,84,W,1,11)
def cart(f,moment=False,trail=False,start=False,push=False):
    t=f/30; x,th,_=P.cart('flip',t); X=x+P.PX; y=-1.0-P.TW/2; pr=lambda a,b,c:P.proj('flip',t,(a,b,c)); p=F.Pen()
    w=(X-P.L*cos(th),y-P.L*sin(th)); A,B=pr(X,y,0),pr(X,y,.225)
    if start: p.line(pr(X,y,.10),B,O,9); p.pill(B[0]-10,B[1]-55,'Pivot',54,W,O); z=pr(w[0],w[1],P.RW); p.pill(z[0]+30,z[1]+330,'Wheel points backward',54,I,W)
    if push: p.arrow((120,330),(470,330),O,30); p.pill(295,225,'Push',62,W,O)
    if moment:
        c=pr(w[0],w[1],0); e_=pr(w[0]-.13,w[1],0); p.arrow(c,e_,W,24); p.pill(max(250,e_[0]-20),e_[1]-85,'Road drags it back',48,I,W)
        curve(p,[pr(X-.15*cos(a),y-.15*sin(a),.0) for a in np.linspace(th+.55,th-.75,60)],G,24); p.pill(560,250,'Turning moment',66,W,G)
    if trail:
        c=pr(w[0],w[1],0); p.line(A,B,O,9); p.line(c,pr(w[0],w[1],.17),W,7,(18,14)); p.pill(B[0]+20,B[1]-55,'Pivot',54,W,O); 
        yy=max(A[1],c[1])+45; p.line((c[0],yy),(A[0],yy),O,12); p.pill((c[0]+A[0])/2,yy+66,'Offset',54,W,O)
    return p
def car5():
    t=8.6; a=F.clip(t).copy(); m.at(t); p=F.Pen(); s=float(m.steer(t)); pv=m.piv('R',s); u=m.AX; g=lambda v:np.array(m_proj(t,v)); lo=pv-u*(pv[2]/u[2]); c=pv.copy(); c[2]=0
    A,C=g(lo),g(c); yy=max(A[1],C[1])+40; p.line(g(pv-u*.25),A,O,9); p.line((C[0],yy),(A[0],yy),O,12); p.pill((A[0]+C[0])/2,yy+66,'Offset',54,W,O); print('car offset px',A-C,'cm',100*(c-lo)); return a,p
def car6():
    t=3.0; a=F.clip(t).copy(); m.at(t); s=float(m.steer(t)); pv=m.piv('R',s); u=m.AX; M=m.corner('R',s)[0]; g=lambda v:np.array(m_proj(t,v)); p=F.Pen()
    p.line(g(pv-u*(pv[2]/u[2])),g(pv+u*.62),O,10); h=M@np.array([0,-1.,0]); ctr=pv-u*.05
    curve(p,[g(ctr+.47*(m.rot(u,x)@h)) for x in np.linspace(-.45,.75,70)],G,26); p.pill(540,170,'Caster angle creates a',62,W,O); p.pill(540,282,'turning moment',84,W,G); return a,p
import importlib.util
def m_proj(t,v):
    c,tg,w,d=m.cam(t); f=(tg-c)/np.linalg.norm(tg-c); r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,f); v=np.asarray(v,float)-c; k=np.linalg.norm(tg-c)/w*1080/(v@f); return 540+v@r*k,960-v@u*k
T=[('starts backward',q(fr[0]),cart(fr[0],start=True)),('Push',q(fr[1]),cart(fr[1],push=True)),('turning moment',q(fr[2]),cart(fr[2],moment=True)),('behind its pivot',q(fr[3]),cart(fr[3],trail=True)),('caster angle',*car5()),('turning moment',*car6())]
out=[]
for i,(c,a,p) in enumerate(T):
    cap(p,c); a=p.on(a); p=F.Pen(); p.pill(70,75,str(i+1),64,I,F.YEL); a=p.on(a); cv2.imwrite(f'f{i+1}.png',a[:,:,::-1]); out.append(cv2.resize(a,(720,1280),interpolation=cv2.INTER_AREA))
g=np.full((1280,12,3),255,np.uint8); r=lambda L:np.hstack([L[0],g,L[1],g,L[2]]); A=r(out[:3]); cv2.imwrite('board.png',np.vstack([A,np.full((12,A.shape[1],3),255,np.uint8),r(out[3:])])[:,:,::-1])
