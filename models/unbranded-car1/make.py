"""Builds unbranded car1 and writes unbranded-car1.blend, unbranded-car1.glb and preview.jpg.   python make.py"""
import bpy,os,sys,math,numpy as np
from mathutils import Matrix,Vector
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.dont_write_bytecode=True
import car,rims,tyre
OUT=H+'/unbranded-car1'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
def mat(name,c,r=.5,me=0,**k):
    x=bpy.data.materials.new(name); x.use_nodes=True; b=x.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=me
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return x
black=mat('black',(.012,.012,.013),.55); car.build(mat,lambda ma,edge:None,black,.45)
RM,CAL=rims.build(4,mat); TY=tyre.build(mat); root=bpy.data.objects.new('unbranded car1',None); col.objects.link(root)
for o in list(col.objects):
    if o is not root: o.parent=root
for n,x,y in(('FR',-.8,-.99),('FL',.8,-.99),('RR',-.8,1.72),('RL',.8,1.72)):
    hub=bpy.data.objects.new('steer_'+n,None); spin=bpy.data.objects.new('wheel_'+n,None)          # turn steer_ about z, roll wheel_ about x
    for o in(hub,spin): col.objects.link(o)
    hub.location=(x,y,.32); hub.parent=root; spin.parent=hub; side=Matrix.Rotation(math.pi,4,'Z') if x<0 else Matrix.Identity(4)
    for me in [TY]+RM: o=bpy.data.objects.new(me.name.split('.')[0]+'_'+n,me); col.objects.link(o); o.parent=spin; o.matrix_local=side
    o=bpy.data.objects.new('caliper_'+n,CAL); col.objects.link(o); o.parent=hub; o.matrix_local=side@Matrix.Rotation(0 if x<0 else math.pi,4,'X')
bpy.ops.wm.save_as_mainfile(filepath=OUT+'.blend',compress=True)
# ---- GLB: the painted-on borders become real edges, because GLB files cannot hold Blender's shader maths
def split(V,A,T,L,d,lab):
    """cut the triangles along d=0; those inside (d<0) get label lab"""
    s=d<0; k=s[T].sum(1); L=L.copy(); L[k==3]=lab; X=(k==1)|(k==2)
    if not X.any(): return V,A,T,L
    t=T[X]; l=L[X]; one=np.where(k[X]==1,1,0)[:,None]==s[t]; r=one.argmax(1); t=np.take_along_axis(t,(r[:,None]+[0,1,2])%3,1)      # first corner is the lonely one
    e=np.concatenate([t[:,[0,1]],t[:,[0,2]]]); e.sort(1); u,iv=np.unique(e,axis=0,return_inverse=True); iv=iv.ravel()
    w=(d[u[:,0]]/(d[u[:,0]]-d[u[:,1]]))[:,None]; mixv=lambda q:q[u[:,0]]*(1-w)+q[u[:,1]]*w
    n=len(V); V=np.concatenate([V,mixv(V)]); A=np.concatenate([A,mixv(A)]); m=len(t); p,q=n+iv[:m],n+iv[m:]
    a=np.stack([t[:,0],p,q],1); b=np.stack([p,t[:,1],t[:,2]],1); c=np.stack([p,t[:,2],q],1); ins=k[X]==1
    return V,A,np.concatenate([T[~X],a,b,c]),np.concatenate([L[~X],np.where(ins,lab,l),np.where(ins,l,lab),np.where(ins,l,lab)])
def bake(name,rules,mats):
    o=bpy.data.objects[name]; me=o.data; n=len(me.vertices); V=np.empty(n*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3)
    N=np.empty(n*3); me.vertex_normals.foreach_get('vector',N); keys=sorted({r[0] for r in rules}|{r[3] for r in rules if r[3]})
    A=[N.reshape(-1,3)]
    for k in keys: v=np.empty(n,'f4'); me.attributes[k].data.foreach_get('value',v); A.append(v.astype(float)[:,None])
    A=np.concatenate(A,1); at=lambda k:A[:,3+keys.index(k)]
    Q=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',Q); Q=Q.reshape(-1,4); T=np.concatenate([Q[:,[0,1,2]],Q[:,[0,2,3]]]); L=np.zeros(len(T),int)
    for key,off,lab,valid in rules:
        if valid is None: V,A,T,L=split(V,A,T,L,at(key)-off,lab)
        else:            # a thin line: cut both of its sides, keep what lies between
            base=L; ok=(at(valid)[T]>0).all(1)&(abs(at(key)[T]).min(1)<.03); V2,A2,T2,L2=split(V,A,T[ok],L[ok]+100,at(key)-off,-1); old=len(V); V,A=V2,A2
            keep=L2!=-1; Tk,Lk=T2[keep],L2[keep]-100; V,A,T3,L3=split(V,A,T2[~keep],np.full((~keep).sum(),lab),at(key)+off,-2)
            T=np.concatenate([T[~ok],Tk,T3]); near=T[:0]; L=np.concatenate([L[~ok],Lk,np.where(L3==-2,0,L3)])
    k=L!=99; T,L=T[k],L[k]; u,iv=np.unique(T,return_inverse=True); V,A,T=V[u],A[u],iv.reshape(-1,3)
    nm=bpy.data.meshes.new(name+'_baked'); nm.from_pydata(V.tolist(),[],T.tolist()); [nm.materials.append(x) for x in mats]; nm.polygons.foreach_set('material_index',L); nm.polygons.foreach_set('use_smooth',[True]*len(T)); nm.update()
    nn=A[:,:3]/np.linalg.norm(A[:,:3],axis=1)[:,None]; nm.normals_split_custom_set_from_vertices(nn.tolist()); o.data=nm; print('BAKED',name,len(T))
paint=mat('paint',(.50,.53,.56),.30,.75,Coat_Weight=1.,Coat_Roughness=.035); trim=mat('trim',(.014,.014,.015),.45); gl=mat('dark glass',(.010,.013,.016),.03,0,Coat_Weight=1.); red=mat('rear lamp',(.35,.008,.008),.08,0,Coat_Weight=1.)
gaps=[(f'g{i}',.0021,1,f'g{i}v') for i in range(1,7)]
bake('body',[('sill',0,1,None),('in',0,1,None),('gr',0,1,None),('rl',0,2,None)]+gaps+[('cut',0,99,None),('lamp',0,99,None)],[paint,trim,red])
bake('cabin',[('sw',.013,1,None),('ws',.012,1,None),('rw',.014,1,None),('sw',0,2,None),('ws',0,2,None),('rw',0,2,None),('cowl',0,1,None)],[paint,trim,gl])
for nme in('lampcover','lamphouse'):
    ma=bpy.data.materials[nme]; bake(nme,[('lamp',.0,1,None)],[ma,ma]); me=bpy.data.objects[nme].data
    import bmesh; bmm=bmesh.new(); bmm.from_mesh(me); bmesh.ops.delete(bmm,geom=[f for f in bmm.faces if f.material_index==0],context='FACES'); bmm.to_mesh(me); bmm.free()
cl=mat('clear cover',(1,1,1),.02,0,Alpha=.12); ho=mat('lamp housing',(.03,.032,.036),.25,.6)
for nme,x in(('lampcover',cl),('lamphouse',ho)):
    me=bpy.data.objects[nme].data; me.materials.clear(); me.materials.append(x); me.polygons.foreach_set('material_index',[0]*len(me.polygons))
t=bpy.data.materials['rubber'].node_tree; b=t.nodes['Principled BSDF']
for k in('Base Color','Normal'):
    for l in list(b.inputs[k].links): t.links.remove(l)
b.inputs['Base Color'].default_value=(.02,.02,.021,1)
bpy.ops.export_scene.gltf(filepath=OUT+'.glb',export_format='GLB',export_apply=True,export_yup=True,export_draco_mesh_compression_enable=False)
