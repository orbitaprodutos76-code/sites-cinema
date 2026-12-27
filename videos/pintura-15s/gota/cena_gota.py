"""Rascunho de "A gota". Usa a casa, a rua, a gota e a coroa do filme antigo, sem editar nada de la.
As pecas antigas moram no ramo claude/ecstatic-cray-b845mc: diga onde com PECAS=/caminho/videos/pintura-15s
python cena_gota.py ceus                              os dois ceus (uma vez)
python cena_gota.py LARG AMOSTRAS 3.2,5.8,9  [min]    instantes em segundos;  0-20/12 = todos, 12 por segundo"""
import os, sys, time, inspect
AQUI_G = os.path.dirname(os.path.abspath(__file__)); PECAS = os.environ.get('PECAS', os.path.dirname(AQUI_G)); os.environ.setdefault('CACHE', os.path.join(AQUI_G, 'cache')); sys.path[:0] = [AQUI_G, PECAS]
from adapta import *
import cv2, movimento_gota as g, tinta as T_, cape
U = g.U; S = lambda f: f/U
mp.camera = lambda f: g.camera(S(f)); mp.base = g.base; mp.projeta = g.projeta; mp.luz = lambda f: g.luz(S(f)); mp.P0 = g.P0; mp.IMPACTO = int(g.TOQUE*U); mp.telhado = g.telhado; mp.gota = lambda f: g.gota(S(f)); mp.raio = lambda f: -999.; mp.largura = lambda f: .02
import onda as O
# ================================================================ quem ja foi pintado: um mapa na casa, o sol no resto
MAPA = {}
def hora():
    if 'T' not in MAPA: MAPA['T'] = T_.mapa(os.path.join(CACHE, 'mapa.npy'), MAPA.get('relevo'))
    return MAPA['T']
def grupo():
    """mesmo nome e mesmas saidas da onda antiga: cor (0 cinza, 1 colorido), q (metros para dentro da tinta), l (maciez da beira)"""
    G = bpy.data.node_groups.get('ONDA')
    if G: return G
    G = bpy.data.node_groups.new('ONDA', 'ShaderNodeTree'); G.interface.new_socket('ruido', in_out='INPUT', socket_type='NodeSocketFloat')
    for n in ('cor', 'q', 'l'): G.interface.new_socket(n, in_out='OUTPUT', socket_type='NodeSocketFloat')
    e, s = G.nodes.new('NodeGroupInput'), G.nodes.new('NodeGroupOutput'); p = no(G, 'ShaderNodeNewGeometry'); x, y, z = separa(G, p); va = no(G, 'ShaderNodeValue'); va.q.node.name = 'VARRE'
    dx = (x*-1. + 30.).abs(); dy = (y - 1.).abs()*.62; D = (dx*dx + dy*dy)**.5; n1 = ruido(G, p, .13, 3, .5); D = D*((n1 - .5)*.75 + 1.); lv = D*.10 + .35; qv = va - D
    zt = (x - g.XB)*g.SL + 3.2; tel = (z - zt) > -.075; tel = tel*(x < g.XR + .1)*(z > 3.0); s_ = (x*-1. + float(g.P0[0]))*g.K*tel + (z*-1. + g.ZC + g.S2)*(tel*-1. + 1.); fr = ((x > 29.7)*(x < 30.06)*(z > .37)).max(tel)*(y > T_.Y0)*(y < T_.Y1)
    im = G.nodes.new('ShaderNodeTexImage'); im.name = 'TINTA'; im.interpolation = 'Linear'; im.extension = 'EXTEND'; liga(G, im.inputs[0], junta(G, (y - T_.Y0)*(1/(T_.Y1 - T_.Y0)), (s_ - T_.S0)*(1/(T_.S1 - T_.S0)), 0.)); c = separa(G, V(G, im.outputs[0]), True)
    q = c[0]*fr + qv*(fr*-1. + 1.); l = c[1]*fr + lv*(fr*-1. + 1.); q = q + l*V(G, e.outputs[0])*.35; cor = ((q + l)/(l*1.15)).faixa(0., 1.)
    for i, v in enumerate((cor, q, l)): G.links.new(v.q, s.inputs[i])
    return G
def quadro_mapa(f):
    G = grupo(); t = S(f); G.nodes['VARRE'].outputs[0].default_value = float(g.varre(t)); T = hora(); q = T_.distancia(T, t, T_.P, T_.redondo(T_.SS, t)) if t > g.TOQUE else np.full_like(T, -9.); ob = MAPA.setdefault('ob', T_._obst()); q = np.where(ob, np.clip((t-T)*.9, -9, 9), q); mac = np.where(ob, .22, .012).astype(np.float32); mac = np.where(ob & (T_.YS[None] > 1.6) & (T_.YS[None] < 3), 1.1, mac); alto = (T_.SS < .05)[:, None]; mac = np.where(alto, .02, mac); velha = G.nodes['TINTA'].image; h, w = q.shape
    im = bpy.data.images.new('mapa_tinta', w, h, alpha=False, float_buffer=True); im.colorspace_settings.name = 'Non-Color'          # imagem nova a cada quadro: a antiga fica presa na memoria do render
    b = np.ones((h, w, 4), np.float32); b[..., 0] = q; b[..., 1] = mac; im.pixels.foreach_set(b.ravel()); im.update(); G.nodes['TINTA'].image = im; MAPA['q'] = q
    if velha: bpy.data.images.remove(velha)
def q_em(P, t):
    """o mesmo, em numpy, para as lascas"""
    P = np.asarray(P, float); d = P[:, 2] - g.telhado(P[:, 0]); s = np.where(d > -.075, (g.P0[0]-P[:, 0])*g.K, g.s_da_parede(P[:, 2])); u = (P[:, 1]-T_.Y0)/T_.P; v = (s-T_.S0)/T_.P; q = cv2.remap(MAPA['q'], u.astype(np.float32)[None], v.astype(np.float32)[None], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[0]; fr = np.abs(P[:, 0]-29.95) < .12; return np.where(fr, q, float(g.varre(t)) - np.hypot(P[:, 0]-30, .62*(P[:, 1]-1)))
O.grupo = grupo; O.quadro = quadro_mapa
import bairro as B, sequencia as Q, impacto as I, pingo as G_
B.casa_cape = cape.faz(B.casa)
def refaz(mod, f_, *trocas, **extra):
    s = inspect.getsource(getattr(mod, f_))
    for a, b in trocas: assert a in s, (f_, a); s = s.replace(a, b)
    mod.__dict__.update(extra); exec(s, mod.__dict__)
refaz(B, 'casa_principal', ("casa.monta('viva'", "casa_cape.monta('viva'"), ('guarnicao=tinta_de_casa(\'guarn\', np.minimum(G, .86), (.74, .72, .68), .46), ', ''), ("porta=tinta_de_casa('porta_p', D, (.24, .24, .23), .36, rug=.30), ", ''))
refaz(B, 'tinta_de_casa', ('trinca*(pre*.85 + .10)', 'trinca*(pre*.45 + .02)'), ('trinca*(pre*.6 + .1)', 'trinca*(pre*.35 + .02)'), ('q.faixa(-.075, -.030, 0., .86)', 'q.faixa(-.022, -.004, 0., .40)'))
refaz(B, 'lascas', ('jan = [(-5, -3), (-1, 1), (3.4, 5.4)]', 'jan = %r' % (g.JAN,)), ("falta = np.linalg.norm(P - mp.P0, axis=1) - (mp.raio(f) if f >= mp.IMPACTO else -999)", 'falta = -q_em(P, f/60.); falta = np.where(falta < 0, falta*6, falta)'), ('n = 7600', 'n = 3000'), ('.16*w**2', '.035*w**2'), ('rng.normal(0, 1.6, (n, 3))', 'rng.normal(0, .8, (n, 3))'), q_em=q_em)
refaz(B, 'gramado', ('(7.2, 15., 36.)', '(0., 6., 20.)'))
refaz(B, 'no_lote', ('a |= (x > 27.6) & (x < 30.) & (u > .9) & (u < 6.);', 'a |= np.where(k == 0, (x > 28.3) & (x < 30.) & (u > 1.) & (u < 3.5), (x > 27.6) & (x < 30.) & (u > .9) & (u < 6.));'), ('(u > 1.5) & (u < 3.) & (x > 18) & (x < 28)', '(u > 1.5) & (u < 3.) & (x > 18) & (x < 29)'))
refaz(B, 'plantas', ('for u in np.r_[np.arange(-7.6, .9, .82), np.arange(6.3, 8.1, .82)]:', 'for u in (np.r_[np.arange(-7.6, -.5, .82), np.arange(3.9, 8.1, .82)] if (cx, cy) == mp.CASA_XY else np.r_[np.arange(-7.6, .9, .82), np.arange(6.3, 8.1, .82)]):'))
refaz(B, 'ruas', ("    objeto('calcada', M.malha('calcada', [mc]))", "    [laje(x, x + 1.2, 1.65, 2.85, .010) for x in (27.51,)]\n    objeto('calcada', M.malha('calcada', [mc]))"))
refaz(B, 'ceus', ("('luz', 2048, 16), ('fundo', 8192, 8)", "('luz', 1024, 12), ('fundo', 4096, 6)"))
I.N_, I.X_, I.Y_ = g.NT, -g.DT, np.array([0, 1., 0]); I.BASE = np.stack([I.X_, I.Y_, I.N_], 1)

def liso(nome_, cor, rug=.5, esp=.4, **k):
    m = bpy.data.materials.get(nome_)
    if m: return m
    m, t = material(nome_); fecha(t, principled(t, Base_Color=tuple(cor), Roughness=rug, Specular_IOR_Level=esp, **k)); O.grava(t, 1.); return m
def tira_obj(n):
    o = bpy.data.objects.get(n)
    if o: me = o.data; bpy.data.objects.remove(o); me.users or (bpy.data.meshes.remove(me) if isinstance(me, bpy.types.Mesh) else bpy.data.curves.remove(me))
# ================================================================ a pele de tinta: malha de verdade em cima das telhas e das tabuas
PM = .006; YA, YB, SA, SB_ = -.30, 2.70, -.12, 6.86
def chao():
    """altura das telhas, da moldura e das tabuas embaixo da tinta: raios contra a casa, uma vez"""
    arq = os.path.join(CACHE, 'chao.npz')
    if os.path.exists(arq): return np.load(arq)['h']
    from mathutils.bvhtree import BVHTree
    t0 = time.time(); o = bpy.data.objects['casa']; me = o.data; n = len(me.vertices); co = np.empty(n*3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3) + np.array(o.location, np.float32); F = [f for f, q in ((tuple(p.vertices), co[list(p.vertices)]) for p in me.polygons) if q[:, 0].max() > 29.5 and q[:, 0].min() < 33.6 and q[:, 1].max() > YA-.1 and q[:, 1].min() < YB+.1 and q[:, 2].max() > .3]; u = sorted({v for f in F for v in f}); ix = {v: i for i, v in enumerate(u)}; A = BVHTree.FromPolygons([tuple(map(float, co[v])) for v in u], [tuple(ix[v] for v in f) for f in F])
    ys, ss = np.arange(YA, YB+1e-6, PM), np.arange(SA, SB_+1e-6, PM); C, N = g.perfil(ss); h = np.zeros((len(ss), len(ys)), np.float32)
    for i in range(len(ss)):
        a = C[i] + N[i]*.12; d = tuple(-N[i])
        for j, y in enumerate(ys): r = A.ray_cast((a[0], y, a[2]), d, .5); h[i, j] = .12 - r[3] if r[0] is not None else np.nan
    h = np.where(np.isnan(h), -.16, h); np.savez(arq, h=h); print('CHAO %.0fs' % (time.time()-t0), h.shape, flush=True); return h
def onda_1d(y, sem): r = np.random.default_rng(sem); return sum(np.sin(y*k + p)*a for k, p, a in zip(r.uniform(14, 60, 6), r.uniform(0, 6.3, 6), r.uniform(.5, 1, 6)))/3
def mat_pele():
    m = bpy.data.materials.get('pele')
    if m: return m
    m, t = material('pele'); p = no(t, 'ShaderNodeNewGeometry'); f = atributo(t, 'fio', saida=2); sec = no(t, 'ShaderNodeValue'); sec.q.node.name = 'SECA'; n = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(1., 1., .25)), 26., 3, .5)
    c = mist(t, f.faixa(0., 1.), tuple(TINTA*[.86, .80, .70]), tuple(np.minimum(TINTA*[1.06, 1.05, 1.1], .95))); fecha(t, principled(t, Base_Color=c, Roughness=sec*.24 + .13, Specular_IOR_Level=.42, Coat_Weight=sec*-.6 + .6, Coat_Roughness=.04, Normal=relevo(t, n, .10, .002))); O.grava(t, 1.); return m
_b = {}
def pele(f):
    """a frente e um cordao gordo e redondo; atras dela fica um filme fino, com riscos que descem"""
    tira_obj('pele'); t = S(f)
    if not g.TOQUE + .03 < t < 14.9: return
    if not _b:
        h = chao(); ys, ss = np.arange(YA, YB+1e-6, PM), np.arange(SA, SB_+1e-6, PM); T = hora(); u, v = np.meshgrid((ys-T_.Y0)/T_.P, (ss-T_.S0)/T_.P); C, N = g.perfil(ss); vz = np.exp(.5*T_.campo(1, .016, .30)+.4*T_.campo(5, .040, .6)); m = lambda A: cv2.remap(A.astype(np.float32), u.astype(np.float32), v.astype(np.float32), cv2.INTER_CUBIC)
        _b.update(fora=m(T_._obst()) > .5, h=h, liso=cv2.GaussianBlur(h, (0, 0), .014/PM), ys=ys, ss=ss, T=cv2.GaussianBlur(np.where(m(T_._obst()) > .5, 60, cv2.remap(T, u.astype(np.float32), v.astype(np.float32), cv2.INTER_LINEAR)), (0, 0), .6), C=C, N=N, gordo=np.clip(cv2.GaussianBlur(m(vz), (0, 0), 3), .5, 2.2), risco=m(T_.campo(11, .012, .35)))
    b = _b; q = T_.distancia(b['T'], t, PM, T_.redondo(b['ss'], t), b['fora']); s = b['ss'][:, None]; tel = np.clip((g.SB-s)/.2, 0, 1); r = .017 + .026*tel; hb = (.0095 + .0205*tel)*b['gordo']; x = np.clip(q/r, 0, 1); bojo = hb*np.sqrt(np.clip(1-(1-x)**2, 0, 1)); cai = np.exp(-np.clip(q-r, 0, 9)/(.05+.07*tel)); fino = .0012 + .0045*tel + (.0007+.0016*tel)*np.clip(b['risco'], -1, 2); sec = float(g.e(10.6, 12.6, t)); esp = np.where(q > 0, np.minimum(bojo, fino) + (bojo-np.minimum(bojo, fino))*cai, 0)*(1-.55*sec)
    ju = float(g.e(g.BEIRAL, 6.35, t)*(1-.55*g.e(6.6, 7.8, t))); lob = .55+.45*onda_1d(b['ys'], 3)[None]; esp = esp + ju*.020*np.exp(-((s-(g.S2+.012))/.030)**2)*lob*np.clip(q/.02, 0, 1)                        # junta no beiral antes de descer
    esp = cv2.GaussianBlur(esp.astype(np.float32), (0, 0), 1.15); b['esp'], b['q'] = esp, q; esp = np.where(q < .003, esp-np.clip(.003-q, 0, .012)*(.6+.8*tel), esp); cob = np.clip(esp/.006, 0, 1); H = b['h']*(1-cob*.8) + np.maximum(b['liso'], b['h']-.004)*cob*.8; H = np.maximum(H, b['h']) + esp; H = np.where(b['h'] < -.14, b['liso']+esp, H); ok = q > -2.4*PM
    if t >= g.FITA_TIRA[0]: ok &= ~((b['ys'][None] > g.BATENTE[0]-.001) & (s > g.s_da_parede(2.72)))
    if t > 7.6: ok &= s > g.S1 - .3*max(0, 1-(t-7.6))                                                                                     # o telhado ja saiu do quadro: quem mostra e o material dele
    k = ok[:-1, :-1] & ok[1:, :-1] & ok[:-1, 1:] & ok[1:, 1:]
    if not k.any(): return
    ns, ny = q.shape; P = b['C'][:, None] + b['N'][:, None]*H[..., None]; P[..., 1] = b['ys'][None]; i = np.arange(ns*ny).reshape(ns, ny); F = np.stack([i[:-1, :-1][k], i[1:, :-1][k], i[1:, 1:][k], i[:-1, 1:][k]], 1); us = np.unique(F); mapa_ = np.full(ns*ny, -1, np.int32); mapa_[us] = np.arange(len(us)); fio = np.clip(1-q/.05, 0, 1)*(q < .05)
    m = mat_pele(); m.node_tree.nodes['SECA'].outputs[0].default_value = sec; objeto('pele', malha('pele', P.reshape(-1, 3)[us], mapa_[F], m, dict(fio=('POINT', 'FLOAT', fio.ravel()[us]))))
# ================================================================ pingos do beiral, em camera lenta
_r = np.random.default_rng(12); PINGOS = [(1.205, .0125, 5.95, 6.62, 1.)] + [(float(y), float(r), float(a), float(a+d), float(v)) for y, r, a, d, v in zip((1.31, 1.12, 1.255, 1.03, 1.40, 1.17), (.0075, .0085, .006, .0065, .0055, .0065), (6.1, 6.25, 6.6, 6.75, 6.9, 7.3), _r.uniform(.45, .7, 6), _r.uniform(.8, 1.1, 6))]
def pingos(f):
    for i, (y, r, nasce, solta, v) in enumerate(PINGOS):
        n = 'pingo%d' % i; tira_obj(n); t = S(f)
        if not nasce < t < solta + 1.9: continue
        cr = float(g.e(nasce, solta-.05, t)); P, F = G_.corpo(4 if t < solta else min(4 + (t-solta)*22, 30), r*(.35+.65*cr), 1.3*i); P = P*[1, -1, -1]
        def em(t): q = max(0, t-solta); return (float(g._c[0]-g.RO-.004-.016*cr), y, float(g.ZC - .004 - r*2.3*cr - .5*2.5*q*q*v - .05*q))
        o = objeto(n, malha(n, P, F, bpy.data.materials['tinta_gota']))
        for k in (f-3, f, f+3): o.location = em(S(k)); o.keyframe_insert('location', frame=k)
# ================================================================ fita azul
FITA_L = .118; YF = 1.69
def corrente():
    """a fita solta e simulada: corrente com peso e rigidez. Uma mao que nao se ve puxa a ponta para fora e para baixo, depois larga"""
    if 'corr' in _b: return _b['corr']
    z0, z1 = .42, 2.70; n = 64; L = (z1-z0)/(n-1); X = np.c_[np.full(n, g.X_BAT-.001), np.full(n, YF), np.linspace(z1, z0, n)]; X0 = X.copy(); V_ = np.zeros_like(X); dt = 1/600; out = {}; t0 = g.FITA_TIRA[0]
    mao = [g.liga([0, .25, .6, 1.0, 1.45, 1.9], a) for a in ([29.944, 29.80, 29.50, 29.30, 29.20, 29.10], [1.69, 1.70, 1.80, 2.02, 2.35, 2.75], [2.70, 2.60, 2.12, 1.32, .55, -.1])]; k = 0
    for i in range(int(2.2/dt)):
        t = i*dt; p = float(g.descola_z(t0+t)); solto = X0[:, 2] > p
        if i % 10 == 0: out[k] = X.copy(); k += 1
        A = np.zeros_like(X); A[:, 2] = -3.2; V_ = (V_ + A*dt)*(1-3.2*dt); Xn = X + V_*dt
        for _ in range(26):
            Xn[0] = [float(c(min(t, 1.9))) for c in mao]; d = np.diff(Xn, axis=0); ln = np.linalg.norm(d, axis=1, keepdims=True); c = d*(1-L/np.maximum(ln, 1e-9))*.5; Xn[:-1] += c; Xn[1:] -= c; m = (Xn[2:]+Xn[:-2])/2-Xn[1:-1]; Xn[1:-1] += m*.10; Xn[~solto] = X0[~solto]; Xn[:, 0] = np.where(solto, np.minimum(Xn[:, 0], g.X_BAT-.0012), Xn[:, 0])
        V_ = (Xn-X)/dt; V_[~solto] = 0; X = Xn
    _b['corr'] = out; return out
def mat_fita():
    m = bpy.data.materials.get('fita_azul')
    if m: return m
    m, t = material('fita_azul'); p = atributo(t, 'pint', saida=2); lado = no(t, 'ShaderNodeNewGeometry', saida='Backfacing'); r = ruido(t, no(t, 'ShaderNodeTexCoord', saida=3), 90., 3, .6); az = mist(t, r*.25, tuple(FITA), tuple(FITA*.72)); c = mist(t, p.faixa(.3, .6)*(lado*-1.+1.), az, tuple(TINTA)); c = mist(t, lado, c, tuple(FITA*.55+.10)); fecha(t, principled(t, Base_Color=c, Roughness=mist_(t, p, .55, .22), Specular_IOR_Level=.35, Normal=relevo(t, r, .12, .001))); O.grava(t, 1.); return m
mist_ = B.mist_f
def fita(f):
    tira_obj('fita'); tira_obj('rolo'); t = S(f); a0, a1 = g.FITA_POE; b0, b1 = g.FITA_TIRA
    if t < a0 or t > b0+2.1: return
    nz, ny = 300, 17; ys = np.linspace(-.5, .5, ny)*FITA_L; zf = max(float(g.rolo_z(t)), .42) if t < a1 else .42; zs = np.linspace(2.70, zf, nz); 
    if t < b0: C = np.c_[np.full(nz, g.X_BAT-.0012), np.full(nz, YF), zs]; N = np.tile([-1., 0, 0], (nz, 1)); pi_ = np.zeros((nz, ny)); al = pi_
    else:
        Xc = corrente(); k = min((t-b0)*60, max(Xc)-1e-3); i = int(k); X = Xc[i]*(1-(k-i)) + Xc[min(i+1, max(Xc))]*(k-i); u = np.linspace(0, 63, nz); C = np.stack([np.interp(u, np.arange(64), cv2.GaussianBlur(X[:, j:j+1].astype(np.float32), (1, 5), 1.)[:, 0]) for j in range(3)], 1); d = np.gradient(C, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); la = np.array([0, 1., 0]); N = np.cross(d, la); N = N/np.linalg.norm(N, axis=1, keepdims=True); N = -N
        if 'pf' not in _b: q = T_.distancia(_b['T'], b0, PM, T_.redondo(_b['ss'], b0), _b['fora']); u_, v_ = np.meshgrid((YF+ys-YA)/PM, (g.s_da_parede(np.linspace(2.70, .42, nz))-SA)/PM); _b['pf'] = (cv2.remap(q, u_.astype(np.float32), v_.astype(np.float32), cv2.INTER_LINEAR), cv2.remap((_b['esp'] if 'esp' in _b else np.zeros_like(q)).astype(np.float32), u_.astype(np.float32), v_.astype(np.float32), cv2.INTER_LINEAR))
        pi_ = np.clip(_b['pf'][0]/.004+.5, 0, 1); al = _b['pf'][1]*pi_
    P = C[:, None] + np.array([0, 1., 0])*ys[None, :, None] + N[:, None]*(al[..., None]+.0002); i = np.arange(nz*ny).reshape(nz, ny); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); me = malha('fita', P.reshape(-1, 3), F, mat_fita(), dict(pint=('POINT', 'FLOAT', pi_.ravel()))); objeto('fita', me)
    if me.polygons[len(me.polygons)//2 if t < b0 else -1].normal.x > 0: me.flip_normals()
    if t < a1:
        r = .046; M = Monte(); n = 64; a = np.arange(n)*2*pi/n; per = [(-.5, .034), (-.5, 1.*r), (.5, 1.*r), (.5, .034), (-.5, .034)]; V_ = np.concatenate([np.c_[np.cos(a)*q, np.full(n, w*FITA_L), np.sin(a)*q] for w, q in per]); j = np.arange(n)
        for k in range(4): M.poe(V_, np.stack([j+k*n, (j+1) % n+k*n, (j+1) % n+(k+1)*n, j+(k+1)*n], 1), 1 if k == 3 else 0)
        o = objeto('rolo', M.malha('rolo', [mat_fita(), liso('papelao', (.42, .30, .17), .8)], True)); [setattr(p, 'use_smooth', p.area < .002 and abs(p.normal.y) < .5) for p in o.data.polygons]
        for k in (f-3, f, f+3): z = float(g.rolo_z(S(k))); o.location = (g.X_BAT-.002-r, YF, z); o.rotation_euler = (0, (2.7-z)/r, 0); o.keyframe_insert('location', frame=k); o.keyframe_insert('rotation_euler', frame=k)
# ================================================================ marcas do menino no batente
NUM = {3: [(.08, .92), (.42, 1.), (.72, .82), (.62, .60), (.36, .53), (.68, .44), (.76, .20), (.48, .0), (.10, .08)], 4: [(.60, 1.), (.08, .34), (.80, .36), None, (.60, .62), (.58, -.02)], 5: [(.74, 1.), (.24, .98), (.18, .58), (.52, .62), (.76, .36), (.58, .04), (.12, .04)], 6: [(.66, 1.), (.28, .66), (.12, .28), (.36, .0), (.70, .18), (.60, .46), (.18, .36)], 7: [(.10, .95), (.78, 1.), (.52, .52), (.34, .0)]}
def risco(M, pts, larg, x, ate=1.):
    """traco de lapis: fita estreita com beira irregular"""
    p = np.asarray(pts, float)
    if len(p) > 2: tt = np.linspace(0, len(p)-1, len(p)*8); p = np.stack([g.liga(np.arange(len(p)), p[:, i])(tt) if len(p) > 3 else np.interp(tt, np.arange(len(p)), p[:, i]) for i in (0, 1)], 1)
    else: p = p[0] + (p[1]-p[0])*np.linspace(0, 1, 14)[:, None]
    n = max(2, int(round(len(p)*ate))); p = p[:n]; d = np.gradient(p, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); r = larg/2*(1+.22*np.sin(np.arange(n)*1.7+len(p))); a = p+np.c_[-d[:, 1], d[:, 0]]*r[:, None]; b = p-np.c_[-d[:, 1], d[:, 0]]*r[:, None]; V_ = np.concatenate([np.c_[np.full(n, x), q[:, 0], q[:, 1]] for q in (a, b)]); i = np.arange(n-1); M.poe(V_, np.stack([i, i+1, i+1+n, i+n], 1))
def marcas(f):
    tira_obj('marcas'); t = S(f)
    if t < 6.4: return
    M = Monte(); x = g.X_BAT-.0006; rng = np.random.default_rng(2)
    for k, h in g.IDADES.items():
        z = g.PISO+h; inc = rng.uniform(-.004, .004); u0, u1 = 0., 1.
        if k == 7:
            u0 = float(np.clip((t-g.RISCO7[0])/.22, 0, 1)); u1 = float(np.clip((t-g.RISCO7[0]-.24)/.2, 0, 1))
            if u0 <= 0: continue
            risco(M, [(1.632, z), (1.746, z+inc)], .0062, x, u0)
        else: risco(M, [(1.632, z), (1.746, z+inc)], .0062, x)
        if k == 7 and u1 <= 0: continue
        tam, larg = .049, .040; y0 = 1.728; p = [None if q is None else (y0-q[0]*larg, z+.007+q[1]*tam) for q in NUM[k]]; parte = []; tr = []
        for q in p+[None]:
            if q is None: tr.append(parte); parte = []
            else: parte.append(q)
        [risco(M, q, .0068, x, u1 if k == 7 else 1.) for q in tr if len(q) > 1]
    objeto('marcas', M.malha('marcas', [liso('grafite', (.022, .024, .030), .75)]))
# ================================================================ sombras de mae e filho: recortes entre o sol e a parede
sys.path.append(os.path.join(AQUI_G, '..', 'marcas'))
def pessoas(f):
    [tira_obj(n) for n in ('s_men', 's_mae')]; t = S(f)
    if not 12.3 < t < 15.9: return
    import sombras as Z; p = g.gente(t)
    for n, M, k in (('s_men', Z.menino(**p['men']), .75), ('s_mae', Z.mae(**p['mae']), 1.15)):
        c = Z.contorno(M)
        if c is None: continue
        w = np.c_[np.full(len(c), 29.966), 1.69-(c[:, 0]+.16), g.PISO+c[:, 1]]; w = w[(w[:, 2] > -.5)]; P = w + g.SOL*k; me = bpy.data.meshes.new(n); me.from_pydata([tuple(v) for v in P], [], [tuple(range(len(P)))]); me.materials.append(liso('preto', (0, 0, 0), 1.)); o = objeto(n, me); o.visible_camera = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False
# ================================================================ camera, mundo e quadro
def reta(o):
    a = o.animation_data.action
    try: fc = [c for l in a.layers for st in l.strips for cb in st.channelbags for c in cb.fcurves]
    except AttributeError: fc = a.fcurves
    for c in fc:
        for k in c.keyframe_points: k.interpolation = 'LINEAR'
def caixas(s):
    """duas caixas de luz que andam com a camera e so aparecem no brilho da tinta: sem elas, dia nublado deixa a tinta sem volume"""
    for n, tam, e in (('cx_alto', (1.2, .16), 5.), ('cx_lado', (.13, 1.4), 5.)):
        l = bpy.data.lights.new(n, 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = tam; l.energy = e; o = objeto(n, l); o.visible_camera = o.visible_diffuse = False
def poe_caixas(t):
    from mathutils import Vector
    c = g.camera(t); fr, di, ci = g.base(c); p = np.array(c[:3]); al = p + fr*g.foco(t); L = g.luz(t); k = (1-.75*L)*(1-float(g.e(14.6, 15.4, t)))*float(g.e(g.TOQUE, 3.3, t))
    for n, q in (('cx_alto', p + np.array([0, 0, 1.])*.95 - fr*.1), ('cx_lado', p + di*.95 + ci*.25)):
        o = bpy.data.objects[n]; o.location = tuple(q); o.rotation_euler = Vector(q-al).to_track_quat('Z', 'Y').to_euler(); o.data.energy = (4.6 - 1.6*float(g.e(6.6, 7.6, t)))*k
def camera_viva(s):
    from mathutils import Matrix
    d = bpy.data.cameras.new('cam'); d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.sensor_width = 20.25; d.clip_start = .004; d.clip_end = 5000; d.dof.use_dof = True; o = objeto('cam', d); o.rotation_mode = 'QUATERNION'; ant = None; s.camera = o
    for q in range(0, int(g.DUR*U)+3):
        c = mp.camera(min(q, g.DUR*U)); fr, di, ci = g.base(c); r = Matrix(((di[0], ci[0], -fr[0]), (di[1], ci[1], -fr[1]), (di[2], ci[2], -fr[2]))).to_quaternion()
        if ant is not None and r.dot(ant) < 0: r.negate()
        ant = r; o.location = c[:3]; o.rotation_quaternion = r; d.lens = c[6]; [o.keyframe_insert(k, frame=q) for k in ('location', 'rotation_quaternion')]
    reta(o)
def gota(f):
    from mathutils import Vector
    tira_obj('gota'); t = S(f); [tira_obj('gotinha%d' % k) for k in range(4)]
    if t >= g.TOQUE: return
    f30 = t/g.TOQUE*70; q = g.gota(t); v = g.gota(t+.02)-g.gota(max(t-.02, 0)); v /= np.linalg.norm(v); e = v*.35+np.array([0, 0, -.65]); P, F = G_.corpo(f30, g.GOTA_R, 0.); o = objeto('gota', malha('gota', P, F, bpy.data.materials['tinta_gota'])); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(e/np.linalg.norm(e)).to_track_quat('Z', 'Y')
    for k in range(f-3, f+4): o.location = tuple(g.gota(max(S(k), 0))); o.keyframe_insert('location', frame=k)
    reta(o)
    for j, (a, b, d, r) in enumerate(((-.021, .034, .020, .0017), (.024, .047, .050, .0011), (.017, -.040, .035, .0013), (-.026, -.018, .075, .0020))):
        P, F = G_.corpo(f30+17*j, r, 1.3*j, False); o = objeto('gotinha%d' % j, malha('gt%d' % j, P, F, bpy.data.materials['tinta_gota']))
        for k in range(f-3, f+4): x = max(S(k), 0); fr, di, ci = g.base(g.camera(x)); o.location = tuple(g.gota(x)+di*(a+.0015*sin(x*.18+j))+ci*(b-.005*x)+fr*d); o.keyframe_insert('location', frame=k)
        reta(o)
def coroa(f):
    """a batida antiga, esticada em camera lenta"""
    t = (S(f)-g.TOQUE)*30*.85; mat = bpy.data.materials['tinta_gota']; guarda = mp.IMPACTO; mp.IMPACTO = 0
    try: I.poe(t if 0 <= t <= 11 else -1, mat)
    finally: mp.IMPACTO = guarda
def sombra_de_arvore():
    """arvores que so existem para o sol: a sombra comprida delas atravessa o gramado no fim"""
    c = [o.data for o in bpy.data.collections['arv_rua'].objects]
    for i, (x, y, e, r) in enumerate(((9.2, -11.5, .84, .4), (6.4, 1.8, .92, 2.1))): o = objeto('so_sombra%d' % i, c[(0, 3)[i]], loc=(x, y, 0), rot=(0, 0, r), esc=(e, e, e)); o.visible_camera = o.visible_glossy = o.visible_diffuse = False
def mundo(ts):
    t = time.time(); s = zera(); s.render.fps = U; grupo(); G_.mat_tinta().use_fake_user = True; O.grava(bpy.data.materials['tinta_gota'].node_tree, 1.); B.casa_principal(); h = chao(); T = MAPA; ys, ss = np.arange(YA, YB+1e-6, PM), np.arange(SA, SB_+1e-6, PM); R = np.zeros((T_.NS, T_.NY), np.float32); i0, j0 = int((SA-T_.S0)/T_.P), int((YA-T_.Y0)/T_.P); q = cv2.resize(h, (int(len(ys)*PM/T_.P), int(len(ss)*PM/T_.P)), interpolation=cv2.INTER_AREA); R[i0:i0+q.shape[0], j0:j0+q.shape[1]] = q; T['relevo'] = R; hora(); quadro_mapa(int(ts[0]*U)); print('CASA e mapa %.0fs' % (time.time()-t), flush=True)
    longe = [x for x in list(np.arange(0, 2.7, .12)) + list(np.arange(14.8, 20.01, .15))]; cams = [g.camera(x) for x in longe]; B.lascas(int(ts[0]*U)); B.vizinhas(); B.ruas(); B.miudezas(); B.gramado(cams); B.plantas(cams); sombra_de_arvore(); Q.luz_viva(s); caixas(s); camera_viva(s); print('MUNDO %.0fs' % (time.time()-t), flush=True); return s
def acende(s, L):
    s.world.node_tree.nodes['QUANTO'].inputs[0].default_value = L
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and 'cheia' in o: o.data.energy = max(o['cheia']*((1-L) if o.name == 'rebate' else L), 1e-3)                 # nunca zero: luz apagada some da memoria e nao volta
def poe(s, f):
    t = S(f); O.quadro(f); acende(s, g.luz(t)); poe_caixas(t); gota(f); coroa(f); pele(f); pingos(f); fita(f); marcas(f); pessoas(f)
    if 3. < t < 18. or MAPA.get('lf') is None: B.lascas(f); MAPA['lf'] = f
    b = bpy.data.materials['telha_p'].node_tree.nodes.get('AMARELO')
    if b: b.outputs[0].default_value = .30 if t > 14.7 else 0.
    s.render.motion_blur_shutter = float(np.interp(t, [0, 2.3, 2.8], [.7, .9, 2.])); s.camera.data.dof.aperture_fstop = g.diafragma(t); s.camera.data.dof.focus_distance = g.foco(t); O.completa(s); s.frame_set(int(f))
def arq(f, larg): return os.path.join(CACHE, 'rua_q%d_%d_p00.exr' % (f, larg))
if __name__ == '__main__':
    if sys.argv[1] == 'ceus': t = time.time(); B.ceus(); print('CEUS %.0fs' % (time.time()-t)); sys.exit()
    larg, am = int(sys.argv[1]), int(sys.argv[2]); mi = float(sys.argv[4]) if len(sys.argv) > 4 else 60.; ts = []
    for p in sys.argv[3].split(','):
        if '-' in p: a, r = p.split('-'); b, k = r.split('/'); ts += [float(a)+i/float(k) for i in range(int(round((float(b)-float(a))*float(k))))]
        else: ts.append(float(p))
    fila = [f for f in [int(round(t*U)) for t in ts] if not os.path.exists(arq(f, larg))]
    if os.environ.get('PARTE'): a, b = map(int, os.environ['PARTE'].split('/')); fila = fila[a::b]
    if not fila: print('NADA A FAZER'); sys.exit()
    t0 = time.time(); s = mundo([S(fila[0])]); render.ajusta(s, larg, am, float(os.environ.get('OBTURADOR', 2.))); s.render.film_transparent = True; c = s.cycles; c.diffuse_bounces = 1; c.max_bounces = 4; c.glossy_bounces = 2; c.transparent_max_bounces = 3; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_prefilter = 'FAST'
    for f in fila:
        if time.time()-t0 > mi*60: print('PAUSA', flush=True); break
        t = time.time(); poe(s, f); t1 = time.time(); c.seed = 1000+f; s.render.filepath = arq(f, larg)[:-4]+'_tmp.exr'; bpy.ops.render.render(write_still=True); os.replace(s.render.filepath, arq(f, larg)); print('Q %.2fs  %.1fs (preparo %.1f)' % (S(f), time.time()-t, t1-t), flush=True)
