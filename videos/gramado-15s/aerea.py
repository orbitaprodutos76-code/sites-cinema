"""Cena 5: o bairro visto do alto (uma vez) e o nome em cerca viva (uma vez por cliente).
python aerea.py fundo 540 64 | python aerea.py nome 540 64 'TALLOWBRIDGE & SONS'"""
import sys, time; from adapta import *
import arvores, vizinhos
from math import pi, cos as cos_, sin as sin_
CAM = tuple(float(v) for v in mv.camera(420.)); K = m15.CANTEIRO; BASE = -.6
MIN_LETRA, MIN_TRACO = 80, 14                                 # 80 px: ainda maior que os numeros do telefone. O roteiro pedia 90; o diretor corrigiu. Abaixo disso para e avisa; so segue com a palavra 'forcar' no comando
FORCAR = 'forcar' in sys.argv
class NomeNaoCabe(Exception): pass

# ---------------------------------------------------------------- encaixe
def _larg(txt, tr): cap = letras.contornos(FONTE, 'E')[2]; return sum(letras.contornos(FONTE, c)[1] for c in txt)/cap + tr*(len(txt) - 1)
def quebras(txt):
    """so em espaco ou antes do &"""
    p = txt.split(' '); return [(' '.join(p[:i]), ' '.join(p[i:])) for i in range(1, len(p))]
def encaixe(txt):
    """uma ou duas linhas, a que der letra mais alta, sem espremer. Devolve altura, espaco entre letras e linhas com a posicao"""
    TR, EN = .058, .30; op = [(txt,)] + (quebras(txt) if len(txt) > 8 else []); melhor = None
    for L in op:
        n = len(L); h = min(K['alt']/(n + EN*(n - 1)), min(K['larg']/_larg(l, TR) for l in L))
        if melhor is None or h > melhor[0] + 1e-6: melhor = (h, L)
    h, L = melhor; tr = TR if len(L) > 1 else min(.24, TR + max(0, K['larg']/h - _larg(L[0], TR))/max(1, len(L[0]) - 1)); alt = h*len(L) + EN*h*(len(L) - 1); topo = (K['alt'] + alt)/2; out = [(l, topo - h - i*h*(1 + EN)) for i, l in enumerate(L)]
    p = lambda a, b: np.hypot(*(np.array(m15.projeta(a, CAM)[:2]) - np.array(m15.projeta(b, CAM)[:2]))); xm = K['x0'] + K['alt']/2; px = p((xm - h/2, 0, 3), (xm + h/2, 0, 3)); traco = _traco()*h*p((xm, 0, 3), (xm, 1, 3)); print('NOME %s: %d linha(s), letra de %.1f m = %.0f px, traco de %.0f px' % (txt, len(L), h, px, traco), flush=True)
    if px < MIN_LETRA or traco < MIN_TRACO:
        aviso = '"%s" fica com letra de %.0f px e traco de %.0f px (minimo %d e %d). Peca um nome mais curto para o filme.' % (txt, px, traco, MIN_LETRA, MIN_TRACO)
        if not FORCAR: raise NomeNaoCabe(aviso)
        print('AVISO, seguindo por ordem explicita: ' + aviso, flush=True)
    return h, tr, out
def _traco(): cs, w, cap = letras.contornos(FONTE, 'I'); return np.ptp(cs[0][:, 0])/cap

def planta(txt):
    """contornos no chao: [(ordem da letra, [contornos em x, y do mundo])]"""
    h, tr, linhas = encaixe(txt); cap = letras.contornos(FONTE, 'E')[2]; out = []; n = 0
    for l, v0 in linhas:
        W_ = _larg(l, tr)*h; u = -W_/2
        for ch in l:
            cs, w, _ = letras.contornos(FONTE, ch)
            if ch != ' ': out.append((n, [np.stack([K['x0'] + v0 + c[:, 1]*h/cap, -(u + c[:, 0]*h/cap)], 1) for c in cs])); n += 1
            u += w*h/cap + tr*h
    return h, out

# ---------------------------------------------------------------- cerca do nome
def letras_dentro_folga(top, L, f=.13):
    """flor so longe da beirada: sobra um friso de folha verde em volta e a letra fica recortada"""
    k = np.ones(len(top), bool)
    for i, cs in L:
        q = np.nonzero(top[:, 2] == i)[0]
        for a in np.arange(8)*pi/4: k[q] &= letras.dentro(top[q, :2] + f*np.array([cos_(a), sin_(a)]), cs)
    return k
def cerca_nome(txt, flor):
    h, L = planta(txt); alto = float(np.clip(.20*h, 1.5, 4.2)); topo_z = BASE + alto; rng = np.random.default_rng(55); mb, mi, mfl = nome.mat_buxo(), nome.mat_miolo(), nome.mat_flor((.80, .765, .70)); at = lambda D: dict(dados=('POINT', 'FLOAT_COLOR', D)); pc = pecas('painel', [malha('painel%02d' % k, *(lambda q: (q[0], q[1], mb, at(q[2])))(nome.folhinhas(np.random.default_rng(640 + k), 260, gordas=1.75, solto=.05))) for k in range(8)]); lat, top = [], []
    for i, cs in L:
        tri = vivo.triangulos(cs); P = np.concatenate(cs); M = Monte(); M.poe(np.c_[P, np.full(len(P), topo_z - .10)], tri)
        for c in cs: j = np.arange(len(c)); k = len(c); M.poe(np.r_[np.c_[c, np.full(k, BASE - .2)], np.c_[c, np.full(k, topo_z - .10)]], np.stack([j, (j+1) % k, k + (j+1) % k, k + j], 1))
        objeto('miolo%02d' % i, M.malha('miolo%02d' % i, [mi]))
        for c in cs:
            S = np.r_[0, np.cumsum(np.linalg.norm(np.roll(c, -1, 0) - c, axis=1))]; m = max(3, int(S[-1]/.42)); s = (np.arange(m) + .5)*S[-1]/m; F = np.r_[c, c[:1]]; p = np.stack([np.interp(s, S, F[:, 0]), np.interp(s, S, F[:, 1])], 1); q = np.stack([np.interp((s + .05) % S[-1], S, F[:, 0]), np.interp((s + .05) % S[-1], S, F[:, 1])], 1); d = q - p; d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; nn = np.stack([d[:, 1], -d[:, 0]], 1); nn = -nn if letras.dentro(p + nn*.10, cs).mean() > .5 else nn
            for z in np.arange(BASE + .15, topo_z - .02, .40): lat.append(np.c_[p, np.full(m, z), nn])
        lo, hi = P.min(0), P.max(0); X, Y = np.meshgrid(np.arange(lo[0], hi[0] + .3, .30), np.arange(lo[1], hi[1] + .3, .30), indexing='ij'); g = np.stack([X.ravel(), Y.ravel()], 1) + rng.normal(0, .035, (X.size, 2)); g = g[letras.dentro(g, cs)]; top.append(np.c_[g, np.full(len(g), i)])
    lat, top = np.concatenate(lat), np.concatenate(top); n = len(lat); az = np.arctan2(lat[:, 4], lat[:, 3]); espalha('lado', np.c_[lat[:, :2] + lat[:, 3:5]*(rng.normal(-.05, .03, n))[:, None], lat[:, 2]], np.c_[np.zeros(n), np.full(n, pi/2) + rng.normal(0, .06, n), az], rng.uniform(.95, 1.12, n), rng.integers(0, 8, n), pc)
    n = len(top); espalha('topo', np.c_[top[:, :2], topo_z + rng.normal(-.02, .02, n)], np.c_[rng.normal(0, .07, (n, 2)), rng.random(n)*6.28], rng.uniform(.95, 1.15, n), rng.integers(0, 8, n), pc)
    if flor:
        g = top[letras_dentro_folga(top, L)]; g = g[rng.random(len(g)) < .56]; top = g; n = len(g); pf = pecas('flores', [malha('flor%02d' % j, *(lambda r: (r[0], r[1], mfl, at(r[2])))(nome.painel_flor(np.random.default_rng(700 + j)))) for j in range(10)]); u, v = top[:, 0], top[:, 1]; espalha('flores', np.c_[top[:, :2], topo_z - .03 + .07*np.sin(u*2.3 + 1.7*np.sin(v*1.9))*np.sin(v*2.7) + rng.normal(0, .03, n)], np.c_[rng.normal(0, .18, (n, 2)), rng.random(n)*6.28], rng.uniform(.80, 1.08, n), rng.integers(0, 10, n), pf)
    return h, alto, L

# ---------------------------------------------------------------- cenas
def ajeita():
    """trocas feitas nas pecas antigas so para a vista aerea: camera parada, sem poste nem fio, moldura sem letras, arvore por galho"""
    mv.camera = lambda f: CAM; vizinhos.postes = lambda *a, **k: None; pol = nome.poligonos; nome.poligonos = lambda: [q for q in pol() if not q[1]]; ceu.malhas_arvore = lambda n=5, semente=11, baixa=False, **k: _baixas(n) if baixa else arvores.malhas(True, 90000, .135, solta=.34, cheia=True)
def _baixas(n):
    mc = bpy.data.materials.get('casca') or ceu.mat_casca(); mf = bpy.data.materials.get('copa2') or arvores.mat_folhagem(); out = []
    for k in range(n): V_, F_, PT = arvores.esqueleto(np.random.default_rng(880 + k), 2.2 + .5*k, .72, .05, 6, .12); PT = arvores.copa_cheia(np.random.default_rng(895 + k), PT, int(len(PT)*1.3)); P, F, D = arvores.folhas(np.random.default_rng(890 + k), PT, 21000, .075, .30); out.append(malha('baixa%d' % k, np.concatenate([V_, P]), [np.concatenate([F_, F + len(V_)])], [mc, mf], dict(dados=('POINT', 'FLOAT_COLOR', np.r_[np.zeros((len(V_), 4)), D])), matidx=np.r_[np.zeros(len(F_)), np.ones(len(F))]))
    return out
def luzes(): ceu.rebate(2.6); ceu.mundo_vivo(.32); ceu.sol(vivo.SOL_FORCA, alt=vivo.SOL_ALTO)
def comeca(larg, transparente):
    s = zera(); s.render.fps = 30; ajeita(); camera_parada(s, CAM); render.ajusta(s, larg, 32, 0); s.render.film_transparent = transparente; return s

def fundo(larg, am):
    s = comeca(larg, False); vivo.monta(420); camera_parada(s, CAM); return render.passadas(s, 'aerea_fundo_%d' % larg, am, 32, 8)

def ficha(txt): return ''.join(c if c.isalnum() else '_' for c in txt).lower()
def so_nome(txt, larg, am):
    ok = True
    for flor in (False, True):
        n = 'nome_%s_%s_%d' % (ficha(txt), 'flor' if flor else 'folha', larg)
        if os.path.exists(os.path.join(CACHE, '%s_p%02d.exr' % (n, -(-am//32) - 1))): continue
        s = comeca(larg, True); s.view_layers[0].use_pass_position = True; h, alto, L = cerca_nome(txt, flor); antes = set(bpy.data.objects); m, t = material('grama_plana'); fecha(t, principled(t, Base_Color=(.045, .075, .02), Roughness=1.)); objeto('chao', malha('chao', [(-10, -70, BASE + .03), (75, -70, BASE + .03), (75, 70, BASE + .03), (-10, 70, BASE + .03)], [(0, 1, 2, 3)], m)); nome.cercas(420, CAM); objeto('casa_s', casa.monta('viva'), loc=(mv.CASA_X, 0, BASE))
        for o in set(bpy.data.objects) - antes: o.is_shadow_catcher = True                       # recebem a sombra do nome, mas nao aparecem: ja estao no fundo
        luzes(); ok &= render.passadas(s, n, am, 32, 8)
    json.dump(dict(ordem=[i for i, _ in L], y=[float(np.concatenate(c)[:, 1].mean()) for _, c in L], x=[float(np.concatenate(c)[:, 0].mean()) for _, c in L]) if 'L' in dir() else json.load(open(os.path.join(CACHE, 'nome_%s.json' % ficha(txt)))), open(os.path.join(CACHE, 'nome_%s.json' % ficha(txt)), 'w')); return ok

if __name__ == '__main__':
    a = sys.argv; t = time.time(); fundo(int(a[2]), int(a[3])) if a[1] == 'fundo' else so_nome(a[4], int(a[2]), int(a[3])); print('AEREA %s %.1fs' % (a[1], time.time() - t))
