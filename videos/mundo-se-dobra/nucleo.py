"""Ferramentas de base: malha a partir de numpy, nos escritos como conta, espalhador de instancias.
Nada aqui sabe o que e jardim: serve para qualquer filme."""
import bpy, numpy as np

# ---------------------------------------------------------------- limpeza e colecoes
def zera():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; return s

def colecao(nome, visivel=True):
    c = bpy.data.collections.get(nome)
    if c is None:
        c = bpy.data.collections.new(nome)
        if visivel: bpy.context.scene.collection.children.link(c)
    return c

# ---------------------------------------------------------------- malha
def malha(nome, V, F, mat=None, attrs=None, liso=True, matidx=None):
    """V (n,3); F (m,3) ou (m,4), ou lista desses blocos; attrs {nome: (dominio, tipo, array)}"""
    me = bpy.data.meshes.new(nome); V = np.asarray(V, np.float32)
    blocos = [np.asarray(b, np.int32) for b in (F if isinstance(F, list) and len(F) and np.ndim(F[0]) == 2 else [F]) if len(b)]
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel())
    if blocos:
        idx = np.concatenate([b.ravel() for b in blocos]); tam = np.concatenate([np.full(len(b), b.shape[1], np.int32) for b in blocos])
        me.loops.add(len(idx)); me.loops.foreach_set('vertex_index', idx)
        me.polygons.add(len(tam)); me.polygons.foreach_set('loop_start', np.r_[0, np.cumsum(tam)[:-1]].astype(np.int32))
        if matidx is not None: me.polygons.foreach_set('material_index', np.asarray(matidx, np.int32))
    me.update(calc_edges=True)
    campo = dict(FLOAT='value', INT='value', FLOAT_VECTOR='vector', FLOAT_COLOR='color')
    for k, (dom, tipo, arr) in (attrs or {}).items():
        a = me.attributes.new(k, tipo, dom); a.data.foreach_set(campo[tipo], np.asarray(arr, np.int32 if tipo == 'INT' else np.float32).ravel())
    if blocos: me.shade_smooth() if liso else me.shade_flat()       # sem dizer nada, o Blender alisa: tabua plana vira almofada
    for m in (mat if isinstance(mat, (list, tuple)) else [mat] if mat else []): me.materials.append(m)
    return me

def objeto(nome, me, col=None, loc=(0, 0, 0), rot=(0, 0, 0), esc=(1, 1, 1)):
    o = bpy.data.objects.new(nome, me); (col or bpy.context.scene.collection).objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.scale = esc; return o

class Monte:
    """junta muitos pedacos numa malha so, com material por face"""
    def __init__(s): s.V, s.Q, s.T, s.mq, s.mt, s.n = [], [], [], [], [], 0
    def poe(s, V, F, m=0):
        V = np.asarray(V, float).reshape(-1, 3); F = np.asarray(F, int)
        (s.Q if F.shape[1] == 4 else s.T).append(F + s.n); (s.mq if F.shape[1] == 4 else s.mt).append(np.full(len(F), m)); s.V.append(V); s.n += len(V)
    def caixa(s, a, b, m=0, M=None):
        (x0, y0, z0), (x1, y1, z1) = a, b
        V = np.array([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)], float)
        s.poe(V if M is None else M(V), [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], m)
    def malha(s, nome, mats, liso=False):
        fs = [np.concatenate(b) for b in (s.Q, s.T) if b]; mi = np.concatenate([np.concatenate(b) for b in (s.mq, s.mt) if b])
        return malha(nome, np.concatenate(s.V), fs, mats, liso=liso, matidx=mi)

# ---------------------------------------------------------------- nos como conta: V(soquete) aceita + - * / e funcoes
class V:
    def __init__(s, t, q): s.t, s.q = t, q
    def _m(s, op, *a):
        n = s.t.nodes.new('ShaderNodeMath'); n.operation = op; liga(s.t, n.inputs[0], s)
        for i, v in enumerate(a): liga(s.t, n.inputs[i + 1], v)
        return V(s.t, n.outputs[0])
    def __add__(s, o): return s._m('ADD', o)
    __radd__ = __add__
    def __mul__(s, o): return s._m('MULTIPLY', o)
    __rmul__ = __mul__
    def __sub__(s, o): return s._m('SUBTRACT', o)
    def __rsub__(s, o): return s._m('MULTIPLY_ADD', -1.0, o)
    def __truediv__(s, o): return s._m('DIVIDE', o)
    def __pow__(s, o): return s._m('POWER', o)
    def __gt__(s, o): return s._m('GREATER_THAN', o)
    def __lt__(s, o): return s._m('LESS_THAN', o)
    def sen(s): return s._m('SINE')
    def cos(s): return s._m('COSINE')
    def abs(s): return s._m('ABSOLUTE')
    def fr(s): return s._m('FRACT')
    def chao(s): return s._m('FLOOR')
    def max(s, o): return s._m('MAXIMUM', o)
    def min(s, o): return s._m('MINIMUM', o)
    def faixa(s, a, b, c=0.0, d=1.0, suave=True):
        """leva [a,b] para [c,d], preso nas pontas"""
        n = s.t.nodes.new('ShaderNodeMapRange'); n.interpolation_type = 'SMOOTHSTEP' if suave else 'LINEAR'; n.clamp = True
        for i, v in enumerate((s, a, b, c, d)): liga(s.t, n.inputs[i], v)
        return V(s.t, n.outputs[0])

def liga(t, soq, v):
    if isinstance(v, V): t.links.new(v.q, soq)
    elif v is not None:
        if soq.type == 'RGBA' and len(v) == 3: v = (*v, 1)
        soq.default_value = v

def no(t, tipo, props=None, saida=0, **ins):
    """cria um no; ins usa o nome da entrada com _ no lugar de espaco, ou i0, i1... pelo indice"""
    n = t.nodes.new(tipo)
    for k, v in (props or {}).items(): setattr(n, k, v)
    for k, v in ins.items():
        s = n.inputs[int(k[1:])] if k[0] == 'i' and k[1:].isdigit() else n.inputs[k.replace('_', ' ')]; liga(t, s, v)
    return V(t, n.outputs[saida]) if saida is not None else n   # saida: indice ou nome

def mist(t, f, a, b, modo='MIX'):
    n = t.nodes.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = modo; n.clamp_factor = True
    liga(t, n.inputs[0], f); liga(t, n.inputs[6], a); liga(t, n.inputs[7], b); return V(t, n.outputs[2])

def ruido(t, vec, esc, det=3.0, rug=.55, dist=0.0, cor=False, dim='3D', w=None):
    n = t.nodes.new('ShaderNodeTexNoise'); n.noise_dimensions = dim
    if vec is not None: liga(t, n.inputs['Vector'], vec)
    if w is not None: liga(t, n.inputs['W'], w)
    n.inputs['Scale'].default_value = esc; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = rug; n.inputs['Distortion'].default_value = dist
    return V(t, n.outputs[1 if cor else 0])

def rampa(t, f, pts, modo='LINEAR'):
    n = t.nodes.new('ShaderNodeValToRGB'); n.color_ramp.interpolation = modo; e = n.color_ramp.elements
    while len(e) < len(pts): e.new(.5)
    for q, (p, c) in zip(e, pts): q.position = p; q.color = (*c, 1) if len(c) == 3 else c
    liga(t, n.inputs[0], f); return V(t, n.outputs[0])

def atributo(t, nome, tipo='GEOMETRY', saida=0):
    n = t.nodes.new('ShaderNodeAttribute'); n.attribute_type = tipo; n.attribute_name = nome; return V(t, n.outputs[saida])   # 0 cor, 1 vetor, 2 fator, 3 alfa

def separa(t, v, cor=False):
    n = t.nodes.new('ShaderNodeSeparateColor' if cor else 'ShaderNodeSeparateXYZ'); liga(t, n.inputs[0], v); return [V(t, o) for o in n.outputs[:3]]

def junta(t, x=0., y=0., z=0.):
    n = t.nodes.new('ShaderNodeCombineXYZ'); [liga(t, n.inputs[i], v) for i, v in enumerate((x, y, z))]; return V(t, n.outputs[0])

def relevo(t, altura, forca=.5, dist=.01, normal=None):
    n = t.nodes.new('ShaderNodeBump'); n.inputs['Strength'].default_value = forca; n.inputs['Distance'].default_value = dist
    liga(t, n.inputs['Height'], altura)
    if normal is not None: liga(t, n.inputs['Normal'], normal)
    return V(t, n.outputs[0])

def material(nome):
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); return m, t

def fecha(t, sup, desloc=None):
    o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(sup.q, o.inputs[0])
    if desloc is not None: t.links.new(desloc.q, o.inputs[2])

def principled(t, **k): return no(t, 'ShaderNodeBsdfPrincipled', **k)

# ---------------------------------------------------------------- espalhador de instancias (Geometry Nodes)
def nos_geo(nome, extras=()):
    g = bpy.data.node_groups.new(nome, 'GeometryNodeTree')
    g.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    e, s = g.nodes.new('NodeGroupInput'), g.nodes.new('NodeGroupOutput'); return g, e, s

def nomeado(g, nome, tipo='FLOAT'):
    n = g.nodes.new('GeometryNodeInputNamedAttribute'); n.data_type = tipo; n.inputs[0].default_value = nome; return V(g, n.outputs[0])

def espalha(nome, P, rot, esc, idx, pecas, extra=None, col=None, dobra=None):
    """P (n,3); rot (n,3) euler; esc (n,) ou (n,3); idx (n,) qual peca; pecas = colecao com as malhas.
    dobra = funcao que recebe (grupo, posicao, rotacao) e devolve as duas ja dobradas."""
    n = len(P); esc = np.asarray(esc, float); esc = np.repeat(esc[:, None], 3, 1) if esc.ndim == 1 else esc
    at = dict(rot=('POINT', 'FLOAT_VECTOR', rot), esc=('POINT', 'FLOAT_VECTOR', esc), idx=('POINT', 'INT', idx))
    if dobra: at['orig'] = ('POINT', 'FLOAT_VECTOR', P)           # a posicao muda antes do giro ser lido; o giro precisa da original
    for k, v in (extra or {}).items(): v = np.asarray(v); at[k] = ('POINT', 'FLOAT' if v.ndim == 1 else 'FLOAT_VECTOR', v)
    o = objeto(nome, malha(nome, P, [], attrs=at), col)
    g, e, s = nos_geo(nome)
    info = g.nodes.new('GeometryNodeCollectionInfo'); info.inputs[0].default_value = pecas; info.inputs[1].default_value = True; info.inputs[2].default_value = True
    r = no(g, 'FunctionNodeEulerToRotation', i0=nomeado(g, 'rot', 'FLOAT_VECTOR')); geo = V(g, e.outputs[0])
    if dobra:
        pos, r = dobra(g, nomeado(g, 'orig', 'FLOAT_VECTOR'), r)
        geo = no(g, 'GeometryNodeSetPosition', i0=geo, i2=pos)
    ip = g.nodes.new('GeometryNodeInstanceOnPoints'); g.links.new(geo.q, ip.inputs[0]); g.links.new(info.outputs[0], ip.inputs[2]); ip.inputs[3].default_value = True
    liga(g, ip.inputs[4], nomeado(g, 'idx', 'INT')); liga(g, ip.inputs[5], r); liga(g, ip.inputs[6], nomeado(g, 'esc', 'FLOAT_VECTOR'))
    g.links.new(ip.outputs[0], s.inputs[0]); o.modifiers.new('espalha', 'NODES').node_group = g; return o

def pecas(nome, malhas):
    """guarda malhas numa colecao fora da cena, na ordem dada"""
    c = colecao(nome, visivel=False)
    for i, me in enumerate(malhas): objeto('%s_%03d' % (nome, i), me, c)
    return c
