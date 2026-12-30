"""Draws the guide lines and labels on the rendered frames and writes the film.
usage: overlay.py FRAMES_DIR OUT.mp4 | overlay.py FRAMES_DIR OUT_DIR frame frame ..."""
import sys,os,subprocess,numpy as np
from math import *
from PIL import Image,ImageDraw,ImageFont
import motion as m
W,H=1080,1920; Q=2
FB='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'; FM='/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf'
WHITE=(255,255,255); ORG=(255,122,20); INK=(16,20,26)
fonts={}
def font(p,s): return fonts.setdefault((p,s),ImageFont.truetype(p,int(s*Q)))
def proj(t,p):
    c,tg,w,d=m.cam(t); f=(tg-c)/np.linalg.norm(tg-c); r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,f)
    v=np.asarray(p,float)-c; k=np.linalg.norm(tg-c)/w*W/(v@f); return np.array([W/2+v@r*k,H/2-v@u*k])
class Pen:
    def __init__(s): s.im=Image.new('RGBA',(W*Q,H*Q),(0,0,0,0)); s.d=ImageDraw.Draw(s.im)
    def line(s,a,b,c,al,w=7,dash=None):
        a,b=np.array(a)*Q,np.array(b)*Q; L=np.linalg.norm(b-a); u=(b-a)/max(L,1e-6)
        seg=[(0,L)] if not dash else [(x,min(x+dash[0]*Q,L)) for x in np.arange(0,L,sum(dash)*Q)]
        for col,ww in((INK+(int(150*al),),w+5),(c+(int(255*al),),w)):
            for x,y in seg:
                p,q=a+u*x,a+u*y; s.d.line([*p,*q],fill=col,width=int(ww*Q)); r=ww*Q/2
                for e in(p,q): s.d.ellipse([e[0]-r,e[1]-r,e[0]+r,e[1]+r],fill=col)
    def wedge(s,o,r,a0,a1,c,al):
        if abs(a1-a0)<.4: return
        o=np.array(o)*Q; r*=Q; a0,a1=sorted((a0,a1)); s.d.pieslice([o[0]-r,o[1]-r,o[0]+r,o[1]+r],a0,a1,fill=c+(int(120*al),)); s.d.arc([o[0]-r,o[1]-r,o[0]+r,o[1]+r],a0,a1,fill=c+(int(255*al),),width=5*Q)
    def text(s,p,tx,size,al,c=WHITE,bg=None,f=FB):
        ft=font(f,size); x0,y0,x1,y1=ft.getbbox(tx,anchor='ls'); w=x1-x0; cap=-ft.getbbox('H',anchor='ls')[1]; x,y=p[0]*Q,p[1]*Q; px,py=.42*size*Q,.36*size*Q
        s.d.rounded_rectangle([x-w/2-px,y-cap/2-py,x+w/2+px,y+cap/2+py],radius=.32*size*Q,fill=(bg or INK)+(int((235 if bg else 190)*al),)); s.d.text((x-w/2-x0,y+cap/2),tx,font=ft,fill=c+(int(255*al),),anchor='ls')
def mix(base,pen): 
    # each layer is drawn on a clear sheet, then averaged down for smooth edges
    base.alpha_composite(pen.im.reduce(Q)); return base
def wheel(p,t,side,al,ang_text=True,ext=.44,size=60):
    s=float(m.steer(t)); M,c,dz,cb=m.corner(side,s)
    up=M@np.array([0,0,1.]); n=M@np.array([1.,0,0]); 
    v=np.array([0,0,1.])-n*n[2]; v/=np.linalg.norm(v)        # steepest line in the wheel's own plane = centreline
    lo=c-v*m.R; hi=c+v*ext; o,h=proj(t,lo),proj(t,hi); g=proj(t,lo+np.array([0,0,m.R+ext]))
    p.line(o,g,WHITE,al,6,(20,15))
    A=lambda q:degrees(atan2(q[1]-o[1],q[0]-o[0]))
    if ang_text: p.wedge(o,np.linalg.norm(g-o)*.93,A(g),A(h),ORG,al)
    p.line(o,h,ORG,al,9)
    if ang_text: p.text(((g[0]+h[0])/2,min(g[1],h[1])-size*1.05),f'{abs(cb):.0f}°',size,al,WHITE,ORG)
def draw(t,im):
    NOTE=bool(os.environ.get('NOTE'))     # the 'exaggerated' note is off from version 5 on
    e=lambda t,a,b: m.ease(t-m.SHIFT,a,b); p=Pen(); m.at(t)
    # opening and front view: no lines or angles on the wheels, they would read as the camber angle
    b=float(e(t,6.3,6.8)*(1-e(t,12.2,12.7)))
    if b>0:   # steering axis: fixed line that the wheel turns around
        # both lines cross at the wheel centre (seen from the side); the vertical ends at the tyre's contact point, the axis meets the road ahead of it
        pv=m.piv('R',float(m.steer(t))); g=float(e(t,6.6,7.5)); u=m.AX/m.AX[2]; z=pv[2]; tp=.92-z; side=float(1-e(t,8.6,9.2))
        c0,lo,h,vb,v=(proj(t,q) for q in(pv,pv-u*z,pv+u*tp,pv-[0,0,z],pv+[0,0,tp]))
        if side>0:
            p.line(vb,v,WHITE,b*side,6,(20,15)); A=lambda q:degrees(atan2(q[1]-c0[1],q[0]-c0[0])); p.wedge(c0,np.linalg.norm(v-c0)*.80,A(v),A(v)+(A(h)-A(v))*g,ORG,b*side*g)
            q=(v+(h-v)*g+v)/2; p.text((q[0],min(v[1],h[1])-62),f'{m.CASTER*g:.0f}°',64,b*side,WHITE,ORG)
            p.text((W/2,235),'Caster angle',76,b*side*g,WHITE,ORG)
            p.text((W/2,347),'the steering axis leans back',46,b*side*g,f=FM)
        k=g if side>0 else 1.
        p.line(vb+(lo-vb)*k,v+(h-v)*k,ORG,b,10)
    c=float(e(t,9.2,9.8)*(1-e(t,12.2,12.7)))
    if c>0: p.text((W/2,235),'Turning around that axis',58,c,f=FB); p.text((W/2,335),'tilts the wheel',58,c,WHITE,ORG)
    x=min(1,(m.caster(t)-m.CASTER)/2)     # not in the side view: the angle there is true
    if NOTE and x>.02: p.text((W/2,1640),'Tilt exaggerated to make it easy to see',34,.9*x,f=FM)
    return mix(im,p)
def frame(D,f):
    im=Image.open(f'{D}/{m.source(f):04d}.png').convert('RGB')
    if im.size!=(W,H): im=im.resize((W,H),Image.LANCZOS)
    return draw(f/m.FPS,im.convert('RGBA')).convert('RGB')
def raw(D,f): return frame(D,f).tobytes()
if __name__=='__main__':
    D,out=sys.argv[1:3]
    if len(sys.argv)>3:
        for f in map(int,sys.argv[3:]): frame(D,f).save(f'{out}/o{f:04d}.png')
    else:
        from multiprocessing import Pool
        from functools import partial
        ff=subprocess.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(m.FPS),'-i','-','-vf','unsharp=5:5:0.5:5:5:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','16','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
        with Pool(4) as P:
            for b in P.imap(partial(raw,D),range(m.N),chunksize=4): ff.stdin.write(b)
        ff.stdin.close(); sys.exit(ff.wait())
