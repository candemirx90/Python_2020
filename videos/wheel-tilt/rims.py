"""Own alloy wheel designs, built from code (no outside model). Outside of the car = +x. RIM=1..6"""
import bpy,numpy as np
from math import *
def _obj(name,V,F,ma):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(map(int,f)) for f in F]); me.materials.append(ma)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=radians(38)); me.update(); return me
def revolve(name,prof,ma,n=192):
    V=[];F=[];k=len(prof)
    for i in range(n):
        a=2*pi*i/n; V+=[(x,r*cos(a),r*sin(a)) for x,r in prof]
    for i in range(n):
        for j in range(k-1): a,b=i*k,((i+1)%n)*k; F.append((a+j,a+j+1,b+j+1,b+j))
    return _obj(name,V,F,ma)
def bar(path,width,face,depth,ma,ang,n=44,crown=.0022,edge=.0035):
    """spoke along path(u)->(radius, sideways); rounded section, flat back"""
    V=[];F=[]; us=np.linspace(0,1,n); P=np.array([path(u) for u in us]); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]
    S=[(-1,-1),(-1,-.35),(-1,.0)]; q=np.linspace(0,pi/2,6); ca,sa=cos(ang),sin(ang); K=None
    for u,p,t in zip(us,P,T):
        w=width(u)/2; xf=face(p[0]); d=depth(u); e=min(edge,w*.6); sec=[(-w*.86,xf-d),(-w*.95,xf-d*.5)]
        sec+=[(-w+e-e*cos(a),xf-e+e*sin(a)) for a in q]; sec+=[(s*(w-e),xf+crown*(1-s*s)) for s in np.linspace(-1,1,9)[1:-1]]
        sec+=[(w-e+e*sin(a),xf-e+e*cos(a)) for a in q]; sec+=[(w*.95,xf-d*.5),(w*.86,xf-d)]; K=len(sec)
        for y,x in sec:
            a=p[0]-t[1]*y; b=p[1]+t[0]*y; V.append((x,a*ca-b*sa,a*sa+b*ca))
    for i in range(n-1):
        for j in range(K): a,b=i*K,(i+1)*K; F.append((a+j,a+(j+1)%K,b+(j+1)%K,b+j))
    F+=[tuple(range(K))[::-1],tuple(range((n-1)*K,n*K))]
    return _obj('spoke',V,F,ma)
def build(style,mat):
    sil=mat('alloy',(.66,.67,.69),.24,1.,Coat_Weight=.5,Coat_Roughness=.05); gra=mat('graphite',(.060,.063,.070),.30,.85,Coat_Weight=.8,Coat_Roughness=.05)
    drk=mat('barrel',(.16,.165,.175),.38,1.); cap=mat('capM',(.03,.031,.034),.25,.3,Coat_Weight=1.); stl=mat('disc',(.40,.40,.41),.36,1.); cal=mat('caliper',(.10,.105,.11),.4,.6); hole=mat('hole',(.01,.01,.01),.8)
    body={1:sil,2:sil,3:gra,4:sil,5:gra,6:sil}[style]
    out=[]; add=out.append
    # lip and barrel
    add(revolve('lip',[(.040,.206),(.052,.2085),(.0605,.2125),(.0640,.2165),(.0655,.2205),(.0685,.2235),(.0735,.2262),(.0765,.2295),(.0770,.2335),(.0752,.2372),(.0715,.2388),(.066,.2385)],sil if style!=5 else gra))
    add(revolve('barrel',[(.066,.2385),(.040,.206),(.0,.199),(-.05,.203),(-.075,.222),(-.078,.2375)],drk))
    face=lambda r:.034+.027*max(0,min(1,(r-.045)/.165))**1.5     # slightly dished
    R0,R1=.034,.2125
    lin=lambda a,b:(lambda u:a+(b-a)*u)
    fl=lambda w0,w1,f0=.010,f1=.012:(lambda u:w0+(w1-w0)*u+f0*exp(-u/.10)+f1*exp(-(1-u)/.06))
    dp=lambda u:.034-.012*u
    def ring(k,off=0): return [2*pi*i/k+off+pi/2 for i in range(k)]
    if style==1:      # five double spokes
        for a in ring(5):
            for s in(-1,1): add(bar(lambda u,s=s:(R0+(R1-R0)*u,s*(.0165+.013*u)),fl(.0185,.0165),face,dp,body,a))
    if style==2:      # ten slim spokes
        for a in ring(10): add(bar(lambda u:(R0+(R1-R0)*u,0),fl(.0185,.0150,.004,.014),face,dp,body,a))
    if style==3:      # five Y spokes, dark
        for a in ring(5):
            add(bar(lambda u:(R0+(.128-R0)*u,0),lambda u:.042-.004*u if u<.8 else (.0388-.030*((u-.8)/.2)**1.6),face,dp,body,a))
            for s in(-1,1): add(bar(lambda u,s=s:(.098+(R1-.100)*u,s*(.008+.052*u**1.15)),fl(.0190,.0150,.002,.012),lambda r:face(r)-.0016*max(0,min(1,(.150-r)/.03)),dp,body,a,crown=.0018))
    if style==4:      # five wide spokes
        for a in ring(5): add(bar(lambda u:(R0+(R1-R0)*u,0),lambda u:.050+.020*u+.016*exp(-(1-u)/.08),face,dp,body,a,crown=.0045,edge=.007))
    if style==5:      # seven double spokes, dark
        for a in ring(7):
            for s in(-1,1): add(bar(lambda u,s=s:(R0+(R1-R0)*u,s*(.0085+.019*u)),fl(.0120,.0110,.004,.010),face,dp,body,a,edge=.003))
    if style==6:      # fifteen fine spokes
        for a in ring(15): add(bar(lambda u:(R0+(R1-R0)*u,0),fl(.0125,.0095,.001,.012),face,dp,body,a,edge=.003))
    # hub, cap, bolts
    add(revolve('hub',[(-.02,.066),(.020,.067),(.0315,.0655),(.0350,.062),(.0362,.056),(.0365,.031),(.0350,.0295),(.0350,.0)],body))
    add(revolve('cap',[(.034,.0288),(.0385,.0284),(.0402,.0268),(.0412,.018),(.0415,0)],cap,96))
    for a in ring(5,pi/5):
        c,s=.0455*cos(a),.0455*sin(a)
        for nm,pr,ma in(('hole',[(.0366,.0098),(.0368,.0096),(.0368,.0)],hole),('bolt',[(.0360,.0068),(.0385,.0068),(.0395,.0058),(.0395,0)],stl)):
            me=revolve(nm,pr,ma,6 if nm=='bolt' else 40); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)+[0,c,s]; me.vertices.foreach_set('co',co.ravel()); add(me)
    # brake disc turns with the wheel
    add(revolve('disc',[(-.034,.0),(-.034,.075),(-.022,.0755),(-.022,.150),(-.0235,.1515),(-.0445,.1515),(-.046,.150),(-.046,.07)],stl))
    add(revolve('bell',[(-.022,.0805),(-.010,.079),(-.008,.076),(-.008,0)],cal))
    # caliper stays still in the rolling direction, steers with the wheel
    a=np.linspace(radians(-32),radians(32),24); V=[];F=[]
    for q in a:
        e=min(1,(1-abs(q)/radians(32))*6+.35)
        for x,r in((-.060,.100),(-.060,.158),(-.052,.166),(-.018,.166),(-.008,.158),(-.008,.100)): V.append((x,(r if r>.12 else r+.012*(1-e))*cos(q),r*sin(q)))
    for i in range(23):
        for j in range(6): F.append((i*6+j,i*6+(j+1)%6,i*6+6+(j+1)%6,i*6+6+j))
    F+=[(5,4,3,2,1,0),tuple(range(138,144))]
    return out,_obj('caliper',V,F,cal)
