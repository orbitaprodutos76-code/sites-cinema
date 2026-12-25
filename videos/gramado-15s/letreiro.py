"""SAME HOUSE. em palha (levanta e se desfaz) e NEW LAWN. em buxo. Um letreiro por quadro, posicao em funcao pura de f."""
from adapta import *
from math import pi
from mathutils import Matrix
FRENTE = 2.6                                                    # quadros entre o bico do cortador e o centro dele: a palha quebra quando e tocada, nao quando ja foi atravessada

def em_pe(o, f, y, k, z=.03):
    o.rotation_mode = 'QUATERNION'
    for q in (f - 1, f, f + 1): M = Matrix.Translation((m15.TEXTO_X, y, z - .14*(1 - float(m15.suave(0, .20, float(k(q))))))) @ Matrix.Rotation(-pi/2*float(k(q)), 4, 'Y'); l, r, _ = M.decompose(); o.location = l; o.rotation_quaternion = r; o.keyframe_insert('location', frame=q); o.keyframe_insert('rotation_quaternion', frame=q)

def hora_quebra(yw, h, rng=None):
    """quadro em que aquele pedaco da letra se solta: segue o bico do cortador, com beirada irregular; o alto demora um pouco mais"""
    yw = np.asarray(yw, float); r = morto.campo(yw, h, 9., 3, 3) - .5; return m15.hora_verde(m15.TEXTO_X, yw) - 1 - FRENTE + 2.6*r + 1.3*np.clip(h, 0, 1.2)

def corta_malha(o, y, f, por=1):
    """tira da malha as faces que ja se soltaram. por = quantos vertices formam uma lamina (0: decide face a face)"""
    me = o.data; n = len(me.vertices); V_ = np.empty(n*3, np.float32); me.vertices.foreach_get('co', V_); V_ = V_.reshape(-1, 3); T = hora_quebra(y + V_[:, 1], V_[:, 0]); lt = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('loop_start', lt); li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); T0 = T[li[lt]] if por == 1 else T[(li[lt]//por)*por]; fora = T0 < f
    if not fora.any(): return
    import bmesh; b = bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[b.faces[i] for i in np.nonzero(fora)[0]], context='FACES'); b.to_mesh(me); b.free()

def fio(rng, comp=.125, seg=4):
    """um fio de palha: canudo de tres lados, torto"""
    t = np.linspace(-.5, .5, seg + 1); c = np.c_[t*comp, comp*.10*rng.normal()*(4*t*t - 1), comp*.10*rng.normal()*(4*t*t - 1)]; a = np.arange(3)*2*pi/3; V_ = np.concatenate([p + .0021*np.c_[np.zeros(3), np.cos(a), np.sin(a)]*(1 - .5*abs(q)) for p, q in zip(c, t*2)]); i = np.arange(seg)[:, None]*3; j = np.arange(3)[None]; F = np.stack([i+j, i+(j+1) % 3, i+3+(j+1) % 3, i+3+j], -1).reshape(-1, 4); D = np.zeros((len(V_), 4)); D[:, 0] = rng.uniform(.45, .95); D[:, 1] = np.repeat(t + .5, 3)*.6 + .4; D[:, 3] = 1; return V_, F, D

def voa(p0, v0, dt, k, chao=.035):
    """queda com arrasto do ar. Quem encosta no chao para ali. voa.pouso guarda a hora do pouso de cada peca"""
    k3 = k[:, None]; g = 9.8/k3*np.array([[0, 0, 1.]]); onde = lambda t: p0 + (v0 + g)*(1 - np.exp(-k3*t[:, None]))/k3 - g*t[:, None]; lo, hi = np.zeros(len(k)), np.full(len(k), 4.)
    for _ in range(16): m = (lo + hi)/2; ar_ = onde(m)[:, 2] > chao; lo = np.where(ar_, m, lo); hi = np.where(ar_, hi, m)
    voa.pouso = hi; t = np.minimum(dt, hi); P = onde(t); v = (v0 + g)*np.exp(-k3*t[:, None]) - g; pousou = dt >= hi; P[pousou, 2] = (chao + .012*np.random.default_rng(1).random(len(k)))[pousou]; v[pousou] = 0; return P, v, pousou

def nuvem_de_palha(f, blocos, corte):
    """2.500 a 4.000 fios por letra, mais torroes: saem na direcao do cortador e para cima, com giro, arrasto e gravidade"""
    rng = np.random.default_rng(77); mg = bpy.data.materials.get('palha_clara'); pc = pecas('fios_palha', [malha('fio%d' % k, *(lambda q: (q[0], q[1], mg, dict(dados=('POINT', 'FLOAT_COLOR', q[2]))))(fio(np.random.default_rng(k)))) for k in range(12)]); PP, VV_, T0 = [], [], []
    for i, y, w, cs in blocos:
        n = int(4600*w); q = np.stack([rng.uniform(0, w, n*2), rng.uniform(0, m15.TEXTO_ALT, n*2)], 1); q = q[letras.dentro(q, cs)][:n]; n = len(q); PP.append(np.c_[m15.TEXTO_X + rng.uniform(-.02, letras.ESP, n), y - q[:, 0], q[:, 1] + .03]); T0.append(hora_quebra(y - q[:, 0], q[:, 1]) + rng.exponential(.8, n)); b = rng.beta(1.6, 2.4, n); alto = rng.random(n) < .14; VV_.append(np.c_[rng.normal(-.7, 1.5, n), -(1.4 + 7.*b) + rng.normal(0, .9, n), np.where(alto, rng.uniform(2.2, 5.2, n), rng.uniform(-.8, 1.7, n))])          # poucos fios sobem; o resto desaba e e arrastado
    p0, v0, t0 = np.concatenate(PP), np.concatenate(VV_), np.concatenate(T0); dt = (f - t0)/30.; N_ = len(p0); some = .45
    if not (dt > 0).any(): return
    # tudo sorteado antes do corte: cada fio e o mesmo fio em todos os quadros, e so some depois de pousar
    kk = rng.uniform(.7, 2.3, N_); g0, g1, e, idx = rng.random((N_, 3))*6.28, rng.normal(0, 9, (N_, 3)), rng.uniform(.5, 1.25, N_), rng.integers(0, 12, N_); sorte = np.random.default_rng(78).random(N_); tor = rng.choice(N_, min(2600, N_), replace=False); et, it = rng.lognormal(np.log(.009), .6, len(tor)).clip(.003, .035), rng.integers(0, 6, len(tor)); gt = rng.random((len(tor), 3))*6.28
    P, v, ch = voa(p0, v0, np.maximum(dt, 0), kk); tl = voa.pouso; giro = g0 + g1*np.minimum(np.maximum(dt, 0), tl)[:, None]; giro[ch, 1] *= .06; e = e*np.clip((tl + some - dt)/.35, 0, 1); c = m15.cortador(f)
    if c: xc, yc, sn = c; ao = (P[:, 1] - yc)*sn; dentro_ = np.clip((xc + .30 - P[:, 0])/.3, 0, 1)*np.clip((ao + 1.25)/.3, 0, 1)*np.clip((1.15 - ao)/.3, 0, 1)*np.clip((1.30 - P[:, 2])/.3, 0, 1); e = e*(1 - dentro_*(sorte < .88))      # nada de palha tapando a maquina, e sem piscar na beirada
    k = (dt > 0) & (e > .02)
    if k.any(): solta('palha_voa', P[k], v[k], giro[k], e[k], idx[k], pc, f)
    V0, F0 = gr.esfera(2); tr = pecas('torroes_p', [malha('tp%d' % j, V0*(1 + .3*np.sin(V0[:, :1]*3.1 + j) + .22*np.sin(V0[:, 1:2]*4.7 + j*2) + np.random.default_rng(j).normal(0, .07, (len(V0), 1))), F0, corte, dict(ref=('POINT', 'FLOAT_VECTOR', V0*.05 - [0, 0, .1])), liso=False) for j in range(6)])
    dtt = dt[tor]; P, v, ch = voa(p0[tor], v0[tor]*[.8, .62, .75], np.maximum(dtt, 0), np.full(len(tor), .7)); e = et*np.clip((voa.pouso + some - dtt)/.35, 0, 1); k = (dtt > 0) & (e > .0005)
    if k.any(): solta('torrao_voa', P[k], v[k], gt[k] + 4*np.minimum(np.maximum(dtt, 0), voa.pouso)[k][:, None], e[k], it[k], tr, f)

def solta(nome_, P, v, R, e, idx, pc, f):
    """peca solta no ar com a velocidade certa para o borrao (m/s a 30 quadros)"""
    o = morto.no_ar(nome_, P, v*24./30., e, idx, pc, f); a = o.data.attributes['rot']; a.data.foreach_set('vector', np.asarray(R, np.float32).ravel()); return o

def palha(f):
    """SAME HOUSE.: bloco do proprio gramado seco, face clara, terra e raiz na lateral, cova umida atras"""
    corte, raiz, solo = morto.mat_corte(), morto.mat_raiz(), morto.mat_solo(); mg = morto.mat_grama_morta(True); mg.name = 'palha_clara'; m, t = material('cova'); g = ruido(t, no(t, 'ShaderNodeNewGeometry'), 14, 6, .7); fecha(t, principled(t, Base_Color=mist(t, g, (.010, .007, .005), (.030, .020, .013)), Roughness=1., Specular_IOR_Level=.0, Normal=relevo(t, g, .8, .02))); bl = []
    for i, objs, y, w, cs in letras.letreiro(P_['texto_velho'], False, [solo, corte, mg, raiz]):
        if f > m15.PASSADAS[1][1]: [bpy.data.objects.remove(o) for o in objs]; bl.append((i, y, w, cs)); continue
        if f >= m15.PASSADAS[1][0]:
            for o, por in zip(objs, (0, 12, 28)): corta_malha(o, y, f, por or 1)
        for o in objs: em_pe(o, f, y, lambda q, i=i: m15.palha(q, i))
        if m15.palha(f, i) > .05 and f < m15.desfaz(y - w/2): objeto('cova%02d' % i, malha('cova%02d' % i, np.concatenate([np.c_[c[:, 1], -c[:, 0], np.zeros(len(c))] for c in cs]), [tuple(reversed(q)) for q in vivo.triangulos(cs)], m), loc=(m15.TEXTO_X + .02, y, .030))
        bl.append((i, y, w, cs))
    if f >= m15.PASSADAS[1][0]: nuvem_de_palha(f, bl, corte)

# ---------------------------------------------------------------- NEW LAWN.
def folha_solta(rng, C, N, tam):
    """folhas de buxo em volta de pontos C com a normal N"""
    n = len(C); nor = N*.95 + rng.normal(0, .62, (n, 3)); nor /= np.linalg.norm(nor, axis=1)[:, None]; u = np.cross(nor, rng.normal(0, 1, (n, 3))); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(nor, u); L = rng.uniform(*tam, n); W_ = L*rng.uniform(.30, .40, n); f_ = W_*rng.uniform(.15, .5, n); c_ = lambda a, b, d: C + u*(L*a)[:, None] + v*(W_*b)[:, None] + nor*(f_*abs(b) + L*d)[:, None]; P = np.stack([c_(-.5, 0, 0), c_(-.12, 1, 0), c_(.28, .82, -.05), c_(.5, 0, -.1), c_(.28, -.82, -.05), c_(-.12, -1, 0)], 1).reshape(-1, 3); i = np.arange(n)[:, None]*6; return P, np.concatenate([i + np.array([[0, 3, 2, 1]]), i + np.array([[0, 5, 4, 3]])])

def mat_buxo_claro():
    """buxo novo aparado: verde vivo na luz, fundo escuro entre as folhas"""
    m, t = material('buxo_letra'); r, u, w = separa(t, atributo(t, 'dados'), True); g = ruido(t, no(t, 'ShaderNodeNewGeometry'), 2.2, 4); c = rampa(t, (r*.7 + g*.55 - .15).faixa(0, 1), [(0, (.044, .115, .022)), (.45, (.095, .205, .034)), (.8, (.165, .295, .052)), (1, (.245, .365, .080))]); c = mist(t, u.faixa(0, .8, .85, 0.), c, (.008, .020, .006)); c = mist(t, (w - .5).abs().faixa(0, .07, .35, 0.), c, (.16, .24, .08))
    fecha(t, no(t, 'ShaderNodeMixShader', i0=.30, i1=principled(t, Base_Color=c, Roughness=(r*.14 + .34), Specular_IOR_Level=.42), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=mist(t, 1., c, (1.8, 1.8, .55), 'MULTIPLY')))); return m

def _aberto():
    """N com as fendas mais largas que as da fonte: com folha e flor por cima, as originais fechavam e o N virava R de longe"""
    p = np.array([(.04, 0), (.04, .688), (.180, .688), (.338, .300), (.338, .688), (.478, .688), (.478, 0), (.338, 0), (.180, .388), (.180, 0)]); return np.concatenate([a + (b - a)*np.linspace(0, 1, max(2, int(np.hypot(*(b - a))/.02)), endpoint=False)[:, None] for a, b in zip(p, np.roll(p, -1, 0))])
ENE = _aberto()

def folhagem(f):
    txt = P_['texto_novo']; H = m15.TEXTO_ALT; cap = letras.contornos(FONTE, 'E')[2]; larg = sum(letras.contornos(FONTE, c)[1] for c in txt)*H/cap; AR = .085; ex = (m15.TEXTO_LARG - AR*(len(txt) - 1))/larg; y = m15.TEXTO_LARG/2; mb, mi, mfl = mat_buxo_claro(), nome.mat_miolo(), nome.mat_flor((.86, .84, .78)); terra = gr.mat_terra('pe_letra', .5); E = .30; at = lambda D: dict(dados=('POINT', 'FLOAT_COLOR', D))
    for i, ch in enumerate(txt):
        rng = np.random.default_rng(700 + i); cs, w, _ = letras.contornos(FONTE, ch); cs = [ENE] if ch == 'N' else cs; k = H/cap; w *= k*ex
        if ch == ' ': y -= w + AR; continue
        cs = [c*[k*ex, k] for c in cs]; dens = 7600; q = np.stack([rng.uniform(0, w, int(dens*w*H)), rng.uniform(-.01, H + .01, int(dens*w*H))], 1); q = q[letras.dentro(q, cs)]; n = len(q); fundo = rng.random(n)**1.5; C = [np.c_[q, .010 - .070*fundo]]; N = [np.tile([0, 0, 1.], (n, 1))]; U = [1 - fundo]
        for c in cs:
            for a, b in zip(c, np.roll(c, -1, 0)):
                L = np.linalg.norm(b - a); d = (b - a)/max(L, 1e-9); nn = np.array([d[1], -d[0]]); m = (a + b)/2 + nn*.004; nn = -nn if letras.dentro(m[None], cs)[0] else nn; j = rng.poisson(5200*L*E); t = rng.random(j); fu = rng.random(j)**1.5; C.append(np.c_[a + (b - a)*t[:, None] + nn*(-.006 - .05*fu)[:, None], -E*rng.random(j)]); N.append(np.tile([*nn, .25], (j, 1))); U.append(1 - fu)
        C, N, U = np.concatenate(C), np.concatenate(N), np.concatenate(U); V_, F = folha_solta(rng, C, N, (.017, .029)); D = np.zeros((len(C), 6, 4)); D[..., 0] = rng.random(len(C))[:, None]; D[..., 1] = U[:, None]; D[..., 2] = [.5, 0, 0, .5, 1, 1]; L_ = lambda P: np.stack([P[:, 1], -P[:, 0], P[:, 2]], 1); folh = objeto('buxo%02d' % i, malha('buxo%02d' % i, L_(V_), F, mb, at(D.reshape(-1, 4))))
        mm = Monte(); dentro_ = [c - _norm(c, cs)*.035 for c in cs]; tri = vivo.triangulos(dentro_); P = np.concatenate(dentro_); mm.poe(np.c_[P, np.full(len(P), -.040)], tri); k0 = 0
        for c in dentro_: j = np.arange(len(c)); mm.poe(np.r_[np.c_[c, np.full(len(c), -.040)], np.c_[c, np.full(len(c), -E)]], np.stack([j, (j+1) % len(c), len(c) + (j+1) % len(c), len(c) + j], 1))
        me = mm.malha('nucleo%02d' % i, [mi]); X = np.empty(len(me.vertices)*3, np.float32); me.vertices.foreach_get('co', X); me.vertices.foreach_set('co', L_(X.reshape(-1, 3)).astype(np.float32).ravel()); nuc = objeto('nucleo%02d' % i, me)
        PP, FF, DD, k0 = [], [], [], 0; q = q[rng.permutation(len(q))]; esc = []
        na_borda = np.any([~letras.dentro(q + .055*np.array([np.cos(a), np.sin(a)]), cs) for a in np.arange(8)*pi/4], 0); q = q[np.argsort(rng.random(len(q)) + ~na_borda*.55)]; area = letras.dentro(np.stack([rng.uniform(0, w, 4000), rng.uniform(0, H, 4000)], 1), cs).mean()*w*H; coberto = 0.      # flor em 20% da face, mais na beirada
        for p in q:
            if coberto > .20*area: break
            r_ = rng.uniform(.024, .042)
            if all(np.hypot(*(p - e)) > .062 for e in esc): esc.append(p); coberto += 3.14*r_*r_; A, B = nome.cabeca_hortensia(rng, r_, 26); PP.append(A + [*p, .020]); FF.append(B + k0); k0 += len(A); DD.append(np.c_[np.full(len(A), rng.random()), np.ones(len(A)), np.zeros((len(A), 2))])
        flo = objeto('florzinha%02d' % i, malha('florzinha%02d' % i, L_(np.concatenate(PP)), np.concatenate(FF), mfl, at(np.concatenate(DD))))
        for o in (folh, nuc, flo): em_pe(o, f, y, lambda q, i=i: m15.folhagem(q, i), CHAO_NOVO + .01)
        y -= w + AR

def _norm(c, cs):
    """normal para fora em cada ponto do contorno"""
    tg = np.roll(c, -1, 0) - np.roll(c, 1, 0); nn = np.stack([tg[:, 1], -tg[:, 0]], 1); nn /= np.linalg.norm(nn, axis=1)[:, None] + 1e-9; s = letras.dentro(c + nn*.006, cs).mean() > .5; return -nn if s else nn
