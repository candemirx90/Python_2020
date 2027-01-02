# Blender makes the broken stone, paint flakes and leaf used by the crash and the gutters. python chips.py out.glb
import bpy,sys,random,math
from mathutils import Vector,noise
bpy.ops.wm.read_factory_settings(use_empty=True);random.seed(11)
def done(o,n):
    o.name=o.data.name=n
    for p in o.data.polygons:p.use_smooth=False
for k in range(5): # stone: a ball cut by random planes, then roughened
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=.5);o=bpy.context.object;me=o.data
    P=[(Vector([random.gauss(0,1) for _ in range(3)]).normalized(),random.uniform(.18,.4)) for _ in range(9)]
    for v in me.vertices:
        c=v.co.copy()
        for n,d in P:
            q=c.dot(n)-d
            if q>0:c-=n*q
        v.co=c+c.normalized()*.03*noise.noise(c*7+Vector((k*9,0,0)))
    m=o.modifiers.new('d','DECIMATE');m.ratio=.35;bpy.ops.object.modifier_apply(modifier='d');done(o,f'stone{k}')
bpy.ops.mesh.primitive_grid_add(x_subdivisions=4,y_subdivisions=3,size=1);o=bpy.context.object # flake of paint, curled
for v in o.data.vertices:v.co=Vector((v.co.x*(1+.3*noise.noise(v.co*5)),v.co.y*.6*(1+.4*noise.noise(v.co*4)),.35*v.co.x**2+.05*noise.noise(v.co*6)))
done(o,'flake')
W=[0,.2,.36,.42,.38,.26,.1,0];V=[];F=[] # leaf, folded along the middle and curled up
for i,w in enumerate(W):
    x=i/(len(W)-1)-.5;z=.5*x*x
    V+=[(x,-w*.75,z+.12*w),(x,0,z),(x,w*.75,z+.15*w)]
for i in range(len(W)-1):
    for j in(0,1):a=i*3+j;F.append((a,a+3,a+4,a+1))
me=bpy.data.meshes.new('leaf');me.from_pydata(V,[],F);me.validate();o=bpy.data.objects.new('leaf',me);bpy.context.scene.collection.objects.link(o);done(o,'leaf')
bpy.ops.export_scene.gltf(filepath=sys.argv[1],export_materials='NONE',export_yup=True)
print({o.name:len(o.data.polygons) for o in bpy.data.objects})
