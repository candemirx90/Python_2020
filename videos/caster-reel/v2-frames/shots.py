"""Draws the new shots with Blender. usage: shots.py OUT shot[:first:last[:step]] ...   (frame numbers are film frames)
Yard, light and render settings are taken from ../videos/wheel-tilt/scene.py so the shots match the clip."""
import sys,os,time,math
H=os.path.dirname(os.path.abspath(__file__)); WT=os.environ.get('WT',H+'/../videos/wheel-tilt'); sys.path[:0]=[WT,H]
import plan as P, numpy as np
src=open(WT+'/scene.py').read(); cut=lambda a,b: src[src.index(a):src.index(b)]
import motion as m
argv=sys.argv; OUT=argv[1]; jobs=argv[2:]; NAMES={j.split(':')[0] for j in jobs}; CART=NAMES<={'cart','side','swing','flip'}
glob=globals(); exec(src[:src.index('# ---------- car\n')].replace("H=os.path.dirname(os.path.abspath(__file__))","H=WT"),glob)
from math import *
env=cut('# ---------- ground','# ---------- camera')
if not CART: env=env[env.index("wd=bpy.data.worlds"):]
exec(env,glob)
exec(cut('# ---------- camera','def setpts'),glob)
def wires(name,lines,r,ma,cyc=False):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=3; c.use_fill_caps=True
    for pts in lines:
        s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_smooth=True; s.use_cyclic_u=cyc
        for p,q in zip(s.points,pts): p.co=(*q,1)
    c.materials.append(ma); o=bpy.data.objects.new(name,c); col.objects.link(o); return o
def rnd(pts,r=.05,n=7):
    """round the corners of a polyline"""
    pts=[np.array(p,float) for p in pts]; o=[pts[0]]
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        u,v=(a-b)/np.linalg.norm(a-b),(c-b)/np.linalg.norm(c-b); p,q=b+u*r,b+v*r
        o+=[(1-t)**2*p+2*t*(1-t)*b+t*t*q for t in np.linspace(0,1,n)]
    return o+[pts[-1]]
def lathe(name,prof,ma,axis='Y',n=96):
    """prof: (radius, along) points turned round an axis"""
    V=[];F=[]; k=len(prof)
    for i in range(n):
        a=2*pi*i/n
        for r,y in prof: V.append((r*cos(a),y,r*sin(a)) if axis=='Y' else (r*cos(a),r*sin(a),y))
    for i in range(n):
        for j in range(k-1): F.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1))
    o=mesh(name,V,F,ma); md=o.modifiers.new('e','EDGE_SPLIT'); md.split_angle=radians(40); return o
def box(name,c,s,ma,bev=.004,seg=3):
    x,y,z=[q/2 for q in s]; V=[(a*x,b*y,d*z) for d in(-1,1) for b in(-1,1) for a in(-1,1)]
    o=mesh(name,V,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],ma); o.location=c
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='NONE'; return o
def under(o,p): o.parent=p; return o
if CART:
    chrome=mat('chrome',(.62,.64,.67),.22,1.); grey=mat('tyre',(.16,.165,.175),.55); hubm=mat('hub',(.55,.56,.58),.45); blue=mat('blue',(.012,.085,.36),.3,.1,Coat_Weight=1.)
    zinc=mat('zinc',(.50,.52,.55),.32,1.); tilet=mat('mark',(1,.30,.02),.45)
    root=empty('cart'); CY=-1.0
    # basket: narrower and lower at the front
    x0,x1=-.44,.46; zb0,zb1=.50,.60; zt0,zt1=.98,.90; w0,w1=.27,.20; b0,b1=.23,.17
    lp=lambda a,b,t:a+(b-a)*t
    def pt(u,v,side): return (lp(x0,x1,u)*(1-.05*(1-v)*(1 if u>.5 else -1)*0),side*lp(lp(b0,b1,u),lp(w0,w1,u),v),lp(lp(zb0,zb1,u),lp(zt0,zt1,u),v))
    thin=[]; 
    for s in(-1,1):
        for i in range(27): u=i/26; thin.append([pt(u,0,s),pt(u,1,s)])
        for v in(.25,.5,.75): thin.append([pt(0,v,s),pt(1,v,s)])
    for u in(0,1):
        for i in range(1,14): q=i/14; a,b=pt(u,0,-1),pt(u,0,1); c,d=pt(u,1,-1),pt(u,1,1); thin.append([[lp(a[k],b[k],q) for k in range(3)],[lp(c[k],d[k],q) for k in range(3)]])
        for v in(.25,.5,.75): thin.append([pt(u,v,-1),pt(u,v,1)])
    for i in range(27): u=i/26; thin.append([pt(u,0,-1),pt(u,0,1)])
    for i in range(1,12): q=i/12; thin.append([[lp(pt(0,0,-1)[k],pt(0,0,1)[k],q) for k in range(3)],[lp(pt(1,0,-1)[k],pt(1,0,1)[k],q) for k in range(3)]])
    under(wires('wire',thin,.0021,chrome),root)
    rim=[pt(0,1,-1),pt(1,1,-1),pt(1,1,1),pt(0,1,1)]; bot=[pt(0,0,-1),pt(1,0,-1),pt(1,0,1),pt(0,0,1)]
    under(wires('rim',[rim,bot],.0065,chrome,True),root)
    # frame
    top=.192
    fr=[]
    for s in(-1,1):
        y=s*P.TW/2; fr.append(rnd([(P.PX+.0,y,top),(-P.PX-.02,y,top+.02),(-.44,s*.25,.55),(-.50,s*.262,1.0)],.06))
        fr.append(rnd([(P.PX-.10,y,top+.003),(.05,s*.19,.40),(.0,s*.20,.545)],.05))
    fr+=[[(P.PX,-P.TW/2,top),(P.PX,P.TW/2,top)],[(-P.PX,-P.TW/2,top+.02),(-P.PX,P.TW/2,top+.02)]]
    under(wires('frame',fr,.0115,chrome),root)
    shelf=[[(-.28,y,top+.022),(.30,y,top+.010)] for y in np.linspace(-.18,.18,13)]; under(wires('shelf',shelf,.0025,chrome),root)
    under(tube('handle',[(-.50,-.285,1.0),(-.50,.285,1.0)],.017,blue),root)
    root.location=(0,CY,0)
    CS=[]
    def caster(px,py):
        """origin = pivot line on the ground; the wheel sits at x=-L (behind)"""
        g=empty('sw'); z=P.RW; w=empty('wh'); w.parent=g; w.location=(-P.L,0,z)
        under(lathe('tyre',[(.044,-.0135),(.0585,-.0150),(P.RW-.0008,-.0115),(P.RW,-.006),(P.RW,.006),(P.RW-.0008,.0115),(.0585,.0150),(.044,.0135)],grey),w)
        under(lathe('hub',[(.004,-.016),(.017,-.016),(.018,-.011),(.043,-.010),(.0445,-.0132),(.0445,.0132),(.043,.010),(.018,.011),(.017,.016),(.004,.016)],hubm),w)
        for k in range(3):
            a=k*2*pi/3; o=box('spot',(.031*cos(a),-.0102,.031*sin(a)),(.010,.003,.010),tilet,.002); under(o,w)
        under(tube('axle',[(-P.L,-.026,z),(-P.L,.026,z)],.0055,zinc),g)
        for s in(-1,1):       # fork plates
            pr=[(-P.L-.014,z-.012),(-P.L+.012,z-.014),(.022,z+.070),(.024,z+.086),(-.034,z+.086),(-P.L-.020,z+.030)]; n=len(pr); y0,y1=s*.0195,s*.0225
            V=[(x,y0,q) for x,q in pr]+[(x,y1,q) for x,q in pr]; F=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
            o=mesh('fork',V,F,zinc,False); b=o.modifiers.new('b','BEVEL'); b.width=.0012; b.segments=2; under(o,g); under(ball('nut',(-P.L,s*.0265,z),.0085,zinc),g)
        under(box('crown',(-.005,0,z+.087),(.058,.045,.004),zinc,.0015),g); under(lathe('race',[(.001,z+.088),(.026,z+.088),(.027,z+.092),(.027,z+.099),(.022,z+.102),(.001,z+.102)],zinc,'Z'),g)
        under(tube('stem',[(0,0,z+.10),(0,0,z+.132)],.009,zinc),g); CS.append((g,w,px,py))
    for x in(P.PX,-P.PX):
        for y in(-P.TW/2,P.TW/2): caster(x,y)
    def pose(n,t):
        x,th,ro=P.cart(n,t); root.location=(x,CY,0)
        for g,w,px,py in CS:
            a=th if py<0 or n not in('swing','flip') else th*.98; g.location=(x+px,CY+py,-.0008); g.rotation_euler=(0,0,a); w.rotation_euler=(0,ro,0)
        p,tg,wd,d=P.cam(n,t); C_.location=p; C_.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=36*np.linalg.norm(tg-p)/wd
        cd.dof.focus_distance=float(np.linalg.norm(tg-p))-(.1 if n!='cart' else .15); cd.dof.aperture_fstop={'cart':3.2,'side':7,'swing':6,'flip':7}[n]
else:
    # ---------- driver's view. The driver looks along +y; the steering wheel is a plain invented one without any badge
    lea=mat('leather',(.020,.021,.023),.46); nt=lea.node_tree; b=nt.nodes['Principled BSDF']; no=nt.nodes.new('ShaderNodeTexVoronoi'); no.inputs['Scale'].default_value=620; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],no.inputs['Vector'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.0006; nt.links.new(no.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    pl=mat('plastic',(.028,.030,.034),.55); al=mat('alu',(.55,.57,.60),.28,1.); org=mat('org',(1,.20,.008),.5); sti=mat('stitch',(.75,.17,.02),.6)
    HUB=Vector((0,0,.92)); TILT=radians(24)      # plane leans away from the driver at the top
    sw=empty('sw'); sw.location=HUB; col_=empty('col'); sw.rotation_mode='QUATERNION'
    # built in the xz-plane, driver on the -y side
    RR,rr=.183,.0165
    def ring(a0,a1,n,ma,rs,name,grip=True):
        V=[];F=[];k=28; closed=abs(a1-a0)>=2*pi-1e-6; N=n if closed else n+1
        for i in range(N):
            a=a0+(a1-a0)*i/n; q=1+(.13*sum(exp(-((((a-c+pi)%(2*pi))-pi)/.13)**2) for c in(radians(28),radians(152))) if grip else 0)
            for j in range(k):
                f=2*pi*j/k; r_=RR+rs*q*cos(f); V.append((r_*cos(a),rs*1.08*q*sin(f),r_*sin(a)))
        for i in range(n):
            for j in range(k): F.append((i*k+j,i*k+(j+1)%k,((i+1)%N)*k+(j+1)%k,((i+1)%N)*k+j))
        return under(mesh(name,V,F,ma),sw)
    ring(0,2*pi,200,lea,rr,'rim'); ring(radians(86.5),radians(93.5),14,org,rr*1.025,'mark',False)
    for s in(28,152,-60,240): ring(radians(s-0.5),radians(s+.5),3,sti,rr*1.03,'st')
    def slab(pts,y0,y1,ma,bev,name):
        n=len(pts); V=[(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
        o=mesh(name,V,F,ma); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=5; b.angle_limit=radians(20); w=o.modifiers.new('n','WEIGHTED_NORMAL'); return under(o,sw)
    sq=lambda a,b,n,c=0,d=0:[(c+a*abs(cos(t))**(2/n)*(1 if cos(t)>=0 else -1),d+b*abs(sin(t))**(2/n)*(1 if sin(t)>=0 else -1)) for t in np.linspace(0,2*pi,72,endpoint=False)]
    slab(sq(.074,.060,3.2,0,-.006),.000,.036,lea,.011,'hub'); slab(sq(.082,.068,3.2,0,-.006),.012,.05,pl,.006,'hub2')
    for s in(-1,1):
        slab([(s*.060,.034),(s*.176,.024),(s*.176,-.006),(s*.060,-.030)][::s],.008,.022,pl,.004,'spoke'); slab([(s*.090,.022),(s*.150,.017),(s*.150,.001),(s*.090,-.012)][::s],.0045,.012,al,.002,'trim')
    slab([(-.030,-.050),(.030,-.050),(.017,-.176),(-.017,-.176)][::-1],.010,.022,pl,.004,'spoke3'); slab([(-.012,-.082),(.012,-.082),(.008,-.150),(-.008,-.150)][::-1],.0065,.012,al,.002,'trim3')
    BQ=Matrix.Rotation(-TILT,4,'X').to_quaternion()
    # column cowl, dashboard, instrument hood
    def bent(name,prof,xs,ma):
        V=[];F=[];k=len(prof)
        for x in xs:
            for y,z in prof: V.append((x,y+.05*(x/.75)**2*0,z-.03*(x/.75)**2))
        for i in range(len(xs)-1):
            for j in range(k-1): F.append((i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1))
        return mesh(name,V,F,ma)
    box('cowl',(0,.17,.845),(.105,.26,.085),pl,.025,5).rotation_euler=(-TILT*.6,0,0)
    a=np.linspace(0,pi/2,10); prof=[(.34,.45),(.32,.80)]+[(.32+.05*(1-cos(q)),.93+.05*sin(q)) for q in a]+[(1.05,.955)]
    dash=bent('dash',prof,np.linspace(-1.1,1.1,40),pl); dash.location=(.0,0,0)
    hood=[(.27+.07*0,.0)]
    V=[];F=[];N=30
    for y,kk in((.255,1),(.255,.93),(.33,.90),(.60,.9)): 
        for i in range(N+1): q=pi*i/N; V.append((.175*kk*cos(q),y,.93+.118*kk*sin(q)**.8))
    for r in((0,1),(1,2),): 
        for i in range(N): F.append((r[0]*(N+1)+i,r[0]*(N+1)+i+1,r[1]*(N+1)+i+1,r[1]*(N+1)+i))
    k0=len(V)
    for i in range(N+1): q=pi*i/N; V.append((.175*cos(q),.62,.93+.10*sin(q)**.8))
    for i in range(N): F.append((i,k0+i,k0+i+1,i+1))
    mesh('hood',V,F,lea)
    face=mat('face',(.010,.012,.016),.35); mesh('faceplate',[(-.135,.335,.93),(.135,.335,.93),(.135,.335,1.004),(-.135,.335,1.004)],[(0,1,2,3)],face)
    glow=mat('glow',(.8,.9,1),.4,0,Emission_Strength=1.4); glow.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.75,.88,1,1)
    red=mat('needle',(1,.2,.02),.4,0,Emission_Strength=2.); red.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.18,.01,1)
    needles=[]
    for cx in(-.078,.078):
        L_=[]
        for i in range(13): q=radians(215-250*i/12); r0=.040 if i%2 else .036; L_.append([(cx+r0*cos(q),.332,.975+r0*sin(q)),(cx+.045*cos(q),.332,.975+.045*sin(q))])
        wires('ticks',L_,.0007,glow); n_=empty('n'); n_.location=(cx,.330,.975); under(tube('nd',[(-.008,0,0),(.036,0,0)],.0010,red),n_); needles.append(n_)
    black_=mat('dark',(.012,.013,.015),.8)
    # windscreen frame
    for s in(-1,1): tube('pillar',rnd([(s*.93,.95,.90),(s*.72,.35,1.50),(s*.60,.05,1.62)],.12),.038,pl)
    for v_,n_ in((((-1.4,.46,-.6),(1.4,.46,-.6),(1.4,.46,.62),(-1.4,.46,.62)),'knee'),(((-1.4,-1.2,.30),(1.4,-1.2,.30),(1.4,.46,.30),(-1.4,.46,.30)),'floor')): mesh(n_,v_,[(0,1,2,3)],black_)
    # road outside (drawn lane lines and barrier; the surface is a CC0 photo)
    T0=os.environ.get('ROADTEX',os.path.dirname(os.path.abspath(__file__))+'/tex'); rd=mat('road',(.1,.1,.1),.9); nt=rd.node_tree; b=nt.nodes['Principled BSDF']
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); nt.links.new(tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=(.25,.25,.25)
    for f,i in(('b','Base Color'),('r','Roughness')):
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{T0}/road_{f}.jpg'); nt.links.new(mp.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],b.inputs[i])
        if f!='b': t.image.colorspace_settings.name='Non-Color'
    paint=mat('paint',(.72,.72,.70),.7); grass=mat('grass',(.060,.105,.028),.95); nt=grass.node_tree; no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.6; no.inputs['Detail'].default_value=8; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'
    tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],no.inputs['Vector']); nt.links.new(no.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=(.03,.062,.014,1); mx.inputs[7].default_value=(.13,.17,.05,1); nt.links.new(mx.outputs[2],nt.nodes['Principled BSDF'].inputs['Base Color'])
    world=empty('world'); q=lambda n,x0,x1,z,ma,y0=-20,y1=600: under(mesh(n,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],ma),world)
    q('gr',-400,400,-.05,grass); q('rd',-5.6,5.6,-.02,rd)
    q('eL',-5.15,-5.0,-.012,paint); q('eR',5.0,5.15,-.012,paint)
    V=[];F=[]
    for lx in(-1.75,1.75):
        for i in range(-2,44): y=i*12.; k=len(V); V+=[(lx-.07,y,-.011),(lx+.07,y,-.011),(lx+.07,y+4,-.011),(lx-.07,y+4,-.011)]; F.append((k,k+1,k+2,k+3))
    under(mesh('dashes',V,F,paint,False),world); galv=mat('galv',(.46,.48,.50),.42,.9)
    for s in(-1,1):
        x=s*6.3; pr=[(0,.42),(.05*-s,.47),(.05*-s,.53),(0,.58),(.05*-s,.63),(.05*-s,.69),(0,.74)]; V=[(x+a,y,z) for y in(-20,520) for a,z in pr]; k=len(pr)
        under(mesh('rail',V,[(i,i+1,i+1+k,i+k) for i in range(k-1)],galv,False),world)
        V=[];F=[]
        for i in range(-3,86):
            y=i*6.; k=len(V); c=x+s*.08; V+=[(c+a*.05,y+b*.05,z) for z in(-.05,.72) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; F+=[(k,k+1,k+5,k+4),(k+1,k+2,k+6,k+5),(k+2,k+3,k+7,k+6),(k+3,k,k+4,k+7),(k+4,k+5,k+6,k+7)]
        under(mesh('posts',V,F,galv,False),world)
    # tree line and hills far away
    rg=np.random.default_rng(7); tr=mat('trees',(.022,.045,.016),.95); hl=mat('hills',(.10,.16,.16),1.)
    for s in(-1,1):
        for i in range(90):
            y=rg.uniform(40,560); x=s*rg.uniform(17,60); h=rg.uniform(3,6.5); o=bpy.data.objects.new('t',None)
            if not i and s<0:
                bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); T_=bpy.context.object; T_.data.materials.append(tr); TM=T_.data
                for v in TM.vertices: v.co*=1+.22*(sin(v.co.x*7+1)*sin(v.co.y*8)*sin(v.co.z*6+2))+rg.normal(0,.035)
                T_.hide_render=True
            o=bpy.data.objects.new('t',TM); col.objects.link(o); o.scale=(h*.55,h*.55,h*.62); o.location=(x,y,h*.5); o.rotation_euler=(0,0,rg.uniform(0,6)); under(o,world)
    V=[];F=[];xs=np.linspace(-700,700,120)
    for i,x in enumerate(xs): z=26+16*sin(x*.011+1)+9*sin(x*.027)+4*sin(x*.06+2); V+=[(x,640,-2),(x,640,z)]
    for i in range(119): F.append((2*i,2*i+2,2*i+3,2*i+1))
    mesh('hills',V,F,hl)
    lamp('AREA','cab',5.5,(-.5,-.75,1.55),(0,0,.95),.7,(1,.97,.92)); lamp('AREA','cab2',3,(.7,-.3,1.5),(0,.1,.9),.5,(.85,.93,1))
    VEL=30.5       # 110 km/h
    def pose(n,t):
        sw.rotation_quaternion=BQ@Matrix.Rotation(radians(P.swheel(n,t)),4,'Y').to_quaternion()
        a,b=P.S[n]; u=(t-a)/(b-a); cdv={'unwind':((0,-.60,1.22),(0,.0,.945),.50),'speed':((0,-.80,1.25),(0,.35,1.165),.80),'price':((0,-.62,1.20),(0,.0,.93),.53-.05*u)}[n]
        p,tg,wd=np.array(cdv[0]),np.array(cdv[1]),cdv[2]
        if n=='speed': p=p+[0,0,.0012*sin(t*31)+.001*sin(t*19)]
        C_.location=p; C_.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=36*np.linalg.norm(tg-p)/wd
        cd.dof.focus_distance=.70 if n!='speed' else 3.2; cd.dof.aperture_fstop={'unwind':4,'speed':9,'price':4}[n]; cd.clip_end=2000
        v=VEL if n=='speed' else 0; f=round(t*P.FPS)
        world.animation_data_clear()
        if v:
            for k in(-1,0,1): world.location=(-.0,-((v*(t-a+k/P.FPS))),0); world.keyframe_insert('location',frame=f+k)
            for fc in (world.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if hasattr(world.animation_data.action,'layers') and world.animation_data.action.layers else world.animation_data.action.fcurves):
                for kp in fc.keyframe_points: kp.interpolation='LINEAR'
        sc.render.use_motion_blur=bool(v); sc.render.motion_blur_shutter=.5; sc.frame_set(f)
        kmh=110 if n=='speed' else 0; needles[0].rotation_euler=(0,-radians(215-250*kmh/220),0); needles[1].rotation_euler=(0,-radians(215-250*(.42 if v else .13)),0)
exec(src[src.index('# ---------- render'):src.index('import time\nout=')],glob)
os.makedirs(OUT,exist_ok=True)
cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'; cy.max_bounces=int(os.environ.get('BNC',4)); sc.render.image_settings.compression=5
if os.environ.get('THR'): sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ['THR'])
if NAMES=={'unwind'}: sc.render.resolution_y=960      # lower half of a split picture
for j in jobs:
    q=j.split(':'); n=q[0]; fr=list(P.frames(n)); fr=[int(q[1])] if len(q)==2 else list(range(*[int(x) for x in q[1:]])) if len(q)>2 else fr
    for f in fr:
        fn=f'{OUT}/{f:04d}.png'
        if os.path.exists(fn) or os.path.exists(fn+'.lock'): continue
        open(fn+'.lock','w').close(); t0=time.time(); pose(n,f/P.FPS); sc.render.filepath=fn+'.tmp.png'; bpy.ops.render.render(write_still=True); os.rename(fn+'.tmp.png',fn); os.remove(fn+'.lock'); print('FRAME',n,f,round(time.time()-t0,1),flush=True)
