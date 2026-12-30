"""Pure numpy: how the car drives while the voice explains the turning moment, and when it pulls away. Film seconds."""
import sys,os
import numpy as np
from math import *
import plan as P
sys.path.insert(0,P.H+'/../videos/wheel-tilt'); import motion as m
e=P.e; VMAX=1.0; RY=1.338*1.0273+.4997      # rear axle of the car
SC=dict(too=(e['too']-.1,P.S['unwind'][0]),unwind=P.S['unwind'])
FORCE=None      # set to a scene name to let that scene run on past its end (for the short blend into the next one)
def name(t): return FORCE or ('too' if t<SC['unwind'][0]-1e-6 else 'unwind')
def vclip(t,n=None):
    """clip second that shows this steering, as in film.py"""
    if (n or name(t))=='too': u=t-e['too']-1.25; return 3.0 if u<0 else min(5.4,3.2+u)
    return max(3.0,min(5.45,3.2+t-P.UN0))
idx=lambda t,n=None:min(608,floor(vclip(t,n)*30+.25))
steer=lambda t,n:float(m.steer(idx(t,n)/30))
def speed(t,n): a=SC[n][0]; return VMAX*(.12+.88*P.ease(t,a,a+1.3))
_c={}
def state(t):
    """x, y, yaw of the rear axle on the road, and rolling angle of the right and left front wheel"""
    n=name(t)
    if n not in _c:
        dt=1/600; ts=np.arange(SC[n][0],SC[n][1]+.3,dt); x=0.;y=RY;h=0.;r=l=0.; o=[]
        for q in ts:
            o.append((x,y,h,r,l)); v=speed(q,n); s=float(m.steer(vclip(q,n))); a=m.angles(s); kR,kL=[tan(radians(a[k])) for k in'RL']
            k=0 if abs(s)<1e-6 else 1/(m.WB/kR+m.TRACK/2)          # curvature at the middle of the rear axle, right turn positive
            h-=v*k*dt; x+=v*sin(h)*dt; y-=v*cos(h)*dt               # heading 0 = towards -y, negative = to the car's right (-x)
            r+=v*(1-k*m.TRACK/2)/cos(radians(a['R']))/m.R*dt; l+=v*(1+k*m.TRACK/2)/cos(radians(a['L']))/m.R*dt
        _c[n]=(ts,np.array(o))
    ts,o=_c[n]; return [float(np.interp(t,ts,o[:,i])) for i in range(5)]
def world(t):
    """4x4 matrix that moves the road the opposite way, seen from the car"""
    x,y,h,*_=state(t); c,s=cos(h),sin(h); Rz=np.array([[c,-s,0],[s,c,0],[0,0,1.]]); M=np.eye(4); M[:3,:3]=Rz.T; M[:3,3]=np.array([0,RY,0])-Rz.T@np.array([x,y,0]); return M
def frames():      # film frames in which the car drives
    return [f for f in range(ceil(SC['too'][0]*30-1e-6),ceil(SC['unwind'][1]*30-1e-6)+1)]
def farbox(t):  # the strip beside springbox that holds the far (left) spring, or None
    q=np.array([project(t,(x,y,z)) for x in(.45,.63) for y in(-1.10,-.74) for z in(.17,.76)]); lo,hi=q.min(0)-25,q.max(0)+25; R=springbox(t)[1]*1080
    if hi[0]<=R+3 or R>=1079 or lo[0]>=1080: return None
    x0=max(R-16,min(lo[0],1079)) if lo[0]>R-16 else R-16; return x0/1080,min(1,hi[0]/1080),1-min(1920,hi[1])/1920,1-max(0,lo[1])/1920
def after():      # pictures after a scene's end, needed while it blends into the next: (scene, film frame)
    return [(n,f) for n in SC for f in range(ceil(SC[n][1]*30-1e-6),ceil((SC[n][1]+.14)*30)) if n=='too' or f>frames()[-1]]
def project(t,p):
    c,tg,w,d=m.cam(t); f=(tg-c)/np.linalg.norm(tg-c); r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,f); v=np.asarray(p,float)-c; k=np.linalg.norm(tg-c)/w*1080/(v@f); return np.array([540+v@r*k,960-v@u*k])
def springbox(t):  # part of the picture that holds the springs, old and new place, as fractions (left,right,bottom,top)
    q=np.array([project(t,(o*x,y,z)) for o in((-1,1) if m.cam(t)[0][0]>-2.2 else (-1,)) for x in(.45,.63) for y in(-1.10,-.74) for z in(.17,.76)]); a,b=q.min(0)-25,q.max(0)+25
    a=np.clip(a,0,[1080,1920]); b=np.clip(b,0,[1080,1920]); return a[0]/1080,b[0]/1080,1-b[1]/1920,1-a[1]/1920
if __name__=='__main__':
    for n in SC:
        for t in np.linspace(SC[n][0],SC[n][1]-.04,6): s=state(t); print(n,round(t,2),'steer',round(steer(t,n),2),'x %.2f y %.2f yaw %.1f roll %.0f'%(s[0],s[1]-RY,degrees(s[2]),degrees(s[3])))
