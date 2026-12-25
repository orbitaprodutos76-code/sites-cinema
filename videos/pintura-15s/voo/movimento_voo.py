"""PINTURA 15 s, o voo (25/12, noite). Um plano so, sem corte. A camera e o destaque; gente so em sombra, 3 s ao todo. Funcao pura do quadro f, 30 fps, 0 a 449.
Metros, mesmo mundo de movimento_pintura.py: x para dentro do lote, y para a esquerda de quem olha da rua, z para cima. Fachada em x=30, piso da varanda z=.36."""
import numpy as np, movimento_pintura as b
from math import radians, degrees, sin, cos, atan2
FPS, N, W, H, SENSOR, MARGEM = 30, 450, 1080, 1920, 36.0, .08; projeta, base = b.projeta, b.base
def e(a, c, f): t = np.clip((np.asarray(f, float)-a)/(c-a), 0, 1); return t*t*t*(t*(6*t-15)+10)
CENAS = dict(madeira=(0, 46), recuo=(46, 98), giro=(98, 196), rente=(196, 244), subida=(244, 298), mergulho=(298, 334), reacao=(334, 380), final=(380, 450))
PISO = .36; PORTA = (1.75, 2.75, .42, 2.55); BATENTE = (1.63, 1.75, .055); POSTES = [(28.02, 1.25), (28.02, 3.35), (28.02, 5.65)]; FAIXA = dict(y=1.69, larg=.080, z=(1.16, 1.78))      # faixa antiga com as marcas, no meio do batente
IDADES = {3: .95, 4: 1.02, 5: 1.09, 6: 1.15, 7: 1.22}                 # altura do piso. No comeco so existem 3 e 4; no fim, todas
def marcas(f): return {k: v+PISO for k, v in IDADES.items() if k <= 4 or f > 290}
PLACA = dict(y=1.845, z=1.46, larg=.105, alt=.24)                     # aviso de porta pendurado na macaneta: nome do cliente. Sempre em cores
SOMBRA1, SOMBRA2 = (6, 50), (334, 380)                                # quadros em que a sombra manda na tela: 3 s ao todo
# ---------- tempo do mundo (fita, folhas, frente da tinta): camera lenta na cena rente
_q = np.arange(-1, 461); _vel = 1-.72*e(198, 212, _q)+.72*e(232, 246, _q); _tau = np.concatenate([[0], np.cumsum((_vel[1:]+_vel[:-1])/2)])-1
def tau(f): return float(np.interp(f, _q, _tau))
def velocidade(f): return float(np.interp(f, _q, _vel))
# ---------- cor: nasce na placa com o nome, toma a casa atras da camera, cruza a lente na camera lenta e depois acende a rua
P0 = np.array([29.94, PLACA['y'], PLACA['z']]); raio = b._pchip([42, 52, 75, 98, 125, 160, 196, 208, 232, 246, 258, 273, 288, 304, 322], [0, .10, 1.0, 2.5, 4.9, 7.3, 8.6, 9.0, 10.0, 12.2, 18, 36, 78, 140, 190])
def larg(r): return float(np.interp(r, [0, .5, 3, 12, 60, 175], [.02, .05, .20, .45, 2., 5.]))
def cor(P, f, ruido=0.):
    """0 = velho e sem cor, 1 = pintado e em cores. O canto esquerdo da casa (y > 5,5) fica por ultimo: e la que a frente da tinta cruza a lente na camera lenta"""
    P = np.asarray(P, float); r = float(raio(f)); l = larg(r); d = np.linalg.norm(P-P0, axis=-1)+1.95*np.clip(P[..., 1]-5.5, 0, 6); return b.suave(-l, l*.15, r-d+.8*l*ruido) if f > 42 else np.zeros(np.shape(P)[:-1])
def luz(f): return float(.12+.88*e(228, 288, f))                      # sol: fraco no comeco (a sombra do menino precisa dele), fim de tarde no fim
# ---------- fita: solta de baixo para cima na camera lenta
def descola(f): return float(np.interp(tau(f), [tau(200), tau(243)], [FAIXA['z'][0]-.02, FAIXA['z'][1]+.06]))
# ---------- camera: (quadro, x, y, z, rumo, inclinacao, lente)
_K = [(0, 29.60, 1.835, 1.475, 0, 0, 28), (14, 29.585, 1.80, 1.470, 0, 0, 28), (30, 29.33, 1.545, 1.40, 0, 0, 28), (44, 29.20, 1.50, 1.42, 0, 0, 28), (56, 28.3, 1.80, 1.52, -1, 0, 27), (70, 23.5, 2.2, 1.95, -1, 0, 25), (85, 17.4, 2.4, 2.6, 0, 1, 24), (97, 14.4, 3.4, 2.9, -4, 1, 24),
      (113, 13.7, 6.8, 3.0, -15, 1, 24), (132, 15.2, 11.2, 2.9, -31, 1, 24), (152, 19.2, 13.9, 2.7, -48, 1, 24), (171, 24.0, 13.6, 2.3, -62, 1, 25), (186, 27.4, 11.8, 1.95, -70, 0, 26), (200, 28.95, 9.3, 1.76, -71, 0, 27), (214, 29.20, 7.0, 1.70, -69, 0, 28), (228, 29.18, 4.6, 1.68, -65, 0, 28), (240, 28.90, 2.8, 1.70, -57, 0, 28),
      (250, 27.5, 2.2, 1.98, -50, 0, 26.5), (261, 23.8, 4.4, 4.3, -49, -7, 24), (275, 17.2, 10.8, 8.2, -56, -12, 22), (288, 13.2, 15.6, 10.3, -60, -13, 21.5), (296, 13.0, 15.4, 10.2, -59, -13.5, 21.5), (308, 16.9, 10.2, 7.9, -47, -14, 23), (320, 23.0, 4.0, 4.6, -25, -11, 26), (331, 27.5, 1.95, 2.10, -6, -3, 28), (342, 28.72, 1.52, 1.70, 0, 0, 28), (374, 28.80, 1.46, 1.66, 0, 0, 28),
      (386, 27.9, 1.80, 1.72, 0, 0, 27.5), (399, 24.2, 2.3, 2.0, -1, 1, 26), (417, 17.8, 2.0, 2.5, 0, 2, 24.5), (434, 15.3, 1.7, 2.7, 0, 2.5, 24), (470, 14.9, 1.7, 2.75, 0, 2.5, 24)]
def _serie():
    fs = np.arange(0, 451, 1.); kf = [k[0] for k in _K]; A = np.stack([b._pchip(kf, [k[i] for k in _K])(fs) for i in range(1, 7)], 1); o = A.copy(); n = len(A)
    s = 3.4+3.6*(e(54, 72, fs)-e(188, 204, fs))+4.2*(e(248, 266, fs)-e(322, 340, fs))+3.*(e(386, 400, fs))
    for i in range(n):
        j = np.arange(max(0, i-24), min(n, i+25)); w = np.exp(-.5*((j-i)/s[i])**2); o[i] = (A[j]*w[:, None]).sum(0)/w.sum()
    return fs, o
_FS, _CAM = _serie()
def camera(f):
    """(x, y, z, rumo, inclinacao, tombo, lente)"""
    c = [float(np.interp(f, _FS, _CAM[:, k])) for k in range(6)]; return (*c[:5], 0., c[5])
def foco(f): c = camera(f); fr = base(c)[0]; return float(np.clip((30.-c[0])/max(fr[0], .25), .2, 40))
def diafragma(f): return 4. if f < 58 or 192 < f < 252 or 328 < f < 388 else 11.
# ---------- textos do fim, na montagem, presos na tela: (centro y em px, largura maxima, altura maxima, quadro em que entra)
TXT = dict(nome=(430, 860, 170, 390), telefone=(1440, 760, 104, 394), chamada=(1560, 520, 66, 398)); DUR = 10
