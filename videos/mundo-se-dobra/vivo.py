"""O jardim novo: gramado listrado, casa viva, canteiros, vizinhanca ate o fim da vista."""
from math import pi, sin, cos, radians, tan
from mathutils import Matrix
from nucleo import *
import grama as gr, casa, ceu, nome, letras, rua, movimento as mv
import os, vizinhos
Z = nome.BASE
def verde(f, alto):
    """acerto fino do gramado por plano: contra o sol ele amarela, na sombra ele esfria. Alvo: storyboard/provas/grama_540.jpg"""
    return (.62, .84, .80) if alto else (.90, .90, .58) if f > 185 else (.64, .80, .98) if f < 160 else (.74, .84, .86)
SOL_FORCA, SOL_ALTO = 14., float(os.environ.get('SOLALT', 18))

def visivel(P, cam, folga=1.0, m=3.0):
    """pontos dentro do quadro (com folga), para nao montar o que ninguem ve"""
    fr, di, ci = mv.base(cam); d = np.asarray(P, float) - np.array(cam[:3]); z = d @ fr; k = cam[6]/mv.SENSOR; return (z > -m) & (np.abs(d @ di)*k < (mv.W/mv.H/2)*np.maximum(z, 0)*folga + m*k + .3) & (np.abs(d @ ci)*k < .5*np.maximum(z, 0)*folga + m*k + .3)

def barranco(x):
    """o gramado sobe os 60 cm ate a calcada numa rampa macia"""
    t = np.clip((7.2 - np.asarray(x, float))/(7.2 - mv.PG0), 0, 1); return (.55)*(t*t*(3 - 2*t))

def gramado(f, cam, fundo=190, lado=95, casa_fora=True):
    ma = gr.mat_grama(tom=verde(f, cam[2] > 20)); ps = []; niveis = ((7200, 6, 1.0, 900), (3300, 3, 1.45, 300), (1150, 2, 2.6, 60), (330, 2, 4.6, 20))
    for k, (n, seg, eng, pal) in enumerate(niveis):
        for inc in (.40, -.40):
            for j in range(4): (P, F, D), _ = gr.placa_viva(np.random.default_rng(100*k + j + (50 if inc > 0 else 0)), n, .046, seg, inc, engorda=eng, palha=pal); ps.append(malha('viva%d_%d_%d' % (k, inc > 0, j), P, F, ma, dict(dados=('POINT', 'FLOAT_COLOR', D))))
    pc = pecas('viva', ps); rng = np.random.default_rng(5); X, Y = np.meshgrid(np.arange(np.floor(mv.PG0), fundo), np.arange(-lado, lado), indexing='ij'); X, Y = X.ravel() + .8, Y.ravel().astype(float); c = np.stack([X + .5, Y + .5, np.full(len(X), Z)], 1); k = visivel(c, cam, 1.05, 1.6); X, Y, c = X[k], Y[k], c[k]
    if f > 185: k = ~nome.area_ocupada(c[:, :2], -.75); X, Y, c = X[k], Y[k], c[k]
    k = ~((X > 61) & (X < 70.2) & (np.abs(Y + .5) < 7.9)) & ~bairro_ocupado(c[:, 0], c[:, 1], .38); X, Y, c = X[k], Y[k], c[k]
    d = np.sqrt(((c - np.array(cam[:3]))**2).sum(1)); nv = np.digitize(d, (3.6, 10., 150.)); fx = (np.floor((Y + .5)/2.).astype(int) % 2); n = len(X); esp = rng.random(n) < .5
    jx, jy = rng.uniform(-.10, .10, n)*(X > 6), rng.uniform(-.16, .16, n); espalha('gramado', np.c_[X + jx, Y + esp*1.12 - .06 + jy, Z + barranco(X)], np.c_[np.zeros(n), np.arctan(barranco(X) - barranco(X + 1.)), np.zeros(n)], np.c_[np.full(n, 1.08), np.where(esp, -1.12, 1.12), rng.uniform(.92, 1.12, n)], nv*8 + fx*4 + rng.integers(0, 4, n), pc)
    x = np.r_[np.arange(mv.PG0, 9, .2), np.arange(9, 120, 1.5), np.arange(120, 760, 20)]; y = np.r_[np.arange(-760, -100, 20), np.arange(-100, 100, 2.), np.arange(100, 761, 20)]; Xg, Yg = np.meshgrid(x, y, indexing='ij'); a, b = Xg.shape; i = (np.arange(a-1)[:, None]*b + np.arange(b-1)).ravel(); objeto('terra', malha('terra', np.stack([Xg, Yg, Z + barranco(Xg) - .004], -1).reshape(-1, 3), np.stack([i, i+b, i+b+1, i+1], 1), mat_longe()))
    return ma

def mat_longe():
    """terra perto; de longe, cor media de gramado (la nao ha lamina)"""
    m, t = material('longe'); p = no(t, 'ShaderNodeNewGeometry'); d = no(t, 'ShaderNodeCameraData', saida=2); g = ruido(t, p, .05, 6, .6); f = ruido(t, p, 3., 5, .7); ter = mist(t, f, (.020, .014, .009), (.060, .042, .026)); ver = rampa(t, g*.7 + f*.3, [(.3, (.030, .052, .014)), (.6, (.058, .082, .022)), (.8, (.095, .105, .036))]); x, y, z = separa(t, p); longe = x.faixa(180., 200.).max((y.abs()).faixa(92., 98.)); fecha(t, principled(t, Base_Color=mist(t, longe, ter, ver), Roughness=.95, Specular_IOR_Level=.1)); return m

def letras_vivas(f, mg):
    import json, os; txt = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'props.json')))['texto_novo']; import morto; corte, raiz, terra = morto.mat_corte(), morto.mat_raiz(), gr.mat_terra('buraco', .6); m, t = material('amarela'); u = separa(t, atributo(t, 'dados'), True)[1]; fecha(t, no(t, 'ShaderNodeMixShader', i0=.35, i1=principled(t, Base_Color=mist(t, u, (.75, .33, .01), (.90, .62, .03)), Roughness=.5), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=(.95, .65, .04)))); amarela = m
    P = []; F = []; D = []; n = 9
    for j in range(n): a = 2*pi*j/n; b = a + .30; c = a - .30; k = len(P); P += [(0, 0, .3), (cos(c)*.7, sin(c)*.7, .22), (cos(a)*1.05, sin(a)*1.05, .10), (cos(b)*.7, sin(b)*.7, .22)]; F.append((k, k+1, k+2, k+3)); D += [(0, 0, 0, 0), (0, .8, 0, 0), (0, 1, 0, 0), (0, .8, 0, 0)]
    fl = pecas('margarida', [malha('margarida', np.array(P), F, amarela, dict(dados=('POINT', 'FLOAT_COLOR', D)))])
    for i, objs, y, w, cs in letras.letreiro(txt, True, [terra, corte, mg, raiz], 5):
        rng = np.random.default_rng(900 + i); q = np.stack([rng.uniform(0, w, 900), rng.uniform(0, letras.ALTURA, 900)], 1); q = q[letras.dentro(q, cs)][:int(12*w)]; h = len(q); e = espalha('amarelas%02d' % i, np.stack([q[:, 1], -q[:, 0], rng.uniform(.035, .058, h)], 1), rng.normal(0, .35, (h, 3)), rng.uniform(.020, .034, h), np.zeros(h, int), fl)
        for o in (*objs, e):
            o.rotation_mode = 'QUATERNION'
            for s in (f - 1, f, f + 1): M = Matrix.Translation((mv.TEXTO_X, y, Z + .03)) @ Matrix.Rotation(-pi/2*mv.texto_novo(s, i), 4, 'Y'); l, r, _ = M.decompose(); o.location = l; o.rotation_quaternion = r; o.keyframe_insert('location', frame=s); o.keyframe_insert('rotation_quaternion', frame=s)
        # buraco de onde a letra saiu
        b = malha('buraco%02d' % i, np.concatenate([np.c_[c[:, 1], -c[:, 0], np.full(len(c), 0.)] for c in cs]), [tuple(reversed(q)) for q in triangulos(cs)], terra); objeto('buraco%02d' % i, b, loc=(mv.TEXTO_X, y, Z + .052 if mv.texto_novo(f, i) > .3 else Z - .3))

def triangulos(cs):
    from mathutils import geometry, Vector; return [tuple(q) for q in geometry.tessellate_polygon([[Vector((*p, 0)) for p in c] for c in cs])]

# ---------------------------------------------------------------- moitas e canteiros
def moita(rng, ps_folha, n=210, flor=None, raio=(.45, .45, .40)):
    """junta paineis num volume redondo (malha unica)"""
    V_, F_, D_, k = [], [], [], 0; r = np.array(raio)
    for j in range(n):
        ph = np.arccos(1 - 1.75*(j + .5)/n); th = pi*(1 + 5**.5)*j; d = np.array([sin(ph)*cos(th), sin(ph)*sin(th), cos(ph)]); P, F, D = ps_folha[j % len(ps_folha)]; e = np.cross(d, [.2, .5, .84]); e /= np.linalg.norm(e); g = np.cross(d, e); c = d*r*(1 + .10*rng.normal()) + [0, 0, r[2]*.72]; s = .92; V_.append(c + (P[:, :1]*e + P[:, 1:2]*g)*s + P[:, 2:]*d); F_.append(F + k); D_.append(D); k += len(P)
    return np.concatenate(V_), np.concatenate(F_), np.concatenate(D_)

def canteiros(f, cam):
    """buxinhos redondos, hortensias e flores baixas em volta da casa, com terra escura e pedra na borda"""
    fol = [nome.folhinhas(np.random.default_rng(800 + k), 260, gordas=1.5, solto=.06) for k in range(5)]; mb = bpy.data.materials.get('buxo') or nome.mat_buxo(); at = lambda D: dict(dados=('POINT', 'FLOAT_COLOR', D)); E0, E1 = gr.esfera(2); bola = lambda q: malha('bola', np.r_[q[0], E0*[.37, .37, .33] + [0, 0, .29]], [q[1], E1 + len(q[0])], [mb, bpy.data.materials.get('miolo') or nome.mat_miolo()], at(np.r_[q[2], np.zeros((len(E0), 4))]), matidx=np.r_[np.zeros(len(q[1])), np.ones(len(E1))]); ps = [bola(moita(np.random.default_rng(810 + k), fol)) for k in range(4)]
    cores = [((.88, .84, .78), 'fb'), ((.62, .16, .22), 'fr'), ((.42, .30, .62), 'fl')]; mats = []
    for c, nm in cores: m = nome.mat_flor(c); m.name = nm; mats.append(m)
    rng = np.random.default_rng(4)
    for j, m in enumerate(mats):
        V_, F_, D_, k = [], [], [], 0
        for _ in range(26): ph = np.arccos(1 - 1.5*rng.random()); th = rng.random()*2*pi; d = np.array([sin(ph)*cos(th), sin(ph)*sin(th), cos(ph)]); A, B = nome.cabeca_hortensia(rng, rng.uniform(.06, .10), 30); q = d*[.44, .44, .38] + [0, 0, .32]; V_.append(A + q); F_.append(B + k); k += len(A); D_.append(np.c_[np.full(len(A), rng.random()), np.ones(len(A)), np.zeros((len(A), 2))])
        ps.append(malha('hort%d' % j, np.concatenate(V_), np.concatenate(F_), m, at(np.concatenate(D_))))
    pc = pecas('moitas', ps); P, I_, E = [], [], []; cx = mv.CASA_X
    def poe(x, y, i, e): P.append((x, y, Z)); I_.append(i); E.append(e)
    for y in np.r_[np.arange(-7.8, .9, .78), np.arange(6.3, 8.2, .8)]: poe(cx - 4.75 + rng.normal(0, .06), y, rng.integers(0, 4), rng.uniform(.95, 1.3))
    for y in np.r_[np.arange(-8.2, 1.0, .55), np.arange(6.2, 8.6, .55)]: j = rng.choice([0, 0, 1, 2]); x = cx - 5.55 + rng.normal(0, .08); poe(x, y, 0, .62); poe(x, y, 4 + j, .70)
    for x in np.arange(-4.2, 5.4, .95):
        for s in (-1, 1): poe(cx + x, s*8.75 + rng.normal(0, .06), rng.integers(0, 4), rng.uniform(.9, 1.4))
    for s in (-1, 1): poe(cx - 6.6, 3.45 + s*2.75, 1, 1.0)
    P = np.array(P); n = len(P); espalha('canteiros', P, np.c_[rng.normal(0, .08, (n, 2)), rng.random(n)*6.28], np.array(E), np.array(I_), pc); terra = gr.mat_terra('canteiro', .55)
    for a, b, c, d in ((cx-6.1, cx-3.9, -8.7, 1.1), (cx-6.1, cx-3.9, 5.9, 9.3), (cx-5, cx+5.6, -9.4, -7.9), (cx-5, cx+5.6, 7.9, 9.4)): objeto('ct', malha('ct', [(a, c, Z+.05), (b, c, Z+.05), (b, d, Z+.05), (a, d, Z+.05)], [(0, 1, 2, 3)], terra))
    return pc

# ---------------------------------------------------------------- vizinhanca
RUA2 = (112., 120.)                                              # rua de tras
CASAS = [(98., -27., 0.), (99., -2., pi), (97., 24., 0.), (100., 50., pi), (98., -53., 0.), (133., -44., 0.), (134., -16., pi), (132., 11., 0.), (134., 37., 0.), (133., 63., pi), (172., -58., 0.), (171., -29., pi), (173., 0., 0.), (171., 28., pi), (172., 57., 0.), (70.5, 70., 0.), (68., -70., 0.), (30., 78., pi/2), (30., -78., -pi/2)]
def bairro_ocupado(x, y, m=1.):
    r = ((x > RUA2[0] - 2.6) & (x < RUA2[1] + 2.6)) | vizinhos.ocupado(x + .5, y)
    for a, b, g in CASAS: r |= (np.abs(x - a - .5) < m*(5.6 if abs(cos(g)) > .5 else 9.)) & (np.abs(y - b) < m*(9. if abs(cos(g)) > .5 else 5.6))
    return r

TINTAS = [(.80, .69, .50), (.62, .66, .64), (.30, .40, .50), (.78, .76, .72), (.42, .20, .13), (.44, .50, .38), (.70, .54, .36), (.24, .25, .27)]
TELHAS = [(1.5, 1.4, 1.3), (1.9, 1.1, .75), (.7, .8, 1.), (2.2, 1.9, 1.5), (1.4, .72, .52), (.55, .58, .62), (1.1, .95, .8)]
def rua_de_tras(cam):
    """quarteirao do fundo: cada casa com planta, altura, cor, telhado e recuo proprios (ala em L, sobrado, garagem, puxado)"""
    rng = np.random.default_rng(14); bases = [casa.monta('viva', semente=30 + k, luz=3.6, tinta=c) for k, c in enumerate(TINTAS)]
    for i, (x, y, g) in enumerate(CASAS):
        if not visivel(np.array([(x, y, 3.)]), cam, 1.1, 22)[0]: continue
        me = bases[(i*3 + 1) % len(bases)]; tl = TELHAS[(i*5 + 2) % len(TELHAS)]; ox, oy, gg = x + rng.uniform(-2.6, 2.6), y + rng.uniform(-1.8, 1.8), g + rng.normal(0, .07); R = Matrix.Rotation(gg, 4, 'Z'); esp = rng.choice([-1, 1]); tipo = i % 5
        def parte(nm, dx, dy, giro, ex, ey, ez): v = R @ Matrix.Translation((dx, dy*esp, 0)).to_translation(); o = objeto('viz%d_%s' % (i, nm), me, loc=(ox + v[0], oy + v[1], Z), rot=(0, 0, gg + giro), esc=(ex, ey*esp, ez)); o.color = (*tl, 1)
        if tipo == 0: parte('a', 0, 0, 0, 1.05, .95, .92); parte('b', -3.6, 4.4, -pi/2*esp, .72, .62, .86)
        elif tipo == 1: parte('a', 0, 0, 0, 1.0, .72, 1.42); parte('b', .8, -8.2, 0, .78, .42, .74)
        elif tipo == 2: parte('a', 0, 0, 0, 1.18, 1.12, .84); parte('b', -4.4, -3.6, pi/2, .50, .60, .66)
        elif tipo == 3: parte('a', 0, 0, pi/2, 1.0, .80, 1.10); parte('b', 1.5, 6.6, 0, .82, .55, .80)
        else: parte('a', 0, 0, 0, 1.0, 1.06, .98); parte('b', 4.6, 3.6, pi/2, .60, .50, .72); parte('c', -4.0, -5., pi/2, .42, .36, .58)

def bairro(f, cam, alto):
    rng = np.random.default_rng(14); vizinhos.par('vivo', Z, luz=4.2); vizinhos.postes(lambda x, y: Z)
    if alto: rua_de_tras(cam)
    pm = bpy.data.collections['moitas']; P = []
    for l in (-1, 1):
        for y in np.arange(29.6, 43, .92): P.append((vizinhos.VX - 4.9, l*y, Z))
    P = np.array(P); n = len(P); P += np.c_[rng.normal(0, .12, (n, 2)), np.zeros(n)]; k = rng.random(n) < .8; P = P[k]; n = len(P); espalha('moitas_viz', P, np.c_[np.zeros((n, 2)), rng.random(n)*6.28], rng.uniform(.8, 1.7, n), rng.integers(0, 4, n), pm)
    ma, mc = bpy.data.materials['asfalto'], bpy.data.materials['calcada']; a, b = RUA2; q = lambda n, x0, x1, y0, y1, z, m: objeto(n, malha(n, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], m)); q('rua2', a, b, -200, 200, Z + .02, ma)
    for x0 in (a - 2.2, b + .9): q('cal2', x0, x0 + 1.3, -200, 200, Z + .06, mc)
    for i, (x, y, g) in enumerate(CASAS[:10]): q('ent%d' % i, *(sorted((x + (4 if x < a else -4), a if x < a else b))), y + 9.4, y + 12.6, Z + .05, mc)
    # arvores: poucas no terreno da casa, muitas em volta
    fino = pecas('alta', ceu.malhas_arvore(6, folhas=52000 if alto else 34000, tam=.095)); baixa = pecas('baixa', ceu.malhas_arvore(4, 41, True, folhas=16000, tam=.06)); P, E, I_ = [(80., 12.5, Z), (83., -10.5, Z), (90., 3., Z), (84., 27., Z), (83., -26., Z), (70., 20.5, Z), (72., -19., Z), (90., 17., Z), (92., -18., Z), (66., 54., Z), (64., -54., Z), (82., 44., Z), (81., -42., Z)], [1.1, 1.25, 1.0, 1.25, 1.35, .74, .86, 1.2, 1.1, 1.0, 1.1, 1.3, 1.2], [0, 1, 2, 3, 4, 5, 1, 2, 0, 3, 5, 1, 4]
    n = 900; x = np.r_[rng.uniform(66, 200, n), rng.uniform(4, 90, 260)]; y = np.r_[rng.uniform(-110, 110, n), rng.choice([-1, 1], 260)*rng.uniform(52, 110, 260)]; k = (~bairro_ocupado(x, y) | (not alto)) & ~((np.abs(y) < 47) & (x < 88)) & ~(alto & (x > RUA2[0] - 5) & (x < RUA2[1] + 5)); x, y = x[k], y[k]; esc = []
    for a_, b_ in zip(x, y):
        if all((a_ - p[0])**2 + (b_ - p[1])**2 > 6.4**2 for p in P) and (not alto or all((a_ - c[0])**2 + (b_ - c[1])**2 > 10.2**2 for c in CASAS)): P.append((a_, b_, Z)); E.append(rng.uniform(.80, 1.55) if alto else rng.uniform(.85, 1.35)); I_.append(rng.integers(0, 6))
    P, E, I_ = np.array(P), np.array(E), np.array(I_); n = len(P); espalha('arvores', P, np.c_[np.zeros((n, 2)), rng.random(n)*6.28], E, I_, fino)
    # do lado de ca da rua e mata do horizonte
    n = 60; x = rng.uniform(-38, -18.5, n); y = rng.choice([-1, 1], n)*rng.uniform(9, 40, n)
    if alto: q('verge', -90, -17., -200, 200, -.03, bpy.data.materials['longe']); m_ = 12*110; gx, gy = np.meshgrid(np.arange(-45, -17.4), np.arange(-55, 55), indexing='ij'); g_ = np.c_[gx.ravel(), gy.ravel(), np.full(gx.size, -.03)]; espalha('gramado_ca', g_, np.zeros((len(g_), 3)), np.ones(len(g_)), 16 + rng.integers(0, 4, len(g_)), bpy.data.collections['viva']); espalha('ca', np.c_[x, y, np.full(n, -.1)], np.c_[np.zeros((n, 2)), rng.random(n)*6.28], rng.uniform(.5, .9, n), rng.integers(0, 4, n), baixa); m2 = np.array([(-24., -19., .95), (-29., 15., 1.15), (-21.5, 23., .8), (-33., -4., .7), (-31., -30., 1.1)]); espalha('ca_alta', np.c_[m2[:, :2], np.full(5, -.1)], np.c_[np.zeros((5, 2)), rng.random(5)*6.28], m2[:, 2], np.arange(5), fino)
    n = 2600; r = 200 + 420*rng.random(n)**.8; a = rng.uniform(-pi*.42, pi*.42, n); x, y = r*np.cos(a), r*np.sin(a); espalha('mata', np.c_[x, y, np.full(n, Z)], np.c_[np.zeros((n, 2)), rng.random(n)*6.28], rng.uniform(.8, 1.45, n), rng.integers(0, 6, n), fino)
    n = 420; x = rng.uniform(56, 108, n); y = rng.uniform(-60, 60, n); k = ~bairro_ocupado(x, y) & ((np.abs(y) > 43) | (x > 89)); x, y = x[k], y[k]; n = len(x); espalha('arbustos', np.c_[x, y, np.full(n, Z)], np.c_[np.zeros((n, 2)), rng.random(n)*6.28], rng.uniform(.35, .8, n), rng.integers(0, 4, n), baixa)

def sopro(f, n=130):
    """folhas e poeira que o baque empurra por tras da camera"""
    import morto; rng = np.random.default_rng(61); mf = gr.mat_folha_seca(); at = lambda r: malha('fv%d' % r[3], r[0], r[1], mf, dict(dados=('POINT', 'FLOAT_COLOR', r[2]))); pc = pecas('folhas_v', [at((*gr.folha_seca(np.random.default_rng(80 + k)), k)) for k in range(8)]); x = rng.uniform(.5, 13, n); morto.no_ar('sopro', np.stack([x, rng.uniform(-.62, .62, n)*(x + .8), .05 + rng.random(n)**1.6*2.9*(.35 + x/13)], 1), np.c_[rng.uniform(3, 9, n), rng.normal(0, 1.2, n), rng.normal(.4, 1, n)], rng.uniform(.7, 1.45, n), rng.integers(0, 8, n), pc, f)

def monta(f):
    cam = mv.camera(f); alto = cam[2] > 20; mg = gramado(f, cam); o = objeto('casa_viva', casa.monta('viva', luz=4.2 if alto else 6.), loc=(mv.CASA_X, 0, Z)); rua.monta(False, larga=alto)
    if f > 178: nome.cercas(f, cam)
    if 158 < f < 205: letras_vivas(f, gr.mat_grama('grama_letra', (1.15, 1.25, 1.0)))
    if 166 < f < 200: sopro(f)
    ceu.rebate(2.6 if alto else 3.4 if f > 185 else 1.9); canteiros(f, cam); bairro(f, cam, alto); ceu.mundo_vivo(.32); ceu.sol(SOL_FORCA, alt=SOL_ALTO if alto else ceu.SOL_ALT)
