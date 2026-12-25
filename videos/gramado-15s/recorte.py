"""Camadas que se mexem: letras, cortador e folhas soltas. So a janela em volta, chao que so guarda a sombra e grama da frente que tapa o pe."""
import sys, time, json; from adapta import *
import quintal as Q
from math import pi

BORRAO = .36                                                   # palha, folhas e letras: 130 graus
BORRAO_CORTA = .25                                             # cortador: 90 graus, pedido do diretor. Com 130 o guidao virava mancha
def panoluz():
    """as duas luzes de ceu guardadas em foto de 360 graus: a camada mistura as duas na conta de luz(f)"""
    for l in ('cinza', 'ouro'):
        if os.path.exists(os.path.join(CACHE, 'pano_%s.exr' % l)): continue
        s = zera(); quintal(); render.ajusta(s, 1024, 16, 0); s.render.film_transparent = False; s.render.resolution_x, s.render.resolution_y = 2048, 1024; c = bpy.data.cameras.new('p'); c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR'; o = objeto('p', c, loc=(0, 0, 0), rot=(pi/2, 0, -pi/2)); s.camera = o; getattr(Q, 'luz_' + l)(); Q.apaga(); render.passadas(s, 'panob_' + l, 16, 16, 8); a = pos.le(os.path.join(CACHE, 'panob_%s_p00.exr' % l)); k = next(k for k in a if k.endswith('Combined')); im = a[k][..., :3]; np.save(os.path.join(CACHE, 'pano_%s.npy' % l), im); open(os.path.join(CACHE, 'pano_%s.exr' % l), 'w').close()

def luz_mista(L):
    w = bpy.data.worlds.new('misto'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); d = no(t, 'ShaderNodeTexCoord', saida=0); q = []
    for l in ('cinza', 'ouro'): im = render.imagem('pano_' + l, np.load(os.path.join(CACHE, 'pano_%s.npy' % l))); n = t.nodes.new('ShaderNodeTexEnvironment'); n.image = im; liga(t, n.inputs[0], d); q.append(V(t, n.outputs[0]))
    bg = no(t, 'ShaderNodeBackground', Color=mist(t, float(L), q[0], q[1])); o = t.nodes.new('ShaderNodeOutputWorld'); t.links.new(bg.q, o.inputs[0]); w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 512
    if L < .999: ceu.rebate(.75*(1 - L), 24., 168., (.86, .93, 1.), 70.)
    if L > .001: ceu.sol(17.*L, cor=(1., .61, .30)); ceu.rebate(.9*L, cor=(1., .90, .78))

def chao_de_sombra(f, cx, cy, rx, ry):
    """chao que so recebe sombra, um chao de cor que so devolve luz, e a grama da frente como recorte"""
    m, t = material('sombra'); fecha(t, principled(t, Base_Color=(.12, .11, .07), Roughness=1.)); o = Q.grade('sombra', np.arange(cx - rx - 1, cx + rx + 5, .2), np.arange(cy - ry - 5, cy + ry + 3, .2), lambda X, Y: Q.relevo(X, Y) + .028, m); o.is_shadow_catcher = True
    v = float(np.mean(m15.hora_verde(np.linspace(max(cx - 1.5, 4.9), cx + 1.5, 9)[:, None], np.linspace(cy - ry*.6, cy + ry*.6, 9)[None]) < f)); m, t = material('devolve'); c = np.array((.150, .120, .078))*(1 - v) + np.array((.050, .085, .022))*v; fecha(t, principled(t, Base_Color=tuple(c), Roughness=1.)); q = objeto('devolve', malha('devolve', [(cx - 14, cy - 18, -.03), (cx + 14, cy - 18, -.03), (cx + 14, cy + 18, -.03), (cx - 14, cy + 18, -.03)], [(0, 1, 2, 3)], m)); q.visible_camera = False; q.visible_shadow = False

def grama_recorte(f, x0, x1, y0, y1):
    """a mesma grama das placas, invisivel mas tapando o que esta atras dela"""
    G, M, F = Q.pecas_secas(); pt = Q.pontos_secos(); os_ = []
    def filtra(P, seca_): T = m15.hora_verde(borda_viva(P[:, 0], P[:, 1]), P[:, 1]); return (P[:, 0] > x0) & (P[:, 0] < x1) & (P[:, 1] > y0) & (P[:, 1] < y1) & ((T > f) if seca_ else (T <= f))
    for a, pc in (('grama', G), ('mato', M)):
        k = filtra(pt[a]['P'], True)
        if k.any(): os_.append(Q.planta('rec_' + a, pt[a], pc, k)); [setattr(o, 'is_holdout', True) for o in pc.objects]
    n = Q.pontos_novos(); c = n['P'] + np.c_[np.full(len(n['P']), .65), np.where(n['E'][:, 1] < 0, -.65, .65), np.zeros(len(n['P']))]; k = filtra(c, False)
    if k.any(): d = np.hypot(c[k][:, 0] - m15.CAM[0], c[k][:, 1]); N = Q.pecas_novas(tuple(np.unique(np.digitize(d, (7.2, 15., 34.))))); os_.append(Q.planta('rec_nova', n, N, k)); [setattr(o, 'is_holdout', True) for o in N.objects]
    for o in os_: o.is_holdout = True

CAUDA = 26                                                         # quadros em que ainda ha grama no ar depois que o cortador saiu
def jato(f, q_=None):
    """grama picada pela saida do lado direito e restos secos pela frente. Cada lamina nasce uma vez, cai de verdade e so some depois de pousar"""
    a, b, xp, s, _, _ = q_ or next(p for p in m15.PASSADAS if p[0] <= f <= p[1]); pa = m15._ponta(xp); dir_ = 1. if s > 0 else -1.; from letreiro import voa, solta, fio
    def lote(nome_, n, semente, pc, np_, onde, v0, arr, esc):
        rng = np.random.default_rng(int(a) + semente); q = rng.uniform(a, b, n); y = s*(-pa + 2*pa*(q - a)/(b - a)); p0 = onde(rng, n, y); v = v0(rng, n); k_ = rng.uniform(*arr, n); g0, g1, e, i = rng.random((n, 3))*6.28, rng.normal(0, 11, (n, 3)), rng.uniform(*esc, n), rng.integers(0, np_, n); dt = (f - q)/30.; P, vv, ch = voa(p0, v, np.maximum(dt, 0), k_); e = e*np.clip((voa.pouso + .28 - dt)/.25, 0, 1); k = (dt > 0) & (e > .02) & (y*s > -pa + .5)
        if k.any(): solta(nome_, P[k], vv[k], g0[k] + g1[k]*np.minimum(dt, voa.pouso)[k][:, None], e[k], i[k], pc, f)
    ma = gr.mat_grama('picada', (.95, 1., .75)); L = [gr.laminas(np.random.default_rng(j), np.zeros((1, 2)), np.zeros(1), np.full(1, 1.5), np.random.default_rng(j).normal(0, .7, 1), np.full(1, .030), np.full(1, .0034), 3, None, seco=np.full(1, .15 if j < 6 else .8)) for j in range(9)]; pc = pecas('picadas', [malha('pic%d' % j, q[0] - q[0].mean(0), q[1], ma, dict(dados=('POINT', 'FLOAT_COLOR', q[2]))) for j, q in enumerate(L)])
    lote('jato', int(200*(b - a)), 1, pc, 9, lambda r, n, y: np.c_[np.full(n, xp) + dir_*.72, y + s*(.40 + r.uniform(-.17, .17, n)), np.full(n, .19) + r.uniform(-.05, .05, n)], lambda r, n: np.c_[dir_*r.uniform(1.6, 5.6, n), s*r.normal(1.2, 1.1, n), r.uniform(.5, 3.0, n)], (2.2, 5.5), (.5, 1.5))
    mg = bpy.data.materials.get('palha_clara') or morto.mat_grama_morta(True); fc = pecas('fios_resto', [malha('fr%d' % j, *(lambda q: (q[0], q[1], mg, dict(dados=('POINT', 'FLOAT_COLOR', q[2]))))(fio(np.random.default_rng(40 + j), .07))) for j in range(6)])
    lote('resto', int(75*(b - a)), 2, fc, 6, lambda r, n, y: np.c_[xp + r.uniform(-.68, .68, n), y + s*r.uniform(.2, .95, n), np.full(n, .08)], lambda r, n: np.c_[r.normal(0, 1.1, n), s*r.uniform(.5, 4, n), r.uniform(.4, 2.4, n)], (2., 5.), (.4, 1.1))

def janela(pts, larg, folga=26):
    """caixa em pixels (1080) em volta dos pontos do mundo; devolve fracoes para o recorte do Blender"""
    X, Y, _ = m15.projeta(np.array(pts, float)); f = lambda v, m: float(np.clip(v, 0, m)); x0, x1, y0, y1 = f(X.min() - folga, m15.W), f(X.max() + folga, m15.W), f(Y.min() - folga, m15.H), f(Y.max() + folga, m15.H); return [round(v/8)*8 for v in (x0, x1, y0, y1)]

def caixa_pts(x, y, z): return [(a, b, c) for a in x for b in y for c in z]

def camada(tipo, f, larg, amostras):
    n = '%s_q%d_%d' % (tipo, f, larg); t = time.time(); s = zera(); s.render.fps = 30; quintal(); camera_parada(s); T = m15.TEXTO_LARG/2; c = m15.cortador(f); ar = False
    if tipo == 'letra':
        import letreiro as L; cai = m15.PASSADAS[1][1] < f < 254; (L.palha if f < 254 else L.folhagem)(f); x = m15.TEXTO_X; pts = caixa_pts((x - (3. if cai else .1), x + (1.6 if f < 90 or 254 <= f < 280 else 1.0)), (-T - (2.5 if cai else 1.4), T), (0, m15.TEXTO_ALT + (1.2 if cai else .12))); cai and f <= m15.PASSADAS[1][1] + CAUDA and jato(f, m15.PASSADAS[1]); chao_de_sombra(f, x, 0, 1., T); grama_recorte(f, x - 1.6, x + .25, -T - .6, T + .6)
    elif tipo == 'corta':
        import cortador as C; o = C.monta(); C.grudada(o); C.no_chao(o, f, .012); x, y, sn = c; jato(f); meio = m15.TEXTO_X == x; pts = caixa_pts((x - (3.4 if sn < 0 else 1.), x + (1. if sn < 0 else 3.4)), (y - 3.6, y + 2.2) if sn < 0 else (y - 2.6, y + 2.2), (0, 1.5))
        if meio: import letreiro as L; L.palha(f); pts += caixa_pts((x, x + .4), (-T - .9, min(T, y + 2.5)), (0, 2.1))
        chao_de_sombra(f, x, y, 2., 3.); grama_recorte(f, x - 2.2, x + .9, min(y - 3.2, -T - .6 if meio else 99), y + 3.2)
    elif tipo == 'rastro':                                             # so o que ainda cai depois que a maquina saiu do quadro
        q = [p for p in m15.PASSADAS if p[1] < f <= p[1] + CAUDA][-1]; x, sn, y = q[2], q[3], q[3]*(m15._ponta(q[2]) - 2.5); jato(f, q); pts = caixa_pts((x - (3.4 if sn < 0 else .8), x + (.8 if sn < 0 else 3.4)), (y - 3., y + 3.), (0, 1.2)); chao_de_sombra(f, x, y, 2., 3.); grama_recorte(f, x - 2.2, x + .9, y - 3.2, y + 3.2)
    elif tipo == 'ar':
        import letreiro as L; ar = True; rng = np.random.default_rng(31); mf = gr.mat_folha_seca(); FS = pecas('fa', [malha('fa%d' % k, *(lambda r: (r[0], r[1], mf, dict(dados=('POINT', 'FLOAT_COLOR', r[2]))))(gr.folha_seca(np.random.default_rng(80 + k)))) for k in range(8)]); k = 10; d = np.r_[rng.uniform(2.2, 4., 3), rng.uniform(5, 13, k - 3)]; fase = rng.random(k); u = ((f - 60)/rng.uniform(95, 150, k) + fase) % 1.; y = (.5 - u)*1.15*d*1.0; z = rng.uniform(.4, 3.2, k) + .25*np.sin(u*9 + fase*6); z = np.minimum(z, 2.4 + .3*d); v = np.c_[rng.normal(0, .3, k), -1.15*d/120*30, .9*np.cos(u*9 + fase*6)]; L.solta('folhas_ar', np.c_[1.2 + d, y, z], v, np.c_[u*21 + fase*6, u*13, u*17 + 2], rng.uniform(.8, 1.5, k), rng.integers(0, 8, k), FS, f); pts = None; s.camera.data.dof.use_dof = True; s.camera.data.dof.focus_distance = 11.; s.camera.data.dof.aperture_fstop = .9
        if m15.PASSADAS[1][0] + 8 < f < 226: mg = morto.mat_grama_morta(True); pc = pecas('fl', [malha('fl%d' % j, *(lambda q: (q[0], q[1], mg, dict(dados=('POINT', 'FLOAT_COLOR', q[2]))))(L.fio(np.random.default_rng(j)))) for j in range(8)]); k = 26; d = rng.uniform(1.0, 3.6, k); u = (rng.random(k) + f/19.) % 1.; L.solta('palha_lente', np.c_[1.2 + d, (.6 - 1.2*u)*d, 2.4 + (rng.uniform(-.8, .25, k) - .5*u*u)*d], np.c_[rng.normal(-1, .6, k), rng.uniform(-6, -2, k), rng.normal(-.5, 1, k)], rng.random((k, 3))*6.28, rng.uniform(.6, 1.2, k), rng.integers(0, 8, k), pc, f)
    luz_mista(m15.luz(f)); render.ajusta(s, larg, 32, BORRAO_CORTA if tipo == 'corta' else BORRAO); s.render.film_transparent = True; s.render.motion_blur_position = 'CENTER' if hasattr(s.render, 'motion_blur_position') else None; s.frame_set(int(f)); cx = [0, m15.W, 0, m15.H] if pts is None else janela(pts, larg); r = s.render
    if pts is not None: r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = cx[0]/m15.W, cx[1]/m15.W, 1 - cx[3]/m15.H, 1 - cx[2]/m15.H
    json.dump(cx, open(os.path.join(CACHE, n + '.json'), 'w'))
    if cx[1] - cx[0] < 16: return True
    print('MONTADA %s %.1fs janela %s' % (n, time.time() - t, cx), flush=True); t = time.time(); ok = render.passadas(s, n, amostras, 32, 8); print('FOTO %s %.1fs' % (n, time.time() - t), flush=True); return ok

if __name__ == '__main__':
    panoluz(); larg, am = int(sys.argv[1]), int(sys.argv[2])
    for a in sys.argv[3:]: tipo, f = a.split(':'); camada(tipo, int(f), larg, am)
