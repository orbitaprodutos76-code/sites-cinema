"""O cachorro do filme, feito em codigo: esqueleto, musculo, pele e pelo fio a fio. Medidas em metros, corpo em repouso de frente para +x,
origem no chao embaixo do peito, 55 cm no ombro. Nada baixado."""
import numpy as np
from escultura import *
AT = np.array((.135, 0, .640))                                    # onde a cabeca encaixa no pescoco; as pecas da cabeca sao medidas daqui
# ---------------------------------------------------------------- ossos: nome, pai, junta em repouso
OSSOS = [('peito', None, (-.06, 0, .42)), ('lombo', 'peito', (-.22, 0, .47)), ('bacia', 'lombo', (-.36, 0, .475)), ('pesc1', 'peito', (.01, 0, .45)), ('pesc2', 'pesc1', (.080, 0, .545)), ('cab', 'pesc2', AT), ('mand', 'cab', AT + (.055, 0, -.030)),
         ('ore_E', 'cab', AT + (.048, .050, .046)), ('esc_E', 'peito', (-.02, .045, .50)), ('bra_E', 'esc_E', (.075, .068, .385)), ('ant_E', 'bra_E', (-.015, .076, .300)), ('mao_E', 'ant_E', (.0, .074, .135)), ('ded_E', 'mao_E', (.020, .074, .048)),
         ('cox_E', 'bacia', (-.405, .058, .44)), ('per_E', 'cox_E', (-.325, .086, .300)), ('met_E', 'per_E', (-.490, .076, .165)), ('pat_E', 'met_E', (-.468, .076, .048))]
OSSOS += [(n.replace('_E', '_D'), p.replace('_E', '_D'), np.array(j)*(1, -1, 1)) for n, p, j in OSSOS if n.endswith('_E')]
RABO = [(-.480, 0, .487), (-.530, 0, .462), (-.575, 0, .425), (-.612, 0, .380), (-.640, 0, .330), (-.660, 0, .280), (-.674, 0, .235)]
OSSOS += [('rab%d' % i, 'rab%d' % (i-1) if i else 'bacia', RABO[i]) for i in range(6)]
JUNTA = {n: np.array(j, float) for n, _, j in OSSOS}

def arma(pose, desloca=(0, 0, 0), base=(0, 0, 0)):
    """pose {osso: (inclinacao, rumo, tombo)} em graus, relativo ao pai; ou {osso: ('fixo', inc, rumo, tombo)} medido no corpo. Devolve {osso: (R, t)}, X = R x + t"""
    M = {}; O = giro(*base); d = np.array(desloca, float)
    for n, pai, j in OSSOS:
        j = np.array(j, float); Rp, tp = M[pai] if pai else (O, O @ (-JUNTA['peito']) + JUNTA['peito'] + d); g = pose.get(n, (0, 0, 0))
        R = giro(*g[1:]) if g[0] == 'fixo' else Rp @ giro(*g); M[n] = (R, Rp @ j + tp - R @ j)
    return M

# ---------------------------------------------------------------- cor e pelo por regiao
MEL, CLARO, ESC, CREME = np.array((.40, .155, .034)), np.array((.58, .355, .155)), np.array((.26, .10, .028)), np.array((.66, .47, .27))
TRAS, BAIXO = np.array((-1., 0, -.35)), np.array((-.15, 0, -1.))
def _r(fluxo, pelo, cor, dens=1., lev=.42): return dict(fluxo=np.array(fluxo, float), pelo=pelo, cor=cor, dens=dens, lev=lev)
def _corpo():
    P = []; a = P.append
    a(ovo('peito', (-.085, 0, .412), (.190, .090, .128), -4, k=.03, **_r(TRAS, .026, MEL)))                                     # caixa das costelas
    a(ovo('peito', (.045, 0, .385), (.072, .070, .080), k=.035, **_r((.1, 0, -1), .034, CLARO)))                                 # peito da frente
    a(ovo('peito', (-.10, 0, .315), (.12, .045, .035), 6, k=.03, **_r((-1, 0, -.2), .028, CLARO)))                               # esterno
    a(cone('peito', (.00, 0, .492), (-.20, 0, .492), .046, .044, k=.04, **_r((-1, 0, -.1), .028, MEL*.86)))                      # cernelha e costas
    a(cone('lombo', (-.20, 0, .492), (-.35, 0, .490), .044, .046, k=.04, **_r((-1, 0, -.1), .028, MEL*.86)))
    a(ovo('lombo', (-.275, 0, .448), (.120, .066, .072), -8, k=.05, **_r(TRAS, .026, MEL)))                                      # barriga recolhida
    a(ovo('bacia', (-.405, 0, .447), (.098, .074, .078), 8, k=.04, **_r(TRAS, .028, MEL)))
    a(cone('pesc1', (-.02, 0, .440), (.080, 0, .545), .088, .068, k=.05, lado=.86, **_r((-.75, 0, -.8), .034, MEL)))             # pescoco
    a(cone('pesc2', (.080, 0, .545), (.142, 0, .632), .070, .062, k=.035, lado=.92, **_r((-.75, 0, -.8), .028, MEL)))
    a(cone('pesc1', (.060, 0, .420), (.128, 0, .530), .060, .046, k=.04, lado=.85, **_r((-.1, 0, -1), .034, CLARO)))              # garganta
    for s in (1, 0):
        L = []; b = L.append
        b(ovo('esc_E', (.015, .056, .440), (.050, .032, .098), 24, k=.035, **_r((-.5, 0, -1), .024, MEL)))                       # escapula
        b(cone('bra_E', (.068, .066, .390), (-.012, .076, .305), .046, .034, k=.03, **_r((-.4, 0, -1), .020, MEL)))
        b(ovo('bra_E', (-.045, .070, .345), (.045, .030, .050), 20, k=.03, **_r((-.6, 0, -1), .024, MEL)))                       # triceps
        b(cone('ant_E', (-.015, .076, .300), (.000, .074, .140), .0290, .0185, k=.016, **_r((-.15, 0, -1), .010, MEL*1.05, 1.2)))
        b(ovo('ant_E', (-.040, .076, .298), (.018, .015, .020), k=.014, **_r((-.3, 0, -1), .018, MEL)))                          # ponta do cotovelo
        b(ovo('mao_E', (.002, .074, .133), (.0215, .0205, .024), k=.012, **_r(BAIXO, .009, CLARO, 1.3)))                         # carpo
        b(cone('mao_E', (.001, .074, .128), (.019, .074, .052), .0185, .0195, k=.012, **_r(BAIXO, .009, CLARO, 1.3)))
        b(ovo('ded_E', (.026, .074, .033), (.031, .027, .024), k=.010, **_r((1, 0, -.5), .008, CREME, 1.4)))
        for y, x in ((-.0225, .046), (-.0078, .060), (.0078, .060), (.0225, .046)): b(ovo('ded_E', (x, .074 + y, .0185), (.021, .0098, .0155), -14, k=.0045, **_r((1, 0, -.5), .006, CREME, 1.5)))
        b(cone('cox_E', (-.400, .052, .430), (-.330, .082, .312), .082, .050, k=.04, lado=.62, **_r((-.5, 0, -1), .022, MEL)))    # coxa
        b(cone('cox_E', (-.445, .052, .425), (-.415, .070, .285), .058, .034, k=.035, lado=.66, **_r((-.35, 0, -1), .032, CLARO*.5 + MEL*.5)))
        b(cone('per_E', (-.328, .085, .300), (-.478, .077, .182), .043, .0205, k=.022, lado=.80, **_r((-.4, 0, -1), .016, MEL)))
        b(cone('per_E', (-.418, .078, .268), (-.496, .076, .178), .020, .0125, k=.020, lado=.8, **_r((-.3, 0, -1), .020, MEL)))  # tendao
        b(ovo('met_E', (-.494, .076, .166), (.0215, .0185, .024), k=.012, **_r(BAIXO, .010, MEL*.5 + CLARO*.5, 1.2)))            # jarrete
        b(cone('met_E', (-.490, .076, .160), (-.469, .076, .052), .0195, .0185, k=.012, **_r(BAIXO, .009, CLARO, 1.3)))
        b(ovo('pat_E', (-.460, .076, .032), (.031, .025, .023), k=.010, **_r((1, 0, -.5), .008, CREME, 1.4)))
        for y, x in ((-.021, -.440), (-.0073, -.427), (.0073, -.427), (.021, -.440)): b(ovo('pat_E', (x, .076 + y, .0175), (.020, .0092, .0148), -14, k=.0045, **_r((1, 0, -.5), .006, CREME, 1.5)))
        P += L if s else [espelha(q) for q in L]
    for i in range(6): a(cone('rab%d' % i, RABO[i], RABO[i+1], .0235 - .0024*i, .0235 - .0024*(i + 1), k=.006 if i else .035, **_r(np.array(RABO[i+1]) - RABO[i] + (0, 0, -.018), (.030, .040, .048, .052, .050, .042)[i], MEL if i < 4 else CLARO*.5 + MEL*.5, 1., .5)))
    return P

R_OLHO = .0120; OLHO = AT + (.1125, .0283, .0085); EIXO = np.array((cos(radians(17)), sin(radians(17)), .03)); EIXO /= np.linalg.norm(EIXO); OL = np.cross((0, 0, 1.), EIXO); OL /= np.linalg.norm(OL); OC = np.cross(EIXO, OL)
def _cabeca():
    """tudo medido a partir da nuca, focinho para +x, 21 cm da nuca ao nariz"""
    P = []; h = lambda q: (np.array(q, float) + AT)
    def a(p, sim=False): P.append(p); sim and P.append(espelha(p))
    N = None                                                      # fluxo None = foge do nariz
    R = lambda pelo, cor, dens=1.6, lev=.30: dict(fluxo=N, pelo=pelo, cor=cor, dens=dens, lev=lev)
    a(ovo('cab', h((.050, 0, .010)), (.066, .0585, .046), k=.02, **R(.013, MEL*.80)))                                               # cranio
    a(ovo('cab', h((.086, .024, .024)), (.036, .029, .027), -12, k=.016, **R(.008, MEL*.85)), True)                                    # testa, duas metades com risco no meio
    a(ovo('cab', h((.070, .040, -.012)), (.045, .025, .036), k=.022, **R(.014, MEL*.92 + CLARO*.08)), True)                          # bochecha
    a(ovo('cab', h((.104, .034, -.006)), (.030, .013, .012), -8, 8, k=.026, **R(.007, MEL*.8 + CLARO*.2)), True)                   # osso embaixo do olho
    a(ovo('cab', h((.110, .0255, .0265)), (.017, .018, .0095), -6, -20, 14, k=.010, **R(.0085, MEL*.80, 2.2, .5)), True)                               # sobrancelha
    a(ovo('cab', OLHO - (.0016, 0, 0), (.0148, .0150, .0138), k=.009, **R(.0055, MEL*.8 + CLARO*.2, 2.0)), True)                           # orbita: a palpebra abraca o olho
    a(cone('cab', h((.028, .040, .028)), h((.058, .046, .030)), .017, .013, k=.016, **R(.012, MEL*.8)), True)                       # raiz da orelha
    a(cone('cab', h((.105, 0, -.008)), h((.163, 0, -.015)), .036, .0262, k=.020, lado=1.04, **R(.0075, CLARO*.7 + CREME*.3, 3.0, .42)))   # focinho
    a(cone('cab', h((.108, 0, .012)), h((.174, 0, .0000)), .0155, .0130, k=.014, lado=1.15, **R(.0065, CLARO*.6 + MEL*.4, 3.0, .40)))    # cana do nariz
    a(ovo('cab', h((.143, .0195, -.0285)), (.038, .0145, .0225), -5, -5, k=.012, **R(.0075, CREME, 3.0, .42)), True)                     # labio de cima
    a(ovo('cab', h((.1715, .0132, -.0200)), (.0200, .0152, .0180), k=.006, **R(.0060, CREME, 3.0, .45)), True)                            # almofada do bigode
    a(cone('mand', h((.070, 0, -.042)), h((.152, 0, -.0438)), .0265, .0146, k=.004, lado=1.10, **R(.0085, CREME, 2.6, .42)))             # queixo
    a(ovo('cab', h((.030, 0, -.030)), (.046, .040, .034), k=.03, **R(.024, CLARO, 1.2)))                                           # embaixo da mandibula
    return P
CORPO, CABECA = _corpo(), _cabeca(); TUDO = CORPO + CABECA

# ---------------------------------------------------------------- rosto: olho, palpebra, boca, nariz
def amendoa(x, s, abre=1.):
    """distancia ate a fresta do olho, vista de frente (negativa dentro), e quanto esta a frente do centro. x nas medidas de repouso da cabeca"""
    d = x*np.array((1, s, 1.)) - OLHO; u, v, w = d @ OL, d @ OC, d @ EIXO; u = u*.98 + v*.10; L = .0114; q = np.clip(u/L, -1, 1); m = (1 - q*q); sob, desc = (.0060*abre + .0003)*m**.70, (.0052*abre + .0002)*m**.75; e = np.maximum(v - sob, -v - desc); return np.where(np.abs(u) < L, e*.85, np.hypot(np.abs(u) - L, np.abs(v))), w
def risca(x):
    """linha da boca fechada: distancia (m) ate a curva, no plano de lado; sobe no canto"""
    d = x - AT; X = np.clip(d[:, 0], .100, .198); z = np.interp(X, (.100, .114, .134, .154, .169, .181, .198), (-.0340, -.0425, -.0485, -.0490, -.0440, -.0380, -.0330)); return np.hypot(d[:, 0] - X, d[:, 2] - z)
def cavas(M, abre=1., boca=.0022):
    R, t = M['cab']
    def f(X, D):
        x = (X - t) @ R; q = np.linalg.norm(x - (AT + (.12, 0, -.01)), axis=1) < .11
        if not q.any(): return D
        D = np.array(D, float); y = x[q]; d = D[q]
        for s in (1, -1): e, w = amendoa(y, s, abre); d = cava(d, np.maximum(e, .002 - w), .0022)
        d = cava(d, np.maximum(risca(y) - boca, -d - .0032), .0012); D[q] = d; return D
    return [f]

# ---------------------------------------------------------------- pele
def _na_cabeca(X, M): R, t = M['cab']; return (X - t) @ R - AT
def _corta(V, F, k): F = F[k[F].all(1)]; u, i = np.unique(F, return_inverse=True); return V[u], i.reshape(F.shape)
def esculpe(M, passo=.0045, fino=.0014, abre=1., boca=.0010):
    """duas malhas do mesmo campo: corpo grosso, cabeca fina"""
    cv = cavas(M, abre, boca); cx = np.array([caixa(p, M[p['o']]) for p in TUDO]); lo, hi = cx[:, 0].min(0) - .02, cx[:, 1].max(0) + .02
    V, F = pele(*grade(lo, hi, passo, TUDO, M)); h = _na_cabeca(V, M); V, F = _corta(V, F, ~((h[:, 0] > .006) & (h[:, 2] > -.077) & (h[:, 0] < .23)))
    R, t = M['cab']; q = np.array([(x, y, z) for x in (-.02, .225) for y in (-.075, .075) for z in (-.085, .085)]) + AT; W = q @ R.T + t
    V2, F2 = pele(*grade(W.min(0), W.max(0), fino, TUDO, M, cv)); h = _na_cabeca(V2, M); V2, F2 = _corta(V2, F2, (h[:, 0] > -.004) & (np.abs(h[:, 1]) < .074) & (np.abs(h[:, 2]) < .083)); return (V, F), (V2, F2), cv

def orelha(lado=1, nu=30, nv=15):
    """aba caida, dobrada perto da raiz, com a borda da frente rente a bochecha. Devolve pontos (nu, nv, 3) em repouso e a espessura"""
    C = np.array([(.034, .034, .034), (.036, .050, .0440), (.040, .065, .0390), (.046, .0755, .020), (.053, .0805, -.008), (.061, .0800, -.035), (.068, .0775, -.057), (.072, .0755, -.070)]); L = np.array([.008, .022, .030, .031, .029, .023, .014, .002])
    t = np.linspace(0, 1, len(C)); u = np.linspace(0, 1, nu); c = np.stack([np.interp(u, t, C[:, i]) for i in range(3)], 1); l = np.interp(u, t, L)
    for _ in range(3): c[1:-1] = (c[:-2] + 2*c[1:-1] + c[2:])/4; l[1:-1] = (l[:-2] + 2*l[1:-1] + l[2:])/4
    tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); W = np.array((.84, -.50, .10)); W = W - (tg @ W)[:, None]*tg; W /= np.linalg.norm(W, axis=1, keepdims=True); N = np.cross(W, tg); N *= np.sign(N[:, 1:2] + .3*N[:, 2:3]); v = np.linspace(-1, 1, nv)
    P = c[:, None] + W[:, None]*(l[:, None]*v)[..., None] - N[:, None]*((.30*l[:, None] + .001)*np.abs(v)**2.2*np.linspace(.4, 1, nu)[:, None])[..., None] + N[:, None]*(.0022*np.sin(5*v + 9*u[:, None])*u[:, None])[..., None]
    P = P*(1, lado, 1) + AT; return P, N[:, None]*np.ones((1, nv, 1))*(1, lado, 1), tg[:, None]*np.ones((1, nv, 1))*(1, lado, 1)
def orelha_malha(lado, M, esp=.0016):
    P, N, T = orelha(lado); R, t = M['ore_E' if lado > 0 else 'ore_D']; nu, nv = P.shape[:2]; b = np.sqrt(np.clip(1 - np.linspace(-1, 1, nv)**4, 0, 1))[None, :, None]; A, B = (P + N*esp*b).reshape(-1, 3), (P - N*esp*b).reshape(-1, 3); i = (np.arange(nu-1)[:, None]*nv + np.arange(nv-1)).ravel(); f = np.stack([i, i+1, i+nv+1, i+nv], 1); n = nu*nv
    f2 = f[:, ::-1] + n; f = f[:, ::1]; (f, f2) = (f, f2) if lado > 0 else (f[:, ::-1], f2[:, ::-1]); return np.r_[A, B] @ R.T + t, np.r_[f, f2], (np.r_[A, A], n)

def nariz(M):
    """couro do nariz: bola achatada com duas narinas em virgula e o risco no meio"""
    P = [ovo('cab', AT + (.1880, 0, -.0010), (.0130, .0160, .0115), -6, k=.006), ovo('cab', AT + (.1905, .0080, -.0042), (.0092, .0080, .0080), k=.005), ovo('cab', AT + (.1905, -.0080, -.0042), (.0092, .0080, .0080), k=.005), ovo('cab', AT + (.1890, 0, -.0130), (.0070, .0050, .0080), k=.005)]; R, t = M['cab']
    def f(X, D):
        x = (X - t) @ R - AT; D = np.array(D, float)
        for s in (1, -1):
            y = x*(1, s, 1); q = np.stack([(y[:, 0] - .2000)/.0095, (y[:, 1] - .0068)/.0043, (y[:, 2] + .0024)/.0046], 1); D = cava(D, (np.linalg.norm(q, axis=1) - 1)*.0036, .0012)
            q = np.stack([(y[:, 0] - .1945)/.0085, (y[:, 1] - .0125)/.0058, (y[:, 2] + .0052 - (y[:, 1] - .0125)*.30)/.0014], 1); D = cava(D, (np.linalg.norm(q, axis=1) - 1)*.0015, .0010)
        return cava(D, np.maximum(np.hypot(x[:, 1], np.minimum(0, x[:, 0] - .200)*.5) - .0006, x[:, 2] - .002), .0010)
    q = np.array([(x, y, z) for x in (.168, .210) for y in (-.024, .024) for z in (-.026, .018)]) + AT; W = q @ R.T + t; return pele(*grade(W.min(0), W.max(0), .0006, P, M, [f]))

# ---------------------------------------------------------------- pose em pe, olhando
def em_pe(rumo_cab=0., inc_cab=0., tombo=0.):
    return dict(cab=('fixo', inc_cab, rumo_cab, tombo), pesc1=(-20, rumo_cab*.25, 0), pesc2=(-12, rumo_cab*.3, 0), ore_E=(4, 0, 3), ore_D=(4, 0, -3), esc_E=(0, 0, 0), bra_E=(-3, 0, 0), bra_D=(4, 0, 0), ant_E=(1, 0, 0), ant_D=(-2, 0, 0), cox_E=(5, 0, 0), cox_D=(-6, 0, 0), per_D=(3, 0, 0), rab0=(-30, -22, 0), rab1=(-16, -14, 0), rab2=(-18, -12, 0), rab3=(-18, -8, 0), rab4=(-12, 0, 0), rab5=(-8, 6, 0))

def deitado(rumo_cab=0., inc_cab=-4., tombo=0.):
    """barriga no chao, patas da frente esticadas, queixo em cima delas. Usar com desloca=(0, 0, -.275)"""
    p = dict(cab=('fixo', inc_cab, rumo_cab, tombo), pesc1=(-58, rumo_cab*.3, 0), pesc2=(-24, rumo_cab*.3, 0), lombo=(9, 0, 0), bacia=(7, 0, 0), rab0=(28, 14, 0), rab1=(24, 16, 0), rab2=(8, 16, 0), rab3=(-14, 14, 0), rab4=(-16, 10, 0), rab5=(-10, 8, 0))
    for l, s in (('E', 1), ('D', -1)): p.update({'esc_'+l: (4, 0, 0), 'bra_'+l: ('fixo', -4, 0, 6*s), 'ant_'+l: ('fixo', 86, -5*s, 0), 'mao_'+l: ('fixo', 82, -6*s, 0), 'ded_'+l: ('fixo', 4, -4*s, 0), 'cox_'+l: ('fixo', 34, 0, 22*s), 'per_'+l: ('fixo', -24, 0, 4*s), 'met_'+l: ('fixo', 78, 4*s, 0), 'pat_'+l: ('fixo', 0, 6*s, 0)})
    p['ant_E'], p['mao_E'], p['ded_E'] = ('fixo', 84, -10, 0), ('fixo', 82, -14, 0), ('fixo', 4, -10, 0); return p

PASSO_CEDO = .30                                                  # acerta a fase do roteiro com o desenho do galope
def _perna(p, frente, tras, dobra):
    """p = fase da pata, 0 quando toca o chao. Devolve (balanco em graus, dobra 0 a 1)"""
    p = p % 1.; ap = .24
    if p < ap: return frente + (-tras - frente)*p/ap, .12*sin(pi_*p/ap)
    q = (p - ap)/(1 - ap); return -tras + (frente + tras)*(1 - cos(pi_*q**1.08))/2, dobra*sin(pi_*q**.85)**1.3
pi_ = np.pi
def galope(fase, rumo_cab=0., inc_cab=-6., tombo=0.):
    """galope: pata de tras, pata de tras, voa esticado, pata da frente, pata da frente, voa recolhido"""
    f = fase + PASSO_CEDO; w = 2*pi_*f; arco = cos(w - 5.4)                                         # + = costas recolhidas
    p = dict(cab=('fixo', inc_cab + 3*sin(w), rumo_cab, tombo), pesc1=(-20 - 5*arco, 0, 0), pesc2=(-10, 0, 0), peito=(5*sin(w + .4), 0, 0), lombo=(8*arco, 0, 0), bacia=(13*arco, 0, 0), ore_E=(-16 - 10*sin(w), 0, 34 + 16*sin(w + 1.)), ore_D=(-16 - 10*sin(w), 0, -34 - 16*sin(w + 1.3)))
    p.update({'rab%d' % i: ((-44, -8, -6, -3, 0, 4)[i] - 7*sin(w - .7*i), 5*sin(w*.5 + i), 0) for i in range(6)})
    for l, fh, ff in (('E', 0., .48), ('D', .09, .58)):
        a, d = _perna(f - ff, 46, 48, 1.); p.update({'esc_'+l: (.28*a, 0, 0), 'bra_'+l: (.72*a, 0, 0), 'ant_'+l: (78*d + max(0., a)*.10, 0, 0), 'mao_'+l: (-88*d - max(0., -a)*.25, 0, 0), 'ded_'+l: (-30*d - max(0., -a)*.5 + max(0., a)*.1, 0, 0)})
        a, d = _perna(f - fh, 46, 44, 1.); p.update({'cox_'+l: (a - 6*arco, 0, 0), 'per_'+l: (-52*d + 10*max(0., -a)/44, 0, 0), 'met_'+l: (58*d - 22*max(0., -a)/44, 0, 0), 'pat_'+l: (-46*d - 34*max(0., -a)/44, 0, 0)})
    return p, .030 + .035*cos(2*w - 1.6)                            # e quanto o corpo sobe
