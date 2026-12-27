import cairocffi as C, numpy as np, cv2, subprocess, sys, os
from math import *
W,H,FPS=1080,1920,30
L,TR,R=2.8,1.5,4.5; HW=.9; FO,RO=.75,.85; BR=.1
NAVY=(.09,.14,.27);CREAM=(.965,.94,.885);FR=(.05,.62,.80);RE=(.96,.29,.16);YEL=(.98,.80,.25)
S=113.7
X=lambda x:(x+2.9)*S
Y=lambda y:640+(7.6-y)*S
def path(shift):
    ds=.005;x,y,h=0.,-7.,0.;out=[];dm=atan(L/R);d=0
    while x<11:
        if y>=shift-.6 and h<radians(76): d=min(dm,d+dm*ds/1.2)
        elif h>=radians(76): d=max(0,d-dm*ds/1.2)
        out.append((x,y,h,d)); x+=sin(h)*ds;y+=cos(h)*ds;h+=tan(d)/L*ds
    return np.array(out)
def loc(p,f,r): # forward, right offsets
    x,y,h=p[:3];return x+sin(h)*f+cos(h)*r, y+cos(h)*f-sin(h)*r
P1=path(0);P2=path(.75)
ic=int(np.argmax(P1[:,2]>=radians(48)));PC=P1[ic]
BOL=loc(PC,.4,HW+BR); CEN=loc(PC,0,R)
RI=R-TR/2;FI=hypot(RI,L)
def clear(P,upto):
    m=9
    for p in P[:upto:10]:
        dx,dy=BOL[0]-p[0],BOL[1]-p[1];h=p[2]
        f=dx*sin(h)+dy*cos(h);r=dx*cos(h)-dy*sin(h)
        m=min(m,hypot(max(-RO-f,0,f-L-FO),max(abs(r)-HW,0))-BR)
    return m
if __name__=='__main__' and sys.argv[1]=='check':
    print('bollard',BOL,'centre',CEN,'inner rear',RI,'inner front',FI,'gap',FI-RI,'steer',degrees(PC[3]))
    print('clear before contact',clear(P1,ic-20),'at',clear(P1,ic+1),'late turn',clear(P2,len(P2)))
    print('max y front-left',max(loc(p,L+FO,-HW)[1] for p in P2[::10]))
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def text(c,s,x,y,sz,col=NAVY,a=1,al='l',bold=True):
    c.select_font_face('Inter Display',0,1 if bold else 0);c.set_font_size(sz)
    w=c.text_extents(s)[4]
    if al=='c':x-=w/2
    c.set_source_rgba(*col,a);c.move_to(x,y);c.show_text(s);return w
def pill(c,s,x,y,sz,bg,fg=(1,1,1),a=1):
    c.select_font_face('Inter Display',0,1);c.set_font_size(sz);w=c.text_extents(s)[4]
    rr(c,x-w/2-26,y-sz*.95,w+52,sz*1.55,sz*.5);c.set_source_rgba(*bg,a);c.fill();text(c,s,x,y+sz*.18,sz,fg,a,'c')
ez=lambda t:0 if t<=0 else 1 if t>=1 else t*t*(3-2*t)
def surf():
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);return s,C.Context(s)
def street():
    s,c=surf();c.set_source_rgb(*CREAM);c.paint()
    c.set_source_rgb(.27,.30,.34)
    c.rectangle(X(-1.7),Y(7.6),W,H);c.fill()
    # building block bottom-right: pavement then shop
    bx,by=BOL[0]-.28,BOL[1]+.28
    def block(o,r,col):
        c.set_source_rgb(*col);c.move_to(X(bx+o),H+9);c.line_to(X(bx+o),Y(by-o)+r)
        c.arc(X(bx+o)+r,Y(by-o)+r,r,pi,1.5*pi);c.line_to(W+9,Y(by-o));c.line_to(W+9,H+9);c.close_path();c.fill()
    block(-.09,95,(.62,.62,.60));block(0,86,(.80,.78,.73))
    block(.75,40,(.40,.52,.75))
    x0=X(bx+.75);y0=Y(by-.75)
    c.save();c.rectangle(x0+34,y0-12,W,62);c.clip()
    for i in range(20):
        c.set_source_rgb(*(NAVY if i%2 else CREAM));c.rectangle(x0+34+i*36,y0-12,36,62);c.fill()
    c.restore()
    c.set_line_width(5);c.set_source_rgb(*YEL)
    for o in(.14,.26):
        c.move_to(X(-1.7+o),H);c.line_to(X(-1.7+o),Y(7.6-o));c.line_to(W,Y(7.6-o));c.stroke()
    c.set_source_rgb(.62,.62,.60);c.set_line_width(10);c.move_to(X(-1.7)-5,H);c.line_to(X(-1.7)-5,Y(7.6)-5);c.line_to(W,Y(7.6)-5);c.stroke()
    return s
def bollard(c,hit=0):
    x,y=X(BOL[0]),Y(BOL[1])
    if hit>0:
        c.set_source_rgba(*RE,.9*(1-hit));c.set_line_width(9);c.arc(x,y,20+110*hit,0,2*pi);c.stroke()
    c.set_source_rgb(.06,.06,.08);c.arc(x,y,BR*S+3,0,2*pi);c.fill();c.set_source_rgb(*YEL);c.set_line_width(4);c.arc(x,y,BR*S-2,0,2*pi);c.stroke()
def van(c,p,a=1,scrape=False):
    x,y,h,d=p;c.save();c.translate(X(x),Y(y));c.rotate(h);c.scale(S,S)
    c.set_source_rgba(0,0,0,.25*a);rr(c,-HW+.07,-L-FO+.09,2*HW,L+FO+RO,.28);c.fill()
    c.set_source_rgba(.97,.97,.98,a);rr(c,-HW,-L-FO,2*HW,L+FO+RO,.28);c.fill()
    c.set_source_rgba(.80,.82,.85,a);c.set_line_width(.03);rr(c,-.72,-1.75,1.44,2.4,.1);c.stroke()
    c.set_source_rgba(.17,.23,.32,a);c.move_to(-.74,-2.75);c.curve_to(-.4,-2.98,.4,-2.98,.74,-2.75);c.line_to(.62,-2.15);c.line_to(-.62,-2.15);c.close_path();c.fill()
    c.set_source_rgba(*YEL,a)
    for q in(-.72,.47):rr(c,q,-L-FO+.05,.25,.1,.04);c.fill()
    for f,r in((L,-1),(L,1),(0,-1),(0,1)):
        c.save();c.translate(r*TR/2,-f)
        if f and d: c.rotate(atan(L/(L/tan(d)-r*TR/2)))
        col=(FR if f else RE) if r>0 else (.12,.13,.15)
        c.set_source_rgba(*col,a);rr(c,-.11,-.32,.22,.64,.07);c.fill();c.restore()
    if scrape:
        c.set_source_rgba(*RE,a);c.set_line_width(.09);c.move_to(HW-.03,-.95);c.line_to(HW-.03,.1);c.stroke()
    c.restore()
def track(c,P,n,f,col,a=1,dash=False):
    q=P[:max(n,2):12];pts=[loc(p,f,TR/2) for p in q]
    c.set_source_rgba(*col,a);c.set_line_width(11);c.set_line_cap(1);c.set_line_join(1)
    c.set_dash([4,24] if dash else [])
    c.move_to(X(pts[0][0]),Y(pts[0][1]))
    for u,v in pts[1:]:c.line_to(X(u),Y(v))
    c.stroke();c.set_dash([])
def head(c,l1,l2,t,sub=None,col2=NAVY):
    a=ez(t/.3);o=30*(1-a)
    text(c,l1,80,345+o,76,NAVY,a);text(c,l2,80,435+o,76,col2,a)
    if sub:text(c,sub,80,510+o,38,(.3,.34,.42),a,bold=False)
UP='/mnt/user-data/uploads/'
def photo(c,img,cx,cy,w,dx,dy,dw,dh):
    h=w*dh/dw;M=np.float32([[dw/w,0,-(cx-w/2)*dw/w],[0,dw/w,-(cy-h/2)*dw/w]])
    o=cv2.warpAffine(img,M,(dw,dh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    b=np.dstack([o,np.full(o.shape[:2],255,np.uint8)]).copy()
    s=C.ImageSurface.create_for_data(bytearray(b.tobytes()),C.FORMAT_RGB24,dw,dh);c.set_source_surface(s,dx,dy);c.paint()
def loadimg(n):
    from PIL import Image,ImageOps,ImageCms;import io
    i=ImageOps.exif_transpose(Image.open(UP+n));p=i.info.get('icc_profile');i=i.convert('RGB')
    if p:i=ImageCms.profileToProfile(i,ImageCms.ImageCmsProfile(io.BytesIO(p)),ImageCms.createProfile('sRGB'))
    return cv2.cvtColor(np.array(i),cv2.COLOR_RGB2BGR)
def s1(c,t):
    c.set_source_rgb(*CREAM);c.paint()
    text(c,'Why do vans',80,400,108);text(c,'get scraped',80,520,108);text(c,'right here?',80,640,108,RE)
    k=ez(t/4);w=930-70*k;cx,cy=600+5*k,365
    photo(c,IM1,cx,cy,w,0,740,1080,780)
    z=1080/w;px=(620-(cx-w/2))*z;py=740+390+(385-cy)*z
    a=ez((t-.7)/.7)
    if a>0:
        c.save();c.translate(px,py);c.scale(1,.42);c.set_line_width(11);c.new_sub_path();c.arc(0,0,400*z/1.2,-2.4,-2.4+2*pi*a);c.restore()
        c.set_line_width(11);c.set_source_rgb(*RE);c.stroke()
def s2(c,t):
    k=ez(t/3.5);w=741-90*k;photo(c,IM2,800-10*k,1181+30*k,w,0,0,W,H)
    g=C.LinearGradient(0,0,0,820);g.add_color_stop_rgba(0,*NAVY,.95);g.add_color_stop_rgba(.62,*NAVY,.82);g.add_color_stop_rgba(1,*NAVY,0);c.set_source(g);c.rectangle(0,0,W,820);c.fill()
    a=ez(t/.3);text(c,'Tight corner.',80,370,92,(1,1,1),a);a=ez((t-.8)/.3);text(c,'Bollards on',80,475,92,YEL,a);text(c,'the inside.',80,580,92,YEL,a)
def idx(P,s0,s1,u): return int(s0+(s1-s0)*u)
def s3(c,t):
    c.set_source_surface(BG);c.paint()
    T=4.6;u=min(t/T,1);u=1-(1-u)**1.35;n=idx(P1,150,ic,u)
    track(c,P1,n,L,FR);track(c,P1,n,0,RE)
    hit=t>=T
    van(c,P1[n],1,hit);bollard(c,min((t-T)/.6,1) if hit else 0)
    if not hit: head(c,'Watch the two','inside wheels',t,'Blue = front   Red = rear')
    else: head(c,'Front clears.','Rear hits.',t-T+.1,'Same van, same turn',RE)
def arrowlabel(c,s,x,y,col,a):pill(c,s,x,y,40,col,a=a)
def s4(c,t):
    c.set_source_surface(BG);c.paint();c.set_source_rgba(*NAVY,.30*ez(t/.4));c.rectangle(X(-1.7)-10,Y(7.6)-10,W,H);c.fill()
    track(c,P1,ic,L,FR,.35);track(c,P1,ic,0,RE,.35);van(c,PC,.92);bollard(c)
    cx,cy=X(CEN[0]),Y(CEN[1]);a=ez((t-.4)/.9)
    rw,fw=loc(PC,0,TR/2),loc(PC,L,TR/2);c.set_line_cap(1)
    for p,col in((rw,RE),(fw,FR)):
        x,y=X(p[0]),Y(p[1]);c.set_source_rgb(1,1,1);c.set_line_width(14);c.move_to(x,y);c.line_to(x+(cx-x)*a,y+(cy-y)*a);c.stroke()
        c.set_source_rgb(*col);c.set_line_width(8);c.move_to(x,y);c.line_to(x+(cx-x)*a,y+(cy-y)*a);c.stroke()
    b=ez((t-1.3)/.3)
    if b>0:
        c.set_source_rgba(1,1,1,b);c.arc(cx,cy,17,0,2*pi);c.fill();c.set_source_rgba(*NAVY,b);c.arc(cx,cy,9,0,2*pi);c.fill()
        pill(c,'turn centre',cx-20,cy+75,38,NAVY,a=b)
    e=ez((t-3)/.9)
    if e>0:
        for r,p,col in((RI,rw,RE),(FI,fw,FR)):
            t0=atan2(Y(p[1])-cy,X(p[0])-cx);c.set_line_width(9);c.set_source_rgb(*col)
            c.new_sub_path();c.arc(cx,cy,r*S,t0-.75*e,t0+.55*e);c.set_dash([20,20]);c.stroke();c.set_dash([])
        g=ez((t-3.5)/.3)
        for p,s,col,q in((rw,'3.75 m',RE,.50),(fw,'4.68 m',FR,.42)):
            pill(c,s,X(p[0])+(cx-X(p[0]))*q,Y(p[1])+(cy-Y(p[1]))*q,42,col,a=g)
    if t<3: head(c,"Rear wheels","can't steer",t,'So both axles circle a point in line with the rear axle')
    else:
        head(c,'The rear runs','0.93 m tighter',t-3,'Example van: 2.8 m wheelbase, 1.5 m track',RE)
def s5(c,t):
    c.set_source_surface(BG);c.paint()
    track(c,P1,ic,0,RE,.55,True)
    T=4.8;u=min(t/T,1);e2=int(np.argmax(P2[:,0]>=2.9));n=idx(P2,150,e2,u)
    track(c,P2,n,L,FR);track(c,P2,n,0,RE);van(c,P2[n]);bollard(c)
    if t<4.4: head(c,'The fix: drive','deeper, then turn',t,'Dotted = the path that hit')
    else: head(c,'At low speed, the','rear cuts the corner',t-4.4,'Leave it room.',RE)
SC=[(s1,3.6),(s2,3.2),(s3,6.6),(s4,7.4),(s5,7.0)]
def frame(i,t):
    s,c=surf();SC[i][0](c,t);s.flush()
    return cv2.cvtColor(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
if __name__=='__main__':
    IM1=loadimg('b6665080-image.jpg');IM2=loadimg('15db472b-image.jpg');BG=street()
    if sys.argv[1]=='check':
        T=[(0,2.5),(1,2),(2,2.6),(2,5),(3,2),(3,5.5),(4,2.8),(4,6)]
        fs=[cv2.resize(frame(*x),(540,960),interpolation=cv2.INTER_AREA) for x in T]
        cv2.imwrite('check.jpg',cv2.cvtColor(np.vstack([np.hstack(fs[:4]),np.hstack(fs[4:])]),cv2.COLOR_RGB2BGR))
    else:
        i=int(sys.argv[1]);p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 t{i}.mp4'.split(),stdin=subprocess.PIPE)
        for k in range(round(SC[i][1]*30)):p.stdin.write(frame(i,k/30).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename(f't{i}.mp4',f's{i}.mp4')
        else: sys.exit(1)
