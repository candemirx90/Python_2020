import sys,json,base64,subprocess,os,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright
import shoot,impact
D=json.load(open('ev.json'));e=D['ev'];caps=D['caps'];W,H=1080,1920
F='/tmp/claude-0/s/334097276221/scratchpad/tts/Poppins-Bold.ttf'
def lab(txt,sz,fill,st,out=(18,16,22),w=1080,h=None,sh=8):
    f=ImageFont.truetype(F,sz);h=h or int(sz*1.7);im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im)
    while d.textlength(txt,font=f)>w-150:sz-=3;f=ImageFont.truetype(F,sz)
    d.text((w/2,h/2+sh),txt,font=f,fill=out,anchor='mm',stroke_width=st,stroke_fill=out);d.text((w/2,h/2),txt,font=f,fill=fill,anchor='mm',stroke_width=st,stroke_fill=out)
    return np.array(im)
def paste(fr,im,cx,cy,sc=1,rot=0):
    h,w=im.shape[:2]
    pm=im.astype(np.float32);pm[...,:3]*=pm[...,3:]/255
    if sc!=1 or rot:
        M=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);pm=cv2.warpAffine(pm,M,(w,h),flags=cv2.INTER_LINEAR)
    x0,y0=int(cx-w/2),int(cy-h/2);a,b=max(0,x0),max(0,y0);c,d=min(W,x0+w),min(H,y0+h)
    if d<=b or c<=a:return
    p=pm[b-y0:d-y0,a-x0:c-x0];q=fr[b:d,a:c];q[:]=np.clip(q*(1-p[...,3:]/255)+p[...,:3],0,255).astype(np.uint8)
cache={}
def cap(t):
    if t not in cache:cache[t]=lab(t,92,(255,255,255),11)
    return cache[t]
T1=lab('THE MYSTERY',122,(255,211,74),14);T2=lab('SCRAPE',176,(240,72,48),16)
def burst():
    im=Image.new('RGBA',(1000,620),(0,0,0,0));d=ImageDraw.Draw(im)
    def star(k,o):
        p=[]
        for i in range(28):
            a=i*np.pi/14;r=1 if i%2 else .72+.05*((i*7)%5)/5;r=(1.0 if i%2==0 else .70)+.06*np.sin(i*5);p.append((500+k*430*r*np.cos(a),310+k*265*r*np.sin(a)))
        d.polygon(p,fill=o)
    star(1.05,(18,16,22));star(1.0,(255,211,74));star(.86,(255,240,190))
    b=np.array(im);tx=Image.fromarray(lab('CRUNCH!',168,(240,72,48),15,w=1000,h=620));im.alpha_composite(tx);return np.array(im)
def burst3d(): # the solid metal star (fx/star2x.png, drawn by crunch/build/fx.html) with the same word in front
    a=Image.open('fx/star2x.png').convert('RGBA');a=a.crop(a.getbbox());a=a.resize((900,int(a.height*900/a.width)),Image.LANCZOS);c=np.zeros((620,1000,4),np.uint8);im=np.array(a);y=(620-im.shape[0])//2-4;c[y:y+im.shape[0],50:950]=im
    m=np.zeros_like(c);m[...,3]=(cv2.GaussianBlur(np.roll(c[...,3],(14,8),(0,1)),(0,0),11)*.6).astype(np.uint8)
    o=Image.alpha_composite(Image.fromarray(m),Image.fromarray(c));w=Image.fromarray(lab('CRUNCH!',168,(240,72,48),15,w=1000,h=620)).rotate(-4,Image.BICUBIC).resize((955,592),Image.LANCZOS);o.alpha_composite(w,(16,14));return np.array(o)
BU=burst3d();pop=lambda u:min(1.12,.55+u*6.5) if u<.09 else 1+.12*max(0,1-(u-.09)/.08)
PH=[]
def polaroid(img,w):
    h=int(w*1.12);b=int(w*.055);im=Image.new('RGBA',(w+2*b+80,h+b+int(w*.2)+80),(0,0,0,0));d=ImageDraw.Draw(im)
    W2,H2=w+2*b,h+b+int(w*.2);d.rounded_rectangle((40,40,40+W2,40+H2),14,fill=(250,247,238,255),outline=(18,16,22,255),width=7)
    im.paste(Image.fromarray(img).resize((w,h),Image.LANCZOS),(40+b,40+b));d.rectangle((40+b,40+b,40+b+w,40+b+h),outline=(18,16,22,255),width=5);return np.array(im)
TG={}
def tag(t,c,sz=58):
    f=ImageFont.truetype(F,sz);w=int(ImageDraw.Draw(Image.new('L',(9,9))).textlength(t,font=f))+56;h=int(sz*1.5);im=Image.new('RGBA',(w+40,h+40),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle((20,20,20+w,20+h),h//2,fill=c,outline=(18,16,22),width=7);d.text((20+w/2,20+h/2),t,font=f,fill=(18,16,22) if c[1]>190 else (255,255,255),anchor='mm');return np.array(im)
A1=lab('ACKERMANN',132,(255,211,74),14);A2=lab('STEERING GEOMETRY',84,(255,255,255),12)
TC=tag('turning center',(245,201,60),50);TB=tag('front: wide',(31,143,206),54);TR_=tag('back: tight',(240,64,44),54)
SK=lab('SKRRRT!',190,(255,211,74),17);O1=lab('BACK WHEELS',104,(255,255,255),13);O2=lab("CAN'T STEER",118,(240,72,48),14)
def banner():
    im=Image.new('RGBA',(1400,700),(0,0,0,0));d=ImageDraw.Draw(im);K=(18,16,22)
    def tx(t,wd,c,y,st):
        f=ImageFont.truetype(F,300);x0,y0,x1,y1=f.getbbox(t);l=Image.new('L',(x1-x0,y1-y0),0);ImageDraw.Draw(l).text((-x0,-y0),t,font=f,fill=255)
        h=int(l.height*wd/l.width*st);l=l.resize((wd,h),Image.LANCZOS);im.paste(Image.new('RGBA',l.size,c+(255,)),(700-wd//2,y-h//2),l)
    d.rectangle((0,140,1400,560),fill=K);d.rectangle((0,152,1400,398),fill=(240,72,48));tx('ACKERMANN',1010,(255,255,255),275,1.22);tx('STEERING EXPLAINED',990,(255,211,74),478,1.12);return np.array(im)
OB=banner()
E1=lab('FRONT STEERS',122,(70,180,240),14);E2=lab('BACK FOLLOWS',122,(240,72,48),14);E3=lab('GIVE IT ROOM',122,(255,211,74),14)
WIN=[]
def load_photos(g):
    for n,f,r in(('c',0,0),('b',4.68*.94,-4.68*.34),('r',3.75*.80,-3.75*.60)):TG[n]=g.evaluate(f'proj({f},{r})')
    for k in(0,1):
        a=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'photo({k})').split(',')[1]),np.uint8),1)[:,:,::-1];h,w=a.shape[:2];ch=int(w*1.12);y0=(h-ch)//2
        PH.append(polaroid(a[y0:y0+ch].copy(),700));z=np.zeros((ch,w,3),np.uint8);A_,B_=polaroid(z,700),polaroid(z+255,700);WIN.append((np.abs(A_[...,:3].astype(int)-B_[...,:3]).max(2)/255).astype(np.float32))
ez=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
FL=.3
def photo_at(fr,k,t,a,b,x,y,rot,sc=1,blink=False):
    if not a<=t<b:return
    im=PH[k]
    if blink and t<a+FL: # the camera flash lights up only the picture inside the frame
        q=(1-(t-a)/FL)**1.5;m=WIN[k][...,None]*q;im=im.astype(np.float32);im[...,:3]=im[...,:3]*(1-m)+255*m
    i=ez((t-a)/.22);o=ez((t-b+.22)/.22);paste(fr,im,x+(1200*o),y+90*(1-i),sc*(.82+.18*i if blink else 1.25-.25*i),rot-6*(1-i))
def deco(fr,t):
    if PH:
        sn,cl,so=e['snap']+.8,e['clue']+1.0,e['solve']
        photo_at(fr,0,t,sn,e['why']+.35,540,760,-4,blink=True)
        photo_at(fr,1,t,cl,e['front']-.05,540,760,4,blink=True)
        photo_at(fr,1,t,so+.05,e['fix']-.05,355,650,-6,.74);photo_at(fr,0,t,so+.75,e['fix']-.05,725,900,5,.74)
    if TG and e['meet']<=t<e['cut']:
        u=lambda a:pop(t-a) if t-a<.4 else 1
        if t>e['meet']+1.25:paste(fr,TC,min(TG['c'][0],1080-TC.shape[1]/2+10),TG['c'][1]+95,u(e['meet']+1.25))
        if t>e['ack']:paste(fr,A1,540,215,u(e['ack']),2);paste(fr,A2,540,345,u(e['ack']+.12) if t>e['ack']+.12 else .01,2)
        if t>e['closer']+1.2:paste(fr,TR_,TG['r'][0]+150,TG['r'][1]+75,u(e['closer']+1.2))
        if t>e['closer']+2.2:paste(fr,TB,TG['b'][0]+60,TG['b'][1]-75,u(e['closer']+2.2))
    if e['ZOOM']+1.05<=t<e['ZOOM']+2.95:
        k=t-e['ZOOM']-1.05;paste(fr,SK,540,300,pop(k) if k<.4 else 1,4+1.5*np.sin(k*40)*max(0,1-k))
    if t<e['walk']-.05:
        paste(fr,OB,540,335,1,3)
    if t>=e['take']+.9:
        for im,k,y in((E1,e['take']+.9,190),(E2,e['take2'],330),(E3,e['take3'],470)):
            if t>k+.02:paste(fr,im,540,y,pop(t-k) if t-k<.4 else 1,2)
    if e['walk']-.05<=t<7.42:
        out=max(0,(t-7.2)/.2);dy=-out*out*600
        paste(fr,T1,540,330+dy,1,3);paste(fr,T2,540,480+dy,pop(max(0,t-e['walk']-.12)) if t<e['walk']+.4 else 1,3)
    h=t-e['HIT']
    if 0<=h<.95:paste(fr,BU,540,470,pop(h),-6+2*np.sin(h*30)*max(0,1-h*2))
    for a,b,w in caps:
        if a<=t<b:paste(fr,cap(w),540,1290 if t>=e['take']-.05 else 1470,.86+.14*min(1,(t-a)/.07));break
    return fr
SPT=[]
def crash(fr,g,t): # the crash effect of the opening shot; it follows the point where the car meets the post
    if t>=e['open2']-.08:return
    if not SPT:g.evaluate('frame(0)');SPT.append(g.evaluate('pick(486,1168)'));print('contact',SPT);g.evaluate(f'frame({t})')
    x,y=g.evaluate('where()');k=1 if t<1.75 else max(0,1-(t-1.75)/.5);a=fr.copy();impact.impact(a,t,(x+14,y))
    fr[:]=(fr*(1-k)+a*k).astype(np.uint8)
    if t<1.45:
        u=max(0,(t-1.3)/.15);paste(fr,BU,824,1198,.53*(1+.05*np.exp(-t*5)*np.sin(t*38))*(1-.98*u),-3+1.5*np.exp(-t*4)*np.sin(t*30))
if __name__=='__main__':
    f0,f1,name,ss,port=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),8123
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -threads 1 -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_{name}.mp4'.split(),stdin=subprocess.PIPE)
    with sync_playwright() as pw:
        b,g=shoot.open_(pw,ss);load_photos(g)
        for i in range(f0,f1):
            t=i/30;j=base64.b64decode(g.evaluate(f'frame({t})').split(',')[1]);fr=cv2.imdecode(np.frombuffer(j,np.uint8),1)
            if fr.shape[0]!=H:fr=cv2.resize(fr,(W,H),interpolation=cv2.INTER_AREA)
            fr=fr[:,:,::-1].copy();crash(fr,g,t);fr=deco(fr,t);p.stdin.write(fr.tobytes())
            if name=='test':cv2.imwrite(f'q{i}.jpg',fr[:,:,::-1])
        b.close()
    p.stdin.close()
    if p.wait()==0:os.rename(f'tmp_{name}.mp4',f'{name}.mp4')
