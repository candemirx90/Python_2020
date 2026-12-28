import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
import render
B=cv2.imread('cov/base.png')[:,:,::-1].copy();L=lambda n:np.array(Image.open(f'fx/r_{n}.png').convert('RGBA'));wd=render.lab('CRUNCH!',168,(240,72,48),15,w=1000,h=620);o=[]
def pad(a):return np.pad(a,((190,190),(100,100),(0,0)))
def shadow(fr,a,x,y,s,r):
    m=np.zeros_like(a);m[...,3]=(cv2.GaussianBlur(a[...,3],(0,0),14)*.55).astype(np.uint8);render.paste(fr,m,x+10,y+16,s,r)
def go(*ls):
    fr=B.copy()
    for n,x,y,s,r in ls:a=pad(L(n));shadow(fr,a,x,y,s,r);render.paste(fr,a,x,y,s,r)
    render.paste(fr,wd,842,1196,.56,-7);o.append(fr)
go(('dust',845,1235,1.02,-4))
go(('fire',812,1235,.95,-4))
go(('stone',846,1196,.56,-5))
go(('dust',850,1205,1.12,-4),('stone',846,1196,.47,-5))
h=Image.new('RGB',(2200,1840),(5,7,12));d=ImageDraw.Draw(h);f=ImageFont.truetype(render.F,110)
for i,a in enumerate(o):
    x,y=i%2*1120,i//2*940;h.paste(Image.fromarray(a[700:1600]),(x,y));d.ellipse((x+25,y+25,x+195,y+195),fill='#ffd34a',outline='#121016',width=8);d.text((x+110,y+112),str(i+1),font=f,fill='#16181d',anchor='mm')
h.save('cov/crunch-choice.jpg',quality=91)
