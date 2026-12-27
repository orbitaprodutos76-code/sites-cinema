"""Rascunho cinza de "As marcas do filho": formas simples, amarelo so na tinta. Tudo vem de movimento_marcas.py.
python cena.py SAIDA LARG AMOSTRAS FPS quadros        ex.: python cena.py q 480 16 12 0-179"""
import bpy, sys, os, json, math, time
import numpy as np
from mathutils import Vector, Matrix
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
import movimento_marcas as m, sombras
P = json.load(open(os.path.join(A, 'props.json'))); NOME = os.environ.get('NOME', P['nome'])
SOL = np.array([.50, .30, .81]); SOL /= np.linalg.norm(SOL)
AMARELO, AZUL, NAVY, FUNDO = (.84, .47, .012), (.045, .21, .56), (.012, .024, .055), (.030, .085, .105)
S = None; G = {}
# ---------- ferramentas
def mat(n, cor, rug=.6, luz=0, metal=0):
    a = bpy.data.materials.new(n); a.use_nodes = True; b = a.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal
    if luz: b.inputs['Emission Color'].default_value = (*cor, 1); b.inputs['Emission Strength'].default_value = luz
    return a
def obj(n, d, mt=None, sombra=True):
    o = bpy.data.objects.new(n, d); S.collection.objects.link(o); mt and d.materials.append(mt); o.visible_shadow = sombra; return o
def malha(n, V, F, mt=None, sombra=True, liso=False):
    d = bpy.data.meshes.new(n); d.from_pydata([tuple(map(float, v)) for v in V], [], F); d.update(); o = obj(n, d, mt, sombra)
    if liso: [setattr(p, 'use_smooth', True) for p in d.polygons]
    return o
def caixa(n, a, b, mt, chanfro=.006, sombra=True):
    x0, y0, z0 = a; x1, y1, z1 = b; o = malha(n, [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mt, sombra)
    if chanfro: k = o.modifiers.new('b', 'BEVEL'); k.width = chanfro; k.segments = 3
    return o
def rolico(n, r, comp, mt, eixo='x', r2=None, lados=40, sombra=True):
    """cilindro centrado na origem"""
    r2 = r if r2 is None else r2; V, F = [], []; g = np.linspace(0, 2*np.pi, lados, endpoint=False)
    for s, R in ((-.5, r), (.5, r2)): V += [(s*comp, R*math.cos(a), R*math.sin(a)) for a in g]
    F = [(i, (i+1) % lados, lados+(i+1) % lados, lados+i) for i in range(lados)]+[tuple(range(lados))[::-1], tuple(range(lados, 2*lados))]
    if eixo == 'y': V = [(-b, a, c) for a, b, c in V]
    if eixo == 'z': V = [(b, c, a) for a, b, c in V]
    o = malha(n, V, F, mt, sombra); [setattr(p, 'use_smooth', len(p.vertices) == 4) for p in o.data.polygons]; return o
def tubo(n, pts, r, mt, sombra=True):
    c = bpy.data.curves.new(n, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.use_fill_caps = True; s = c.splines.new('POLY'); s.points.add(len(pts)-1); [setattr(q, 'co', (*p, 1)) for q, p in zip(s.points, pts)]; return obj(n, c, mt, sombra)
def texto(n, txt, fonte, tam, mt, fundo=.0, larg=None):
    c = bpy.data.curves.new(n, 'FONT'); c.body = txt; c.font = bpy.data.fonts.load(os.path.join(A, 'fontes', fonte+'.ttf'), check_existing=True); c.size = tam; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = fundo; o = obj(n, c, mt); S.view_layers[0].update()
    if larg and o.dimensions.x: k = larg/o.dimensions.x; c.size *= k; S.view_layers[0].update()
    return o
def nos(mt):
    t = mt.node_tree; b = t.nodes['Principled BSDF']
    def no(tipo, props={}, **e):
        k = t.nodes.new(tipo); [setattr(k, a, v) for a, v in props.items()]
        for a, v in e.items():
            q = k.inputs[int(a[1:])] if a[0] == 'i' and a[1:].isdigit() else k.inputs[a.replace('_', ' ')]
            if hasattr(v, 'bl_idname'): t.links.new(v, q)
            else: q.default_value = v
        return k
    return t, b, no
# ---------- parede com a tinta: so existe onde o rolo passou
def mat_parede():
    mt = mat('parede', (.5, .5, .5), .7); t, b, no = nos(mt); geo = no('ShaderNodeNewGeometry').outputs['Position']; s = no('ShaderNodeSeparateXYZ', i0=geo).outputs; r = no('ShaderNodeTexNoise', Vector=geo, Scale=38., Detail=4.).outputs[0]
    op = lambda o, a, c=0.: no('ShaderNodeMath', {'operation': o}, i0=a, i1=c).outputs[0]; v = lambda n, k=0.: G.setdefault(n, no('ShaderNodeValue')).outputs[0]
    x = op('ADD', s[0], op('MULTIPLY', op('SUBTRACT', r, .5), .035)); y = op('ADD', s[1], op('MULTIPLY', op('SUBTRACT', r, .5), .05))
    f1 = op('MULTIPLY', op('MULTIPLY', op('GREATER_THAN', x, .30), op('LESS_THAN', x, .772)), op('MULTIPLY', op('LESS_THAN', y, v('sobe')), op('GREATER_THAN', y, v('baixo')))); f2 = op('MULTIPLY', op('LESS_THAN', x, .305), op('GREATER_THAN', y, v('desce'))); f = op('MAXIMUM', op('MAXIMUM', f1, f2), op('MULTIPLY', op('GREATER_THAN', x, .765), v('lado')))
    manchas = no('ShaderNodeTexNoise', Vector=geo, Scale=2.6, Detail=7., Roughness=.66).outputs[0]; q = no('ShaderNodeMapRange', Value=manchas, i1=.36, i2=.66, i3=.17, i4=.40).outputs[0]
    risc = no('ShaderNodeTexNoise', Vector=no('ShaderNodeMapping', Vector=geo, Scale=(9., 1.2, 1.)).outputs[0], Scale=2.2, Detail=8., Roughness=.7).outputs[0]; q = op('SUBTRACT', q, op('MULTIPLY', op('GREATER_THAN', risc, .60), .09))
    cz = no('ShaderNodeCombineColor', i0=op('MULTIPLY', q, 1.03), i1=q, i2=op('MULTIPLY', q, .95)).outputs[0]; mx = no('ShaderNodeMix', {'data_type': 'RGBA'}, i0=f); t.links.new(cz, mx.inputs[6]); mx.inputs[7].default_value = (*AMARELO, 1); t.links.new(mx.outputs[2], b.inputs['Base Color'])
    rg = no('ShaderNodeMapRange', Value=op('MULTIPLY', f, v('molhada')), i3=.72, i4=.20).outputs[0]; t.links.new(rg, b.inputs['Roughness']); fel = no('ShaderNodeTexNoise', Vector=geo, Scale=230., Detail=2.).outputs[0]
    alto = op('ADD', op('MULTIPLY', f, .9), op('MULTIPLY', op('MULTIPLY', fel, f), .35)); alto = op('ADD', alto, op('MULTIPLY', risc, op('MULTIPLY', op('SUBTRACT', 1., f), .5))); bp = no('ShaderNodeBump', Height=alto, Strength=.55, Distance=.004).outputs[0]; t.links.new(bp, b.inputs['Normal']); return mt
def mat_nome():
    """letra que so existe atras do rolo gigante"""
    mt = mat('nome', AMARELO, .28); t, b, no = nos(mt); s = no('ShaderNodeSeparateXYZ', i0=no('ShaderNodeNewGeometry').outputs['Position']).outputs; k = G['nome_x'] = no('ShaderNodeValue'); t.links.new(no('ShaderNodeMath', {'operation': 'LESS_THAN'}, i0=s[0], i1=k.outputs[0]).outputs[0], b.inputs['Alpha']); return mt
def no_plano(u, v, z):
    """ponto do plano z visto na fracao (u, v) da tela no ultimo quadro: u da esquerda, v do alto"""
    c, a, _ = m.camera(m.DUR); f = (a-c)/np.linalg.norm(a-c); d = np.cross(f, (0, 1, 0)); d /= np.linalg.norm(d); s = np.cross(d, f); h = 36/m.LENTE; w = f+s*(.5-v)*h+d*(u-.5)*h*9/16; return c+w*(z-c[2])/w[2]
# ---------- monta tudo uma vez
def monta(larg, am, fps):
    global S; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; r = S.render; r.engine = 'CYCLES'; r.resolution_x = larg; r.resolution_y = round(larg*16/9/2)*2; r.fps = fps; r.use_motion_blur = True; r.motion_blur_shutter = .42; r.use_persistent_data = True
    c = S.cycles; c.samples = am; c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 6; c.sample_clamp_indirect = 4; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
    cz = mat('cinza', (.46, .455, .44)); claro = mat('claro', (.74, .73, .70), .45); esc = mat('escuro', (.12, .12, .125), .5); velho = mat('velho', (.40, .355, .28), .8); porta = mat('porta', (.085, .10, .105), .4); azul = mat('azul', AZUL, .55); amar = mat('amar', AMARELO, .3); navy = mat('navy', NAVY, .5); piso = mat('piso', (.30, .27, .235), .5); preto = mat('preto', (.02, .02, .02), .9); lapis = mat('lapis', (.03, .03, .034), .8); metal = mat('metal', (.55, .55, .56), .3, metal=1); mad = mat('mad', (.33, .24, .155), .55); G['bat'] = mat('bat', (.42, .41, .39), .45)
    # parede da historia, porta e batente
    malha('parede', [(-1.9, 0, 0), (2.5, 0, 0), (2.5, 2.5, 0), (-1.9, 2.5, 0)], [(0, 1, 2, 3)], mat_parede()); caixa('batE', (-.28, 0, -.03), (-.16, 2.12, .030), G['bat']); caixa('batA', (-1.27, 2.06, -.03), (-.16, 2.18, .034), G['bat']); caixa('batD', (-1.27, 0, -.03), (-1.15, 2.12, .030), G['bat']); caixa('porta', (-1.15, 0, -.02), (-.28, 2.06, .008), porta); [caixa('alm%d' % i, (-1.03, a, .0), (-.40, b, .016), porta, .01) for i, (a, b) in enumerate([(.22, .95), (1.12, 1.90)])]
    q = rolico('macaneta', .032, .05, metal, 'z'); q.location = (-.35, 1.02, .05); caixa('rodape', (-.16, 0, 0), (2.5, .11, .016), claro); caixa('faixa', (-.262, .78, .028), (-.178, 1.45, .0312), velho, 0)
    for i, y in m.IDADE.items():
        s = .0037; D = {3: [[(0, 9), (3, 10), (5.4, 8.2), (4, 5.8), (2, 5.3), (4.6, 4.7), (5.8, 2.4), (3.6, 0), (0, 1)]], 4: [[(3.8, 10), (.2, 3.6), (6.4, 3.8)], [(4.8, 6.4), (4.5, -.3)]], 5: [[(5.6, 9.8), (1.2, 9.7), (.8, 5.7), (3.6, 6.1), (5.6, 3.6), (3.6, .1), (.1, .8)]], 6: [[(5., 10), (1.6, 6.8), (.4, 2.6), (2.8, 0), (5.4, 2.2), (3.4, 4.6), (.8, 3.2)]], 7: [[(.2, 9.6), (6.2, 9.9), (3.6, 4.6), (2.4, -.2)]]}[i]
        L = [[(-.224, y+.0015*(i % 2)), (-.204, y), (-.181, y-.001)]]+[[(-.255+px*s, y-.018+py*s) for px, py in sombras.curva(d, 8, False)] for d in D]; G['risco%d' % i] = [tubo('r%d_%d' % (i, k), [(a, b, .0318) for a, b in p], .0017, lapis, False) for k, p in enumerate(L)]
    # fita: rolinho e tira
    G['fita'] = malha('fita', [(0, 0, 0)]*3, [(0, 1, 2)], azul, liso=True); G['rolinho'] = rolico('rolinho', .046, .086, azul); G['tubete'] = rolico('tubete', .030, .0875, velho); G['tubete'].parent = G['rolinho']
    # balde com o nome do cliente, em cima de um banquinho
    bx, bz = .62, .47; caixa('banco', (bx-.21, .24, bz-.21), (bx+.21, .285, bz+.21), mad); [caixa('pe%d%d' % (i, j), (bx+i*.17-.02, 0, bz+j*.17-.02), (bx+i*.17+.02, .24, bz+j*.17+.02), mad, .003) for i in (-1, 1) for j in (-1, 1)]
    q = rolico('balde', .150, .36, claro, 'y', .168, 64); q.location = (bx, .465, bz); q = rolico('beira', .176, .030, claro, 'y', None, 64); q.location = (bx, .625, bz); q = rolico('tintab', .158, .012, amar, 'y', None, 64); q.location = (bx, .640, bz)
    rot = rolico('rotulo', .1535, .20, amar, 'y', .163, 64); rot.location = (bx, .465, bz); cam0 = np.array(m.camera(3.95)[0]); g = math.atan2(cam0[0]-bx, cam0[2]-bz)
    for txt, f, w, y, k in ((NOME, 'ArchivoCond-Black', .215, .480, .0), (P['servico'], 'Montserrat-800', .175, .402, .0)):
        q = texto('rot_'+txt[:5], txt, f, .08, navy, .001, w); q.data.size = min(q.data.size, .115); S.view_layers[0].update(); bpy.context.view_layer.objects.active = q; me = bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(q); R = .1605+(y-.465)*.05
        for v in me.vertices: a = v.co.x/R+g; h = v.co.z; yy = v.co.y; v.co = (bx+(R+.0012+h)*math.sin(a), y+yy, bz+(R+.0012+h)*math.cos(a))
        me.materials.clear(); obj('rotulo_'+txt[:5], me, navy)
    v = G['balde'] = bpy.data.objects.new('balde_pai', None); S.collection.objects.link(v); [setattr(o, 'parent', v) for o in S.collection.objects if o.name in ('balde', 'beira', 'tintab', 'rotulo') or o.name.startswith('rotulo_')]
    # rolo de pintura com cabo comprido: quem pinta esta fora do quadro
    v = G['rolo'] = bpy.data.objects.new('rolo', None); S.collection.objects.link(v); la = mat('la', AMARELO, .5); t, b, no = nos(la); t.links.new(no('ShaderNodeBump', Height=no('ShaderNodeTexNoise', Scale=260., Detail=2.).outputs[0], Strength=.8, Distance=.004).outputs[0], b.inputs['Normal'])
    k = G['la'] = rolico('la', .032, m.LR, la, lados=56); k.parent = v; [setattr(rolico('tampa%d' % i, .026, .012, esc), 'parent', v) for i in (0,)]; [setattr(o, 'location', (.236*s, 0, 0)) or setattr(o, 'parent', v) for s, o in ((1, rolico('tpa', .024, .014, esc)), (-1, rolico('tpb', .024, .014, esc)))]
    G['cabo'] = bpy.data.objects.new('cabo', None); S.collection.objects.link(G['cabo']); G['cabo'].parent = v; [setattr(o, 'parent', G['cabo']) for o in (tubo('aro', [(.238, 0, 0), (.262, -.006, .004), (.268, -.03, .02), (.262, -.075, .045), (.05, -.125, .070), (0, -.15, .085), (0, -.20, .11)], .0052, metal), tubo('pega', [(0, -.19, .105), (0, -.42, .222)], .0165, esc), tubo('vara', [(0, -.38, .20), (0, -2.0, 1.02)], .0125, mad))]
    G['lombo'] = rolico('lombo', .011, m.LR-.01, amar); rg = np.random.default_rng(4); G['gotas'] = []
    for i in range(30):
        t0 = 3.50 if i < 9 else 4.43+.04*rg.random() if i < 16 else rg.uniform(4.6, 7.8); d = bpy.data.meshes.new('g'); import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=rg.uniform(.0025, .0075)); bm.to_mesh(d); bm.free(); o = obj('gota%d' % i, d, amar); [setattr(p, 'use_smooth', True) for p in d.polygons]; x, y, _ = m.rolo(t0); G['gotas'].append((o, t0, np.array([.62+rg.uniform(-.1, .1), .65, .47+rg.uniform(-.1, .1)]), np.array([rg.normal(0, .22), rg.uniform(.9, 1.7), rg.normal(.05, .22)])) if i < 9 else (o, t0, np.array([x+rg.uniform(-.22, .22), y+rg.uniform(-.02, .04), .05]), np.array([rg.normal(0, .22), rg.uniform(.0, .7), rg.uniform(.15, .55)])))
    # a casa de boneca: aberta na frente. Nada dela tampa o sol da parede
    N = False; X0, X1, Z1, HP, HC = -1.9, 2.5, 2.4, 2.5, 4.15; ex, casca = .12, mat('casca', AMARELO, .55); mid = (X0+X1)/2
    caixa('chao', (X0-ex, -.12, -.25), (X1+ex, 0, Z1), piso, .01); caixa('pE', (X0-ex, 0, -.25), (X0, HP, Z1), casca, .008, N); caixa('pD', (X1, 0, -.25), (X1+ex, HP, Z1), casca, .008, N); caixa('laje', (X0-ex, HP, -.25), (X1+ex, HP+.12, Z1), claro, .008, N)
    malha('fundo2', [(X0-ex, HP+.12, -.02), (X1+ex, HP+.12, -.02), (mid, HC, -.02)], [(0, 1, 2)], cz, N)
    for s, xa in ((1, X0-ex-.22), (-1, X1+ex+.22)):
        ya = HP+.12-.22*(HC-HP-.12)/(mid-X0+ex); d = np.array([mid-xa, HC-ya]); n = np.array([-d[1], d[0]])/np.hypot(*d)*.13*s; V = [(xa, ya), (mid, HC), (mid+n[0]*0, HC+.17), (xa+n[0], ya+n[1])]; malha('telha%d' % s, [(a, b, -.45) for a, b in V]+[(a, b, Z1+.16) for a, b in V], [(0, 1, 2, 3)[::s], (7, 6, 5, 4)[::s], (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], esc, N)
    caixa('chamine', (1.45, 3.0, -.1), (1.80, 4.25, .25), cz, .01, N); caixa('chaminet', (1.40, 4.25, -.15), (1.85, 4.33, .30), esc, .01, N)
    # moveis simples
    caixa('sofa', (1.30, .10, .25), (2.35, .42, .95), cz, .05); caixa('sofae', (1.30, .10, .12), (2.35, .85, .34), cz, .06); caixa('tapete', (.55, 0, .9), (2.2, .015, 2.0), claro, .004); caixa('quadro', (1.45, 1.25, .0), (2.15, 1.85, .03), claro, .004); caixa('quadroi', (1.51, 1.31, .02), (2.09, 1.79, .034), esc, 0)
    caixa('cama', (-.75, HP+.12, .5), (.55, HP+.42, 1.3), claro, .05); caixa('trav', (-.70, HP+.40, .6), (-.35, HP+.52, 1.2), cz, .05); caixa('estante', (.95, HP+.12, .3), (1.45, HP+.62, .6), cz, .01); caixa('degrau', (-1.3, -.12, Z1), (-.1, -.05, Z1+.35), cz, .01)
    G['luz'] = []
    for i, (p, w) in enumerate([((-1.45, 1.55, 1.1), 26), ((1.0, HP+.95, .9), 22), ((2.2, 1.45, 1.2), 24)]):
        l = bpy.data.lights.new('lamp%d' % i, 'POINT'); l.color = (1, .62, .28); l.shadow_soft_size = .12; o = obj('lamp%d' % i, l); o.location = p; bul = rolico('cup%d' % i, .13, .18, mat('cup%d' % i, (1., .72, .40), .5, .01), 'y', .08, sombra=N); bul.location = p; bul.visible_diffuse = False; G['luz'].append((l, w, bul.data.materials[0], bul)); tubo('ped%d' % i, [(p[0], p[1]-.05, p[2]), (p[0], 0 if p[1] < HP else HP+.12, p[2])], .012, esc)
    # base com telefone, mesa e pano de fundo com o nome
    zb = 2.95; caixa('base', (-2.75, -1.42, -.9), (3.35, -.12, zb), mat('base', (.045, .085, .10), .5), .05); caixa('mesa', (-40, -1.62, -3.2), (40, -1.42, 30), mat('mesa', (.13, .125, .12), .45), 0); malha('pano', [(-40, -1.62, -3.2), (40, -1.62, -3.2), (40, 40, -3.2), (-40, 40, -3.2)], [(0, 1, 2, 3)], mat('pano', FUNDO, .75))
    creme = mat('creme', (.92, .89, .82), .5); w = lambda z, f: abs(no_plano(.5+f/2, .5, z)[0]-no_plano(.5-f/2, .5, z)[0])
    tl = texto('tel', P['telefone'], 'Montserrat-800', .5, creme, .012, 5.15); tl.location = (.30, -.50, zb+.012); ch = texto('cham', P['chamada'], 'Montserrat-800', .40, creme, .010); ch.location = (.30, -1.08, zb+.012)
    zn = -3.17; linhas = NOME.split(' ', 1) if len(NOME) > 11 else [NOME]; c = no_plano(.5, .245, zn); mn = mat_nome(); mw = w(zn, .74); T = []
    for i, li in enumerate(linhas): q = texto('nome%d' % i, li, 'ArchivoCond-Black', 2.6, mn, .02, mw); q.data.size = min(q.data.size, 3.6/len(linhas) if len(linhas) > 1 else 4.4); q.location = (c[0], c[1]+(.5-i)*1.75*(len(linhas) > 1), zn); T.append(q)
    S.view_layers[0].update(); alto = max(q.location.y+q.dimensions.y/2 for q in T); la_ = max(q.dimensions.x for q in T); G['nome_faixa'] = (c[0]-la_/2-.4, c[0]+la_/2+.5); q = texto('servico', P['servico'], 'Montserrat-800', .4, creme, .015, w(zn, .50)); q.location = (c[0], alto+.62, zn); G['servico'] = q
    G['rolao'] = rolico('rolao', .34, (alto-c[1])*2+.5, la, 'y', lados=64); G['rolao'].location = (0, c[1], zn+.34); G['vara2'] = tubo('vara2', [(0, -(alto-c[1])-.2, 0), (0, -(alto-c[1])-.55, .25), (.0, -9, .9)], .07, esc); G['vara2'].parent = G['rolao']
    zl = 6.4; q = tubo('lapisg', [(-2.9, -1.23, zl), (2.6, -1.23, zl-.9)], .19, amar); d_ = np.array([5.5, 0, -.9]); d_ /= np.linalg.norm(d_); pt = np.array([2.6, -1.23, zl-.9])
    for n_, r1, r2, L, mt_, de in (('cone', .19, .055, .55, claro, 0), ('ponta', .055, .004, .17, lapis, .55), ('virola', .20, .20, -.35, metal, -5.57), ('borracha', .17, .17, -.30, azul, -5.92)): o = rolico(n_, r1, abs(L), mt_, 'x', r2, 32); o.location = tuple(pt+d_*(de+L/2)); o.rotation_euler = (0, math.atan2(-d_[2], d_[0]), 0)
    o = rolico('fitag', .62, .62, azul, 'y', None, 64); o.location = (3.9, -1.11, 4.9); o = rolico('fitagm', .40, .63, velho, 'y', None, 64); o.location = (3.9, -1.105, 4.9)
    rf = np.random.default_rng(12); Vf, Ff = [], []
    for cx, cy, rx, ry, n_ in ((.62, 1.92, .34, .15, 46), (1.05, 1.55, .20, .30, 40), (.75, .72, .25, .10, 16)):
        for _ in range(n_):
            g_, L_, w_ = rf.uniform(0, 6.28), rf.uniform(.045, .085), rf.uniform(.018, .034); c_ = np.array([cx+rf.normal(0, rx*.55), cy+rf.normal(0, ry*.55), rf.uniform(-.2, .2)]); u_, vv = np.array([math.cos(g_), math.sin(g_), .2]), np.array([-math.sin(g_), math.cos(g_), .1]); b_ = len(Vf); Vf += [c_+u_*L_*math.cos(a)+vv*w_*math.sin(a) for a in np.linspace(0, 2*np.pi, 10, endpoint=False)]; Ff.append(tuple(range(b_, b_+10)))
    o = G['folhas'] = malha('folhas', Vf, Ff, preto); o.location = tuple(SOL/SOL[2]*2.9); [setattr(o, a, False) for a in ('visible_camera', 'visible_glossy', 'visible_diffuse')]
    # sol, ceu e camera
    l = bpy.data.lights.new('sol', 'SUN'); l.angle = math.radians(1.1); o = obj('sol', l); o.rotation_euler = Vector(SOL).to_track_quat('Z', 'Y').to_euler(); G['sol'] = l; w_ = bpy.data.worlds.new('w'); S.world = w_; w_.use_nodes = True; G['ceu'] = w_.node_tree.nodes['Background']
    d = bpy.data.cameras.new('cam'); d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.lens = m.LENTE; d.clip_start = .02; d.clip_end = 200; d.dof.use_dof = True; o = obj('cam', d); o.rotation_mode = 'QUATERNION'; S.camera = o; G['cam'] = o; G['fps'] = fps
    for n in ('men', 'mae'):
        c = bpy.data.curves.new(n, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; o = obj(n, c, preto); dist = {'men': .75, 'mae': 1.05}[n]; o.location = tuple(SOL/SOL[2]*dist); [setattr(o, a, False) for a in ('visible_camera', 'visible_glossy', 'visible_diffuse', 'visible_transmission')]; G[n] = o
    for f in range(-1, int(m.DUR*fps)+2): chaves(f, f/fps)
# ---------- o que anda e borra com a velocidade vai em chave
def chaves(f, t):
    ca, al, tb = m.camera(max(0, t)); fr = Vector(al-ca).normalized(); di = fr.cross(Vector((0, 1, 0))).normalized(); al_ = di.cross(fr); q = Matrix((di, al_, -fr)).transposed().to_quaternion(); R = Matrix.Rotation(math.radians(tb), 4, 'Z'); o = G['cam']; o.location = tuple(ca); qq = (q.to_matrix().to_4x4() @ R).to_quaternion()
    if 'q' in G and qq.dot(G['q']) < 0: qq.negate()
    G['q'] = qq; o.rotation_quaternion = qq; o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion', frame=f)
    x, y, z = m.rolo(t); v = G['rolo']; v.location = (x, y, z); v.keyframe_insert('location', frame=f); G['la'].rotation_euler = (-(y/.032 if t > 4.4 else m.Y0/.032), 0, 0); G['la'].keyframe_insert('rotation_euler', frame=f)
    G['balde'].location = (0, m.queda(t), 0); G['balde'].keyframe_insert('location', frame=f)
    des = m.e(6.05, 6.5, t); G['cabo'].rotation_euler = (math.radians(-6+10*des), 0, math.radians(3-8*des)); G['cabo'].keyframe_insert('rotation_euler', frame=f)
    o = G['folhas']; b0 = SOL/SOL[2]*2.9; o.location = (b0[0]+.05*math.sin(t*1.1)+.02*math.sin(t*2.7), b0[1]+.03*math.sin(t*1.7+1), b0[2]); o.rotation_euler = (0, 0, .03*math.sin(t*1.4)); o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
    c = m.cola(t); o = G['rolinho']; ent = 1-m.e(2.06, 2.32, t); sai = m.e(3.0, 3.26, t); o.location = (-.22+.5*ent+.35*sai, c+.25*ent-.25*sai, .032+.046+.25*ent+.45*sai); o.rotation_euler = (c/.046, 0, 0); o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
    for o, t0, p, ve in G['gotas']: d = max(0, t-t0); o.location = tuple(p+ve*d+np.array([0, -4.9*d*d, 0])); o.scale = (1, 1, 1) if t0 <= t < t0+.9 else (0, 0, 0); o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)
    a, b = G['nome_faixa']; o = G['rolao']; X = a+(b-a)*m.nome(t); fo = 1-m.e(m.NOME[0]-.35, m.NOME[0], t)+m.e(m.NOME[1], m.NOME[1]+.45, t); o.location = (X+(-4.5 if t < 12.7 else 4.5)*fo, o.location.y, -3.17+.36+.4*fo); o.rotation_euler = (0, X/.34, 0); o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
# ---------- o que muda de forma e refeito em cada quadro
def tira(t):
    x0, x1 = -.2632, -.1768; topo, fim = m.FITA; Y = []
    if t < 2.32 or m.voa(t) >= .999: return [], []
    if t < 7.85: pr = [(topo-(topo-m.cola(t))*k/24, .0343) for k in range(25)]
    else:
        yp = m.solta(t); L = topo-yp; pr = [(fim+(yp-fim)*k/14, .0343) for k in range(15)] if yp-fim > .004 else []; g, y, z = math.pi/2, yp, .0343; ds = max(L, .001)/40; r = .040+.05*L; estica = 1.0+.5*math.sin(min(1, L/.3)*1.5)
        for k in range(40): g2 = min(g+ds/r, math.radians(90+118*estica/1.5)); g = g2; y += ds*math.sin(g); z += ds*abs(math.cos(g)); pr.append((y, z))
        s = m.voa(t); pr = [(y-.9*s*s+.12*s, z+1.0*s) for y, z in pr]; x0 += .55*s; x1 += .55*s
    V = [(x, y, z) for y, z in pr for x in (x0, x1)]; return V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(pr)-1)]
def quadro(f):
    t = f/G['fps']; S.frame_set(f); su, de = m.tinta(t); G['sobe'].outputs[0].default_value = su; G['desce'].outputs[0].default_value = de; G['baixo'].outputs[0].default_value = m.Y0-.03 if t < 5.6 else -1; G['lado'].outputs[0].default_value = float(t > 2.95); G['molhada'].outputs[0].default_value = 1-.75*m.e(8.3, 11., t)
    V, F = tira(t); d = G['fita'].data; d.clear_geometry(); d.from_pydata(V, [], F); d.update(); [setattr(p, 'use_smooth', True) for p in d.polygons]; [setattr(o, 'hide_render', t < 3.05) for o in G['balde'].children_recursive]; r = 2.06 < t < 3.3; G['rolinho'].hide_render = G['tubete'].hide_render = not r; vis = 3.7 < t < 8.7
    for o in (G['rolo'], *G['rolo'].children_recursive): o.hide_render = not vis
    x, y, z = m.rolo(t); o = G['lombo']; o.hide_render = not (4.42 < t < 5.98 or 6.52 < t < 8.1); o.location = (x, y+(.026 if t < 6.2 else -.026), .006)
    for i in m.IDADE:
        k = m.risco(i, t); L = G['risco%d' % i]
        for j, o in enumerate(L): a = np.clip(k*len(L)-j, 0, 1); o.hide_render = bool(a <= .01); o.data.bevel_factor_end = float(a)
    g = m.gente(t); perto = t < 2.85 or t > 8.2
    for n, fn in (('men', sombras.menino), ('mae', sombras.mae)):
        o = G[n]; C = sombras.contorno(fn(**g[n])) if perto else None; o.data.splines.clear(); o.hide_render = C is None
        if C is not None: s = o.data.splines.new('POLY'); s.points.add(len(C)-1); s.points.foreach_set('co', np.c_[C, np.zeros(len(C)), np.ones(len(C))].astype(np.float32).ravel()); s.use_cyclic_u = True
    so, pi = m.sol(t), m.piscada(t) if t < 2.3 else 1.; noite = m.e(11.3, 12.7, t); L = G['sol']; L.energy = (2.3+1.5*so)*pi*(1-.62*noite); L.color = tuple(np.array([.92, .95, 1.])*(1-so)+np.array([1., .84, .58])*so); ce = np.array([.62, .68, .76])*(1-so)+np.array([.66, .62, .60])*so; ce = ce*(1-noite)+np.array([.30, .42, .62])*noite; G['ceu'].inputs[0].default_value = (*ce, 1); G['ceu'].inputs[1].default_value = (.62-.10*so)*(.55+.45*pi)*(1-.35*noite)
    b = G['bat'].node_tree.nodes['Principled BSDF'].inputs['Base Color']; k = m.e(6.4, 7.6, t); b.default_value = (*(np.array([.40, .39, .37])*(1-k)+np.array([.80, .785, .74])*k), 1); lig = t > 11.4
    for i, (l, w, mt, bul) in enumerate(G['luz']): a = float(m.acende(i, t)) if lig else 0.; l.energy = w*a; mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 9*a
    a, c = G['nome_faixa']; G['nome_x'].outputs[0].default_value = a+(c-a)*m.nome(t) if t < m.NOME[1] else 99; G['servico'].hide_render = t < 12.95
    ca, al, _ = m.camera(t); fr = al-ca; fr /= np.linalg.norm(fr); D = G['cam'].data.dof
    if t < m.P0: D.focus_distance = float(max(.2, np.dot(al-ca, fr))); D.aperture_fstop = 5.6
    else: D.focus_distance = float(np.dot(np.array([.3, 1., 1.2])*m.e(11.05, 12.2, t)+al*(1-m.e(11.05, 12.2, t))-ca, fr)); D.aperture_fstop = 5.6*(1-m.e(11.2, 12.6, t))+.55*m.e(11.2, 12.6, t)
if __name__ == '__main__':
    pasta, larg, am, fps = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); Q = []
    for p in sys.argv[5].split(','): a, _, b = p.partition('-'); Q += range(int(a), int(b or a)+1)
    os.makedirs(pasta, exist_ok=True); t0 = time.time(); monta(larg, am, fps); print('MONTADA %.1fs' % (time.time()-t0), flush=True); S.render.image_settings.file_format = 'PNG'
    for f in Q:
        n = os.path.join(pasta, 'q%03d.png' % f)
        if os.path.exists(n): continue
        t1 = time.time(); quadro(f); S.render.filepath = os.path.abspath(n); bpy.ops.render.render(write_still=True); print('Q%d %.1fs' % (f, time.time()-t1), flush=True)
