"""Timing, steering and wheel geometry. Pure numpy: used by the renderer, the overlay and the check."""
import os
import numpy as np
from math import sin,cos,radians as rad,degrees as deg,asin,atan,tan
FPS=30; SHIFT=.9; T_END=19.4+SHIFT; N=round(T_END*FPS)   # from version 5 on, everything after the opening comes SHIFT seconds later
CASTER=float(os.environ.get('CASTER',10))   # degrees, true value: shown in the side view. Film versions 1 and 2 used 25 all the way
EXAG=float(os.environ.get('EXAG',25))       # every other scene leans the axis this far, so the wheel tilts more. EXAG=10 is version 3
INNER=40.0            # lock of the wheel on the inside of the turn
WB,TRACK=2.71,1.40    # wheelbase / distance between the two steering axes
OUTER=deg(atan(1/(1/tan(rad(INNER))+TRACK/WB)))   # Ackermann
HUB={'R':np.array([-.8,-.99,.32]),'L':np.array([.8,-.99,.32])}
OFF=.10               # steering axis sits this far inboard of the wheel centre
R=.32; HW=.105; SINK=.006
def axis(c): return np.array([0,sin(rad(c)),cos(rad(c))])
AX=axis(CASTER)       # car faces -y, so +y is backwards
def ease(t,a,b):
    x=np.clip((t-a)/(b-a),0,1); return x*x*x*(x*(6*x-15)+10)
def steer(t):         # +1 = full right lock, -1 = full left lock
    u=t-SHIFT; return ease(t,.7,2.9)-ease(t,3.2,5.4)+ease(u,8.6,10.9)-2*ease(u,14.9,17.3)   # straight again before the camera leaves (5.5 s)
def caster(t):        # leans to the true angle for the side view, then further again while the camera moves on
    return CASTER+(EXAG-CASTER)*float(1-ease(t,5.4,5.8)+ease(t-SHIFT,8.6,10.9))
def at(t):            # call before corner() and piv()
    global AX; AX=axis(caster(t))
def ghost(t): u=t-SHIFT; return ease(u,4.9,6.2)*(1-ease(u,18.0,18.9))
def angles(s):
    a=INNER if s>=0 else OUTER; b=OUTER if s>=0 else INNER
    return {'R':a*s,'L':b*s}         # degrees to the right
def rot(axis,a):
    x,y,z=axis; c,s=cos(a),sin(a); C=1-c
    return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
def corner(side,s):
    """rotation, position of wheel centre, vertical shift, camber in degrees (+ = top leans out)"""
    M=rot(AX,-rad(angles(s)[side])); h=HUB[side]; out=np.array([-1. if side=='R' else 1.,0,0])
    piv=h-out*OFF; c=piv+M@(h-piv); n=M@out
    # lowest point of the tyre (shoulders rounded by 12 mm), kept on the ground
    low=c[2]-(R-.012)*np.sqrt(1-n[2]**2)-(HW-.012)*abs(n[2])-.012
    dz=-SINK-low
    return M,c+[0,0,dz],dz,deg(asin(-n[2]))
def piv(side,s): 
    h=HUB[side]; o=-1. if side=='R' else 1.
    return h-[o*OFF,0,0]+[0,0,corner(side,s)[2]]
# camera keys: time, target, azimuth (0 = in front of the car, 90 = car's right side), height, distance, width seen
_A=((-.74,-1.0,.44),45,.62,4.0,1.34); _B=((-.8,-.99,.42),90,.50,4.2,1.22); _C=((-.76,-1.0,.40),42,.60,4.0,1.16); _D=((0,-1.0,.52),0,.62,6.2,2.14)
K=[(0,*_A),(4.6,*_A),(6.4,*_B),(8.6,*_B),(10.9,*_C),(12.1,*_C),(14.2,*_D),(19.4,*_D)]
def state(t):   # frames with the same state are the same picture
    p,tg,w,d=cam(t); return tuple(np.round([float(steer(t)),float(ghost(t)),caster(t),*p,*tg,w],6))
def source(f):  # first frame with this state inside the same hold
    while f>0 and state(f/FPS)==state((f-1)/FPS): f-=1
    return f
def cam(t):
    t=max(0,t-SHIFT)
    for a,b in zip(K,K[1:]):
        if t<=b[0]: break
    e=ease(t,a[0],b[0]); m=lambda i:np.array(a[i],float)*(1-e)+np.array(b[i],float)*e
    tg,az,h,d,w=m(1),rad(m(2)),m(3),m(4),m(5)
    return np.array([tg[0]-d*sin(az),tg[1]-d*cos(az),h]),tg,w,d
if __name__=='__main__':
    for s in (0,.5,1,-1):
        print(s,{k:(round(angles(s)[k],1),'camber',round(corner(k,s)[3],2),'dz mm',round(corner(k,s)[2]*1000,1)) for k in 'RL'})
