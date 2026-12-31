"""Puts the pictures together: the wheel-tilt-v5 clip, the new shots, table, labels, captions.
usage: film.py OUT.mp4 first last | film.py test SECOND SECOND ..."""
import sys,os,subprocess,functools,json
import numpy as np, cv2
from math import *
from PIL import Image,ImageDraw,ImageFont
import plan as P
sys.path.insert(0,P.H+'/../videos/wheel-tilt'); import motion as P_motion
e,caps=P.D['ev'],P.D['caps']; W,H=1080,1920; HR=P.H
POP=HR+'/../tts/Poppins-Bold.ttf'; IB='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'; IM='/usr/share/fonts/opentype/inter/Inter-Medium.otf'; IS='/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf'
INK=(16,20,26); ORG=(255,122,20); WHITE=(255,255,255); RED=(240,64,44); GREEN=(46,190,96); YEL=(255,211,74)
ease=P.ease; pop=lambda u:0 if u<0 else (.55+u*5 if u<.1 else 1+.05*max(0,1-(u-.1)/.08))
F=functools.lru_cache(None)(lambda p,s:ImageFont.truetype(p,int(s)))
# ---------- pictures
@functools.lru_cache(8)
def clipf(i): i=min(608,max(0,i)); fn=f'{HR}/clip7/{i:04d}.png'; return cv2.imread(fn if os.path.exists(fn) else f'{HR}/clip/{i:04d}.jpg')[:,:,::-1]     # clip7: the spring leans with the steering axis
@functools.lru_cache(4)
def drivef(i,k):
    fn=f"{HR}/T/{'x' if k=='too' else 'y'}{i:04d}.png"; return cv2.imread(fn if os.path.exists(fn) else f'{HR}/T/{i:04d}.png')[:,:,::-1]      # the car drives (drivecomp.py)
@functools.lru_cache(8)
def newf(i): 
    fn=f'{HR}/N5/{i:04d}.png' if P.S['price'][0]*30-1<i<P.S['price'][1]*30+1 else f'{HR}/N2/{i:04d}.png' if i<round(e['car']*30) else f'{HR}/N/{i-P.DF:04d}.png'
    if not os.path.exists(fn) and os.environ.get('STAND'): r=[n for n in P.S if i in P.frames(n)][0]; fn=f'{HR}/stand/'+dict(cart='0605',side='0700',swing='0770',unwind='0930',speed='1015',price='1165')[r]+'.png'
    a=cv2.imread(fn)[:,:,::-1]; return cv2.resize(a,(W,H if a.shape[0]>a.shape[1] else H//2),interpolation=cv2.INTER_LANCZOS4)
clip=lambda v:clipf(floor(v*30+.25))     # floor, not round: a half-frame offset would repeat and skip frames
def zoom(a,z,cx=.5,cy=.5):
    if abs(z-1)<1e-4: return a
    M=np.float32([[z,0,W*cx*(1-z)],[0,z,H*cy*(1-z)]]); return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
CUT=dict(table=e['eclass']-.18,cart=P.S['cart'][0],flip=P.S['flip'][0],car=e['car']-.13,too=e['too']-.1,unwind=P.S['unwind'][0],speed=P.S['speed'][0],corner=P.S['speed'][1],price=P.S['price'][0],nosoft=P.S['price'][1],last=e['last']-.12)
ORDER=['open']+list(CUT); ST=[0]+list(CUT.values())+[e['OUT']]
def vopen(t):     # film time -> clip time in the opening: held at full lock, straight, lock again, straight, then the camera goes to the side
    if t<1.6: return 3.0
    if t<3.8: return 3.2+t-1.6
    if t<6.25: return min(2.95,.7+t-3.8)
    if t<11.55: return 3.2+t-6.25
    return min(13.0,9.0+t-11.55)
LASTGO=e['last']+1.55
BG=None
def vtoo(t): u=t-e['too']-1.25; return 3.0 if u<0 else min(5.4,3.2+u)     # held at lock, then the moment turns it back
def base(k,t):
    global BG
    if k=='open':
        z=1+.10*(1-ease(t,.0,3.6)); return zoom(clip(vopen(t)),z,.45,.55)
    if k=='table':
        if BG is None: BG=(cv2.GaussianBlur(clip(7.0),(0,0),26)*.62).astype(np.uint8)
        return table(BG.copy(),t)
    if k in('cart','flip','speed','price'):
        r=P.frames(k); return newf(min(r[-1],max(r[0],round(t*30)))).copy()
    if k=='car': return clip(min(9.3,7.35+(t-CUT['car']))).copy()
    if k=='too': return drivef(round(t*30),k).copy()
    if k=='unwind':
        r=P.frames(k); low=newf(min(r[-1],max(r[0],round(t*30)))); v=3.2+t-P.UN0; v=max(3.0,min(5.45,v)); top=drivef(round(t*30),k)[560:1520]
        o=np.vstack([top,low[:960]]).copy(); o[954:966]=255; return o
    if k=='corner': return clip(15.65+(t-CUT['corner'])).copy()
    if k=='nosoft': return clip(20.27-(CUT['last']+.14)+t).copy()
    v=3.0 if t<LASTGO else min(5.45,3.2+t-LASTGO); return zoom(clip(v),1.02+.05*ease(t,CUT['last'],e['OUT']),.45,.55)
# ---------- drawing helpers (drawn at double size, averaged down)
Q=2
class Pen:
    def __init__(s): s.im=Image.new('RGBA',(W*Q,H*Q),(0,0,0,0)); s.d=ImageDraw.Draw(s.im); s.used=False
    def line(s,a,b,c,w=8,dash=None,edge=5):
        s.used=True; a,b=np.array(a,float)*Q,np.array(b,float)*Q; Ln=np.linalg.norm(b-a); u=(b-a)/max(Ln,1e-6); seg=[(0,Ln)] if not dash else [(x,min(x+dash[0]*Q,Ln)) for x in np.arange(0,Ln,sum(dash)*Q)]
        for col,ww in((INK+(190,),w+edge),(c+(255,),w)):
            for x,y in seg:
                p,q=a+u*x,a+u*y; s.d.line([*p,*q],fill=col,width=int(ww*Q)); r=ww*Q/2
                for z in(p,q): s.d.ellipse([z[0]-r,z[1]-r,z[0]+r,z[1]+r],fill=col)
    def arrow(s,a,b,c,w=16):
        s.used=True; a,b=np.array(a,float),np.array(b,float); u=(b-a)/max(np.linalg.norm(b-a),1e-6); n=np.array([-u[1],u[0]]); h=w*2.6
        for col,g in((INK+(255,),6),(c+(255,),0)):
            s.d.line([*(a-u*g*.7)*Q,*(b-u*h*.8)*Q],fill=col,width=int((w+2*g)*Q)); T=[b+u*g*1.9,b-u*(h+g)+n*(h*.72+g*1.4),b-u*(h+g)-n*(h*.72+g*1.4)]; s.d.polygon([tuple(q*Q) for q in T],fill=col)
    def pill(s,x,y,tx,size,c=WHITE,bg=None,k=1,f=IB):
        if k<=0: return
        s.used=True; size*=k; ft=F(f,size*Q); x0,y0,x1,y1=ft.getbbox(tx,anchor='ls'); w=x1-x0; cap_=-ft.getbbox('H',anchor='ls')[1]; x,y=x*Q,y*Q; px,py=.42*size*Q,.36*size*Q
        box=[x-w/2-px,y-cap_/2-py,x+w/2+px,y+cap_/2+py]; s.d.rounded_rectangle(box,radius=.32*size*Q,fill=(bg or INK)+(245 if bg else 205,)); s.d.text((x-w/2-x0,y+cap_/2),tx,font=ft,fill=c+(255,),anchor='ls'); return [b/Q for b in box]
    def big(s,x,y,tx,size,c,k=1,st=13):
        if k<=0: return
        s.used=True; ft=F(POP,size*k*Q); s.d.text((x*Q,(y+7)*Q),tx,font=ft,fill=INK+(255,),anchor='mm',stroke_width=int(st*k*Q),stroke_fill=INK+(255,)); s.d.text((x*Q,y*Q),tx,font=ft,fill=c+(255,),anchor='mm',stroke_width=int(st*k*Q),stroke_fill=INK+(255,)); s.d.text((x*Q,y*Q),tx,font=ft,fill=c+(255,),anchor='mm')
    def on(s,a):
        if not s.used: return a
        o=np.array(s.im.reduce(Q)).astype(np.float32); al=o[...,3:]/255; return (a*(1-al)+o[...,:3]*al+.5).astype(np.uint8)
def curve(p,pts,c,w=20):
    """curved arrow through the given picture points"""
    pts=np.array(pts); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; h=min(w*2.7,L[-1]*.7); k=max(1,np.searchsorted(L,L[-1]-h*.8)); u=pts[-1]-pts[k-1]; u/=np.linalg.norm(u)+1e-6; n=np.array([-u[1],u[0]]); p.used=True; b=pts[-1]
    for col,g in((INK+(255,),6),(c+(255,),0)):
        r=(w/2+g)*Q
        for x,y in zip(*(np.interp(np.linspace(0,L[k-1],400),L[:k],pts[:k,j]) for j in(0,1))): p.d.ellipse([x*Q-r,y*Q-r,x*Q+r,y*Q+r],fill=col)
        p.d.polygon([tuple(z*Q) for z in(b+u*g*1.9,b-u*(h+g)+n*(h*.72+g*1.4),b-u*(h+g)-n*(h*.72+g*1.4))],fill=col)
def mproj(t,v):
    """a point of the car scene -> its place in the clip picture at clip time t"""
    c,tg,w,d=P_motion.cam(t); f=(tg-c)/np.linalg.norm(tg-c); r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,f); v=np.asarray(v,float)-c; k=np.linalg.norm(tg-c)/w*W/(v@f); return np.array([W/2+v@r*k,H/2-v@u*k])
ROWS=[('Mercedes E-Class','W211, approximate',10.70,'eclass'),('BMW 5 Series','E60',7.85,'five'),('Opel Insignia A','2.0 BiTurbo CDTI',4.72,None),('Renault Laguna III','2.0 dCi',4.50,None),('Kia Magentis','2001-06',3.25,'kia')]
def table(a,t):
    c0=CUT['table']; p=Pen(); d=p.d; p.used=True; q=lambda *v:[x*Q for x in v]; up=70*(1-ease(t,c0,c0+.35)); T=lambda x,y,s,f,z,c,an='ls':d.text((x*Q,y*Q),s,font=F(f,z*Q),fill=c+(255,),anchor=an)
    x0,x1,y0=56,1024,232+up; d.rounded_rectangle(q(x0,y0,x1,y0+1142),radius=44*Q,fill=(255,255,255,250)); T(x0+46,y0+104,'Front caster angle',IB,76,INK); T(x0+48,y0+158,'5 examples',IM,36,(92,99,112))
    act=[r[3] for r in ROWS if r[3] and t>=e[r[3]]-.03]; now=act[-1] if act else None
    for i,(n,sub,v,k) in enumerate(ROWS):
        y=y0+190+i*156; hot=k is not None and k==now
        if hot: d.rounded_rectangle(q(x0+18,y+6,x1-18,y+150),radius=26*Q,fill=ORG+(255,))
        elif i: d.line(q(x0+46,y,x1-46,y),fill=(226,229,233,255),width=3*Q)
        c=WHITE if hot else INK; T(x0+46,y+72,n,IB,54,c); T(x0+47,y+116,sub,IM,33,(255,240,226) if hot else (92,99,112))
        # the axis at its true angle against a dashed upright
        bx,by,Ln=x1-318,y+130,104
        for s in range(0,Ln,18): d.line(q(bx,by-s,bx,by-min(Ln,s+10)),fill=((255,225,200) if hot else (170,176,186))+(255,),width=4*Q)
        ang=radians(v*ease(t,c0+.15+i*.05,c0+.75+i*.05)); d.line(q(bx,by,bx-Ln*sin(ang)*1.04,by-Ln*cos(ang)*1.04),fill=c+(255,) if hot else ORG+(255,),width=8*Q)
        T(x1-44,y+106,f'{v:.2f}°',IB,74,c,'rs')
    yb=y0+190+5*156; d.line(q(x0+46,yb,x1-46,yb),fill=(226,229,233,255),width=3*Q)
    for j,s in enumerate(('Tolerance ±0.5° to ±1.0°, none given for the BMW. Standard suspension','not confirmed for the Mercedes, BMW and Opel. Different car sizes.','Sources: J&L alignment data, BMW training document, Autoklad.')): T(x0+46,yb+48+j*38,s,IM,26,(92,99,112))
    return p.on(a)
def cloud(p,cx,cy,w,h,fill,line=9):
    """thought bubble drawn from circles: first all outlines, then all fills"""
    n=9; r=h*.27; C=[(cx+(w/2-r)*cos(a),cy+(h/2-r)*sin(a),r*(1.0+.13*sin(3*a+.6))) for a in np.linspace(0,2*pi,n,endpoint=False)]; p.used=True
    for g,c in((line,INK+(255,)),(0,fill+(255,))):
        for x,y,q in C: p.d.ellipse([(x-q-g)*Q,(y-q-g)*Q,(x+q+g)*Q,(y+q+g)*Q],fill=c)
    p.d.ellipse([(cx-w/2+r*.7)*Q,(cy-h/2+r*.6)*Q,(cx+w/2-r*.7)*Q,(cy+h/2-r*.6)*Q],fill=fill+(255,))
def dot(p,x,y,r,fill,line=8):
    p.d.ellipse([(x-r-line)*Q,(y-r-line)*Q,(x+r+line)*Q,(y+r+line)*Q],fill=INK+(255,)); p.d.ellipse([(x-r)*Q,(y-r)*Q,(x+r)*Q,(y+r)*Q],fill=fill+(255,))
def put_brain(p,x,y,n):
    b=brain_img(max(2,int(n*Q))); p.im.alpha_composite(b,(int(x*Q-b.width/2),int(y*Q-b.height/2)))     # Noto Emoji 3D brain
BLUE=(0,12,172); PALE=(205,224,255)
def bsod(p,k):
    """the 'blue-screened brain': an invented error card with a thinking brain"""
    x,y=540,340; d=p.d; p.used=True; at=lambda a,b:(x+(a-x)*k,y+(b-420)*k)     # positions inside the card are written for a centre at y 420
    if os.environ.get('CARD')=='B':      # the error is the thought: a blue bubble rising from the brain
        cloud(p,*at(575,365),880*k,440*k,BLUE); dot(p,*at(262,628),30*k,BLUE); dot(p,*at(212,694),18*k,BLUE); put_brain(p,*at(150,800),215*k)
        X,Y=at(292,372); d.text((X*Q,Y*Q),'ERROR 404',font=F(IB,104*k*Q),fill=WHITE+(255,),anchor='ls'); X,Y=at(294,440); d.text((X*Q,Y*Q),'Your brain has stopped.',font=F(IM,46*k*Q),fill=PALE+(255,),anchor='ls'); return
    w,h=820*k,440*k; q=lambda *v:[c*Q for c in v]
    d.rounded_rectangle(q(x-w/2-8,y-h/2-8,x+w/2+8,y+h/2+8),radius=int(40*k*Q),fill=INK+(255,)); d.rounded_rectangle(q(x-w/2,y-h/2,x+w/2,y+h/2),radius=int(34*k*Q),fill=BLUE+(255,))
    X=x-w/2+52*k; d.text((X*Q,(y-h/2+130*k)*Q),'ERROR 404',font=F(IB,104*k*Q),fill=WHITE+(255,),anchor='ls'); d.text((X*Q,(y-h/2+202*k)*Q),'Your brain has stopped.',font=F(IM,44*k*Q),fill=PALE+(255,),anchor='ls')
    put_brain(p,*at(400,548),190*k); dot(p,*at(524,520),10*k,WHITE,6); dot(p,*at(562,496),16*k,WHITE,6); cloud(p,*at(738,506),290*k,176*k,WHITE,7)
    X,Y=at(738,508); d.text((X*Q,Y*Q),'?!',font=F(POP,104*k*Q),fill=RED+(255,),anchor='mm')
@functools.lru_cache(16)
def brain_img(n):
    b=Image.open(HR+'/img/brain.png').convert('RGBA'); b=b.crop(b.getchannel('A').getbbox()); r=n/max(b.size); return b.resize((max(1,round(b.width*r)),max(1,round(b.height*r))),Image.LANCZOS)
def banner(p,y0=112):
    """cover title: red and black band across the picture, slightly tilted"""
    X=1300; im=Image.new('RGBA',(X*Q,460*Q),(0,0,0,0)); d=ImageDraw.Draw(im); d.rectangle([0,20*Q,X*Q,440*Q],fill=(16,14,26,255)); d.rectangle([0,32*Q,X*Q,268*Q],fill=RED+(255,))
    for tx,y,w,c in(('CASTER ANGLE',152,980,WHITE),('EXPLAINED',353,640,YEL)):
        n=100; n=n*w*Q/d.textlength(tx,font=F(POP,n*Q)); d.text((X*Q/2,y*Q),tx,font=F(POP,n*Q),fill=c+(255,),anchor='mm')
    im=im.rotate(3,Image.BICUBIC,expand=True); p.im.alpha_composite(im.crop(((im.width-W*Q)//2,0,(im.width+W*Q)//2,im.height)),(0,int((y0+230)*Q-im.height/2))); p.used=True
def deco(k,t,a):
    p=Pen()
    if k=='open':
        if t<1.72:
            o=1-ease(t,1.55,1.72); s=1+.02*sin(t*9)
            if o>.5:
                banner(p); p.big(540,1462,'IS THIS WHEEL',96,WHITE); p.big(540,1602,'BROKEN?',176,RED,s,16); r=1+.025*sin(t*8); cx,cy=482,1050
                for col,w in((INK,24),(RED,14)): p.d.ellipse([(cx-235*r-w/2)*Q,(cy-335*r-w/2)*Q,(cx+235*r+w/2)*Q,(cy+335*r+w/2)*Q],outline=col+(255,),width=int(w*Q)) if col!=INK else p.d.ellipse([(cx-235*r-12)*Q,(cy-335*r-12)*Q,(cx+235*r+12)*Q,(cy+335*r+12)*Q],outline=INK+(255,),width=int(24*Q))
        b0=[c[0] for c in caps if c[2]=='brain'][0]
        if b0<=t<e['foryou']+.95: bsod(p,pop(t-b0)*(1-ease(t,e['foryou']+.75,e['foryou']+.95))+1e-3)
    if k=='flip':
        x,th,_=P.cart(k,t); X=x+P.PX; y=-1.0-P.TW/2; pr=lambda a,b,c:P.proj(k,t,(a,b,c)); wx,wy=X-P.L*cos(th),y-P.L*sin(th); A,B,C=pr(X,y,0),pr(X,y,.225),pr(wx,wy,0)
        f0=e['follow']-.2
        if t<f0:
            g=ease(t,e['drag']+.15,e['drag']+.5)
            if g>.05: E=pr(wx-(.13-.03*ease(t,e['moment']-.1,e['moment']+.2))*g,wy,0); p.arrow(C,E,WHITE,24); p.pill(max(255,E[0]+90),max(C[1],E[1])+95,'Road drags it back',48,INK,WHITE,pop(t-e['drag']-.3) if t<e['moment']-.05 else 0)
            g=ease(t,e['moment'],e['moment']+.35)
            if g>.08: curve(p,[pr(X-.165*cos(q),y-.165*sin(q),0) for q in np.linspace(th+1.2,th+1.2-1.4*g,60)],GREEN,24)
            p.pill(560,250,'Turning moment',66,WHITE,GREEN,pop(t-e['moment']-.1))
        else:
            # true pivot axis, upright through the wheel, and the caster trail between them on the ground
            g=ease(t,f0+.05,f0+.4); B=pr(X,y,.225*g+.001); p.line(A,B,ORG,9); yy=max(A[1],C[1])+45
            if t>f0+.35: p.line(C,pr(wx,wy,.20*ease(t,f0+.35,f0+.6)+.001),WHITE,6,(16,14))
            if g>.6: p.pill(B[0]+10,B[1]-55,'Pivot Axis',48,WHITE,ORG,pop(t-f0-.25))
            if t>f0+.6: p.line((C[0],yy),(A[0],yy),ORG,12); p.pill((C[0]+A[0])/2,yy+66,'Caster trail',58,WHITE,ORG,pop(t-f0-.6))
    if k=='car' and 7.35+t-CUT['car']>8.55:
        m=P_motion; m.at(8.6); pv=m.piv('R',0.); u=m.AX; A,C=mproj(8.6,pv-u*(pv[2]/u[2])),mproj(8.6,[*pv[:2],0]); yy=max(A[1],C[1])+40; p.line(mproj(8.6,pv-u*.25),A,ORG,9); p.line((C[0],yy),(A[0],yy),ORG,12); p.pill((A[0]+C[0])/2,yy+66,'Trail',58,WHITE,ORG,pop(t-CUT['car']-1.2))
    if k=='too':
        m=P_motion; v=vtoo(t); m.at(v); s=float(m.steer(v)); pv=m.piv('R',s); u=m.AX; h=m.corner('R',s)[0]@np.array([0,-1.,0]); g=ease(t,CUT['too']+.1,CUT['too']+.4)
        if g>.03: p.line(mproj(v,pv-u*(pv[2]/u[2])),mproj(v,pv-u*(pv[2]/u[2])+u*(pv[2]/u[2]+.62)*g),ORG,10)
        t1=[c[0] for c in caps if c[0]>e['too'] and 'turning' in c[2]][0]; g=ease(t,t1-.35,t1)*min(1,max(0,s)/.35)
        if g>.12: curve(p,[mproj(v,pv-u*.05+.47*(m.rot(u,q)@h)) for q in np.linspace(-.45,-.45+1.2*g,70)],GREEN,26)
        p.pill(540,170,'Caster angle creates a',62,WHITE,ORG,pop(t-e['too']-.45)); p.pill(540,282,'turning moment',84,WHITE,GREEN,pop(t-t1))
    if k=='unwind':
        p.pill(180,868,'Road wheel',46,WHITE,None); p.pill(222,1090,'Steering wheel',46,WHITE,None)
    if k=='corner':
        s=float(P_motion.steer(15.65+t-CUT['corner']))
        p.pill(540,232,'In a corner',58,WHITE,None,pop(t-CUT['corner']-.05)); p.pill(540,335,'both wheels lean into the turn',58,WHITE,ORG,pop(t-CUT['corner']-.25))
        if abs(s)>.12: k_=min(1,abs(s)*1.3); x=-1 if s>0 else 1; p.arrow((540-x*150*k_,470),(540+x*190*k_,470),ORG,24)
    if k=='speed': p.pill(540,300,'Straight and steady',62,WHITE,ORG,pop(t-CUT['speed']-.1))
    if k=='price':
        c0=CUT['price']; p.pill(540,215,'Steering effort',58,WHITE,None,pop(t-c0-.05)); g=.18+.68*ease(t,c0+.35,c0+1.5); x0,x1,y,hh=130,950,335,30; q=lambda *v:[c*Q for c in v]; p.used=True
        p.d.rounded_rectangle(q(x0-10,y-hh-10,x1+10,y+hh+10),radius=(hh+10)*Q,fill=INK+(235,)); X=x0+(x1-x0)*g; c=tuple(int(GREEN[i]+(RED[i]-GREEN[i])*min(1,max(0,(g-.2)/.6))) for i in range(3)); p.d.rounded_rectangle(q(x0,y-hh,X,y+hh),radius=hh*Q,fill=c+(255,))
        p.pill(195,430,'light',44); p.pill(870,430,'heavy',44)
    if k=='nosoft':
        T3={c[2]:c[0] for c in caps if c[0]>=e['nosoft']-.01 and c[0]<e['last']}
        for tx,t0,y in(('Software',T3['No software'],205),('Actuator',T3['No actuator'],342)):
            b=p.pill(540,y,tx,88,INK,WHITE,pop(t-t0-.05)); z=ease(t,t0+.23,t0+.43)
            if b and z>0: p.line((b[0]-34,y+6),(b[0]-34+(b[2]-b[0]+68)*z,y+6),RED,9)
        p.pill(540,484,'Pure mechanics',92,WHITE,GREEN,pop(t-T3['Pure mechanics']-.03))
    if k=='last':
        t1=[c[0] for c in caps if c[2].startswith('what brings')][0]; p.big(540,255,'CASTER ANGLE',116,YEL,pop(t-t1)); p.big(540,385,'pulls it straight',76,WHITE,pop(t-t1-.3),11)
    a=p.on(a)
    for x,y,w in caps:
        if y<1.7: continue      # the cover question stands where the first captions would be
        if x<=t<y:
            c=Pen(); c.big(540,{'unwind':980,'speed':1010,'car':1590}.get(k,1480),w,92*(.88+.12*min(1,(t-x)/.07)),WHITE,1,11); a=c.on(a); break
    return a
def frame(t):
    i=max(j for j in range(len(ORDER)) if ST[j]<=t+1e-6); k=ORDER[i]; a=deco(k,t,base(k,t)); u=(t-ST[i])/.14
    if i and u<1:      # short blend with a small push-in
        b=deco(ORDER[i-1],t,base(ORDER[i-1],t)) if u<1 else a; u=u*u*(3-2*u); a=cv2.addWeighted(zoom(a,1+.05*(1-u)),u,zoom(b,1+.05*u),1-u,0)
    return a
if __name__=='__main__':
    if sys.argv[1]=='test':
        L=[cv2.resize(frame(float(x)),(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; n=min(5,len(L)); 
        while len(L)%n: L.append(L[0]*0)
        cv2.imwrite('ft.png',np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)])[:,:,::-1])
    else:
        out,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
        w=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 15 -preset fast -threads 2 -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv tmp_{out}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b): w.stdin.write(np.ascontiguousarray(frame(f/30)).tobytes())
        w.stdin.close(); assert w.wait()==0; os.rename('tmp_'+out,out)
