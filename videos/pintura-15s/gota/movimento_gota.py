"""PINTURA, "A gota". 20 s, um plano so. Todo o movimento em funcao do tempo t (segundos). So numpy.
Metros, o mesmo mundo do filme antigo: x para dentro do lote, y para a esquerda de quem olha da rua, z para cima. Fachada em x=30.
A casa e a mesma, com beiral curto e sem telhadinho na porta: e o que deixa a tinta descer do telhado ate o batente.
python movimento_gota.py   confere velocidade, sentido e enquadramento"""
import numpy as np
from math import sin, cos, radians, degrees, atan2, asin, sqrt, pi
DUR, U, W, H, SENSOR = 20.0, 60, 1080, 1920, 36.0                       # U = unidades por segundo do relogio da cena
TOQUE, BEIRAL = 2.7, 5.45                                               # a gota bate; a tinta chega na beira do telhado
# ---------- casa
BEI = .14; XB = 30 - BEI; SL = (7.0 - 3.2)/(4.5 + BEI); K = sqrt(1 + SL*SL); XR = 34.5
def telhado(x): return 3.2 + SL*(np.asarray(x, float) - XB)
JAN = [(-6.3, -4.5), (-2.4, -.6), (4.3, 6.1)]; JAN_Z = (.95, 2.45); PORTA = (1.75, 2.75, .42, 2.55); PISO = .36
BATENTE = (1.63, 1.75, .42, 2.70); X_BAT = 30 - .055                    # onde ficam as marcas e a fita
IDADES = {3: .95, 4: 1.02, 5: 1.09, 6: 1.155, 7: 1.22}                  # altura a partir do piso
_x0 = XB + 27.55*.145/K; P0 = np.array([_x0, 1.2, float(telhado(_x0))])                 # no meio de uma telha, longe da emenda
SOL = np.array([cos(radians(21))*cos(radians(205)), cos(radians(21))*sin(radians(205)), sin(radians(21))])
# ---------- caminho da tinta esticado: s = metros desde a batida. Telhado, dobra da beira, parede
NT = np.array([-SL, 0, 1])/K; DT = np.array([-1, 0, -SL])/K; RO = .05; GI = pi/2 - atan2(SL, 1); SB = (P0[0] - XB)*K; S1 = SB - .02; S2 = S1 + RO*GI
_c = P0 + DT*S1 - NT*RO
def perfil(s):
    """ponto e normal do caminho (sem o relevo das telhas e tabuas)"""
    s = np.asarray(s, float)[..., None]; a = np.clip((s - S1)/RO, 0, GI); r = atan2(SL, 1) ; n = np.concatenate([-np.sin(r + a), 0*a, np.cos(r + a)], -1)
    return np.where(s < S1, P0 + DT*s, _c + n*RO + np.array([0, 0, -1.])*np.maximum(s - S2, 0)), n
XP = float(_c[0] - RO); ZC = float(_c[2])                               # plano de onde se mede a parede; altura onde ele comeca
def s_da_parede(z): return S2 + ZC - np.asarray(z, float)
def z_da_parede(s): return ZC - (np.asarray(s, float) - S2)
# ---------- curvas
def liga(xs, ys):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float); h = np.diff(xs); d = np.diff(ys)/h; m = np.zeros_like(ys)
    for i in range(1, len(xs)-1):
        if d[i-1]*d[i] > 0: a, b = 2*h[i]+h[i-1], h[i]+2*h[i-1]; m[i] = (a+b)/(a/d[i-1]+b/d[i])
    m[0] = d[0]; m[-1] = 0
    def F(x):
        x = np.clip(np.asarray(x, float), xs[0], xs[-1]); i = np.clip(np.searchsorted(xs, x)-1, 0, len(h)-1); t = (x-xs[i])/h[i]
        return (2*t**3-3*t**2+1)*ys[i]+(t**3-2*t**2+t)*h[i]*m[i]+(3*t**2-2*t**3)*ys[i+1]+(t**3-t**2)*h[i]*m[i+1]
    return F
def e(a, b, t): x = np.clip((np.asarray(t, float)-a)/(b-a), 0, 1); return x*x*x*(x*(6*x-15)+10)
# ---------- a gota: a mesma queda do filme antigo
GOTA_R, GOTA_D, SOBRE = .009, .078, 9.0
_A = np.array([8.5, -2.6, 16.0]); _cai = liga(np.array([0, 28, 54, 60, 70])/70*TOQUE, [0, .40, .965, .986, 1.0])
def gota(t):
    u = float(_cai(t)); return np.array([_A[0]+(P0[0]-_A[0])*(1.18*u-.18*u*u), _A[1]+(P0[1]-_A[1])*u, _A[2]+(P0[2]+GOTA_R-_A[2])*(.72*u+.28*u*u)])
def _cam_gota(t):
    g = gota(t); d = P0 + np.array([.74, .02, -.67])*2 - g; d /= np.linalg.norm(d); la = np.cross(d, [0, 0, 1.]); la /= np.linalg.norm(la); ci = np.cross(la, d); a = radians(SOBRE); return g - (d*cos(a)+ci*sin(a))*GOTA_D, d
# ---------- a ponta da tinta, no caminho esticado
_L = [(TOQUE, 0), (2.95, .05), (3.4, .42), (4.15, 1.55), (4.95, 3.15), (BEIRAL, 3.96), (5.85, 4.09), (6.4, 4.20), (6.95, 4.42), (7.7, 4.92), (8.5, 5.40), (9.2, 5.84), (10.0, 6.38), (10.8, 6.86)]
ponta = liga(*zip(*_L)); FIM_TINTA = 17.7                               # os cantos da fachada terminam ja com a camera longe
# ---------- fita
FITA_POE, FITA_TIRA = (8.25, 9.10), (10.95, 12.25)
rolo_z = liga([FITA_POE[0], 8.42, 8.72, 8.96, FITA_POE[1]], [2.72, 2.30, 1.40, .75, .38])
descola_z = liga([10.95, 11.15, 11.5, 11.9, 12.25], [2.72, 2.52, 1.85, .95, .38])
# ---------- luz e gente
def luz(t): return float(e(11.5, 12.9, t))
def gente(t):
    """poses das sombras (../marcas/sombras.py). O menino chega, encosta, estica o pe; a mae risca o 7 e faz um carinho"""
    vem = 1-float(e(12.2, 12.95, t)); pe = .055*float(e(13.2, 13.42, t)-e(14.02, 14.18, t)); fel = float(e(14.25, 14.7, t))
    return dict(men=dict(dx=.95*vem, vira=-1+2*float(e(12.92, 13.14, t)), s=1., cab=9*float(e(13.25, 13.45, t))*(1-float(e(14.02, 14.18, t)))+13*fel, ponta=pe, braco=fel, pulo=.028*abs(sin(vem*9))), mae=dict(dx=1.15*(1-float(e(12.45, 13.25, t))), dy=.055*(1-float(e(13.45, 13.6, t)))+pe*.6, solta=1-float(e(12.95, 13.4, t)), afaga=fel))
RISCO7 = (13.55, 13.99)
# ---------- sol varrendo o jardim e a rua, da casa para fora, no recuo
varre = liga([11.8, 13.2, 15.3, 16.0, 16.6, 17.2, 17.8, 18.4, 19.0], [-1, .5, .7, 1.3, 3.2, 7.5, 18, 70, 210])
# ---------- camera: do toque em diante. No telhado: (t, quanto a frente da ponta, altura, y)
def _tel(s, h, y): p = P0 + DT*s + NT*h; return (p[0], y, p[2])
_c0, _d0 = _cam_gota(TOQUE)
_CH = [(TOQUE, _c0, _c0+_d0*.12), (2.95, _tel(.20, .115, 1.2), _tel(.0, .01, 1.2)), (3.4, _tel(.78, .155, 1.19), _tel(.16, .045, 1.2)), (4.15, _tel(2.00, .185, 1.17), _tel(1.22, .05, 1.21)), (4.75, _tel(3.22, .235, 1.17), _tel(2.42, .055, 1.22)), (5.1, _tel(3.96, .30, 1.17), _tel(3.10, .06, 1.24)),
       (5.5, (29.17, 1.17, 3.45), (29.98, 1.25, 3.28)), (6.1, (28.93, 1.14, 3.20), (29.95, 1.2, 3.13)), (6.9, (28.90, 1.18, 2.78), (30, 1.24, 2.78)), (7.6, (28.95, 1.38, 2.10), (30, 1.46, 1.98)), (8.3, (29.00, 1.46, 1.72), (30, 1.52, 1.60)), (9.2, (28.98, 1.46, 1.56), (30, 1.51, 1.50)),
       (10.8, (28.90, 1.42, 1.52), (30, 1.46, 1.47)), (12.0, (28.72, 1.35, 1.50), (30, 1.37, 1.46)), (13.0, (28.34, 1.20, 1.50), (30, 1.19, 1.42)), (14.6, (28.12, 1.17, 1.52), (30, 1.15, 1.44)),
       (15.4, (27.0, .95, 1.80), (30, .95, 1.62)), (16.1, (23.6, .0, 2.75), (30, .55, 2.35)), (16.9, (18.4, -2.1, 4.15), (30, .25, 3.55)), (17.7, (13.4, -4.3, 5.35), (30, .05, 4.85)), (18.5, (10.1, -5.8, 6.05), (30, -.05, 5.75)), (19.3, (8.7, -6.5, 6.35), (30, -.1, 6.1)), (DUR, (8.3, -6.7, 6.42), (30, -.1, 6.2))]
_kt = [k[0] for k in _CH]; _fs = np.arange(0, DUR+.001, 1/120)
def _serie():
    q = _fs[_fs >= TOQUE]; M = np.stack([liga(_kt, [k[a][i] for k in _CH])(q) for a in (1, 2) for i in range(3)], 1); o = M.copy(); n = len(q)
    for i in range(n):
        s = min(26., .30*i, .9*(n-1-i)+.01)
        if s > .5: j = np.arange(max(0, i-78), min(n, i+79)); w = np.exp(-.5*((j-i)/s)**2); o[i] = (M[j]*w[:, None]).sum(0)/w.sum()
    return q, o
_Q, _O = _serie()
def _ang(d): return degrees(atan2(d[1], d[0])), degrees(asin(d[2]/np.linalg.norm(d)))
def lente(t): return 24.0
def camera(t):
    """(x, y, z, rumo, inclinacao, tombo, lente)"""
    if t <= TOQUE: p, d = _cam_gota(t); r, i = _ang(d); return p[0], p[1], p[2], r, i, 2.5*(1-float(e(0, 2.3, t))), 24.0
    v = [float(np.interp(t, _Q, _O[:, k])) for k in range(6)]; p, a = np.array(v[:3]), np.array(v[3:]); r, i = _ang(a-p); tr = np.exp(-(t-TOQUE)/.16)*.9
    return p[0], p[1], p[2], r+tr*sin(t*63), i+tr*sin(t*51), 0., lente(t)
def base(c):
    r, p, b = (radians(v) for v in c[3:6]); fr = np.array([cos(p)*cos(r), cos(p)*sin(r), sin(p)]); di = np.array([sin(r), -cos(r), 0]); ci = np.cross(di, fr); return fr, cos(b)*di-sin(b)*ci, sin(b)*di+cos(b)*ci
def projeta(P, c):
    fr, di, ci = base(c); d = np.asarray(P, float)-np.array(c[:3]); z = d@fr; k = c[6]/SENSOR*H; zz = np.where(np.abs(z) < 1e-6, 1e-6, z); return W/2+k*(d@di)/zz, H/2-k*(d@ci)/zz, z
def foco(t):
    c = camera(t); fr = base(c)[0]; p = np.array(c[:3])
    if t < TOQUE: return GOTA_D - GOTA_R*.5
    q = perfil(float(ponta(t)))[0]; q[1] = 1.2; d1 = max(.06, float((q-p)@fr)); d2 = (30-p[0])/max(fr[0], .3); k = float(e(6.3, 7.2, t)); return float(d1*(1-k)+d2*k)
def diafragma(t): return 60. if t < TOQUE else float(np.interp(t, [TOQUE, 3.4, 6., 9., 14.6, 16.5], [30, 9, 6.3, 6.3, 6.3, 16]))
# ---------- letreiro do fim (px em 1080x1920): centro y, largura maxima, altura maxima, quando entra
TXT = dict(nome=(405, 880, 200, 16.75), telefone=(610, 740, 80, 17.5), chamada=(728, 420, 44, 17.8)); AVISO_Y = 1860
if __name__ == '__main__':
    q = np.arange(0, DUR+.001, 1/30); C = np.array([camera(t) for t in q]); v = np.linalg.norm(np.diff(C[:, :3], axis=0), axis=1)*30
    def trecho(a, b): k = (q[1:] > a) & (q[1:] <= b); return v[k]
    for a, b in ((0, 2.7), (2.7, 5.4), (5.4, 9), (9, 14.6), (14.6, 20)): w = trecho(a, b); print('%4.1f a %4.1f s  pico %.1f m/s  menor %.2f' % (a, b, w.max(), w.min()))
    dz = np.diff(C[:, 2]); print('sobe antes do recuo:', np.round(np.clip(dz[(q[1:] > 2.8) & (q[1:] < 14.6)], 0, None).sum(), 3), 'm'); dg = np.abs(np.diff(C[:, 3:5], axis=0)).max(1)*30; print('giro maximo %.0f graus/s em %.1f s' % (dg[90:].max(), q[1:][90:][dg[90:].argmax()]))
    for t in (3.2, 3.8, 4.5, 5.2, 5.9, 6.5, 7.2, 8., 8.6, 9.5, 10.8, 12., 13.5, 14.6):
        P = perfil(float(ponta(t)))[0]; P[1] = 1.2; x, y, z = projeta(P, camera(t)); m = projeta(np.array([X_BAT, 1.69, PISO+IDADES[5]]), camera(t)); print('%.1f s  ponta em (%4.0f,%5.0f) a %.2f m   marcas em (%4.0f,%5.0f)  incl %.0f' % (t, x, y, z, m[0], m[1], camera(t)[4]))
    for t in (16.5, 17.5, 20):
        c = camera(t); X = [projeta(np.array(p), c)[:2] for p in ((29.86, 8.42, 0), (29.86, -8.42, 0), (34.5, 0, 7), (39, -8.4, 0))]; print('%.1f s casa: esq %.0f dir %.0f topo %.0f chao %.0f fundo dir %.0f' % (t, X[0][0], X[1][0], X[2][1], X[1][1], X[3][0]))
