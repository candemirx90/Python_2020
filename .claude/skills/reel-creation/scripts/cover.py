"""Cover: tilted red and black band at the top, a big question at the bottom, optional red ring.
python cover.py FRAME.png OUT.png "CASTER ANGLE" "EXPLAINED" "IS THIS WHEEL" "BROKEN?" [--ring CX CY RX RY] [--q Y]
FRAME.png is 1080x1920. --q = height of the question's first line (default 1462). layer() can also be laid over film frames. Needs Pillow."""
import argparse,os
from PIL import Image,ImageDraw,ImageFont
W,H,Q=1080,1920,2; INK,RED,YEL,WHITE=(16,14,26),(240,64,44),(255,211,74),(255,255,255)
font=lambda n:ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../fonts/Poppins-Bold.ttf'),int(n))
def fit(d,tx,w,most): return font(min(most*Q,100*Q*w*Q/d.textlength(tx,font=font(100*Q))))
def layer(top,sub,q1='',q2='',ring=None,qy=1462):
    im=Image.new('RGBA',(W*Q,H*Q)); d=ImageDraw.Draw(im); X=1300
    if ring:
        cx,cy,rx,ry=ring
        for g,c,w in((12,INK,24),(7,RED,14)): d.ellipse([(cx-rx-g)*Q,(cy-ry-g)*Q,(cx+rx+g)*Q,(cy+ry+g)*Q],outline=c+(255,),width=w*Q)
    b=Image.new('RGBA',(X*Q,460*Q)); e=ImageDraw.Draw(b); e.rectangle([0,20*Q,X*Q,440*Q],fill=INK+(255,)); e.rectangle([0,32*Q,X*Q,268*Q],fill=RED+(255,))
    e.text((X*Q/2,152*Q),top,font=fit(e,top,980,190),fill=WHITE+(255,),anchor='mm'); e.text((X*Q/2,353*Q),sub,font=fit(e,sub,980,109),fill=YEL+(255,),anchor='mm')
    b=b.rotate(3,Image.BICUBIC,expand=True); im.alpha_composite(b.crop(((b.width-W*Q)//2,0,(b.width+W*Q)//2,b.height)),(0,int(342*Q-b.height/2)))
    for tx,y,n,c,s in((q1,qy,96,WHITE,13),(q2,qy+140,176,RED,16)):
        if not tx: continue
        f=fit(d,tx,960,n)
        for dy,col in((7,INK),(0,c)): d.text((W*Q/2,(y+dy)*Q),tx,font=f,fill=col+(255,),anchor='mm',stroke_width=s*Q,stroke_fill=INK+(255,))
        d.text((W*Q/2,y*Q),tx,font=f,fill=c+(255,),anchor='mm')
    return im.reduce(Q)
if __name__=='__main__':
    a=argparse.ArgumentParser(); [a.add_argument(k) for k in('frame','out','top','sub')]; a.add_argument('q1',nargs='?',default=''); a.add_argument('q2',nargs='?',default=''); a.add_argument('--ring',nargs=4,type=float); a.add_argument('--q',type=int,default=1462); a=a.parse_args()
    f=Image.open(a.frame).convert('RGBA'); assert f.size==(W,H),f'frame must be {W}x{H}'; f.alpha_composite(layer(a.top,a.sub,a.q1,a.q2,a.ring,a.q)); f.convert('RGB').save(a.out)
