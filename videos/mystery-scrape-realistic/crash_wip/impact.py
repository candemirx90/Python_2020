# crash effect for the opening: flash, sparks, dust, stone chips and a small CRUNCH! star
import numpy as np,cv2
R=np.random.RandomState(5);N=95
A=R.uniform(-np.pi*1.02,np.pi*.35,N);SP=R.uniform(380,1250,N);LF=R.uniform(.28,.6,N);PH=R.uniform(0,1,N);TH=R.choice([2,3,4,6],N,p=[.3,.35,.25,.1])
M=16;CA=R.uniform(-np.pi*.95,-.05,M);CS=R.uniform(220,620,M);CP=R.uniform(0,1,M);CZ=R.uniform(9,22,M);CR=R.uniform(0,6,M)
K=14;DA=R.uniform(-np.pi,.4,K);DP=R.uniform(0,1,K);DS=R.uniform(70,130,K)
def impact(fr,t,c,star=None,paste=None,at=(853,1200),sc=.5):
    x,y=c;h,w=fr.shape[:2];f=fr.astype(np.float32)
    d=np.zeros((h//4,w//4),np.float32)
    for a,p,s in zip(DA,DP,DS): # dust
        u=(p+t/1.1)%1;r=(s*(.5+u))/4;q=np.zeros_like(d);cv2.circle(q,(int((x+np.cos(a)*170*u)/4),int((y+30+np.sin(a)*110*u)/4)),int(r),float(.15*(1-u)*min(1,u*6)),-1);d=np.maximum(d,q)*.5+(d+q)*.5
    d=np.clip(cv2.resize(cv2.GaussianBlur(d,(0,0),9),(w,h)),0,.7)[...,None];f=f*(1-d)+np.array([222,212,196],np.float32)*d
    for a,s,p,z,r in zip(CA,CS,CP,CZ,CR): # chips of stone
        u=((p+t/.8)%1)*.8;px,py=x+np.cos(a)*s*u,y+np.sin(a)*s*u+700*u*u;k=np.array([[px+z*np.cos(r+u*9+j*1.7),py+z*.8*np.sin(r+u*9+j*1.7)] for j in range(4)],np.int32)
        cv2.fillConvexPoly(f,k,(150,146,140),cv2.LINE_AA);cv2.polylines(f,[k],True,(40,38,40),3,cv2.LINE_AA)
    L=np.zeros((h,w,3),np.float32)
    for a,s,l,p,th in zip(A,SP,LF,PH,TH): # sparks
        u=((p+t/l)%1)*l;b=max(0,u-.05);g=lambda v:(int(x+np.cos(a)*s*v),int(y+np.sin(a)*s*v+650*v*v));k=1-u/l
        cv2.line(L,g(b),g(u),(255,150+95*k,40+170*k*k),int(th),cv2.LINE_AA)
    gl=cv2.resize(cv2.GaussianBlur(cv2.resize(L,(w//4,h//4)),(0,0),5),(w,h))
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);rr=np.hypot(xx-x,yy-y);fl=.9+.1*np.sin(t*55)
    an=np.arctan2(yy-y,xx-x);ray=.55+.45*np.cos(an*9+.6)**8+.3*np.cos(an*5+2)**12
    core=np.clip(np.exp(-(rr/(78*ray+20))**2)*1.25*fl,0,1)[...,None];halo=(np.exp(-(rr/190)**2)*.32*fl)[...,None]
    f=f+halo*np.array([255,150,45],np.float32)*(1-f/300);f=f*(1-core)+np.array([255,246,205],np.float32)*core
    f=np.clip(f,0,255);v=np.clip(L+gl*1.1,0,255);f=255-(255-f)*(255-v)/255
    fr[:]=np.clip(f,0,255).astype(np.uint8)
    if star is not None:paste(fr,star,at[0],at[1],sc,-7)
    return fr
