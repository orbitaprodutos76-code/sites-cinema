"""Liga esta pasta nas pecas prontas de ../mundo-se-dobra, sem editar nenhuma. Tudo o que muda de la para ca esta aqui."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); VELHO = os.path.join(os.path.dirname(AQUI), 'mundo-se-dobra')
sys.path[:0] = [AQUI, os.path.join(AQUI, 'referencia'), VELHO, os.path.join(VELHO, 'referencia')]
os.environ.setdefault('CACHE', os.path.join(AQUI, 'cache')); CACHE = os.environ['CACHE']; os.makedirs(CACHE, exist_ok=True)
import json, numpy as np, movimento as mv, movimento15 as m15
from nucleo import *
import grama as gr, casa, ceu, letras, nome, vivo, morto, rua, cena, dobra, render, pos
P_ = json.load(open(os.path.join(AQUI, 'props.json'))); FONTE = os.path.join(VELHO, 'fontes', 'ArchivoCond-Black.ttf')
CHAO_NOVO = -.02
# desvio do roteiro, so aqui: a 1a passada vai de x=21 para x=24, senao o cortador some atras das letras no quadro 160. movimento15.py fica intacto
PASSADA_FUNDO = 24.
m15.PASSADAS[0] = m15.PASSADAS[0][:2] + (PASSADA_FUNDO,) + m15.PASSADAS[0][3:]

def _defs(fn, **k):
    """valor padrao de funcao fica preso na hora em que ela nasce: troca ali"""
    c = fn.__code__; n = c.co_varnames[:c.co_argcount]; d = list(fn.__defaults__); off = len(n) - len(d)
    for a, v in k.items(): d[n.index(a) - off] = v
    fn.__defaults__ = tuple(d)

def sol_em(lado, alt):
    ceu.SOL_LADO, ceu.SOL_ALT = lado, alt; _defs(ceu.dir_sol, alt=alt, lado=lado); _defs(ceu.sol, alt=alt, lado=lado)

def quintal():
    """cenas 2 a 4: camera parada, casa a 34 m, os dois mundos na mesma altura"""
    mv.camera = lambda f: m15.CAM; mv.CASA_X, mv.TEXTO_X = m15.CASA_X, m15.TEXTO_X; letras.ALTURA, letras.LARG_T = m15.TEXTO_ALT, m15.TEXTO_LARG; _defs(letras.letreiro, larg_total=m15.TEXTO_LARG)
    cena.CHAO = vivo.Z = nome.BASE = CHAO_NOVO; sol_em(m15.SOL_LADO, m15.SOL_ALTO)

def camera_parada(s, c=m15.CAM):
    from mathutils import Matrix
    d = bpy.data.cameras.new('cam'); d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.sensor_width = 20.25; d.lens = c[6]; d.clip_start = .02; d.clip_end = 4000; o = objeto('cam', d); fr, di, ci = m15.base(c)
    o.matrix_world = Matrix(((di[0], ci[0], -fr[0], c[0]), (di[1], ci[1], -fr[1], c[1]), (di[2], ci[2], -fr[2], c[2]), (0, 0, 0, 1))); s.camera = o; return o

def borda_viva(x, y, z=0.):
    """a divisa entre seco e verde nao e regua: 6 a 12 cm por touceira, mais uma onda larga de quem empurra a maquina, e o mato alto do lado seco tomba por cima"""
    n = lambda e, s: np.clip((morto.campo(np.asarray(x, float), np.asarray(y, float), e, s, 2) - .5)*3.4, -1, 1); return x + .12*n(.30, 31) + .14*n(1.4, 32) - np.clip(np.asarray(z, float) - .04, 0, .30)*(.45 + .35*n(.5, 33))

class classe:
    """tudo o que nasce dentro do 'with' ganha o numero da classe, pelo material"""
    def __init__(s, n): s.n = n
    def __enter__(s): s.antes = set(m.name for m in bpy.data.materials)
    def __exit__(s, *a):
        for m in bpy.data.materials:
            if m.name not in s.antes: m.pass_index = s.n
