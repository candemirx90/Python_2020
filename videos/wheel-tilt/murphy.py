"""Body of the film car: "Murphy '92 - Low poly model" by Daniel Zhabotinsky, CC BY 4.0 (see README).
Taken off: badges, number plates, wheels, brakes, suspension. New: paint, rims, tyres, brakes, suspension (scene.py)."""
import bpy,os
import numpy as np
from mathutils import Matrix
H=os.path.dirname(os.path.abspath(__file__))
KX,K,TY=1.0535,1.0273,.4997          # width, length and height scale; moves the front axle to y=-.99
RY=1.338*K+TY                        # rear axle
PAINT={'black':((.012,.013,.015),.32,.25),'silver':((.50,.52,.545),.30,.75),'red':((.42,.012,.014),.30,.15),'blue':((.012,.085,.36),.30,.3),
    'white':((.78,.78,.76),.30,0),'yellow':((.80,.42,.012),.30,0),'green':((.012,.11,.055),.30,.3),'orange':((.72,.13,.008),.30,.1),'beige':((.50,.40,.27),.30,.45)}   # colour, roughness, metal
OFF_=('Badges','Numberplate','WheelStock','Calipers','Suspension')
def black_gap(mat,ghosted): g=mat('gap',(.004,.004,.004),.8); ghosted(g,.3); return g
def polish(keep,ghosted,gap,lip):
    """dark gaps between the panels, and a smooth rolled edge around each wheel arch"""
    pts=[]
    for o in keep:
        if 'Bodymat' not in o.name: continue
        me=o.data; W=np.array(o.matrix_world); V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=np.c_[V.reshape(-1,3),np.ones(len(me.vertices))]@W.T[:,:3]
        me.materials.append(gap); E={}; key=[tuple(np.round(p,4)) for p in V]
        F=[]
        for p in me.polygons:
            q=list(p.vertices); P=V[q]; n=sum(np.cross(P[i]-P[0],P[i+1]-P[0]) for i in range(1,len(q)-1)); A=np.linalg.norm(n); L=[np.linalg.norm(P[i]-P[i-1]) for i in range(len(q))]
            ks=[tuple(sorted((key[x],key[y]))) for x,y in zip(q,q[1:]+q[:1])]; F.append((n/max(A,1e-12),A/max(max(L),1e-9),ks))
            for k in ks: E.setdefault(k,[]).append(p.index)
        if 'Body_' in o.name:      # a gap is a V-shaped groove: two narrow faces leaning towards each other
            C=[V[list(p.vertices)].mean(0) for p in me.polygons]; g=set()
            for i,(n,w,ks) in enumerate(F):
                for k in ks:
                    for j in E[k]:
                        if j!=i and max(w,F[j][1])<.0105 and np.linalg.norm(np.subtract(*k))>.008 and n@F[j][0]<.75 and (C[j]-C[i])@n>0: g|={i,j}
            for _ in range(2): g|={j for i in g for k in F[i][2] for j in E[k] if F[j][1]<.0105 and F[i][0]@F[j][0]>.97}
            for i in g: me.polygons[i].material_index=1
        E={k:len(v) for k,v in E.items()}
        if 'Body_' in o.name or 'Bumper' in o.name: pts+=[p for e,n in E.items() if n==1 for p in e]
    Q=np.array(sorted(set(pts))); Q=Q[Q[:,0]>.8]
    for y0 in(-.99,RY):
        d=np.c_[Q[:,1]-y0,Q[:,2]-.32]; r=np.hypot(*d.T); a=np.degrees(np.arctan2(d[:,1],d[:,0])); a=np.where(a<-90,a+360,a); m=(r<.425)&(a>-20)&(a<200); a,r,x=a[m],r[m],Q[m,0]
        i=np.argsort(a); a,r,x=a[i],r[i],x[i]; t=np.linspace(a[0],a[-1],120); f=np.poly1d(np.polyfit((a-90)/100,r,6)); R=f((t-90)/100); X=np.poly1d(np.polyfit((a-90)/100,x,6))((t-90)/100)
        for s in(-1,1):
            c=bpy.data.curves.new('lip','CURVE'); c.dimensions='3D'; c.bevel_depth=.0085; c.bevel_resolution=4; c.use_fill_caps=True; sp=c.splines.new('POLY'); sp.points.add(len(t)-1); sp.use_smooth=True
            for p,q,rr,xx in zip(sp.points,np.radians(t),R,X): p.co=(s*(xx-.004),y0+rr*np.cos(q),.32+rr*np.sin(q),1)
            c.materials.append(lip); o=bpy.data.objects.new('lip',c); bpy.context.scene.collection.objects.link(o)
def build(mat,ghosted,black,q=1):
    """returns the objects that vanish completely when the car turns see-through"""
    old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.environ.get('MURPHY',H+'/assets/murphy92.glb')); new=[o for o in bpy.data.objects if o not in old]
    T=Matrix.Translation((0,TY,0))@Matrix.Diagonal((KX,K,K,1))@Matrix.Rotation(-np.pi/2,4,'Z'); keep=[]; hide=[]
    for o in [o for o in new if o.type=='MESH']:
        W=T@o.matrix_world
        if any(k in o.name for k in OFF_): bpy.data.objects.remove(o); continue
        o.parent=None; o.matrix_world=W; keep.append(o)
    for o in new:
        try:
            if o.type!='MESH': bpy.data.objects.remove(o)
        except ReferenceError: pass
    lip=mat('lipP',(0,0,0),.4); polish(keep,ghosted,black_gap(mat,ghosted),lip)
    c,r,me=PAINT[os.environ.get('PAINT','black')]
    for m in {o.data.materials[0] for o in keep}:
        b=m.node_tree.nodes['Principled BSDF']; L=m.node_tree.links
        if 'Bodymat' in m.name:
            for k in('Base Color','Metallic','Roughness','Specular IOR Level'):
                for l in list(b.inputs[k].links): L.remove(l)
            b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=me; b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.035
            b.inputs['Specular IOR Level'].default_value=.5; ghosted(m,.68)
            l=lip.node_tree.nodes['Principled BSDF']
            for k in('Base Color','Roughness','Metallic','Coat Weight','Coat Roughness'): l.inputs[k].default_value=b.inputs[k].default_value
            ghosted(lip,.46)
        else: ghosted(m,.2 if 'Transperent' in m.name else 0)
    for o in keep:
        if any(k in o.name for k in('Bottom','Inner','Interior','Steering','UCB_Lights_and_Glass_0')): hide.append(o)
    return hide
