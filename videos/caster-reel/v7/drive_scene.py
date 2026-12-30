import bpy,sys,os,json,math,random
import numpy as np
from mathutils import Matrix,Vector
R2=os.path.dirname(os.path.abspath(__file__)); H=R2+'/../videos/wheel-tilt'; sys.path[:0]=[H,R2]; import drive
import motion as m
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
def mat(name,c,r=.5,me=0,**k):
    x=bpy.data.materials.new(name); x.use_nodes=True; b=x.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=me
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return x
def mesh(name,v,f,ma,smooth=True,M=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v],[],[tuple(q) for q in f]); me.materials.append(ma)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    me.update(); o=bpy.data.objects.new(name,me); col.objects.link(o); return o
def empty(n): o=bpy.data.objects.new(n,None); col.objects.link(o); return o
def tube(name,pts,r,ma,n=20):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; c.use_fill_caps=True
    s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_smooth=True; c.materials.append(ma); o=bpy.data.objects.new(name,c); col.objects.link(o); return o
def ball(name,p,r,ma):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=32,ring_count=16); o=bpy.context.object; o.name=name
    o.data.materials.append(ma); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
# ---------- car
G=bpy.data.node_groups
gv=[]   # ghost value nodes
def ghosted(ma,edge):
    """fade a material to clear glass; edge>0 keeps a visible outline where the surface turns away"""
    nt=ma.node_tree; out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); src=out.inputs['Surface'].links[0].from_socket
    v=nt.nodes.new('ShaderNodeValue'); gv.append(v); mx=nt.nodes.new('ShaderNodeMixShader'); tr=nt.nodes.new('ShaderNodeBsdfTransparent')
    nt.links.new(v.outputs[0],mx.inputs[0]); nt.links.new(src,mx.inputs[1])
    if edge:
        lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35
        p=nt.nodes.new('ShaderNodeMath'); p.operation='MULTIPLY_ADD'; p.inputs[1].default_value=edge; p.inputs[2].default_value=.03
        e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(.75,.88,1,1); e.inputs[1].default_value=.9
        m2=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(lw.outputs['Facing'],p.inputs[0]); nt.links.new(p.outputs[0],m2.inputs[0])
        nt.links.new(tr.outputs[0],m2.inputs[1]); nt.links.new(e.outputs[0],m2.inputs[2]); nt.links.new(m2.outputs[0],mx.inputs[2])
    else: nt.links.new(tr.outputs[0],mx.inputs[2])
    nt.links.new(mx.outputs[0],out.inputs['Surface'])
black=mat('blk',(.012,.012,.013),.55)
parts={'R':[],'L':[]}; cal={'R':[],'L':[]}
CAR=os.environ.get('CAR','murphy')
import car; RY=drive.RY; before=set(bpy.data.objects)      # our own car stands in, unseen, only to shade the road and the wheel
inner=car.build(mat,ghosted,black,float(os.environ.get('Q',1)))
for o in set(bpy.data.objects)-before: o.visible_camera=False
# ---------- tyre with modelled tread
rub=mat('rubber',(.018,.018,.019),.72); nt=rub.node_tree; b=nt.nodes['Principled BSDF']
at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='dust'; no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=38; no.inputs['Detail'].default_value=8
mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'
nt.links.new(at.outputs['Fac'],mu.inputs[0]); nt.links.new(no.outputs[0],mu.inputs[1]); nt.links.new(mu.outputs[0],mx.inputs[0])
mx.inputs[6].default_value=(.017,.017,.018,1); mx.inputs[7].default_value=(.16,.14,.12,1); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=900
nt.links.new(n2.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
def tyre():
    NC=1512; R,HW=m.R,m.HW
    x=np.linspace(-.086,.086,130); crown=R-.004*(x/.086)**2
    th=np.linspace(0,1,16)[1:]
    # shoulder, sidewall down to the rim
    sx=np.array([.0905,.0945,.098,.101,.1035,.1048,.105,.1045,.103,.1035,.1005,.097,.092,.085,.076,.066]); sr=np.array([.3148,.3128,.310,.306,.300,.292,.283,.273,.264,.258,.250,.243,.2415,.2395,.2375,.237])
    X=np.concatenate([-sx[::-1],x,sx]); RR=np.concatenate([sr[::-1],crown,sr]); n=len(X)
    a=np.arange(NC)*2*np.pi/NC; A,XX=np.meshgrid(a,X,indexing='ij'); D=np.zeros_like(A)
    groove=np.zeros_like(X)
    for g in(-.052,-.018,.018,.052): groove=np.maximum(groove,np.clip((.0052-abs(X-g))/.0012,0,1))
    P=84; pitch=2*np.pi/P; ax=abs(XX)
    def slit(ph,w): 
        q=((A/pitch+ph)%1); q=np.minimum(q,1-q)*pitch*R; return np.clip((w-q)/.0009,0,1)
    sh=slit(.18*np.sin((ax-.057)*30)+XX*2.0,.0021)*(ax>.060)*np.clip((.0885-ax)/.004,0,1)*.9
    mid=slit(XX*9,.0014)*(ax>.0245)*(ax<.041)*.7
    ctr=slit(XX*-12+.5,.0013)*(ax<.0085)*0
    D=np.maximum(np.maximum(groove[None,:],sh),np.maximum(mid,ctr))
    D=D*(RR>.31)[None,:]      # tread only, never the inner edge at the rim
    r=RR[None,:]-.0068*D
    V=np.stack([XX,r*np.cos(A),r*np.sin(A)],-1).reshape(-1,3)
    i=np.arange(NC)[:,None]; j=np.arange(n-1)[None,:]; i2=(i+1)%NC
    F=np.stack([i*n+j,i2*n+j,i2*n+j+1,i*n+j+1],-1).reshape(-1,4)
    me=bpy.data.meshes.new('tyre'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel())
    me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F))
    me.polygons.foreach_set('loop_start',np.arange(0,F.size,4)); me.update(calc_edges=True); me.validate()
    me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(rub)
    d=np.clip(D*.9+np.exp(-((ax-.09)/.012)**2)*.25+.10,0,1); q=me.attributes.new('dust','FLOAT','POINT'); q.data.foreach_set('value',d.ravel().astype('f4'))
    return me
TY=tyre()
import rims
RM,CAL=rims.build(int(os.environ.get('RIM',4)),mat)
for s in 'RL':
    side=Matrix.Rotation(math.pi,4,'Z') if s=='R' else Matrix.Identity(4)   # outside faces outwards
    for me in RM:
        o=bpy.data.objects.new('rim'+s,me); col.objects.link(o); parts[s].append((o,side))
        o=bpy.data.objects.new('rimB'+s,me); col.objects.link(o); o.matrix_world=Matrix.Translation((-.8 if s=='R' else .8,RY,.32-m.SINK))@side
    back=side@Matrix.Rotation(0 if s=='R' else math.pi,4,'X')
    o=bpy.data.objects.new('cal'+s,CAL); col.objects.link(o); cal[s].append((o,back))
    o=bpy.data.objects.new('calB'+s,CAL); col.objects.link(o); o.matrix_world=Matrix.Translation((-.8 if s=='R' else .8,RY,.32-m.SINK))@back
for s in 'RL':
    o=bpy.data.objects.new('tyre'+s,TY); col.objects.link(o); parts[s].append((o,Matrix.Identity(4)))
    o=bpy.data.objects.new('tyreB'+s,TY); col.objects.link(o); o.location=((-.8 if s=='R' else .8),RY,.32-m.SINK+.0)
# ---------- simple double-wishbone front suspension (illustration)
steel=mat('steel',(.42,.44,.47),.38,1.); arm=mat('arm',(.10,.105,.115),.42,.7); spr=mat('spring',(.55,.05,.03),.35,0,Coat_Weight=.6)
axisM=mat('axis',(1,.30,.02),.35); axisM.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.25,.01,1)
kn={'R':[],'L':[]}; dyn=[]; springs={}
UP,LO=.165,-.155     # ball joints along the steering axis, measured from hub height
for s in 'RL':
    o=-1. if s=='R' else 1.; a=m.AX/m.AX[2]
    pu,pl=a*UP,a*LO; w=np.array([o*(m.OFF-.035),0,0])     # relative to pivot point
    kn[s]+=[tube('kn'+s,[pl,pl*.55+w*.45,w*.6,pu*.55+w*.45,pu],.017,arm),tube('st'+s,[w*.3,w*1.2],.036,arm)]
    kn[s]+=[ball('bu'+s,pu,.023,steel),ball('bl'+s,pl,.025,steel)]
    # spring and damper, body side
    c=np.array([o*.545,-.99,0]); bot=c+[0,.0,.215]; top=c+[o*-.02,.05,.70]
    d=(top-bot)/np.linalg.norm(top-bot); u=np.cross(d,[0,1,0]); u/=np.linalg.norm(u); v=np.cross(d,u)
    SP=[tube('damp'+s,[bot,bot+(top-bot)*.55],.021,steel),tube('rod'+s,[bot,top],.010,steel),tube('mount'+s,[top-d*.012,top+d*.012],.055,arm)]
    q=np.linspace(0,1,260); springs[s]=SP; SP+=[None]; SP[3]=tube('coil'+s,[bot+(top-bot)*(.24+.70*t)+.045*(u*math.cos(2*math.pi*6.5*t)+v*math.sin(2*math.pi*6.5*t)) for t in q],.0075,spr)
    A={'sa':tube('sa'+s,[(0,0,0),(1,1,1)],.011,arm)}; sa0=pl*.5+w*.3
    for nme in('u1','u2','l1','l2','tr'): A[nme]=tube(nme+s,[(0,0,0),(1,1,1)],{'u':.012,'l':.016,'t':.009}[nme[0]],arm if nme!='tr' else steel)
    dyn.append((s,o,pu,pl,np.array([-o*.01,.13,-.06]),A,sa0))
tube('rack',[(-.36,-.85,.262),(.36,-.85,.262)],.024,arm); tube('sub',[(-.34,-1.13,.17),(.34,-1.13,.17)],.026,arm)
tube('sub2',[(-.34,-.86,.17),(.34,-.86,.17)],.026,arm)
for o in(-1,1): tube('sub3',[(o*.34,-1.13,.17),(o*.34,-.86,.17)],.024,arm); 
rack=tube('rackbar',[(-.42,-.85,.262),(.42,-.85,.262)],.011,steel)
AXO={}
def lean(new):
    """spring and damper: the old place, or on a line parallel to the steering axis, level with it seen from the side"""
    k=m.AX[1]/m.AX[2]
    for s,SP in springs.items():
        o=-1. if s=='R' else 1.; c=np.array([o*.545,-.99,0]); bot=c+[0,0,.215]; top=c+[o*-.02,.05,.70]
        if new: bot[1]=-.99+(.215-.32)*k; top[1]=-.99+(.70-.32)*k
        d=(top-bot)/np.linalg.norm(top-bot); u=np.cross(d,[0,1,0]); u/=np.linalg.norm(u); v=np.cross(d,u); q=np.linspace(0,1,260)
        for ob,pts in zip(SP,([bot,bot+(top-bot)*.55],[bot,top],[top-d*.012,top+d*.012],[bot+(top-bot)*(.24+.70*t)+.045*(u*math.cos(2*math.pi*6.5*t)+v*math.sin(2*math.pi*6.5*t)) for t in q])): setpts(ob,pts)
# ---------- ground: real block paving, wall, sky
rng=np.random.default_rng(4); bw,bh,g=.2,.1,.004; V=[];F=[];C=[]
pal=np.array([[.30,.20,.155],[.34,.235,.18],[.235,.185,.165],[.20,.18,.17],[.37,.275,.21],[.27,.16,.125]])
for iy in range(-62,72):
    for ix in range(-22,24):
        x=ix*bw+(iy%2)*bw/2; y=iy*bh; z=rng.normal(0,.0009); k=len(V); e=.005
        tx,ty=rng.normal(0,.004,2)
        for (dx,dy,zz) in((g/2,g/2,-.014),(g/2+e*.35,g/2+e*.35,-.0028),(g/2+e*1.3,g/2+e*1.3,0)):
            for sx,sy in((0,0),(1,0),(1,1),(0,1)):
                px=x+(bw-dx if sx else dx); py=y+(bh-dy if sy else dy); V.append((px,py,z+zz+(px-x-.1)*tx+(py-y-.05)*ty))
        for r in(0,4):
            for q in range(4): F.append((k+r+q,k+r+(q+1)%4,k+r+4+(q+1)%4,k+r+4+q))
        F.append((k+8,k+9,k+10,k+11)); C+= [pal[rng.integers(6)]*rng.uniform(.8,1.15)]*9
pm=mat('paver',(.3,.2,.15),.85); nt=pm.node_tree; b=nt.nodes['Principled BSDF']
at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='pc'; no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=260; no.inputs['Detail'].default_value=6
nb=nt.nodes.new('ShaderNodeTexNoise'); nb.inputs['Scale'].default_value=2.2; nb.inputs['Detail'].default_value=6
tc=nt.nodes.new('ShaderNodeTexCoord')
for q in(no,nb): nt.links.new(tc.outputs['Object'],q.inputs['Vector'])
def ramp(src,a,b_):
    r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=a; r.inputs[4].default_value=b_; nt.links.new(src.outputs[0],r.inputs[0]); return r
h1,h2=ramp(no,.62,1.3),ramp(nb,.78,1.15); mm=nt.nodes.new('ShaderNodeMath'); mm.operation='MULTIPLY'; nt.links.new(h1.outputs[0],mm.inputs[0]); nt.links.new(h2.outputs[0],mm.inputs[1])
vm=nt.nodes.new('ShaderNodeVectorMath'); vm.operation='SCALE'; nt.links.new(at.outputs['Color'],vm.inputs[0]); nt.links.new(mm.outputs[0],vm.inputs['Scale']); nt.links.new(vm.outputs[0],b.inputs['Base Color'])
bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.45; bp.inputs['Distance'].default_value=.002; nt.links.new(no.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
pv=mesh('pavers',V,F,pm,False); ca=pv.data.attributes.new('pc','FLOAT_COLOR','FACE'); ca.data.foreach_set('color',np.c_[np.array(C),np.ones(len(C))].ravel().astype('f4'))
sand=mat('sand',(.10,.088,.072),.95); mesh('sand',[(-30,-30,-.006),(30,-30,-.006),(30,30,-.006),(-30,30,-.006)],[(0,1,2,3)],sand)
wm=mat('wall',(1,1,1),.85); nt=wm.node_tree; b=nt.nodes['Principled BSDF']
for f,i in(('b','Base Color'),('r','Roughness')):
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(H+f'/assets/brick_red_{f}.jpg'); nt.links.new(t.outputs[0],b.inputs[i])
    if f!='b': t.image.colorspace_settings.name='Non-Color'
def wall(p,q,h):
    p,q=np.array(p,float),np.array(q,float); L=np.linalg.norm(q-p)
    o=mesh('wall',[(*p,0),(*q,0),(*q,h),(*p,h)],[(0,1,2,3)],wm,False); u=o.data.uv_layers.new(); 
    for l,c in zip(u.data,((0,0),(L/2,0),(L/2,h/2),(0,h/2))): l.uv=c
wall((-9,7.2),(5.2,7.2),2.3); wall((5.2,7.2),(5.2,-9),2.3)
cp=mat('coping',(.42,.41,.38),.8)
for p,q in(((-9,7.2),(5.2,7.2)),((5.2,7.2),(5.2,-9))):
    x0,x1=min(p[0],q[0])-.08,max(p[0],q[0])+.08; y0,y1=min(p[1],q[1])-.08,max(p[1],q[1])+.08
    mesh('cop',[(x,y,z) for z in(2.3,2.38) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],cp,False)
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; sk=nt.nodes.new('ShaderNodeTexSky')
try: sk.sky_type='MULTIPLE_SCATTERING'
except Exception: pass
sk.sun_elevation=math.radians(38); sk.sun_rotation=math.radians(205); sk.sun_disc=False
nt.links.new(sk.outputs[0],nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value=.13
def lamp(kind,name,e,loc,to,size,c=(1,1,1)):
    l=bpy.data.lights.new(name,kind); l.energy=e; l.color=c
    if kind=='AREA': l.size=size
    else: l.angle=size
    o=bpy.data.objects.new(name,l); col.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
lamp('SUN','sun',2.6,(-4,-5,5.2),(0,0,0),.05,(1,.93,.84)); lamp('AREA','fill',55,(-3.6,-3.6,.9),(-.8,-1,.35),1.6)
lamp('AREA','fillF',70,(.4,-6.5,1.2),(0,-1,.4),2.5)
# ---------- camera
cd=bpy.data.cameras.new('c'); C_=bpy.data.objects.new('c',cd); col.objects.link(C_); sc.camera=C_; cd.sensor_width=36; cd.sensor_fit='HORIZONTAL'
cd.dof.use_dof=True; cd.dof.aperture_fstop=5.0
def setpts(o,pts):
    for p,q in zip(o.data.splines[0].points,pts): p.co=(*q,1)
def M4(Rm,t): x=Matrix(Rm.tolist()).to_4x4(); x.translation=Vector(t); return x
ghost_only=[o for o in col.objects if o.name.startswith(('axis',))]
def pose(t):
    m.at(t); s=float(m.steer(t)); gh=float(m.ghost(t))
    for v in gv: v.outputs[0].default_value=gh
    for o in inner: o.hide_render=gh>.995
    for sd in 'RL':
        Rm,c,dz,cb=m.corner(sd,s); X=M4(Rm,c)
        for o,L in parts[sd]+cal[sd]: o.matrix_world=X@L
        k=m.AX[1]/m.AX[2]-math.tan(math.radians(m.CASTER)); K=M4(Rm,m.piv(sd,s))@Matrix(((1,0,0,0),(0,1,k,0),(0,0,1,0),(0,0,0,1)))   # knuckle follows the axis
        for o in kn[sd]: o.matrix_world=K@(Matrix.Translation(o.get('l0',None) or (0,0,0)))
    for sd,o,pu,pl,pt,A,sa0 in dyn:
        sh=lambda p:p+[0,k*p[2],0]; pu,pl,sa0=sh(pu),sh(pl),sh(sa0); Rm=m.corner(sd,s)[0]; pv=m.piv(sd,s); U,Lw,Tt=pv+Rm@pu,pv+Rm@pl,pv+Rm@pt
        setpts(A['u1'],[U,(o*.43,-1.12,.50)]); setpts(A['u2'],[U,(o*.43,-.83,.50)]); setpts(A['l1'],[Lw,(o*.34,-1.13,.17)]); setpts(A['l2'],[Lw,(o*.34,-.86,.17)])
        T0=m.piv(sd,0)+pt; E0=np.array([o*.42,-.85,.262]); Ln=np.linalg.norm(T0-E0); y=E0[1:]-Tt[1:]
        ex=Tt[0]-o*math.sqrt(Ln**2-y@y); setpts(A['sa'],[pv+Rm@sa0,Tt]); setpts(A['tr'],[Tt,(ex,-.85,.262)])
        if sd=='R': rack.location.x=ex+.42
    for sd,o in AXO.items():
        o.location=m.piv(sd,s); k=float(m.ease(t-m.SHIFT,5.8,6.6)*(1-m.ease(t-m.SHIFT,12.2,12.8))); o.hide_render=k<.01; o.scale=(k,k,max(k,.01))
    p,tg,w,d=m.cam(t); C_.location=p; C_.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    cd.lens=36*np.linalg.norm(tg-p)/w; e=float(m.ease(t-m.SHIFT,12.1,14.2)); cd.dof.focus_distance=float(d-.25)
    cd.dof.aperture_fstop=3.2 if e<.01 else 3.2+2*e
for sd in 'RL':
    for o in kn[sd]: 
        if o.type=='MESH': o['l0']=list(o.location)
# ---------- render
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=int(os.environ.get('SPP',40)); cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03
cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=5; cy.transparent_max_bounces=24; cy.diffuse_bounces=2; cy.glossy_bounces=3
cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=4; sc.render.use_persistent_data=True
sc.render.resolution_x,sc.render.resolution_y=1080,1920; sc.render.resolution_percentage=int(os.environ.get('PCT',100))
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=float(os.environ.get('EV',0))
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.compression=30
if os.environ.get('CROP'):
    b=[float(v) for v in os.environ['CROP'].split(',')]; rr=sc.render; rr.use_border=rr.use_crop_to_border=True; rr.border_min_x,rr.border_max_x,rr.border_min_y,rr.border_max_y=b

road=empty('road')
for o in list(col.objects):
    if o.name.split('.')[0]=='pavers':
        for ix in(-1,0,1):
            for iy in(-1,0,1):
                if ix or iy: q=o.copy(); q.name='tile'; col.objects.link(q); q.location=(ix*46*bw,iy*134*bh,0); q.parent=road
for o in list(col.objects):
    if o.name.split('.')[0] in('pavers','sand','wall','cop'): o.parent=road
from math import pi
import time
def drivepose(t):
    pose(drive.idx(t)/30); st=drive.state(t); road.matrix_world=Matrix(drive.world(t).tolist()); s=drive.steer(t,drive.name(t))
    for sd,a in(('R',st[3]),('L',st[4])):
        Rm,c,dz,cb=m.corner(sd,s); X=M4(Rm,c)
        for o,L in parts[sd]: o.matrix_world=X@Matrix.Rotation(a%(2*pi),4,'X')@L
wh=set(o for o,_ in parts['R']+cal['R']); rr=sc.render
def shot(fn,pct,spp,box=None,alpha=False):
    rr.resolution_percentage=pct; cy.samples=spp; rr.use_border=box is not None; rr.use_crop_to_border=False
    if box: rr.border_min_x,rr.border_max_x,rr.border_min_y,rr.border_max_y=box
    rr.film_transparent=alpha; rr.image_settings.color_mode='RGBA' if alpha else 'RGB'; rr.filepath=fn; bpy.ops.render.render(write_still=True)
# job names: m + film frame = driving (x, y = 'too' or 'unwind' running on past its end); with a clip frame number: S standing, W wheel mask, N/O new/old spring alone, A/B/E whole scene with old/new/no spring (spring area only), a/b/e the strip with the far spring
out=sys.argv[1]
for a in sys.argv[2:]:
    k,f=a[0],int(a[1:]); drive.FORCE={'x':'too','y':'unwind'}.get(k); fn=f'{out}/{a}.png'; tmp=f'{out}/tmp_{a}.png'
    if os.path.exists(fn): continue
    t0=time.time()
    if k in'mxy': drivepose(f/30)
    else: road.matrix_world=Matrix.Identity(4); pose(f/30)
    lean(k in'mxyNBb')
    if k in'mxy': shot(tmp,67,10,(0,1,1-1540/1920,1-540/1920) if drive.name(f/30)=='unwind' else None)
    elif k=='S': shot(tmp,50,8,(.15,1,.28,.68) if f!=90 else None)
    elif k in'ABab': shot(tmp,67,10,(drive.springbox if k in'AB' else drive.farbox)(f/30))
    elif k in'Ee':
        so=[o for v in springs.values() for o in v]
        for o in so: o.hide_render=True
        shot(tmp,67,10,(drive.springbox if k=='E' else drive.farbox)(f/30))
        for o in so: o.hide_render=False
    elif k in'NO':
        keep={o:o.visible_camera for o in col.objects}
        for o in col.objects: o.visible_camera=o in springs['R']
        shot(tmp,67,24,None,True)
        for o,v in keep.items(): o.visible_camera=v
    else:
        keep={o:o.hide_render for o in col.objects}
        for o in col.objects: o.hide_render=o not in wh and o.type not in('LIGHT','CAMERA')
        shot(tmp,67,5,(.15,.75,.28,.68),True)
        for o,v in keep.items(): o.hide_render=v
    os.rename(tmp,fn); print('FRAME',a,round(time.time()-t0,1),flush=True)
