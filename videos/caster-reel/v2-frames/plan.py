"""Timing and geometry of the new shots (pure numpy; used by shots.py and film.py). Times are film seconds."""
import json,os
import numpy as np
from math import *
H=os.path.dirname(os.path.abspath(__file__)); D=json.load(open(H+'/ev.json')); e=D['ev']; FPS=30
def ease(t,a,b):
    x=np.clip((t-a)/(b-a),0,1); return float(x*x*x*(x*(6*x-15)+10))
# shot name: start, end
S=dict(cart=(e['what']-.22,e['pivot']-.12),side=(e['pivot']-.12,e['push']-.10),swing=(e['push']-.10,e['car']-.13),
    unwind=(e['pull']-.13,e['steady']-.15),speed=(e['steady']-.15,e['corner']-.10),price=(e['price']-.15,e['nosoft']-.12))
S['flip']=(e['pivot']-.12,e['car']-.13)     # new: the wheel starts backward, swings round and trails
def frames(n): a,b=S[n]; return range(round(a*FPS),round(b*FPS))
# ---- swivel wheel: L = distance from pivot line to wheel centre, RW = wheel radius
L,RW,WW=.052,.0625,.030; WB,TW=.66,.42      # cart: distance between front and rear / left and right pivots
PUSH=e['push']+.62; V=.34
def speed(n,t):
    if n=='cart': return .30
    if n=='side': return .30
    if n=='flip': return .30*ease(t,S['flip'][0]+.9,S['flip'][0]+1.8)
    return V*ease(t,PUSH,PUSH+.9)
_T={}
def track(n):
    """integrates the cart: position x, wheel angle th (0 = wheel exactly behind the pivot), rolling angle"""
    if n not in _T:
        a,b=S[n]; dt=1/600; ts=np.arange(a,b+.2,dt); th=radians(163) if n=='flip' else radians(160) if n=='swing' else 0.; x=roll=0.; o=[]
        for t in ts:
            o.append((x,th,roll)); v=speed(n,t); x+=v*dt; th+=-(v/L)*sin(th)*dt; roll+=v*cos(th)/RW*dt
        _T[n]=(ts,np.array(o))
    return _T[n]
def cart(n,t): ts,o=track(n); return [float(np.interp(t,ts,o[:,i])) for i in range(3)]
PX=WB/2                                       # front pivots sit this far ahead of the cart centre
def cam(n,t):
    """position, target, width of the picture at the target (m), focus distance"""
    a,b=S.get(n,(0,1)); u=(t-a)/(b-a)
    if n=='cart':
        x=cart(n,t)[0]; w=1.50-.20*ease(t,a,b); tg=np.array([x+.02,-1.0,.50]); az,h,d=14,.95,4.2
    elif n=='side':
        x=cart(n,t)[0]+PX; w=.42-.03*u; tg=np.array([x-.02,-1.0-TW/2,.115]); az,h,d=0,.15,1.5
    elif n=='flip':
        x=cart(n,t)[0]+PX; w=.44; tg=np.array([x,-1.0-TW/2,.105]); az,h,d=10,.46,1.5
    else:
        x=cart(n,t)[0]+PX; w=.46; tg=np.array([x,-1.0-TW/2,.10]); az,h,d=24,.62,1.5
    az=radians(az); return np.array([tg[0]+d*sin(az),tg[1]-d*cos(az),h]),tg,w,d
def proj(n,t,p,W=1080,HH=1920):
    c,tg,w,d=cam(n,t); f=(tg-c)/np.linalg.norm(tg-c); r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,f); v=np.asarray(p,float)-c
    k=np.linalg.norm(tg-c)/w*W/(v@f); return np.array([W/2+v@r*k,HH/2-v@u*k])
# ---- steering wheel angle in degrees, clockwise for the driver positive
ROADLOCK=540.
UN0=e['pull']+1.0                             # "with the wheel turned" -> starts to unwind
def swheel(n,t):
    if n=='unwind': return ROADLOCK*(1-ease(t,UN0,UN0+2.2))
    if n=='speed': return 1.2*sin(t*2.1)+.8*sin(t*5.3)
    return 62*ease(t,S['price'][0]+.15,S['price'][1]+.35)
if __name__=='__main__':
    for n in S: print(n,[round(x,2) for x in S[n]],len(frames(n)))
    print([[round(t,2),round(degrees(cart('swing',t)[1]))] for t in np.arange(*S['swing'],.2)])
