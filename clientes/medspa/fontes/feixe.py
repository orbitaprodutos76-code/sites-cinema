# a seda se junta no botão: python feixe.py d|m largura amostras saida [semente]
import sys, os; sys.path.insert(0, '.')
from base import *
fm, lar, sm, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; cel = fm == 'm'; SE = float(sys.argv[5]) if len(sys.argv) > 5 else 2
s = limpa(); M = seda(); nz = lambda *a: noise.noise(Vector((tuple(a)+(0, 0))[:3]))
def asa(lado):
    N, K = 260, 420; V = []; F = []; U = []; C = 6.2
    for i in range(N+1):
        u = i/N; d = -.03+C*u; larg = .24+(2.6 if not cel else 2.1)*(u**1.25)*(1+.10*nz(u*2, lado, SE)); am = .05+.40*u**.75
        for j in range(K+1):
            v = j/K*2-1; w = v+.10*u*nz(u*2.2, v*1.4, SE+lado*3)
            p = .55*math.sin(w*11+2.2*nz(w*1.1, u*.8, SE+lado))+.55*nz(w*4.6, u*.9, SE+7*lado)+.22*nz(w*11, u*1.3, SE+11*lado)
            z = am*(math.copysign(abs(p)**.85, p)); cai = -.55*u*u*(1-.3*v)*(0 if cel else 1); borda = -.35*max(0, abs(v)-.85)/.15*am
            V.append((lado*d, larg*w+cai+.20*math.sin(u*2.4+lado)*u, z+borda+.10*u*nz(u*3, v, SE)))
            U.append((u, j/K*.5))
    k = K+1; F = [(i*k+j, i*k+j+1, (i+1)*k+j+1, (i+1)*k+j) for i in range(N) for j in range(K)]
    me = bpy.data.meshes.new('asa'); me.from_pydata(V, [], F); uv = me.uv_layers.new(name='UVMap')
    for q in me.polygons:
        q.use_smooth = True
        for li in q.loop_indices: uv.data[li].uv = U[me.loops[li].vertex_index]
    o = liga(bpy.data.objects.new('asa', me)); o.modifiers.new('s', 'SMOOTH').iterations = 4; o.data.materials.append(M)
    if cel: o.rotation_euler[2] = math.radians(78)
    else: o.rotation_euler[2] = math.radians(7)
    return o
asa(-1); asa(1)
mundo(s, hx('#3a2a24'), .05); t = (0, 0, 0)
area('chave', (-3.5, 5.2, 4.2), t, 2.2, 120, hx('#FFF6F1')); bpy.data.objects['chave'].data.spread = math.radians(75)
area('contra', (4.5, -5.5, 1.8), t, 5, 60, hx('#E3B878'), .5); area('cheia', (0, 0, 9), t, 3, 16, hx('#F3D6CC'))
s.world.node_tree.nodes['Background'].inputs[0].default_value = hx(CAFE)
if cel: camera((0, 0, 15), (0, 0, 0), 60); W, H = lar, round(lar*844/390)
else: camera((0, 0, 11), (0, 0, 0), 46); W, H = lar, round(lar*.5625)
s.render.film_transparent = True; s.render.image_settings.color_mode = 'RGBA'; tira(os.path.abspath(out+'.png'), W, H, sm)
im = __import__('PIL.Image', fromlist=['x']).open(out+'.png').convert('RGBA'); b = __import__('PIL.Image', fromlist=['x']).new('RGBA', im.size, (0, 0, 0, 255)); b.alpha_composite(im); b.convert('RGB').save(out+'.png')
