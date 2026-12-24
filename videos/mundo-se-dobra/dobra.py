"""A DOBRA: qualquer coisa espalhada num plano que se enrola num cilindro e passa por cima da camera.
Nao sabe o que e jardim. A conta e a mesma de movimento.pagina()."""
from math import pi, cos, sin
from mathutils import Matrix, Vector
from nucleo import *
import movimento as mv

def linear(): bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
def subq(f): return (f - 1, f, f + 1)

def grupo_frente(f):
    """um so numero animado, a linha da dobra, com chave linear por quadro"""
    g = bpy.data.node_groups.new('Frente', 'GeometryNodeTree'); g.interface.new_socket('c', in_out='OUTPUT', socket_type='NodeSocketFloat')
    v = g.nodes.new('ShaderNodeValue'); o = g.nodes.new('NodeGroupOutput'); g.links.new(v.outputs[0], o.inputs[0])
    for q in subq(f): v.outputs[0].default_value = mv.frente(q); v.outputs[0].keyframe_insert('default_value', frame=q)
    return g

def dobrador(frente):
    """devolve a funcao que espalha() e folha() usam: recebe posicao (s, y, altura) e rotacao; devolve as duas ja dobradas"""
    def D(g, pos, rot=None):
        n = g.nodes.new('GeometryNodeGroup'); n.node_tree = frente; c = V(g, n.outputs[0]); s, y, alt = separa(g, pos); d = s - c; R = mv.R
        a = (d/R).max(0.).min(pi); sa, ca = a.sen(), a.cos()
        x = s.min(c) + sa*R - (d - pi*R).max(0.) - alt*sa; z = (1. - ca)*R + alt*ca; p = junta(g, x, y, z)
        if rot is None: return p, None
        gira = no(g, 'FunctionNodeAxisAngleToRotation', i0=(0, 1, 0), i1=a*-1.); r = g.nodes.new('FunctionNodeRotateRotation'); r.rotation_space = 'GLOBAL'; liga(g, r.inputs[0], rot); liga(g, r.inputs[1], gira); return p, V(g, r.outputs[0])
    return D

def folha(nome, me, dobra, col=None):
    """malha inteira que se dobra vertice a vertice"""
    o = objeto(nome, me, col); g, e, s = nos_geo(nome); p, _ = dobra(g, no(g, 'GeometryNodeInputPosition')); g.links.new(no(g, 'GeometryNodeSetPosition', i0=V(g, e.outputs[0]), i2=p).q, s.inputs[0]); o.modifiers.new('dobra', 'NODES').node_group = g; return o

def rigido(o, s, f, y=0., alt=0., local=None):
    """casa, letra, arvore: um giro so, no proprio s. local(q) = giro extra proprio (letra levantando)"""
    o.rotation_mode = 'QUATERNION'; ant = None
    for q in subq(f):
        x, z, a = mv.pagina(s, q, alt); M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(-a, 4, 'Y')
        if local: M = M @ local(q)
        l, r, e = M.decompose()
        if ant is not None and r.dot(ant) < 0: r.negate()
        ant = r; o.location = l; o.rotation_quaternion = r; o.scale = e; o.keyframe_insert('location', frame=q); o.keyframe_insert('rotation_quaternion', frame=q); o.keyframe_insert('scale', frame=q)

def camera_filme(s, f, foco=None, fstop=8.):
    """camera do filme, com chave antes e depois para o borrao sair certo"""
    c = bpy.data.cameras.new('cam'); c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.sensor_width = 20.25; c.clip_start = .004; c.clip_end = 4000; o = objeto('cam', c); o.rotation_mode = 'QUATERNION'; ant = None
    for q in subq(f):
        k = mv.camera(q); fr, di, ci = mv.base(k); r = Matrix(((di[0], ci[0], -fr[0]), (di[1], ci[1], -fr[1]), (di[2], ci[2], -fr[2]))).to_quaternion()
        if ant is not None and r.dot(ant) < 0: r.negate()
        ant = r; o.location = k[:3]; o.rotation_quaternion = r; c.lens = k[6]; o.keyframe_insert('location', frame=q); o.keyframe_insert('rotation_quaternion', frame=q); c.keyframe_insert('lens', frame=q)
    if foco: c.dof.use_dof = True; c.dof.focus_distance = foco; c.dof.aperture_fstop = fstop
    s.camera = o; return o
