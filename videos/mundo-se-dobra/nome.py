"""O NOME: paredes de cerca viva na planta de movimento.LETRAS, com flores que abrem no topo."""
from math import pi, sin, cos, hypot, atan2
from nucleo import *
import movimento as mv, grama as gr
BASE = -.6; ALTO = mv.CERCA - BASE

def folhinhas(rng, n, lado=.5, prof=.07, tam=(.012, .018), solto=.03, gordas=1.0, normal_livre=.75):
    """painel de folhas no plano (x, y), saindo para +z"""
    c = np.stack([rng.uniform(-.54, .54, n)*lado, rng.uniform(-.54, .54, n)*lado, -prof*rng.random(n)**1.4 + .004], 1); fora = rng.random(n) < solto; c[fora, 2] += rng.uniform(.01, .055, fora.sum())
    nor = np.stack([rng.normal(0, normal_livre, n), rng.normal(0, normal_livre, n), np.ones(n)*.9], 1); nor /= np.linalg.norm(nor, axis=1)[:, None]; u = np.cross(nor, rng.normal(0, 1, (n, 3))); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(nor, u); L = rng.uniform(*tam, n)*gordas*np.where(fora, 1.15, 1.); W = L*rng.uniform(.26, .34, n); f = W*rng.uniform(.15, .55, n); c_ = lambda a, b, d: c + u*(L*a)[:, None] + v*(W*b)[:, None] + nor*(f*abs(b) + L*d)[:, None]
    cai = -.12; P = np.stack([c_(-.5, 0, 0), c_(-.12, 1, .0), c_(.28, .82, cai*.5), c_(.5, 0, cai), c_(.28, -.82, cai*.5), c_(-.12, -1, .0)], 1).reshape(-1, 3); i = np.arange(n)[:, None]*6; F = np.concatenate([i + np.array([[0, 3, 2, 1]]), i + np.array([[0, 5, 4, 3]])])
    D = np.zeros((n, 6, 4), np.float32); D[..., 0] = rng.random(n)[:, None]; D[..., 1] = np.clip(1 + c[:, 2]/prof, 0, 1)[:, None]; D[..., 2] = np.array([.5, 0, 0, .5, 1, 1]); D[..., 3] = fora[:, None]; return P, F, D.reshape(-1, 4)

def mat_buxo():
    m, t = material('buxo'); r, u, w = separa(t, atributo(t, 'dados'), True); novo = atributo(t, 'dados', saida=3); inst = no(t, 'ShaderNodeObjectInfo', saida=4); p = no(t, 'ShaderNodeNewGeometry'); g = ruido(t, p, .45, 4)
    c = rampa(t, (r*.55 + inst*.12 + g*.55 - .12).faixa(0, 1), [(0, (.012, .034, .010)), (.4, (.026, .064, .014)), (.8, (.050, .098, .020)), (1, (.090, .135, .030))]); c = mist(t, novo*.8, c, (.115, .175, .036)); c = mist(t, (r*37.).fr().faixa(.965, .975)*.8, c, (.22, .13, .045)); c = mist(t, u.faixa(0, .8, .75, 0.), c, (.008, .014, .005)); c = mist(t, (w - .5).abs().faixa(0, .07, .35, 0.), c, (.10, .14, .06))
    fecha(t, no(t, 'ShaderNodeMixShader', i0=.33, i1=principled(t, Base_Color=c, Roughness=(r*.12 + .30), Specular_IOR_Level=.42), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=mist(t, 1., c, (2.2, 2.0, .55), 'MULTIPLY')))); return m

def mat_miolo():
    m, t = material('miolo'); g = ruido(t, no(t, 'ShaderNodeNewGeometry'), 14, 4, .7); fecha(t, principled(t, Base_Color=rampa(t, g, [(.35, (.004, .005, .002)), (.7, (.020, .022, .010))]), Roughness=1., Specular_IOR_Level=.05)); return m

def cabeca_hortensia(rng, raio=.075, flores=70):
    """bola de florzinhas de 4 petalas"""
    k = np.arange(flores) + .5; ph = np.arccos(1 - 1.55*k/flores); th = pi*(1 + 5**.5)*k + rng.normal(0, .12, flores); n = np.stack([np.sin(ph)*np.cos(th), np.sin(ph)*np.sin(th), np.cos(ph)], 1); c = n*raio*(1 + rng.normal(0, .05, flores))[:, None]*[1, 1, .82]; n = n + rng.normal(0, .22, n.shape); n /= np.linalg.norm(n, axis=1)[:, None]; u = np.cross(n, rng.normal(0, 1, n.shape)); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(n, u); s = raio*.20*rng.uniform(.85, 1.15, flores); PP, FF, k0 = [], [], 0
    for j in range(4):
        a = j*pi/2; e = u*cos(a) + v*sin(a); f = -u*sin(a) + v*cos(a); q = lambda x, y, z: c + e*(s*x)[:, None] + f*(s*y)[:, None] + n*(s*z)[:, None]; PP.append(np.stack([q(.05, 0, 0), q(.55, .50, .12), q(1.05, .28, .05), q(1.05, -.28, .05), q(.55, -.50, .12)], 1).reshape(-1, 3)); i = np.arange(flores)[:, None]*5 + k0; FF += [np.concatenate([i + [0, 1, 2], i + [0, 2, 3], i + [0, 3, 4]])]; k0 += flores*5
    return np.concatenate(PP), np.concatenate(FF)

def painel_flor(rng, lado=.5):
    """50 cm de topo florido: hortensias e rosas brancas, com folha verde aparecendo entre elas"""
    PP, FF, DD, k = [], [], [], 0; pos = []
    for _ in range(400):
        p = rng.uniform(-.52, .52, 2)*lado
        if all(hypot(*(p - q)) > .095 for q in pos): pos.append(p)
    for p in pos:
        rosa = rng.random() < .28; V_, F_ = cabeca_hortensia(rng, rng.uniform(.058, .088), int(rng.integers(48, 76))) if not rosa else rosa_branca(rng); a = rng.normal(0, .28, 2); V_ = V_ + np.c_[V_[:, 2]*a[0], V_[:, 2]*a[1], np.zeros(len(V_))] + [p[0], p[1], rng.uniform(.015, .085)]; PP.append(V_); FF.append(F_ + k); k += len(V_); D = np.zeros((len(V_), 4)); D[:, 0] = rng.random(); D[:, 1] = np.clip((V_[:, 2] + .02)/.16, 0, 1); D[:, 2] = rosa; DD.append(D)
    return np.concatenate(PP), np.concatenate(FF), np.concatenate(DD)

def rosa_branca(rng, r=.048):
    PP, FF, k = [], [], 0
    for j in range(17):
        t = j/17; a = j*2.4 + rng.normal(0, .1); ab = .18 + 1.05*t; R_ = r*(.35 + .75*t); u = np.linspace(-1, 1, 4); v = np.linspace(0, 1, 4); U, W_ = np.meshgrid(u, v, indexing='ij'); an = a + U*(.95 - .25*t); rr = R_*(.25 + .75*np.sin(W_*ab*1.1 + .15)) + .004*W_**3; z = r*1.1*(W_*cos(ab*.72) + .15*(1 - t)) - .010*t*W_**3 - .006*np.abs(U)**2*W_; PP.append(np.stack([rr*np.cos(an), rr*np.sin(an), z], -1).reshape(-1, 3)); i = (np.arange(3)[:, None]*4 + np.arange(3)).ravel(); q = np.stack([i, i+4, i+5, i+1], 1) + k; FF.append(np.concatenate([q[:, :3], q[:, [0, 2, 3]]])); k += 16
    return np.concatenate(PP), np.concatenate(FF)

def mat_flor(cor=(.80, .76, .69)):
    m, t = material('flor'); r, u, w = separa(t, atributo(t, 'dados'), True); c = mist(t, r.faixa(.6, 1.)*.35, cor, (.80, .82, .62)); c = mist(t, u.faixa(0, .62, .80, 0.), c, (.20, .25, .10)); man = ruido(t, no(t, 'ShaderNodeNewGeometry'), 1.1, 4); c = mist(t, man.faixa(.50, .72)*.45, c, (.74, .60, .52)); c = mist(t, man.faixa(.28, .46, .35, 0.), c, (.60, .64, .44)); c = mist(t, (r*23.).fr().faixa(.90, .95)*.35, c, (.62, .42, .24))
    fecha(t, no(t, 'ShaderNodeMixShader', i0=.30, i1=principled(t, Base_Color=c, Roughness=.55, Specular_IOR_Level=.25), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=mist(t, 1., c, (1.05, .98, .80), 'MULTIPLY')))); return m

# ---------------------------------------------------------------- planta
def poligonos():
    """todas as paredes: (poligono no mundo, e_letra)"""
    out = [(np.array([mv.uv(*q) for q in p]), True) for _, _, _, ps in mv.LETRAS for p in ps]; L = mv.LARG/2 + mv.VAO; xa, xb = mv.PE - mv.VAO, mv.PE + mv.ALT + mv.VAO; g = mv.LARG/2 - (mv.LETRAS[1][2] + mv.LETRAS[2][1])/2; e = .55
    for a, b in (((xa, L), (xa, g+2.3)), ((xa, g-2.3), (xa, -L)), ((xb, L), (xb, -L)), ((xa, L), (xb, L)), ((xa, -L), (xb, -L))):
        a, b = np.array(a, float), np.array(b, float); d = (b - a)/np.linalg.norm(b - a); n = np.array([-d[1], d[0]])*e; a, b = a - d*e*(abs(d[1]) < .5), b + d*e*(abs(d[1]) < .5); out.append((np.array([a+n, b+n, b-n, a-n]), False))
    return out

def dentro(P, q, folga=0.):
    c = np.stack([(np.roll(q, -1, 0)[i] - q[i])[0]*(P[:, 1] - q[i][1]) - (np.roll(q, -1, 0)[i] - q[i])[1]*(P[:, 0] - q[i][0]) for i in range(len(q))]); l = np.linalg.norm(np.roll(q, -1, 0) - q, axis=1)[:, None]; c = c/l; return (c >= -folga).all(0) | (c <= folga).all(0)

def area_ocupada(P, folga=0.):
    r = np.zeros(len(P), bool)
    for q, _ in poligonos(): r |= dentro(P, q, folga)
    return r

def cresce_v(f, x): return np.array([mv.cresce(f, a) for a in np.atleast_1d(x)])

def cercas(f, cam, perto=16.):
    """miolo + paineis de folha nas laterais e no topo + flores"""
    pol = poligonos(); rng = np.random.default_rng(55); mb, mi, mfl = mat_buxo(), mat_miolo(), mat_flor(); at = lambda D: dict(dados=('POINT', 'FLOAT_COLOR', D)); ps = []
    for k in range(16): P, F, D = folhinhas(np.random.default_rng(600 + k), 660); ps.append(malha('buxo%02d' % k, P, F, mb, at(D)))
    for k in range(8): P, F, D = folhinhas(np.random.default_rng(640 + k), 260, gordas=1.75, solto=.05); ps.append(malha('buxol%02d' % k, P, F, mb, at(D)))
    pc = pecas('buxos', ps); M_ = Monte(); lat, top = [], []
    for q, letra in pol:
        area = .5*np.sum(q[:, 0]*np.roll(q[:, 1], -1) - np.roll(q[:, 0], -1)*q[:, 1]); q = q if area > 0 else q[::-1]; c = q.mean(0); qi = c + (q - c)*(1 - .09/np.linalg.norm(q - c, axis=1)[:, None]); h = BASE + ALTO*cresce_v(f, q[:, 0]) - .07; n = len(q); M_.poe(np.concatenate([np.c_[qi, np.full(n, BASE - .3)], np.c_[qi, np.maximum(h, BASE - .25)]]), [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]); M_.poe(np.concatenate([np.c_[qi, np.maximum(h, BASE - .25)]]), [(0, i, i+1) for i in range(1, n-1)])
        for a, b in zip(q, np.roll(q, -1, 0)):
            L = np.linalg.norm(b - a); d = (b - a)/L; nn = np.array([d[1], -d[0]]); m = max(1, round(L/.47)); u = (np.arange(m) + .5)/m; v = np.arange(int(ALTO/.47) + 1)*.47 + .10; U, W_ = np.meshgrid(u, v, indexing='ij'); p = a + (b - a)*U.ravel()[:, None]; w = W_.ravel(); lat.append(np.c_[p, w, np.repeat(nn[None], len(p), 0)])
        lo, hi = q.min(0), q.max(0); X, Y = np.meshgrid(np.arange(lo[0], hi[0] + .4, .42), np.arange(lo[1], hi[1] + .4, .42), indexing='ij'); p = np.stack([X.ravel(), Y.ravel()], 1); p = p[dentro(p, q, -.10)]; top.append(np.c_[p, np.full(len(p), letra)])
    objeto('miolo', M_.malha('miolo', [mi]))
    lat = np.concatenate(lat); so = np.ones(len(lat), bool); t = lat[:, :2] + lat[:, 3:5]*.12
    for q, _ in pol: so &= ~dentro(t, q, 0.)
    lat = lat[so]; z = BASE + ALTO*cresce_v(f, lat[:, 0]) - lat[:, 2]; k = z > BASE - .2; lat, z = lat[k], z[k]; n = len(lat); fundo = rng.normal(0, .028, n).clip(-.06, .06) + .045*np.sin(lat[:, 0]*1.7 + lat[:, 1]*2.1 + z*1.3); borda = (lat[:, 2] < .3); fundo = np.where(borda, fundo - .04, fundo); P = np.c_[lat[:, :2] + lat[:, 3:5]*fundo[:, None], z]
    # orienta: z local vira a normal da parede
    az = np.arctan2(lat[:, 4], lat[:, 3]); roda = rng.integers(0, 4, n)*pi/2; R_ = np.c_[np.zeros(n), np.full(n, pi/2) - np.where(borda, .35, 0) + rng.normal(0, .05, n), az]; d = np.sqrt(((P - np.array(cam[:3]))**2).sum(1)); furo = (rng.random(n) < .012) & (d < 40); idx = np.where(d < perto, rng.integers(0, 16, n), 16 + rng.integers(0, 8, n)); P, R_, idx, e = P[~furo], R_[~furo], idx[~furo], rng.uniform(.98, 1.16, (~furo).sum())
    sg = rng.choice([-1, 1], (len(P), 2)); espalha('paredes', P, R_, np.c_[e*sg[:, 0], e*sg[:, 1], e], idx, pc)
    top = np.concatenate(top); _, u = np.unique(np.round(top[:, :2]/.30), axis=0, return_index=True); top = top[np.sort(u)]; cr = cresce_v(f, top[:, 0]); k = cr > .02; top, cr = top[k], cr[k]; n = len(top); z = BASE + ALTO*cr + rng.normal(0, .02, n)
    if n:
        d = np.sqrt(((np.c_[top[:, :2], z] - np.array(cam[:3]))**2).sum(1)); espalha('topo', np.c_[top[:, :2] + rng.normal(0, .03, (n, 2)), z], np.c_[rng.normal(0, .07, (n, 2)), rng.random(n)*2*pi], rng.uniform(1., 1.2, n), np.where(d < perto, rng.integers(0, 16, n), 16 + rng.integers(0, 8, n)), pc)
        flo = np.array([mv.floresce(f - a, mv.LARG/2 - y) for y, a in zip(top[:, 1], rng.uniform(0, 5, n))])*top[:, 2]; k = flo > .03
        if k.any():
            pf = pecas('flores', [malha('flor%02d' % j, *(lambda r: (r[0], r[1], mfl, at(r[2])))(painel_flor(np.random.default_rng(700 + j)))) for j in range(10)]); m = k.sum(); espalha('flores', np.c_[top[k, :2] + rng.normal(0, .04, (m, 2)), z[k] - .02 + .085*np.sin(top[k, 0]*2.3 + 1.7*np.sin(top[k, 1]*1.9))*np.sin(top[k, 1]*2.7) + rng.normal(0, .035, m)], np.c_[rng.normal(0, .20, (m, 2)), rng.random(m)*2*pi], flo[k]*rng.uniform(.86, 1.22, m), rng.integers(0, 10, m), pf)
