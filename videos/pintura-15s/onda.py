"""A cor que se espalha. Um grupo de nos so ('ONDA') sabe o raio do quadro; todo material pergunta a ele. A mascara sai numa passada propria ('cor'), e o preto e branco e feito na montagem."""
from adapta import *

def grupo():
    g = bpy.data.node_groups.get('ONDA')
    if g: return g
    g = bpy.data.node_groups.new('ONDA', 'ShaderNodeTree'); g.interface.new_socket('ruido', in_out='INPUT', socket_type='NodeSocketFloat')
    for n in ('cor', 'q', 'l'): g.interface.new_socket(n, in_out='OUTPUT', socket_type='NodeSocketFloat')
    e, s = g.nodes.new('NodeGroupInput'), g.nodes.new('NodeGroupOutput'); r, l = [no(g, 'ShaderNodeValue') for _ in range(2)]; r.q.node.name, l.q.node.name = 'RAIO', 'LARG'; P0 = tuple(float(v) for v in mp.P0)
    d = no(g, 'ShaderNodeVectorMath', {'operation': 'DISTANCE'}, saida=1, i0=no(g, 'ShaderNodeNewGeometry'), i1=P0); q = r - d + l*V(g, e.outputs[0])*.8; c = ((q + l)/(l*1.15)).faixa(0., 1.)
    for i, v in enumerate((c, q, l)): g.links.new(v.q, s.inputs[i])
    return g

def quadro(f):
    g = grupo(); g.nodes['RAIO'].outputs[0].default_value = float(mp.raio(f)) if f >= mp.IMPACTO else -999.; g.nodes['LARG'].outputs[0].default_value = float(mp.largura(f))

def onda(t, ruido_):
    """-> (0 antes da onda / 1 depois; metros atras da frente; espessura da frente)"""
    n = t.nodes.new('ShaderNodeGroup'); n.node_tree = grupo(); liga(t, n.inputs[0], ruido_); return [V(t, o) for o in n.outputs]

def grava(t, v):
    n = t.nodes.new('ShaderNodeOutputAOV'); n.aov_name = 'cor'; liga(t, n.inputs[1], v)

def por_peca(t, tam):
    """-1 a 1, um valor por pedaco do mundo"""
    n = no(t, 'ShaderNodeTexVoronoi', saida=1, Vector=no(t, 'ShaderNodeNewGeometry'), Scale=1./tam); return separa(t, n, True)[0]*2. - 1.
PEDACO = dict(nova=.12, capim=.12, copa2=.55, casca=.8, asfalto=1.2, calcada=1.5)
def completa(s):
    """todo material que ainda nao grava a mascara passa a gravar"""
    vl = s.view_layers[0]
    if not any(a.name == 'cor' for a in vl.aovs): a = vl.aovs.add(); a.name = 'cor'; a.type = 'VALUE'
    for m in bpy.data.materials:
        t = m.node_tree
        if t is None or any(n.bl_idname == 'ShaderNodeOutputAOV' for n in t.nodes): continue
        k = m.name.split('.')[0]; tam = next((v for a, v in PEDACO.items() if k.startswith(a)), .35); grava(t, onda(t, por_peca(t, tam))[0])
