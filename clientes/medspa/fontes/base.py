import bpy, math, sys, time, bmesh
from mathutils import Vector, noise
def hx(h, k=1):
    c = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]
    return tuple(((x/12.92) if x <= .04045 else ((x+.055)/1.055)**2.4)*k for x in c) + (1,)
CAFE, ROSE, CHAMP = '#1E1714', '#E8C4B8', '#C9A36A'
def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.render.threads_mode = 'AUTO'
    s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'
    s.cycles.max_bounces = 6; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .03
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True
    return s
def mundo(s, cor, f):
    b = s.world.node_tree.nodes.get('Background') or s.world.node_tree.nodes.new('ShaderNodeBackground')
    b.inputs[0].default_value = cor; b.inputs[1].default_value = f
def mat(nome, cor, **k):
    m = bpy.data.materials.new(nome); m.use_nodes = True; n = m.node_tree.nodes['Principled BSDF']
    n.inputs['Base Color'].default_value = cor
    for a, v in k.items(): n.inputs[a.replace('_', ' ')].default_value = v
    return m
def seda(nome='seda', cor=ROSE, trama=900):
    m = mat(nome, hx(cor, .9), Roughness=.40, Sheen_Weight=.5, Sheen_Roughness=.3, Specular_IOR_Level=.55, Anisotropic=.8)
    t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Sheen Tint'].default_value = hx('#F6DCD0')
    uv = t.nodes.new('ShaderNodeTexCoord'); w = t.nodes.new('ShaderNodeTexNoise'); mp = t.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (trama, trama*.05, 1); w.inputs['Scale'].default_value = 1; w.inputs['Detail'].default_value = 1
    bp = t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .05; bp.inputs['Distance'].default_value = .004
    t.links.new(uv.outputs['UV'], mp.inputs['Vector']); t.links.new(mp.outputs[0], w.inputs['Vector']); t.links.new(w.outputs[0], bp.inputs['Height']); t.links.new(bp.outputs[0], b.inputs['Normal'])
    tg = t.nodes.new('ShaderNodeTangent'); tg.direction_type = 'UV_MAP'; t.links.new(tg.outputs[0], b.inputs['Tangent'])
    return m
def liga(o): bpy.context.scene.collection.objects.link(o); return o
def area(nome, pos, alvo, tam, w, cor, ty=None):
    l = bpy.data.lights.new(nome, 'AREA'); l.energy = w; l.color = cor[:3]; l.size = tam
    if ty: l.shape = 'RECTANGLE'; l.size_y = ty
    o = liga(bpy.data.objects.new(nome, l)); o.location = pos; o.rotation_euler = (Vector(alvo)-Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); return o
def camera(pos, alvo, lente=60, cima='Y'):
    c = bpy.data.cameras.new('c'); c.lens = lente; o = liga(bpy.data.objects.new('c', c)); o.location = pos
    o.rotation_euler = (Vector(alvo)-Vector(pos)).to_track_quat('-Z', cima).to_euler(); bpy.context.scene.camera = o; return o
def pano(lx, ly, r, z, fz=None, nome='pano'):
    nx, ny = int(lx/r), int(ly/r); V = []; F = []; U = []
    for j in range(ny+1):
        for i in range(nx+1):
            x, y = (i/nx-.5)*lx, (j/ny-.5)*ly; V.append((x, y, z+(fz(x, y) if fz else 0)))
    for j in range(ny):
        for i in range(nx): a = j*(nx+1)+i; F.append((a, a+1, a+nx+2, a+nx+1))
    me = bpy.data.meshes.new(nome); me.from_pydata(V, [], F); uv = me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        p.use_smooth = True
        for li in p.loop_indices:
            q = me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv = ((q.x/lx+.5), (q.y/lx+.5))
    return liga(bpy.data.objects.new(nome, me))
def roda(fim):
    s = bpy.context.scene; t = time.time()
    for f in range(1, fim+1): s.frame_set(f)
    print('simulou', fim, round(time.time()-t), 's', flush=True)
def congela(o):
    d = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(d)); n = bpy.data.objects.new(o.name+'_p', me); liga(n); bpy.data.objects.remove(o); return n
def tira(fn, w, h, sm=48):
    s = bpy.context.scene; s.render.resolution_x = w; s.render.resolution_y = h; s.cycles.samples = sm; s.render.filepath = fn; s.render.image_settings.file_format = 'PNG'
    t = time.time(); bpy.ops.render.render(write_still=True); print('render', round(time.time()-t), 's', flush=True)
