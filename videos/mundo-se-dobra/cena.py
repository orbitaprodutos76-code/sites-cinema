"""Monta qualquer quadro do filme do zero, a partir de props.json."""
import json, os, sys
from math import radians, sin, cos, pi, tan
from nucleo import *
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, 'referencia'))
import movimento as mv, grama as gr, ceu
P_ = json.load(open(os.path.join(AQUI, 'props.json')))
CHAO = -.6                                                      # o jardim novo fica debaixo da pagina, 60 cm abaixo da rua

def camera_livre(s, pos, mira, lente, foco=None, f=4.0):
    from mathutils import Vector
    c = bpy.data.cameras.new('cam'); c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.sensor_width = 20.25; c.lens = lente; c.clip_start = .005; c.clip_end = 3000; o = objeto('cam', c, loc=pos); o.rotation_euler = (Vector(mira) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); s.camera = o
    if foco: c.dof.use_dof = True; c.dof.focus_distance = foco; c.dof.aperture_fstop = f; c.dof.aperture_blades = 7
    return o

def ajustes(q):
    if q == 'grama': return dict(borrao=0, exposicao=.45, cru=.25, bri=.08, vin=.35)
    return dict(borrao=.5)

def gramado_vivo(cam_xy, z=CHAO, perto=3.2, longe=60, rumo=0., abre=50, meio=9.):
    """placas de 1 m2: cheias perto, mais leves longe. So dentro do angulo da camera."""
    mat = gr.mat_grama(); mats = []
    for incl in (.22, -.22):
        for k in range(4):
            (V_, F_, D_), pt = gr.placa_viva(np.random.default_rng(100 + k + 50*(incl > 0)), 7200, .046, 6, incl); mats.append(malha('viva_c%d' % len(mats), V_, F_, mat, dict(dados=('POINT', 'FLOAT_COLOR', D_))))
    for incl in (.22, -.22):
        for k in range(4):
            (V_, F_, D_), pt = gr.placa_viva(np.random.default_rng(200 + k + 50*(incl > 0)), 3300, .046, 3, incl, engorda=1.45, palha=300); mats.append(malha('viva_m%d' % k, V_, F_, mat, dict(dados=('POINT', 'FLOAT_COLOR', D_))))
    for incl in (.22, -.22):
        for k in range(4):
            (V_, F_, D_), pt = gr.placa_viva(np.random.default_rng(300 + k + 50*(incl > 0)), 1000, .046, 2, incl, engorda=2.7, palha=60); mats.append(malha('viva_l%d' % k, V_, F_, mat, dict(dados=('POINT', 'FLOAT_COLOR', D_))))
    pc = pecas('viva', mats); rng = np.random.default_rng(5); cx, cy = cam_xy; g = np.arange(-longe, longe + 1); X, Y = np.meshgrid(np.floor(cx) + g, np.floor(cy) + g, indexing='ij'); X, Y = X.ravel(), Y.ravel(); d = np.hypot(X + .5 - cx, Y + .5 - cy)
    an = np.abs((np.degrees(np.arctan2(Y + .5 - cy, X + .5 - cx)) - rumo + 180) % 360 - 180); k = (d < longe) & ((an < abre) | (d < 2.2)); X, Y, d = X[k], Y[k], d[k]
    fx = (np.floor(Y/1.1).astype(int) % 2); nivel = np.where(d < perto, 0, np.where(d < meio, 1, 2)); idx = nivel*8 + fx*4 + rng.integers(0, 4, len(X)); esp = rng.random(len(X)) < .5
    esc = np.stack([np.ones(len(X)), np.where(esp, -1, 1), rng.uniform(.94, 1.1, len(X))], 1); P = np.stack([X, Y + esp, np.full(len(X), z)], 1)
    espalha('gramado', P, np.zeros((len(X), 3)), esc, idx, pc); return pc

def horizonte(cx, cy, rumo=0., abre=40., perto=50, longe=95, vao=None, n=70, z=CHAO):
    """linha de arvores e arbustos em profundidade, com um vao por onde o sol entra: vao = (rumo, meia largura)"""
    alta = pecas('alta', ceu.malhas_arvore(5, folhas=30000)); baixa = pecas('baixa', ceu.malhas_arvore(4, 41, True, folhas=12000, tam=.07)); rng = np.random.default_rng(77)
    for nome, pc, m, d0, d1, k in (('arv', alta, n, perto + 6, longe, 5), ('arb', baixa, n*2, perto, longe*.8, 4)):
        a = rumo + rng.uniform(-abre, abre, m); d = rng.uniform(d0, d1, m); fora = np.ones(m, bool) if vao is None or nome == 'arb' else np.abs(a - vao[0]) > vao[1]; a, d = np.radians(a[fora]), d[fora]; m = len(a)
        espalha(nome, np.c_[cx + d*np.cos(a), cy + d*np.sin(a), np.full(m, z)], np.c_[np.zeros((m, 2)), rng.random(m)*6.28], rng.uniform(.75, 1.25, m), rng.integers(0, k, m), pc)

def prova_grama():
    s = zera(); cx, cy = 20., 0.
    gramado_vivo((cx, cy), perto=3., meio=8., longe=46, rumo=20, abre=42)
    n = 160; g = np.linspace(-90, 90, n); X, Y = np.meshgrid(g + 40, g, indexing='ij'); i = (np.arange(n-1)[:, None]*n + np.arange(n-1)[None]).ravel(); objeto('chao', malha('chao', np.stack([X.ravel(), Y.ravel(), np.full(n*n, CHAO)], 1), np.stack([i, i+n, i+n+1, i+1], 1), gr.mat_terra()))
    rng = np.random.default_rng(9)
    # trevos em moita, folhas caidas, orvalho
    tr = [malha('trevo%d' % k, *gr.trevo(np.random.default_rng(k), 40)[:2], gr.mat_trevo(), dict(dados=('POINT', 'FLOAT_COLOR', gr.trevo(np.random.default_rng(k), 40)[2]))) for k in range(3)]
    q = np.array([(20.62, .42), (21.5, .15), (22.2, 1.2), (23.4, .5), (23.2, 2.1)]); m = len(q); espalha('trevos', np.c_[q - .12, np.full(m, CHAO)], np.c_[np.zeros((m, 2)), rng.random(m)*.4], np.full(m, .30), rng.integers(0, 3, m), pecas('trevo', tr))
    fs = [malha('fs%d' % k, *(lambda r: (r[0], r[1]))(gr.folha_seca(np.random.default_rng(60 + k))), gr.mat_folha_seca(), dict(dados=('POINT', 'FLOAT_COLOR', gr.folha_seca(np.random.default_rng(60 + k))[2]))) for k in range(6)]
    q = np.array([(20.95, .22), (21.8, .95), (22.9, .5), (23.6, 1.9), (25.5, 1.1), (27, 3.6), (22.3, 1.3)]); m = len(q); espalha('folhas', np.c_[q, np.full(m, CHAO + .036)], np.c_[rng.normal(0, .25, (m, 2)), rng.random(m)*6.28], rng.uniform(.8, 1.15, m), rng.integers(0, 6, m), pecas('fs', fs))
    horizonte(cx, cy, rumo=24, abre=30, vao=(33, 7))
    ceu.mundo_vivo(.32); ceu.sol(10.); a = radians(20); camera_livre(s, (cx, cy, CHAO + .40), (cx + cos(a), cy + sin(a), CHAO + .40 - .31), 35, foco=.95, f=4.0); return s

def monta(q, larg=540):
    if q == 'grama': return prova_grama()
    raise SystemExit('quadro ainda nao montado')
