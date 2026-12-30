"""Pure numpy: how the car drives while the voice explains the turning moment. Film seconds."""
import sys,os
import numpy as np
from math import *
import plan as P
sys.path.insert(0,P.H+'/../videos/wheel-tilt'); import motion as m
e=P.e; T0=e['too']-.1; T1=P.S['unwind'][0]; VMAX=1.0; RY=1.338*1.0273+.4997      # rear axle of the car
def vtoo(t): u=t-e['too']-1.25; return 3.0 if u<0 else min(5.4,3.2+u)            # same as in film.py: clip second that shows this steering
def speed(t): return VMAX*(.12+.88*P.ease(t,T0,T0+1.3))
_c=None
def state(t):
    """x, y, yaw of the rear axle on the road, and rolling angle of the right and left front wheel"""
    global _c
    if _c is None:
        dt=1/600; ts=np.arange(T0,T1+.3,dt); x=0.;y=RY;h=0.;r=l=0.; o=[]
        for q in ts:
            o.append((x,y,h,r,l)); v=speed(q); s=float(m.steer(vtoo(q))); a=m.angles(s); kR,kL=[tan(radians(a[k])) for k in'RL']
            k=0 if abs(s)<1e-6 else 1/(m.WB/kR+m.TRACK/2)          # curvature at the middle of the rear axle, right turn positive
            h-=v*k*dt; x+=v*sin(h)*dt; y-=v*cos(h)*dt               # heading 0 = towards -y, negative = to the car's right (-x)
            r+=v*(1-k*m.TRACK/2)/cos(radians(a['R']))/m.R*dt; l+=v*(1+k*m.TRACK/2)/cos(radians(a['L']))/m.R*dt
        _c=(ts,np.array(o))
    ts,o=_c; return [float(np.interp(t,ts,o[:,i])) for i in range(5)]
def world(t):
    """4x4 matrix that moves the road the opposite way, seen from the car"""
    x,y,h,*_=state(t); c,s=cos(h),sin(h); Rz=np.array([[c,-s,0],[s,c,0],[0,0,1.]]); M=np.eye(4); M[:3,:3]=Rz.T; M[:3,3]=np.array([0,RY,0])-Rz.T@np.array([x,y,0]); return M
if __name__=='__main__':
    for t in np.linspace(T0,T1,6): s=state(t); print(round(t,2),'steer',round(float(m.steer(vtoo(t))),2),'x %.2f y %.2f yaw %.1f roll %.0f'%(s[0],s[1]-RY,degrees(s[2]),degrees(s[3])))
