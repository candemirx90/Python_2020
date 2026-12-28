"""One small night scene that uses every technique in the skill. Usage: python demo.py out.png [samples] [out.glb]"""
import bpy, sys, random, math
out = sys.argv[1]; samples = int(sys.argv[2]) if len(sys.argv) > 2 else 48
random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; C = S.collection

def mat(name, color=(.8, .8, .8, 1), rough=.5, metal=0., emit=None, strength=0.):
    """PBR material: colour, roughness, metalness; emissive when a glow colour is given."""
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = color; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit: b.inputs['Emission Color'].default_value = emit; b.inputs['Emission Strength'].default_value = strength
    return m

def brick():
    """Procedural texture (no picture file) that also drives the surface relief."""
    m = mat('brick', rough=.85); t = m.node_tree; b = t.nodes['Principled BSDF']; N = t.nodes.new; L = t.links.new
    co = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (math.pi / 2, 0, 0)
    k = N('ShaderNodeTexBrick'); k.inputs['Scale'].default_value = 2.2
    k.inputs['Color1'].default_value = (.36, .09, .04, 1); k.inputs['Color2'].default_value = (.22, .05, .03, 1); k.inputs['Mortar'].default_value = (.3, .28, .25, 1)
    bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .6; bp.inputs['Distance'].default_value = .03; bp.invert = True
    L(co.outputs['Object'], mp.inputs[0]); L(mp.outputs[0], k.inputs['Vector']); L(k.outputs['Color'], b.inputs['Base Color'])
    L(k.outputs['Fac'], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal']); return m

def cobble_normal(n=512, cells=10):
    """Normal map computed in code: rounded cobbles, stored as an image like any downloaded normal map."""
    import numpy as np
    r = np.random.default_rng(2); y, x = np.mgrid[0:n, 0:n] / n * cells; h = np.full((n, n), 9.); 
    P = [(i + .5 + r.uniform(-.2, .2), j + .5 + r.uniform(-.2, .2)) for i in range(cells) for j in range(cells)]
    for a, b in P:
        dx = abs(x - a); dy = abs(y - b); h = np.minimum(h, np.minimum(dx, cells - dx) ** 2 + np.minimum(dy, cells - dy) ** 2)
    h = np.sqrt(np.clip(.36 - h, 0, None)) * .9
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * n / cells / 2; gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * n / cells / 2
    v = np.dstack([-gx, -gy, np.ones_like(h)]); v /= np.linalg.norm(v, axis=2, keepdims=True)
    im = bpy.data.images.new('cobble_normal', n, n, float_buffer=False, is_data=True)
    im.pixels.foreach_set(np.dstack([v * .5 + .5, np.ones((n, n))]).astype('f4').ravel()); im.pack(); return im

def link(name, me, m, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, me); C.objects.link(o); o.location = loc
    if m and not me.materials: me.materials.append(m)
    return o
def box(name, size, loc, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False); o.data.materials.append(m); return o

# ground: normal map + low roughness gives wet, reflecting cobbles
bpy.ops.mesh.primitive_plane_add(size=24, location=(0, 4, 0)); g = bpy.context.object; g.name = 'ground'
gm = mat('wet_cobbles', (.045, .047, .055, 1), .16); t = gm.node_tree; N = t.nodes.new; L = t.links.new
uv = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (9, 9, 1); im = N('ShaderNodeTexImage'); im.image = cobble_normal(); nm = N('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = .55
L(uv.outputs['UV'], mp.inputs[0]); L(mp.outputs[0], im.inputs[0]); L(im.outputs[0], nm.inputs['Color']); L(nm.outputs[0], t.nodes['Principled BSDF'].inputs['Normal']); g.data.materials.append(gm)

# street: two walls, glowing windows
bk = brick(); iron = mat('iron', (.03, .03, .035, 1), .35, 1.); win = mat('window', (.1, .08, .05, 1), .4, 0, (1, .55, .2, 1), 5)
for s in (-1, 1): box('wall', (1, 22, 7), (s * 4, 6, 3.5), bk)
pane = box('window', (.08, .8, 1.3), (-3.47, 0, 1.9), win).data
# instancing: every window and lamp shares one mesh
for s in (-1, 1):
    for i in range(6):
        for z in (1.9, 4.4):
            if random.random() < .6: link('window_i', pane, None, (s * 3.47, i * 2.6 - 1.5, z))
# 3D model: a street lamp built from shapes and joined into one mesh
parts = []
for r, d, z in ((.16, .25, .12), (.055, 2.7, 1.5), (.1, .08, 2.85)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=(0, 0, z), vertices=24); parts.append(bpy.context.object)
bpy.ops.mesh.primitive_cone_add(radius1=.27, radius2=.04, depth=.2, location=(0, 0, 3.38), vertices=6); parts.append(bpy.context.object)
bpy.ops.object.select_all(action='DESELECT')
for p in parts: p.select_set(True)
bpy.context.view_layer.objects.active = parts[1]; bpy.ops.object.join(); lamp = bpy.context.object; lamp.name = 'lamp'; bpy.ops.object.transform_apply(); lamp.data.materials.append(iron)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.17, location=(0, 0, 3.1)); bulb = bpy.context.object.data; bulb.materials.append(mat('bulb', emit=(1, .62, .28, 1), strength=45)); tpl = bpy.context.object
for i in range(4):
    for s in (-1, 1):
        x, y = s * 2.5, i * 4 + (s > 0) * 2; link('lamp_i', lamp.data, None, (x, y, 0)); link('bulb_i', bulb, None, (x, y, 3.1))
for o in (lamp, tpl): bpy.data.objects.remove(o)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.55, location=(.35, .6, .55), segments=64, ring_count=32); bpy.ops.object.shade_smooth(); bpy.context.object.name = 'mirror_ball'; bpy.context.object.data.materials.append(mat('chrome', (.9, .9, .92, 1), .03, 1.))

# particle system: rain, each drop an instance of one thin mesh
bpy.ops.mesh.primitive_cylinder_add(radius=.004, depth=.22, vertices=5, location=(0, 0, -20)); drop = bpy.context.object; drop.data.materials.append(mat('rain', emit=(.7, .8, 1, 1), strength=.6))
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 3, 7)); e = bpy.context.object; e.scale = (6, 12, 1); e.name = 'rain_emitter'
e.modifiers.new('rain', 'PARTICLE_SYSTEM'); p = e.particle_systems[0].settings; p.count = 5000; p.frame_start = -40; p.frame_end = 40; p.lifetime = 60
p.normal_factor = -6; p.render_type = 'OBJECT'; p.instance_object = drop; p.particle_size = 1; p.use_rotation_instance = False; e.show_instancer_for_render = False
for f in range(-40, 21): S.frame_set(f)

# volumetric fog, faint moonlight, camera
fog = bpy.data.materials.new('fog'); fog.use_nodes = True; t = fog.node_tree; t.nodes.clear(); v = t.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value = .035; o_ = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(v.outputs[0], o_.inputs['Volume']); box('fog', (7, 24, 9), (0, 5, 4.4), fog)
S.world = bpy.data.worlds.new('night'); S.world.use_nodes = True; bg = S.world.node_tree.nodes['Background']; bg.inputs[0].default_value = (.03, .06, .14, 1); bg.inputs[1].default_value = .6
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); C.objects.link(cam); cam.location = (-.5, -5.2, 1.25); cam.rotation_euler = (math.radians(91), 0, math.radians(-4)); cam.data.lens = 27; S.camera = cam

R = S.render; R.engine = 'CYCLES'; S.cycles.samples = samples; S.cycles.use_denoising = True; S.cycles.volume_bounces = 0; S.cycles.max_bounces = 5
S.view_settings.view_transform = 'AgX'; R.resolution_x, R.resolution_y = 720, 1280; R.filepath = out; R.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
dg = bpy.context.evaluated_depsgraph_get()
print('particles alive', sum(q.alive_state == 'ALIVE' for q in e.evaluated_get(dg).particle_systems[0].particles), '| lamp mesh shared by', lamp_users if (lamp_users := next(o for o in S.objects if o.name.startswith('lamp_i')).data.users) else 0, 'objects')
if len(sys.argv) > 3: bpy.ops.export_scene.gltf(filepath=sys.argv[3], export_apply=True); print('exported', sys.argv[3])
