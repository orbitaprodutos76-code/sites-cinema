# a seda se abre e mostra a sala: python sala.py d|m largura amostras saida
import sys, os; sys.path.insert(0, '.')
from base import *
fm, lar, sm, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; cel = fm == 'm'
s = limpa(); nz = lambda *a: noise.noise(Vector((tuple(a)+(0, 0))[:3]))
def caixa(n, c, d, m, r=.04, seg=6):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c); o = bpy.context.object; o.name = n; o.scale = d; bpy.ops.object.transform_apply(location=False, scale=True)
    b = o.modifiers.new('b', 'BEVEL'); b.width = r; b.segments = seg; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    return o
def reboco(nome, cor, r=.75, forca=.12):
    m = mat(nome, cor, Roughness=r, Specular_IOR_Level=.3); t = m.node_tree; b = t.nodes['Principled BSDF']; n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3.5; n.inputs['Detail'].default_value = 8; c = t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs['Object'], n.inputs['Vector']); bp = t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = forca; t.links.new(n.outputs[0], bp.inputs['Height']); t.links.new(bp.outputs[0], b.inputs['Normal']); return m
PAR = reboco('parede', hx('#4a382f')); NICHO = reboco('nicho', hx('#8f7464'), .8, .08); LENC = reboco('lencol', hx('#E9D3C8'), .6, .05); COURO = mat('couro', hx('#6b4f42'), Roughness=.45); OURO = mat('ouro', hx(CHAMP), Roughness=.25, Metallic=1); PISO = reboco('piso', hx('#2c211c'), .22, .02); VIDRO = mat('espelho', hx('#cbb7ab'), Roughness=.04, Metallic=1); LOUCA = mat('louca', hx('#d9c0b2'), Roughness=.5)
caixa('piso', (0, 2, -.05), (14, 14, .1), PISO, .001, 1)
# parede com nicho em arco
X0, L, A = (1.62 if not cel else .0), 1.35, 1.75
cv = bpy.data.curves.new('p', 'CURVE'); cv.dimensions = '2D'; cv.fill_mode = 'BOTH'; cv.extrude = .35
def poli(P):
    q = cv.splines.new('POLY'); q.points.add(len(P)-1)
    for a, (x, y) in zip(q.points, P): a.co = (x, y, 0, 1)
    q.use_cyclic_u = True
poli([(-7, 0), (7, 0), (7, 9), (-7, 9)]); poli([(X0-L, .0), (X0+L, .0)]+[(X0+L*math.cos(t*math.pi/40), A+L*math.sin(t*math.pi/40)) for t in range(41)])
o = liga(bpy.data.objects.new('parede', cv)); o.rotation_euler[0] = math.radians(90); o.location = (0, 4.0, 0); cv.materials.append(PAR)
caixa('fundo', (X0, 5.3, 2), (9, .1, 7), NICHO, .001, 1)
# maca com lençol, travesseiro e manta de seda
mx, my = X0+.05, 3.05
caixa('base', (mx, my, .33), (1.9, .62, .42), COURO, .05); caixa('colchao', (mx, my, .66), (2.25, .82, .20), LENC, .09, 8); tv = caixa('trav', (mx+.82, my, .83), (.46, .60, .17), LENC, .08, 8)
def manta():
    V = []; F = []; N, K = 90, 160
    for i in range(N+1):
        x = mx-1.0+.72*i/N
        for j in range(K+1):
            v = j/K*2-1; y = v*.74; d = max(0, abs(y)-.40); z = .785-min(d*1.25, .55)*1.0; yy = math.copysign(min(abs(y), .43)+.02*d, y); g = .018+.05*min(1, d*3)
            V.append((x+.04*nz(y*2, 1), my+yy-(.03 if y < 0 else 0)*0+g*math.sin(x*26+2*nz(x*3, y))*(1 if d > 0 else .15)*(-1 if y < 0 else 1), z+.012*nz(x*6, y*5, 3)))
    k = K+1; F = [(i*k+j, (i+1)*k+j, (i+1)*k+j+1, i*k+j+1) for i in range(N) for j in range(K)]
    me = bpy.data.meshes.new('m'); me.from_pydata(V, [], F); [setattr(p, 'use_smooth', True) for p in me.polygons]; me.uv_layers.new(name='UVMap'); o = liga(bpy.data.objects.new('manta', me)); o.data.materials.append(seda('seda2')); o.modifiers.new('e', 'SOLIDIFY').thickness = .012
manta()
# mesinha, vaso com ramo, espelho redondo
bpy.ops.mesh.primitive_cylinder_add(radius=.24, depth=.03, location=(mx+1.62, my-.15, .58), vertices=64); bpy.context.object.data.materials.append(OURO); bpy.ops.mesh.primitive_cylinder_add(radius=.016, depth=.58, location=(mx+1.62, my-.15, .29), vertices=24); bpy.context.object.data.materials.append(OURO)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.11, location=(mx+1.62, my-.15, .70), segments=48, ring_count=24); v = bpy.context.object; v.scale = (1, 1, 1.15); v.data.materials.append(LOUCA); bpy.ops.object.shade_smooth()
G = mat('ramo', hx('#3d2b22'), Roughness=.7); PE = mat('petala', hx('#EBCFC4'), Roughness=.55, Subsurface_Weight=.2)
import random; random.seed(4)
def ramo(p, d, n, r):
    c = bpy.data.curves.new('r', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; q = c.splines.new('POLY'); q.points.add(n); P = [Vector(p)]
    for i in range(n): d = (Vector(d)+Vector((random.uniform(-.3, .3), random.uniform(-.2, .2), random.uniform(-.12, .16)))).normalized(); P.append(P[-1]+d*.085)
    for a, b in zip(q.points, P): a.co = (*b, 1)
    c.materials.append(G); liga(bpy.data.objects.new('r', c)); return P, d
P, d = ramo((mx+1.62, my-.15, .78), (-.15, 0, 1), 12, .006)
for i in (4, 6, 8, 10):
    Q, _ = ramo(P[i], (random.choice((-1, 1)), 0, .7), 4, .004)
    for q in Q[2:]+[P[i+1]]:
        for _ in range(3):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.026, location=q+Vector((random.uniform(-.03, .03), random.uniform(-.03, .03), random.uniform(-.03, .03))), segments=10, ring_count=6); e = bpy.context.object; e.scale = (1, .5, .8); e.rotation_euler = (random.random()*3, random.random()*3, 0); e.data.materials.append(PE)
# cortina de seda puxada para o lado
def cortina(lado, xb, abre, prende):
    V = []; F = []; U = []; N, K = 220, 300; H = 4.4
    for i in range(N+1):
        t = i/N; z = H*(1-t)
        g = math.exp(-((z-prende)/.75)**2); larg = abre*(1-.50*g)*(1+.12*(z/H)); cx = xb+lado*(.55*abre*g)*-1*-1
        for j in range(K+1):
            v = j/K*2-1; w = v+.05*nz(v*2, z*.7, lado); p = .6*math.sin(w*19+2*nz(w*1.5, z*.35, 5+lado))+.45*nz(w*7, z*.5, lado*4+2)+.15*nz(w*18, z*.8, 3)
            V.append((cx+lado*abs(1)*0+larg*v+.10*nz(z*.8, v, 8), .75+.17*(1-.45*g)*p+.08*nz(v*3, z*1.5, 6), z)); U.append((j/K*.4, t))
    k = K+1; F = [(i*k+j, i*k+j+1, (i+1)*k+j+1, (i+1)*k+j) for i in range(N) for j in range(K)]
    me = bpy.data.meshes.new('c'); me.from_pydata(V, [], F); uv = me.uv_layers.new(name='UVMap')
    for q in me.polygons:
        q.use_smooth = True
        for li in q.loop_indices: uv.data[li].uv = U[me.loops[li].vertex_index]
    o = liga(bpy.data.objects.new('cort', me)); o.data.materials.append(SD); o.modifiers.new('s', 'SMOOTH').iterations = 3; return o
SD = seda()
if cel: cortina(-1, -1.05, .62, 1.15); cortina(1, 1.32, .34, 1.0)
else: cortina(-1, -2.12, 1.15, 1.30)
mundo(s, hx('#3a2a24'), .05)
sol = area('sol', (X0+2.6, 4.75, 3.6), (X0-.3, 4.6, .8), .5, 150, hx('#FFE2BC'), 1.2); area('nicho', (X0, 4.75, 3.0), (X0, 4.6, 0), 1.6, 34, hx('#FFE6CC'), .3)
ch = area('chave', (3.4, -1.2, 3.4), (X0-.4, 3.2, .7), .9, 62, hx('#FFEBDA')); ch.data.spread = math.radians(50); area('cort', (.8, -2.4, 3.6), (-2.2, .8, 1.6), 1.2, 105, hx('#FFF0E6')); area('contra', (-1.0, 3.6, 3.8), (-2.2, .8, 2), 1.5, 40, hx('#E3B878'))
if cel: camera((.05, -3.9, 1.35), (.05, 3, 1.42), 30, 'Y'); W, H = lar, round(lar*844/390)
else: camera((.35, -3.6, 1.28), (.35, 3, 1.22), 30, 'Y'); W, H = lar, round(lar*.5625)
bpy.context.scene.camera.data.dof.use_dof = True; bpy.context.scene.camera.data.dof.focus_distance = 6.6; bpy.context.scene.camera.data.dof.aperture_fstop = 2.2
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out+'.blend')); tira(os.path.abspath(out+'.png'), W, H, sm)
