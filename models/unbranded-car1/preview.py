"""Draws preview.jpg from the GLB file itself, with the front wheels steered, to prove the file works."""
import bpy,math,os,sys
from mathutils import Vector
H=os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=H+'/unbranded-car1.glb')
for n in('FL','FR'): o=bpy.data.objects['steer_'+n]; o.rotation_mode='XYZ'; o.rotation_euler.z-=math.radians(28)
print('OBJECTS',len(bpy.data.objects),'TRIS',sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH'))
bpy.ops.mesh.primitive_plane_add(size=60); g=bpy.data.materials.new('g'); g.use_nodes=True; g.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.32,.33,.35,1); bpy.context.object.data.materials.append(g)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.82,.92,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
def area(p,e,s): l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector((0,.3,.5))-Vector(p)).to_track_quat('-Z','Y').to_euler()
area((-4,-5,5),700,3); area((5,1,4),350,4); area((-5,4,3),300,3)
c=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',c); sc.collection.objects.link(C); sc.camera=C; c.lens=50
sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.use_denoising=True; sc.render.resolution_x,sc.render.resolution_y=1280,720; sc.view_settings.look='AgX - Medium High Contrast'
sc.render.image_settings.file_format='JPEG'
for i,(p,t) in enumerate((((-4.6,-5.2,1.6),(0,.25,.62)),((5.2,5.6,1.9),(0,.5,.65)))):
    C.location=p; C.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'{sys.argv[1]}/p{i}.jpg'; bpy.ops.render.render(write_still=True)
