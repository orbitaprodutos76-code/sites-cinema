"""Veste o cachorro: pele, pelo fio a fio com direcao e comprimento por regiao, olho, nariz, coleira. Tambem a bolinha."""
from adapta import *; import cachorro as K, escultura as E
import cv2
NARIZ = K.AT + (.190, 0, -.004)
def ruido(X, esc, sem):
    """onda macia no espaco, -1 a 1"""
    r = np.random.default_rng(sem); k = r.normal(0, 1, (7, 3))*esc; f = r.uniform(0, 6.28, 7); return np.sin(X @ k.T + f).mean(1)*1.9

def tudo_em(X, M):
    """para cada ponto da pele: para onde o pelo corre, comprimento, cor, densidade e quanto levanta; mistura das pecas mais perto"""
    ds = np.stack([E.dist(p, (X - M[p['o']][1]) @ M[p['o']][0]) for p in K.TUDO], 1); w = np.exp(-(ds - ds.min(1, keepdims=True))/.007); w /= w.sum(1, keepdims=True); F = np.zeros((len(X), 3)); R, t = M['cab']
    for i, p in enumerate(K.TUDO):
        Rp, tp = M[p['o']]
        if p['fluxo'] is None: f = (X - tp) @ Rp - NARIZ; f = f/np.maximum(np.linalg.norm(f, axis=1, keepdims=True), 1e-6) + (0, 0, -.10)
        else: f = np.broadcast_to(p['fluxo']/np.linalg.norm(p['fluxo']), X.shape)
        F += w[:, i:i+1]*(f @ Rp.T)
    g = lambda c: w @ np.array([p[c] for p in K.TUDO], float); return F, g('pelo'), g('cor'), g('dens'), g('lev'), w

def rosto_livre(X, M):
    """0 onde nao nasce pelo: dentro do olho, beira da palpebra, nariz, labio. Devolve (quanto cresce, quanto escurece a pele)"""
    R, t = M['cab']; x = (X - t) @ R; e = np.full(len(X), 1.)
    for s in (1, -1): a, w = K.amendoa(x, s); e = np.minimum(e, np.where(w > -.004, a, 1.))
    h = x - K.AT; perto = np.linalg.norm(h - (.1, 0, 0), axis=1) < .16; e = np.where(perto, e, 1.); b = np.where(perto & (h[:, 0] > .095), np.abs(K.risca(x)), 1.); n = np.where(perto, np.linalg.norm((h - (.189, 0, -.002))/(1, 1.15, 1), axis=1) - .0150, 1.)
    risco = np.where(perto & (h[:, 0] > .165) & (h[:, 2] < -.006) & (h[:, 2] > -.030), np.abs(h[:, 1]), 1.)      # do nariz ate a boca
    cresce = np.clip((e - .0014)/.0026, 0, 1)*np.clip((b - .0012)/.0012, 0, 1)*np.clip((risco - .0011)/.0014, 0, 1)*np.clip((n + .0005)/.0025, 0, 1); escuro = np.maximum.reduce([1 - np.clip((e - .0010)/.0022, 0, 1), 1 - np.clip((b - .0009)/.0012, 0, 1), 1 - np.clip((risco - .0006)/.0012, 0, 1), 1 - np.clip((n + .0005)/.002, 0, 1)]); return cresce, escuro, e

COL_C, COL_E = np.array((.094, 0, .562)), np.array((.52, 0, .86))/np.linalg.norm((.52, 0, .86))
def debaixo_da_coleira(X, M):
    """a coleira amassa o pelo: embaixo dela nao se ve fio, e o que vem de cima acaba na borda. Devolve o comprimento maximo"""
    R, t = M['pesc2']; x = (X - t) @ R - COL_C; d = x @ COL_E; r = np.linalg.norm(x - d[:, None]*COL_E, axis=1); return np.where(r > .13, 1., np.where(np.abs(d) < .0085, 0., np.where(d > 0, (d - .0085)*1.05 + .004, 1.)))

def manchas(X, M, cor):
    """a cor nao e lisa: dorso mais escuro, ondas de tom, orelha e cana mais fechadas"""
    n = ruido(X, 26, 3)*.5 + ruido(X, 70, 4)*.35; return np.clip(cor*(1 + .13*n[:, None]*(1, 1.15, 1.3)), .01, .95)

# ---------------------------------------------------------------- materiais
def _m(nome_): m = bpy.data.materials.new(nome_); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); return m, t
def mat_pelo():
    m, t = _m('pelo'); n = t.nodes.new('ShaderNodeBsdfHairPrincipled'); a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'cor'; h = t.nodes.new('ShaderNodeHairInfo'); r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.62, .56, .50, 1); r.color_ramp.elements[1].color = (1.12, 1.12, 1.12, 1); r.color_ramp.elements[1].position = .8
    x = t.nodes.new('ShaderNodeVectorMath'); x.operation = 'MULTIPLY'; o = t.nodes.new('ShaderNodeOutputMaterial'); l = t.links.new; l(h.outputs['Intercept'], r.inputs[0]); l(a.outputs['Color'], x.inputs[0]); l(r.outputs[0], x.inputs[1]); l(x.outputs[0], n.inputs['Color'])
    n.inputs['Roughness'].default_value = .34; n.inputs['Radial Roughness'].default_value = .55; n.inputs['Random Roughness'].default_value = .25; l(n.outputs[0], o.inputs[0]); return m
def mat_pele():
    m, t = _m('pele'); n = t.nodes.new('ShaderNodeBsdfPrincipled'); a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'cor'; b = t.nodes.new('ShaderNodeAttribute'); b.attribute_name = 'umido'; o = t.nodes.new('ShaderNodeOutputMaterial'); mr = t.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = .85; mr.inputs['To Max'].default_value = .32
    l = t.links.new; l(a.outputs['Color'], n.inputs['Base Color']); l(b.outputs['Fac'], mr.inputs[0]); l(mr.outputs[0], n.inputs['Roughness']); l(n.outputs[0], o.inputs[0]); return m
def mat_nariz():
    m, t = _m('nariz'); n = t.nodes.new('ShaderNodeBsdfPrincipled'); o = t.nodes.new('ShaderNodeOutputMaterial'); n.inputs['Base Color'].default_value = (.012, .010, .010, 1); n.inputs['Roughness'].default_value = .42; n.inputs['Specular IOR Level'].default_value = .30; n.inputs['Coat Weight'].default_value = .35; n.inputs['Coat Roughness'].default_value = .12
    g = t.nodes.new('ShaderNodeTexCoord'); v = t.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 1500; b = t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .16; b.inputs['Distance'].default_value = .0006; l = t.links.new; l(g.outputs['Object'], v.inputs['Vector']); l(v.outputs['Distance'], b.inputs['Height']); l(b.outputs[0], n.inputs['Normal']); l(n.outputs[0], o.inputs[0]); return m
def mat_olho():
    m, t = _m('olho'); n = t.nodes.new('ShaderNodeBsdfPrincipled'); a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'cor'; o = t.nodes.new('ShaderNodeOutputMaterial'); n.inputs['Specular IOR Level'].default_value = 0.; n.inputs['Roughness'].default_value = .6; n.inputs['Coat Weight'].default_value = 1.; n.inputs['Coat Roughness'].default_value = .015; n.inputs['Coat IOR'].default_value = 1.42; t.links.new(a.outputs['Color'], n.inputs['Base Color']); t.links.new(n.outputs[0], o.inputs[0]); return m
def simples(nome_, cor, asp, **k):
    m, t = _m(nome_); n = t.nodes.new('ShaderNodeBsdfPrincipled'); o = t.nodes.new('ShaderNodeOutputMaterial'); n.inputs['Base Color'].default_value = (*cor, 1); n.inputs['Roughness'].default_value = asp; [setattr(n.inputs[a.replace('_', ' ')], 'default_value', v) for a, v in k.items()]; t.links.new(n.outputs[0], o.inputs[0]); return m

# ---------------------------------------------------------------- fios
def sorteia(V, F, n, peso, rng):
    a, b, c, d = (V[F[:, i]] for i in range(4)); T = np.r_[np.stack([a, b, c], 1), np.stack([a, c, d], 1)]; ar = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1)/2; p = ar*np.r_[peso, peso]; q = rng.choice(len(T), n, p=p/p.sum()); u, v = rng.random(n), rng.random(n); k = u + v > 1; u[k], v[k] = 1 - u[k], 1 - v[k]; T = T[q]; return T[:, 0] + u[:, None]*(T[:, 1] - T[:, 0]) + v[:, None]*(T[:, 2] - T[:, 0]), ar.sum(), q % len(F)

def fia(P, N, F, L, cor, lev, rng, peso=None, seg=5, grosso=.00020, junta=.0042, forca=.62):
    """penteia: nasce inclinado, deita no sentido do corpo, cai um pouco com o peso e se junta em mechas"""
    n = len(P); T = F - (F*N).sum(1, keepdims=True)*N; T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-6); B = np.cross(N, T); g = ruido(P, 34, 11)*.30 + ruido(P, 90, 12)*.16 + rng.normal(0, .13, n); T = T*np.cos(g)[:, None] + B*np.sin(g)[:, None]
    L = L*np.clip(1 + .16*ruido(P, 45, 13) + rng.normal(0, .16, n), .35, 1.6); a = np.clip(lev + rng.normal(0, .10, n) + .10*ruido(P, 60, 14), .10, 1.2); s = np.linspace(0, 1, seg + 1); X = np.zeros((n, seg + 1, 3)); X[:, 0] = P - N*.0008
    for i in range(1, seg + 1): al = a*(1.15 - .95*s[i]) - .10*s[i]; d = T*np.cos(al)[:, None] + N*np.sin(al)[:, None] + np.array((0, 0, -1.))*(.16*s[i]*np.clip(L/.03, 0, 1.6))[:, None]; d /= np.linalg.norm(d, axis=1, keepdims=True); X[:, i] = X[:, i-1] + d*(L/seg)[:, None]
    for esp, fo in ((junta*2.6, forca*.55), (junta, forca)):                                   # duas medidas de mecha: a larga e a fina
        m = max(8, int(n*min(.5, .011*(.0042/esp)**1.2*4e5/n))); c = rng.choice(n, m, replace=False); kd = cv2.flann_Index(P[c].astype(np.float32), dict(algorithm=1, trees=1)); dono = c[kd.knnSearch(P.astype(np.float32), 1, params=dict(checks=24))[0][:, 0]]
        w = fo*s[None, :, None]**1.4*np.clip(L/.016, .15, 1)[:, None, None]*np.clip(1.25 - np.linalg.norm(P - P[dono], axis=1)/(esp*3.2), 0, 1)[:, None, None]; X = X + (X[dono] - X)*w
    r = grosso*np.array([1., 1., .92, .75, .5, .12])[:seg + 1] if seg == 5 else grosso*np.linspace(1, .15, seg + 1)
    return X, np.broadcast_to(r, (n, seg + 1))*rng.uniform(.75, 1.25, (n, 1))

def cabelo(nome_, X, r, cor, mat, vel=None):
    n, k = X.shape[:2]; h = bpy.data.hair_curves.new(nome_); h.add_curves([k]*n); h.attributes['position'].data.foreach_set('vector', X.astype(np.float32).ravel()); a = h.attributes.get('radius') or h.attributes.new('radius', 'FLOAT', 'POINT'); a.data.foreach_set('value', r.astype(np.float32).ravel())
    c = h.attributes.new('cor', 'FLOAT_COLOR', 'CURVE'); c.data.foreach_set('color', np.c_[cor, np.ones(n)].astype(np.float32).ravel()); h.materials.append(mat)
    if vel is not None: v = h.attributes.new('vel', 'FLOAT_VECTOR', 'POINT'); v.data.foreach_set('vector', vel.astype(np.float32).ravel())
    return objeto(nome_, h)

def anda(o, f0):
    """o corpo se deforma em volta do quadro f0: cada ponto anda pela sua velocidade (m por quadro), para o borrao ser de verdade"""
    g = bpy.data.node_groups.get('anda') or bpy.data.node_groups.new('anda', 'GeometryNodeTree')
    if not g.nodes:
        g.interface.new_socket('G', in_out='INPUT', socket_type='NodeSocketGeometry'); g.interface.new_socket('G', in_out='OUTPUT', socket_type='NodeSocketGeometry'); n = g.nodes.new; i, o_, sp, at, tm, su, sc = n('NodeGroupInput'), n('NodeGroupOutput'), n('GeometryNodeSetPosition'), n('GeometryNodeInputNamedAttribute'), n('GeometryNodeInputSceneTime'), n('ShaderNodeMath'), n('ShaderNodeVectorMath')
        at.data_type = 'FLOAT_VECTOR'; at.inputs[0].default_value = 'vel'; su.operation = 'SUBTRACT'; su.inputs[1].default_value = f0; sc.operation = 'SCALE'; l = g.links.new; l(tm.outputs['Frame'], su.inputs[0]); l(next(s for s in at.outputs if s.enabled and s.type == 'VECTOR'), sc.inputs[0]); l(su.outputs[0], sc.inputs['Scale']); l(i.outputs[0], sp.inputs[0]); l(sc.outputs[0], sp.inputs['Offset']); l(sp.outputs[0], o_.inputs[0])
    o.modifiers.new('anda', 'NODES').node_group = g

# ---------------------------------------------------------------- o cachorro inteiro
def poe(s, M, fios=400000, mundo=None, f0=None, M1=None, abre=1., olhar=None, coleira=(.050, .012, .010), sem=5, grosso=.00020, passo=.0045, fino=.0014, boca=.0010):
    """mundo (R, t): onde ele esta no quintal. M1: a pose um quadro depois, para o borrao"""
    rng = np.random.default_rng(sem); Rm, tm = mundo or (np.eye(3), np.zeros(3)); leva = lambda X: X @ Rm.T + tm; obs = []
    def veloc(X, w=None):
        if M1 is None: return None
        A, Rm1, tm1 = M1; Y = X.reshape(-1, 3); 
        if isinstance(w, str): R0, t0 = M[w]; R1, t1 = A[w]; Z = (Y - t0) @ R0 @ R1.T + t1
        else:
            Z = np.zeros_like(Y); rep = len(Y)//len(w)
            for i, p in enumerate(K.TUDO): k = np.repeat(w[:, i] > .004, rep); R0, t0 = M[p['o']]; R1, t1 = A[p['o']]; Z[k] += np.repeat(w[:, i], rep)[k, None]*((Y[k] - t0) @ R0 @ R1.T + t1)
            Z /= np.repeat(np.where(w > .004, w, 0).sum(1), rep)[:, None]
        return (Z @ Rm1.T + tm1 - leva(Y)).reshape(X.shape)
    def solida(nome_, V, F, mat, w, **at):
        v = veloc(V, w); A = {k: ('POINT', 'FLOAT_COLOR' if a.ndim == 2 else 'FLOAT', np.c_[a, np.ones(len(a))] if a.ndim == 2 else a) for k, a in at.items()}
        if v is not None: A['vel'] = ('POINT', 'FLOAT_VECTOR', v)
        obs.append(objeto(nome_, malha(nome_, leva(V), F, mat, A))); return obs[-1]
    def pelos(nome_, X, r, cor, w): obs.append(cabelo(nome_, leva(X.reshape(-1, 3)).reshape(X.shape), r, cor, mp, veloc(X, w))); obs[-1].data.surface = None
    mp, ms = mat_pelo(), mat_pele(); (V, F), (V2, F2), cv = K.esculpe(M, passo, fino, abre, boca); campo = lambda X: E.valor(X, K.TUDO, M, cv); P_, N_, Fl, Le, Co, Lv, W_ = [], [], [], [], [], [], []
    for nome_, (A, B), parte in (('corpo', (V, F), .66), ('cabeca', (V2, F2), .34)):
        fl, le, co, de, lv, w = tudo_em(A, M); cr, es, _ = rosto_livre(A, M); solida(nome_, A, B, ms, w, cor=manchas(A, M, co)*.42*(1 - es[:, None]) + np.array((.012, .009, .008))*es[:, None], umido=es)
        X, _, _ = sorteia(A, B, int(fios*parte*(1.3 if nome_ == 'cabeca' else 1)), (de*cr)[B].mean(1), rng); fl, le, co, de, lv, w = tudo_em(X, M); N = E.normal(X, campo); X = X - N*campo(X)[:, None]; cr = rosto_livre(X, M)[0]; tk = debaixo_da_coleira(X, M) if coleira is not None else np.ones(len(X)); le = np.minimum(le, tk*rng.uniform(.8, 1.15, len(X))); cr = cr*(tk > .001); k = rng.random(len(X)) < cr + .02; k &= cr > .01; P_.append(X[k]); N_.append(N[k]); Fl.append(fl[k]); Le.append((le*(.35 + .65*cr))[k]); Co.append(co[k]); Lv.append(lv[k]); W_.append(w[k])
    P, N, Fl, Le, Co, Lv, W = map(np.concatenate, (P_, N_, Fl, Le, Co, Lv, W_)); Co = manchas(P, M, Co)*np.exp(rng.normal(0, .13, len(P)))[:, None]
    cab = ((P - M['cab'][1]) @ M['cab'][0] - K.AT)[:, 0] > .0
    for nm, k, gr_, ju in (('pelo_corpo', ~cab, grosso, .0042), ('pelo_cabeca', cab, grosso*.62, .0026)): X, r = fia(P[k], N[k], Fl[k], Le[k], Co[k], Lv[k], rng, grosso=gr_, junta=ju, forca=.62 if nm == 'pelo_corpo' else .40); pelos(nm, X, r, np.clip(Co[k], .01, .95), W[k])
    for l in (1, -1):                                                                           # orelhas
        osso = 'ore_E' if l > 0 else 'ore_D'; V, F, (T0, meio) = K.orelha_malha(l, M); R, t = M[osso]; solida('orelha', V, F, ms, osso, cor=np.tile(K.MEL*.55, (len(V), 1)), umido=np.zeros(len(V))); n = int(fios*.075); X, _, q = sorteia(V, F, n, np.r_[np.ones(len(F)//2), np.full(len(F) - len(F)//2, .35)], rng); a, b, c, d = (V[F[q, i]] for i in range(4)); N = np.cross(c - a, d - b); N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
        fora = q < len(F)//2; Nf = (K.orelha(l)[1].reshape(-1, 3) @ R.T)[F[q, 0] % meio]; N = N*np.sign((N*Nf).sum(1)*np.where(fora, 1, -1))[:, None]; tg = (K.orelha(l)[2].reshape(-1, 3) @ R.T)[F[q, 0] % meio]; dn = (F[q, 0] % meio)//15/29; Le = np.where(fora, .0085 + .0045*dn, .005); Co = np.where(fora[:, None], K.MEL*(.66 - .22*dn[:, None]), K.MEL*.7 + K.CLARO*.2); Co = manchas(X, M, Co)*np.exp(rng.normal(0, .13, n))[:, None]; Y, r = fia(X, N, tg, Le, Co, np.full(n, .26), rng, grosso=grosso*.7, junta=.003, forca=.5); pelos('pelo_orelha', Y, r, Co, osso)
    V, F = K.nariz(M); solida('nariz', V, F, mat_nariz(), 'cab')
    mo = mat_olho(); R, t = M['cab']                                                            # olho: iris castanha, pupila, beira escura
    nu, nv = 96, 64; th, ph = np.linspace(0, np.pi, nv), np.linspace(0, 2*np.pi, nu, endpoint=False); TH, PH = np.meshgrid(th, ph, indexing='ij'); i = (np.arange(nv-1)[:, None]*nu + np.arange(nu)).ravel(); j = (np.arange(nv-1)[:, None]*nu + (np.arange(nu) + 1) % nu).ravel(); Fq = np.stack([i, i + nu, j + nu, j], 1)
    for l in (1, -1):
        S = np.array((1, l, 1.)); ex = K.EIXO*S; ex = ex if olhar is None else .30*ex + .70*np.asarray(olhar)/np.linalg.norm(olhar); ex /= np.linalg.norm(ex); ol = np.cross((0, 0, 1.), ex); ol /= np.linalg.norm(ol); oc = np.cross(ex, ol); r_ = K.R_OLHO*(1 + .045*np.exp(-(TH/.55)**2)); Q = (np.cos(TH)[..., None]*ex + (np.sin(TH)*np.cos(PH))[..., None]*ol + (np.sin(TH)*np.sin(PH))[..., None]*oc)*r_[..., None]; Q = Q.reshape(-1, 3) + K.OLHO*S; an, fi = TH.ravel(), PH.ravel(); raio = np.sin(fi*31)*.10 + np.sin(fi*17 + 2)*.12
        ir = np.array((.060, .022, .007))*(1 + raio + .5*np.clip((an - .42)/.3, 0, 1))[:, None]; c = np.where((an < .42)[:, None], (.002, .002, .002), np.where((an < .98)[:, None], ir*np.clip((1.0 - an)/.18, .15, 1)[:, None], np.array((.10, .070, .055)))); solida('olho', Q @ R.T + t, Fq, mo, 'cab', cor=c)
    if coleira is not None:                                                                     # coleira lisa, sem nada escrito
        Rp, tp = M['pesc2']; cen, eixo = COL_C, COL_E; u = np.array((0, 1., 0)); v = np.cross(eixo, u); an = np.linspace(0, 2*np.pi, 120, endpoint=False); D = (np.cos(an)[:, None]*u + np.sin(an)[:, None]*v); c0 = cen @ Rp.T + tp; D = D @ Rp.T; lo, hi = np.full(120, .02), np.full(120, .12)
        for _ in range(18): m = (lo + hi)/2; x = E.valor(c0 + D*m[:, None], K.TUDO, M) < 0; lo, hi = np.where(x, m, lo), np.where(x, hi, m)
        for _ in range(4): lo = (np.roll(lo, 1) + 2*lo + np.roll(lo, -1))/4
        ax = eixo @ Rp.T; an_ = [(-.0095, .0020), (-.0102, .0050), (-.0095, .0066), (0, .0070), (.0095, .0066), (.0102, .0050), (.0095, .0020)]; V = np.concatenate([c0 + D*(lo + h)[:, None] + ax*z for z, h in an_]); i = (np.arange(len(an_)-1)[:, None]*120 + np.arange(120)).ravel(); j = (np.arange(len(an_)-1)[:, None]*120 + (np.arange(120) + 1) % 120).ravel(); solida('coleira', V, np.stack([i, i+120, j+120, j], 1), simples('coleira', coleira, .55), 'pesc2')
    if M1 is not None: [anda(o, f0) for o in obs]
    s.cycles_curves.shape = 'RIBBONS'; s.cycles_curves.subdivisions = 2; return obs

def bolinha(s, c, r=.0335, velha=.6, n=60000, sem=8):
    """bola de tenis: feltro de fio curto e a costura clara em onda. velha 0 a 1: desbotada e suja"""
    rng = np.random.default_rng(sem); N = rng.normal(0, 1, (n, 3)); N /= np.linalg.norm(N, axis=1, keepdims=True); G = E.giro(25, 40, 60); H = N @ G; t = np.linspace(0, 2*np.pi, 400); a, b = .44*np.pi, 0; la = .75*np.sin(2*t); lo = t + .32*np.sin(4*t)*0
    S = np.stack([np.cos(t) + .33*np.cos(3*t), np.sin(t) - .33*np.sin(3*t), .94*np.sin(2*t)], 1); S /= np.linalg.norm(S, axis=1, keepdims=True); d = np.arccos(np.clip((H @ S.T).max(1), -1, 1)); costura = d < .085
    verde = np.array((.36, .44, .010))*(1 - velha) + np.array((.25, .25, .045))*velha; cor = verde*(1 + .22*velha*ruido(N*r, 90, 3)[:, None])*np.exp(rng.normal(0, .12, n))[:, None]; F = rng.normal(0, 1, (n, 3)); k = ~costura; P = N*r
    X, ra = fia(P[k], N[k], F[k], np.full(k.sum(), .0030), cor[k], np.full(k.sum(), .75), rng, grosso=.00011, junta=.0016, forca=.5); cabelo('feltro', X + np.array(c), ra, np.clip(cor[k], .01, .9), mat_pelo())
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=40, radius=r, location=c); bpy.context.object.data.materials.append(simples('borracha', tuple((np.array((.36, .44, .010))*(1 - velha) + np.array((.25, .25, .045))*velha)*.8 + .03), .8)); bpy.ops.object.shade_smooth()
