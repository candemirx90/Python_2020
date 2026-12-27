# turns the man's shorts into long trousers: the shorts' own cloth is extended to the shoes
import json,numpy as np
from PIL import Image,ImageFilter
from collections import defaultdict
m=json.load(open('legs.json'))[0];a=np.array(m['a']);SI=np.array(m['si']).reshape(-1,4);SW=np.array(m['sw']).reshape(-1,4)
body=np.zeros(len(a),bool)
for g in m['groups']:
    if g['materialIndex']==0:body[g['start']:g['start']+g['count']]=1
u,v=a[:,3],1-a[:,4];side=np.where(u<.31,-1,np.where(u>.69,1,0));sh=body&(side!=0)&(v<.2485);lg=body&(side!=0)&(v>=.2485)&(v<.435)
nb=len(m['bones']);nm=m['bones'];fix=np.arange(nb)
for i,n in enumerate(nm):
    for s in'LR':
        if n.startswith(f'Bip01_{s}_Foot')or n.startswith(f'Bip01_{s}_Toe'):fix[i]=nm.index(f'Bip01_{s}_Calf')
W=np.zeros((len(a),nb))
for k in range(4):np.add.at(W,(np.arange(len(a)),fix[SI[:,k]]),SW[:,k])
W/=np.maximum(W.sum(1,keepdims=True),1e-6)
idx=np.where(sh)[0].reshape(-1,3);sd=side[idx[:,0]];P=np.concatenate([a[:,:3],u[:,None],v[:,None],W],1)[idx]
for _ in range(3):
    A,B,C=P[:,0],P[:,1],P[:,2];ab,bc,ca=(A+B)/2,(B+C)/2,(C+A)/2
    P=np.concatenate([np.stack(t,1)for t in((A,ab,ca),(ab,B,bc),(ca,bc,C),(ab,bc,ca))]);sd=np.tile(sd,4)
S=np.repeat(sd,3);P=P.reshape(-1,P.shape[-1]);x,y,z,U,V=P[:,:5].T;w0=P[:,5:]
V0,V1,YH=.134,.234,5.6;s=np.clip((V-V0)/(V1-V0),0,1);w=s**1.25;inner=np.clip(V-V1,0,1)
yo=y;y2=y*(1-w)+YH*w;hm=inner>0;y2=np.where(hm,YH+inner*150,y2)
Y=[2,6,16,22,28,34,40,46,53,75];cx=np.interp(y2,Y,[12,12,11.5,11.2,10.8,10.9,11.1,10.6,10.4,10.2]);cz=np.interp(y2,Y,[-.6,-.8,-2,-1.8,-1.2,-.2,.8,1.4,1.5,1.5])
sx=np.interp(yo,[45,72],[10.4,10.2]);sz=np.interp(yo,[45,72],[.8,1.5])
sc=np.interp(s,[0,.35,.7,1],[1,.95,.91,.93])*np.where(hm,.95,1)
ox=(x*S-sx)*sc;oz=(z-sz)*sc;th=np.arctan2(oz,ox)
amp=.55*np.exp(-((y2-15)/9)**2)*(s>.3)+.35*np.exp(-((y2-46)/6)**2)*np.clip(s*3,0,1);r=np.hypot(ox,oz)
k=1+amp*np.sin(y2*.95+1.3*np.sin(th)+.8*np.cos(2*th)+S)/np.maximum(r,3)
nx=(sx+(cx-sx)*w+ox*k)*S;nz=sz+(cz-sz)*w+oz*k
Q=np.stack([nx,y2,nz],1)
# skin weights: follow the real leg at the new height
src=(lg)|(sh&(a[:,1]>54)&(v<.2));sp,si2,sw2=a[src][:,:3],side[src],W[src]
key,inv=np.unique(np.round(np.c_[Q,S],2),axis=0,return_inverse=True);inv=inv.ravel()
KW=np.zeros((len(key),nb))
for sgn in(-1,1):
    t=np.where(key[:,3]==sgn)[0];o=si2==sgn;p=sp[o];ww=sw2[o]
    for c in np.array_split(t,20):
        d=((key[c,None,:3]-p[None])**2*np.array([.35,1,.35])).sum(2);g=np.exp(-(d-d.min(1,keepdims=True))/(2*3.2**2));KW[c]=g@ww/g.sum(1,keepdims=True)
b=np.clip(s/.3,0,1);b=(b*b*(3-2*b))[:,None];NW=w0*(1-b)+KW[inv]*b
top=np.argsort(-NW,1)[:,:4];tw=np.take_along_axis(NW,top,1);tw/=tw.sum(1,keepdims=True)
# smooth normals (the shorts' own near the waist)
f=np.cross(Q[1::3]-Q[0::3],Q[2::3]-Q[0::3]);k2,i2=np.unique(np.round(Q,2),axis=0,return_inverse=True);i2=i2.ravel();N=np.zeros((len(k2),3));np.add.at(N,i2,np.repeat(f,3,0));N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9);N=N[i2]
yb=(72-27*s)*(1-w)+YH*w;T=np.where(V<=V0,V,V0+(72-yb)/255)+inner;TE=V0+(72-YH)/255;H=430/1024
uu=np.where(S<0,U/.62,(U-.69)/.62+.5);vv=1-T/H
M=np.array(m['mw']).reshape(4,4).T;IM=np.linalg.inv(M);G=np.c_[Q,np.ones(len(Q))]@IM.T;GN=N@M[:3,:3];GN/=np.linalg.norm(GN,axis=1,keepdims=True)
np.concatenate([G[:,:3],GN,np.c_[uu,vv],top,tw],1).astype('<f4').tofile('trousers.bin');print(len(Q)//3,'triangles',Q.min(0),Q.max(0),'hem row',TE*1024)
# cloth: the shorts' picture, continued down the leg
def build(name,normal):
    im=np.asarray(Image.open('m/01/'+name).convert('RGB').resize((1024,1024))).astype(float);o=np.zeros((430,634,3));e=round(TE*1024)
    LR=(im[:430,:317],im[:430,707:1024]);u0=((9,277),(1024*.73-707,1024*.9925-707))
    for q in(0,1):
        me,ot=LR[q],LR[1-q];X=np.arange(317)
        def strip(srcim,qs,flip):
            t=(X-u0[q][0])/(u0[q][1]-u0[q][0]);t=1-t if flip else t;xs=np.clip(u0[qs][0]+(t%1)*(u0[qs][1]-u0[qs][0]),0,316);j=np.floor(xs).astype(int);fr=(xs-j)[None,:,None];r=srcim[:,j]*(1-fr)+srcim[:,np.minimum(j+1,316)]*fr
            if normal and flip:r=r.copy();r[...,0]=255-r[...,0]
            return r
        a2,a3=strip(ot,1-q,0),strip(me,q,1);out=me.copy()
        def put(sr,r0,st,d0,n,fd):
            for i in range(n):
                d=d0+i
                if d>=430:break
                p=r0+i/st;p0=int(p);h=p-p0;row=sr[p0]*(1-h)+sr[p0+1]*h;c=min(1,(i+1)/fd);out[d]=out[d]*(1-c)+row*c
        out[205:]=out[204]
        put(a2,126,1.4,183,112,24);put(a3,126,1.4,272,112,24);put(a2,150,1.3,360,70,22);put(me,222,1,e-18,28,5);out[e+9:]=out[e+8]
        o[:,q*317:(q+1)*317]=out
    r=Image.fromarray(o.clip(0,255).astype('uint8')).resize((1902,1290),Image.LANCZOS)
    if not normal:
        A=np.asarray(r).astype(float);rg=np.random.default_rng(3);yy,xx=np.mgrid[:1290,:1902];we=(np.sin((xx+yy)*1.55)*2.2+rg.normal(0,3.2,yy.shape))[...,None];r=Image.fromarray((A+we).clip(0,255).astype('uint8'))
    r.save('trousers_'+('normal' if normal else 'color')+'.jpg',quality=92)
build('body_color.jpg',0);build('body_normal.jpg',1)
