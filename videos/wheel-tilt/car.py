"""An invented, unbranded saloon built from formulas. Not traced from any real car. Front = -y, up = z, metres."""
import bpy,numpy as np
from math import *
FW,RW,ZW,RA=-.99,1.72,.325,.388            # wheel centres (y), height, arch radius
c01=lambda x:np.clip(x,0,1)
def ss(x,a,b): t=c01((x-a)/(b-a)); return t*t*(3-2*t)
def smax(a,b,r): return np.minimum(np.maximum(a+r,b+r),0)+np.hypot(np.maximum(a+r,0),np.maximum(b+r,0))-r
def pl(x,X,Y):                                # smooth curve through points
    from numpy import interp
    X=np.array(X,float); Y=np.array(Y,float); m=np.gradient(Y,X); i=np.clip(np.searchsorted(X,x)-1,0,len(X)-2); h=X[i+1]-X[i]; t=c01((x-X[i])/h)
    r=(2*t**3-3*t**2+1)*Y[i]+(t**3-2*t**2+t)*h*m[i]+(-2*t**3+3*t**2)*Y[i+1]+(t**3-t**2)*h*m[i+1]
    return r
def top(y): return pl(y,[-1.95,-1.75,-1.40,-1.0,-.55,-.1,.6,1.4,2.1,2.5,2.75],[.66,.715,.800,.868,.925,.945,.955,.970,.985,.975,.955])
def side(y,z):
    w=pl(y,[-1.95,-1.6,-1.2,-.8,0,1,1.8,2.3,2.75],[.835,.880,.908,.914,.908,.912,.914,.890,.830])
    sh=.735+.030*(y+1)/2.7                    # shoulder line, rising to the back
    w=w-.115*np.maximum(z-sh,0)/.10*ss(z,sh-.01,sh+.10)-.022*ss(z,sh-.16,sh-.03)*(1-ss(z,sh-.03,sh+.004))
    w=w-.05*(np.maximum(.40-z,0)/.2)**2
    w=w-.014*np.exp(-((z-.42-.03*(y+.4))/.055)**2)*ss(y,-.62,-.35)*(1-ss(y,1.0,1.35))   # light hollow in the doors
    for c in(FW,RW):
        d=np.hypot(y-c,z-ZW); w=w+.016*np.exp(-((d-RA)/.075)**2)*ss(z,.2,.4)
    return w
def front(x,z):
    a=abs(x)
    return -1.865+.30*(a/.9)**3.2+.55*np.maximum(z-.52,0)**1.6+.22*np.maximum(.42-z,0)**1.3
def back(x,z):
    a=abs(x); return 2.63-.22*(a/.9)**3.2-.25*np.maximum(z-.80,0)-.25*np.maximum(.45-z,0)
def Flow(x,y,z):
    a=abs(x); f=a-side(y,z)
    h=top(y)-.055*(a/.8)**2.4+.010*np.exp(-((a-(.40+.10*(y+1.8)))/.05)**2)*(1-ss(y,-.75,-.5))      # bonnet with two soft ridges
    f=smax(f,(z-h)*.95,.055); f=smax(f,front(x,z)-y,.075); f=smax(f,y-back(x,z),.07)
    return smax(f,.185-z,.03)
def Fcab(x,y,z):
    a=abs(x); f=(a-(.765-.42*(z-.93)-.10*np.maximum(z-1.25,0)-.05*((y-.75)/1.3)**2))*.92
    f=smax(f,z-(1.425-.035*((y-.85)/.8)**2-.05*(a/.6)**2.5),.085)
    n1=hypot(.485,.86); f=smax(f,(-(y+.62)*.485+(z-.915)*.86+.09*a*a*.5)/n1,.045)         # windscreen
    f=smax(f,((y-2.20)*.43+(z-.97)*.80+.05*a*a)/hypot(.43,.80),.06)                        # rear window
    return f
def shell(F,ax,y0,y1,nc,nm,nb,na,a0=0,a1=2*pi,rmax=1.6):
    """shoot rays from a line inside the body to its surface: an even, clean mesh"""
    P0=[];D=[]
    th=np.linspace(a0,a1,na)
    rows=[(y0,-cos(q)) for q in np.linspace(.0008,pi/2,nc,endpoint=False)]+[(y,0) for y in np.linspace(y0,y1,nm)]+[(y1,sin(q)) for q in np.linspace(0,pi/2-.0008,nb+1)[1:]]
    Y=np.array([r[0] for r in rows])[:,None]*np.ones(na); dy=np.array([r[1] for r in rows])[:,None]*np.ones(na); k=np.sqrt(1-dy**2)
    dx,dz=k*np.sin(th),k*np.cos(th); lo=np.zeros_like(Y); hi=np.full_like(Y,rmax)
    for _ in range(26):
        m=(lo+hi)/2; f=F(dx*m,Y+dy*m,ax+dz*m); lo=np.where(f<0,m,lo); hi=np.where(f<0,hi,m)
    m=(lo+hi)/2; return dx*m,Y+dy*m,ax+dz*m
def grid(name,X,Y,Z,ma,attrs={},keep=None):
    n,k=X.shape; V=np.stack([X,Y,Z],-1).reshape(-1,3); i=np.arange(n-1)[:,None]; j=np.arange(k-1)[None,:]
    Q=np.stack([i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j],-1).reshape(-1,4)
    if keep is not None:
        Q=Q[keep.ravel()[Q].any(1)]; u,iv=np.unique(Q,return_inverse=True); V=V[u]; Q=iv.reshape(-1,4); attrs={a:np.asarray(v).ravel()[u] for a,v in attrs.items()}
    me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(Q.size); me.loops.foreach_set('vertex_index',Q.ravel())
    me.polygons.add(len(Q)); me.polygons.foreach_set('loop_start',np.arange(0,Q.size,4)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(Q),bool)); me.materials.append(ma)
    for a,v in attrs.items(): me.attributes.new(a,'FLOAT','POINT').data.foreach_set('value',np.asarray(v,'f4').ravel())
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def poly(px,py,P,r=.02):
    """signed distance to a convex polygon with rounded corners (negative inside); points counter-clockwise"""
    f=None; n=len(P)
    for (ax,ay),(bx,by) in zip(P,P[1:]+P[:1]):
        L=hypot(bx-ax,by-ay); d=((px-ax)*(by-ay)-(py-ay)*(bx-ax))/L; f=d if f is None else smax(f,d,r)
    return f
class Sh:
    """small helper for shader maths"""
    def __init__(s,ma): s.nt=ma.node_tree; s.n=s.nt.nodes; s.l=s.nt.links
    def at(s,a): x=s.n.new('ShaderNodeAttribute'); x.attribute_name=a; return x.outputs['Fac']
    def m(s,op,a,b=0.):
        x=s.n.new('ShaderNodeMath'); x.operation=op
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: s.l.new(v,x.inputs[i])
        return x.outputs[0]
    def neg(s,a,w=.0006): r=s.n.new('ShaderNodeMapRange'); r.inputs[1].default_value=w; r.inputs[2].default_value=-w; s.l.new(a,r.inputs[0]); return r.outputs[0]   # 1 inside
    def mix(s,f,a,b): x=s.n.new('ShaderNodeMixShader'); s.l.new(f,x.inputs[0]); s.l.new(a,x.inputs[1]); s.l.new(b,x.inputs[2]); return x.outputs[0]
    def bsdf(s,c,r,me=0,coat=0): 
        b=s.n.new('ShaderNodeBsdfPrincipled'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=me; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.03; return b.outputs[0]
    @property
    def out(s): return next(x for x in s.n if x.type=='OUTPUT_MATERIAL').inputs['Surface']
def build(mat,ghosted,black,q=1.):
    """returns the objects that vanish completely when the car turns see-through"""
    PA=dict(c=(.50,.53,.56),r=.30,me=.75); hide=[]; col=bpy.context.scene.collection
    N=lambda n:int(n*q)
    # ---- lower body
    X,Y,Z=shell(Flow,.52,-1.25,2.05,N(330),N(760),N(200),N(1000)); a=abs(X); A={}
    arch=np.minimum(np.hypot(Y-FW,Z-ZW),np.hypot(Y-RW,Z-ZW))-RA; A['cut']=np.where(a>.50,arch,1.)
    A['cut']=np.maximum(A['cut'],-(.0+(Z*0+1)))    # keep finite
    # head lamp: slim, wraps round the corner; measured along the nose (s) and height
    s_=a+np.maximum(Y+1.62,0)*.9
    fr=Y<-1.05
    lampz=.629+.050*(s_-.45); half=.060+.012*ss(s_,.4,.8)
    A['lamp']=np.where(fr,smax(smax(abs(Z-lampz)-half,.43-s_+.9*(lampz-Z),.012),s_-1.00-.6*(Z-lampz),.012),1.)
    # grille: one plain dark slot, and a lower air intake
    A['gr']=np.where(fr&(Y<-1.5),smax(abs(Z-.600)-.030,a-.355-.5*(Z-.6),.022),1.)
    A['in']=np.where(fr&(Y<-1.45),smax(abs(Z-.325)-.060,a-.60+.5*(Z-.325),.03),1.)
    A['in']=np.where(fr&(Y<-1.2),np.minimum(A['in'],smax(abs(Z-.365)-.085,abs(a-.775-.25*(Z-.365))-.028,.02)),A['in'])
    A['sill']=Z-(.255+.0*Y)
    # shut lines: a distance and a "where valid" mask
    door=lambda y0,k:Y-(y0+k*(Z-.5)); G={}
    g1=np.where(Y<0,door(-.475,-.10),np.where(Y<1.1,door(.55,.03),door(1.52,-.35))); v1=np.where((a>.6)&(Z>.262),np.where(Y>1.1,np.hypot(Y-RW,Z-ZW)-RA-.045,1.),-1.)
    G['g1']=(g1,v1)
    g2=a-(.735+.06*ss(Y,-1.75,-1.2)-.0*Y); G['g2']=(g2,np.where((Y<-.50)&(Z>.70)&(Y>-1.70),1.,-1.))           # bonnet sides
    G['g3']=(Y-(-1.70+.10*(a/.8)**2),np.where((a<.76)&(Z>.68)&(Y<-1.4),1.,-1.))                             # bonnet front
    G['g4']=(Z-(.560+.10*(Y+1.38)),np.where((a>.8)&(Y>-1.62)&(Y<-1.2),1.,-1.))                              # bumper to wing
    G['g5']=(Z-.262,np.where((a>.6)&(Y>-.48)&(Y<1.2),1.,-1.))
    G['g6']=(a-.60,np.where((Y>2.0)&(Z>.80),1.,-1.))
    for k,(d,v) in G.items(): A[k]=d; A[k+'v']=v
    A['rl']=np.where(Y>2.25,smax(abs(Z-.845)-.035,.42-a,.012),1.)
    body=grid('body',X,Y,Z,None,A) if False else None
    bm=mat('bodyM',PA['c'],PA['r'],PA['me'],Coat_Weight=1.,Coat_Roughness=.035); h=Sh(bm); base=h.n['Principled BSDF'].outputs[0]
    blk=h.bsdf((.012,.012,.013),.6); gl=h.bsdf((.006,.006,.007),.12,0,1.)
    # grille with thin horizontal bars
    tc=h.n.new('ShaderNodeSeparateXYZ'); ge=h.n.new('ShaderNodeNewGeometry'); h.l.new(ge.outputs['Position'],tc.inputs[0])
    st=h.m('SINE',h.m('MULTIPLY',tc.outputs[2],2*pi/.0125)); bars=h.mix(h.neg(h.m('MULTIPLY',st,-1.),.25),blk,h.bsdf((.05,.052,.055),.25,.8,.5))
    x=base
    x=h.mix(h.neg(h.at('sill')),x,h.bsdf((.022,.022,.024),.55)); x=h.mix(h.neg(h.at('in')),x,bars); x=h.mix(h.neg(h.at('gr')),x,bars)
    rim=h.m('SUBTRACT',h.m('ABSOLUTE',h.at('gr')),.0035); x=h.mix(h.neg(rim),x,h.bsdf((.03,.031,.033),.15,.6,1.))
    x=h.mix(h.neg(h.at('rl')),x,h.bsdf((.35,.008,.008),.08,0,1.))
    for k in G:
        d=h.m('SUBTRACT',h.m('ABSOLUTE',h.at(k)),.0021); x=h.mix(h.m('MULTIPLY',h.neg(d),h.m('GREATER_THAN',h.at(k+'v'),0.)),x,blk)
    h.l.new(x,h.out); ghosted(bm,.68)
    tr=h.n.new('ShaderNodeBsdfTransparent').outputs[0]; cur=h.out.links[0].from_socket
    x=h.mix(h.neg(h.at('cut')),cur,tr); x=h.mix(h.neg(h.at('lamp')),x,tr); h.l.new(x,h.out)
    grid('body',X,Y,Z,bm,A)
    # ---- head lamps: clear cover, dark housing behind, three lenses and a light bar
    R=slice(0,N(330)+N(140)); lm=np.where(A['lamp']<.004,1,0)
    e=1e-3; gx=Flow(X+e,Y,Z)-Flow(X-e,Y,Z); gy=Flow(X,Y+e,Z)-Flow(X,Y-e,Z); gz=Flow(X,Y,Z+e)-Flow(X,Y,Z-e); gn=np.sqrt(gx**2+gy**2+gz**2); gx,gy,gz=gx/gn,gy/gn,gz/gn
    def patch(name,off,ma,extra=0.):
        sel=A['lamp']+extra; o=grid(name,(X-gx*off)[R],(Y-gy*off)[R],(Z-gz*off)[R],ma,{'lamp':sel[R]},sel[R]<.012); 
        hh=Sh(ma); cu=hh.out.links[0].from_socket; hh.l.new(hh.mix(hh.neg(hh.at('lamp')),hh.n.new('ShaderNodeBsdfTransparent').outputs[0],cu),hh.out); return o
    lens=mat('lampcover',(1,1,1),.02,0); hl=Sh(lens); g=hl.n.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.02; fz=hl.n.new('ShaderNodeFresnel'); fz.inputs[0].default_value=1.45
    hl.l.new(hl.mix(fz.outputs[0],hl.n.new('ShaderNodeBsdfTransparent').outputs[0],g.outputs[0]),hl.out); ghosted(lens,.2); patch('lampcover',-.0004,lens)
    hs=mat('lamphouse',(.030,.032,.036),.25,.6,Coat_Weight=.5); ghosted(hs,0); hide.append(patch('lamphouse',.045,hs,-.012))
    wallm=mat('lampwall',(.02,.021,.023),.35,.3); ghosted(wallm,0)
    glow=mat('drl',(.9,.95,1),.3,0); b=glow.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(.85,.93,1,1); b.inputs['Emission Strength'].default_value=2.2; ghosted(glow,0)
    proj=mat('projector',(.72,.76,.82),.05,.9,Coat_Weight=1.); ghosted(proj,0); ringm=mat('lampring',(.35,.36,.38),.2,1.); ghosted(ringm,0)
    def on(sv,dz,off):   # point on the nose at lamp coordinate sv
        m=(A['lamp']<.03)&(X>0); i=np.argmin(np.where(m,(s_-sv)**2+(Z-(lampz+dz))**2,9)); i=np.unravel_index(i,X.shape); p=np.array([X[i],Y[i],Z[i]]); n=np.array([gx[i],gy[i],gz[i]]); return p-n*off,n
    from mathutils import Vector
    for sg in(1,-1):
        for sv in(.565,.680,.795):
            p,n=on(sv,.010,.032); d=Vector((p[0]*0+n[0]*.35*sg,-1,0)).normalized(); p=Vector((p[0]*sg,p[1],p[2]))
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.031,location=p,segments=40,ring_count=20); o=bpy.context.object; o.scale=(1,.55,1); o.data.materials.append(proj); bpy.ops.object.shade_smooth(); hide.append(o)
            bpy.ops.mesh.primitive_torus_add(major_radius=.0355,minor_radius=.0045,location=p-d*(-.002),rotation=(pi/2,0,0),major_segments=48); o=bpy.context.object; o.data.materials.append(ringm); bpy.ops.object.shade_smooth(); hide.append(o)
        pts=[on(v,-.047,.010)[0] for v in np.linspace(.50,.93,60)]
        cu=bpy.data.curves.new('drl','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.0055; sp=cu.splines.new('POLY'); sp.points.add(59)
        pts=np.array(pts); ker=np.ones(9)/9; pts=np.stack([np.convolve(np.pad(pts[:,i],4,'edge'),ker,'valid') for i in range(3)],-1)
        for k_,p in zip(sp.points,pts): k_.co=(p[0]*sg,p[1],p[2],1)
        cu.materials.append(glow); o=bpy.data.objects.new('drl',cu); col.objects.link(o); hide.append(o)
    # ---- wheel arches: painted lip and black liner
    lipm=mat('lip',PA['c'],PA['r'],PA['me'],Coat_Weight=1.,Coat_Roughness=.035); ghosted(lipm,.46)
    blackM=mat('trimM',(.014,.014,.015),.4); ghosted(blackM,.2)
    lin=mat('liner',(.010,.010,.011),.85); ghosted(lin,0)
    for c in(FW,RW):
        a0=asin((ZW-.19)/RA); t=np.linspace(-a0,pi+a0,220); yy=c+RA*np.cos(t); zz=ZW+RA*np.sin(t); lo=np.full(220,.5); hi=np.full(220,1.2)
        for _ in range(30): m=(lo+hi)/2; f=Flow(m,yy,zz); lo=np.where(f<0,m,lo); hi=np.where(f<0,hi,m)
        for sg in(1,-1):
            prof=[(0,0),(-.004,.0012),(-.010,.0016),(-.022,.0016)]
            U=[np.stack([sg*(lo+dx),c+(RA-dr)*np.cos(t),ZW+(RA-dr)*np.sin(t)],-1) for dx,dr in prof]; U=np.array(U); grid('lip',U[...,0],U[...,1],U[...,2],lipm)
            U=np.array([np.stack([sg*(lo*0+x_)+sg*(lo-.022)*(k_==0),c+(RA+ro)*np.cos(t),ZW+(RA+ro)*np.sin(t)],-1) for k_,(x_,ro) in enumerate([(0,.0),(.80,.012),(.50,.014)])]); hide.append(grid('liner',U[...,0],U[...,1],U[...,2],lin))
    def box(x0,x1,y0,y1,z0,z1,ma):
        bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); o=bpy.context.object; o.scale=(x1-x0,y1-y0,z1-z0); o.data.materials.append(ma); hide.append(o)
    box(-.40,.40,-1.50,-.52,.215,.70,lin); box(-.84,.84,-.58,1.30,.20,.62,lin); box(-.45,.45,1.2,2.4,.22,.62,lin); box(-.70,.70,-1.62,-1.42,.22,.52,lin)
    # ---- cabin
    X,Y,Z=shell(Fcab,.895,.05,1.55,N(300),N(420),N(240),N(560),-pi*.56,pi*.56); a=abs(X); A={}
    zs=1.375-.030*((Y-.80)/.8)**2-.012                                                     # top edge of the side windows
    bl=.985+.012*(Y+.2)
    sw=smax(smax(bl-Z,Z-zs+.030,.018),smax(-(Y+.335)*.54+(Z-.985)*.95,((Y-1.93)*.42+(Z-1.0)*.80)/.904+.0,.02)/1.05,.022)
    flank=a-(.700-.42*(Z-.93)); A['sw']=np.where(flank>-.012,sw,1.)
    A['bp']=abs(Y-(.585-.10*(Z-1.)))-.030
    # windscreen and rear window use the distance to the roof pillars
    sc_=(.635-.33*(Z-.93)); ws=smax(smax(a-sc_,Z-1.338+.05*a*a,.05),.955-Z,.03); A['ws']=np.where((Y<.52)&(flank<.03),ws,1.); A['rw']=np.where((Y>1.45)&(flank<.03),smax(smax(a-sc_+.02,Z-1.315,.05),1.02-Z,.03),1.)
    A['cowl']=np.where(Y<-.33,Z-.955-.010*(a/.6)**2,1.)
    cm=mat('cabM',PA['c'],PA['r'],PA['me'],Coat_Weight=1.,Coat_Roughness=.035); h=Sh(cm); x=h.n['Principled BSDF'].outputs[0]
    glass=h.bsdf((.010,.013,.016),.03,0,1.); trim=h.bsdf((.012,.012,.013),.25,0,.6)
    for k,w in(('sw',.013),('ws',.012),('rw',.014)):
        x=h.mix(h.neg(h.m('SUBTRACT',h.at(k),w)),x,trim); x=h.mix(h.neg(h.at(k)),x,glass)
    x=h.mix(h.m('MULTIPLY',h.neg(h.at('bp')),h.neg(h.m('SUBTRACT',h.at('sw'),.012))),x,trim)
    x=h.mix(h.neg(h.at('cowl')),x,h.bsdf((.012,.012,.013),.6))
    h.l.new(x,h.out); ghosted(cm,.55); grid('cabin',X,Y,Z,cm,A)
    # ---- mirrors, handles, wipers
    for sg in(1,-1):
        me=bpy.data.metaballs.new('m') if False else None
        u,v=np.meshgrid(np.linspace(0,2*pi,72),np.linspace(1e-3,pi-1e-3,48),indexing='ij'); pw=lambda c_,e_:np.sign(c_)*abs(c_)**e_
        mx=.108*pw(np.cos(v),.62); sv=pw(np.sin(v),.62); my=.080*sv*pw(np.cos(u),.7); mz=.060*sv*pw(np.sin(u),.7); my=np.where(my>0,my*.35,my); tap=1-.16*(mx/.108); mz=mz*tap; my=my*tap
        grid('mirror',sg*(.925+mx),-.30+my+.16*(mx+.1),1.030+mz+.05*mx,lipm)
        u,v=np.meshgrid(np.linspace(0,2*pi,48),np.linspace(0,1,16),indexing='ij'); grid('mbase',sg*(.700+.17*v),-.265+(.060-.018*v)*np.cos(u),.950+.050*v**1.5+(.022-.008*v)*np.sin(u),blackM)
        # wipers lie on the glass
        q_=np.linspace(0,1,60); wx=(-.06 if sg>0 else -.60)+.62*q_; wz=.985+(.020 if sg>0 else .016)*np.sin(q_*2.2)+.012*q_; w0=np.full(60,-.9); w1=np.full(60,.3)
        for _ in range(30): m=(w0+w1)/2; f=Fcab(wx,m,wz); w0=np.where(f>0,m,w0); w1=np.where(f>0,w1,m)
        cu=bpy.data.curves.new('wiper','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.0065; sp=cu.splines.new('POLY'); sp.points.add(59)
        for k_,a_,b_,c_ in zip(sp.points,wx,w0,wz): k_.co=(a_,b_-.006,c_+.008,1)
        cu.materials.append(blackM); o=bpy.data.objects.new('wiper',cu); col.objects.link(o); hide.append(o)
        for y0 in(.36,1.24):
            t=np.linspace(0,1,40); yy=y0+.17*t; zz=.790+.012*(yy)+0*t; x0=np.full(40,.5); x1=np.full(40,1.2)
            for _ in range(28): m=(x0+x1)/2; f=Flow(m,yy,zz); x0=np.where(f<0,m,x0); x1=np.where(f<0,x1,m)
            u=np.linspace(0,2*pi,28)[:,None]; r=.0105*np.minimum(1,np.minimum(t,1-t)*14+.15)**.5; grid('handle',sg*(x0+.004+.011*np.cos(u)),yy+0*u,zz+r*np.sin(u),lipm)
    return hide
