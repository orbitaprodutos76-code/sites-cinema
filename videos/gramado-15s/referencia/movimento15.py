"""GRAMADO 15s. Todo o movimento do filme em funcao pura do quadro f. Metros; x para a frente, y para a esquerda, z para cima.
30 fps, quadros 0 a 449. So precisa de numpy. No Blender e na montagem: importar daqui, nunca refazer numero a olho."""
import numpy as np
from math import sin, cos, radians
FPS, N, W, H, SENSOR = 30, 450, 1080, 1920, 36.0
# ---------- cenas (primeiro quadro de cada uma)
GOTA, SECA, CORTE, NOVA, NOME = 0, 60, 135, 270, 330
SOLTA, BATE = 27, 56                                        # a gota se solta; a gota toca o chao (57 a 59 = respingo, 60 = corte)
# ---------- quintal, camera parada nas cenas 2 a 4
CAM = (1.2, 0.0, 2.4, 0.0, -1.0, 0.0, 24.0)                 # x, y, z, rumo, inclinacao, tombo, lente (sensor 36 mm na vertical)
GRAMA_X0, CASA_X, FRENTE_X = 4.8, 34.0, 30.0                # comeco do gramado, origem da casa (casa.monta), parede da frente
TEXTO_X, TEXTO_ALT, TEXTO_LARG = 12.0, 1.12, 7.7            # letras em pe, de frente para a camera
SOL_LADO, SOL_ALTO = 118.0, 15.0                            # graus: 118 para a esquerda da frente = lado e um pouco atras da camera
def suave(a, b, v): t = np.clip((np.asarray(v, float) - a)/(b - a), 0, 1); return t*t*(3 - 2*t)
def mola(f, f0, dur=10):                                    # 0 -> 1 com um unico passo a mais, peso de terra
    t = np.maximum((np.asarray(f, float) - f0)/dur, 0); return np.where(t < 3, 1 - np.exp(-4.2*t)*(np.cos(3.6*t) + 1.1*np.sin(3.6*t)), 1.0)
# ---------- cortador: 3 passadas. (quadro inicial, quadro final, x da passada, sentido em y, faixa de x que ela transforma, quadros por metro da onda)
MEIO = .42                                                  # meia largura visivel por metro de distancia
PASSADAS = [(135, 176, 21.0, +1, (16.5, 99.0), 2.0), (178, 222, TEXTO_X, -1, (9.6, 16.5), 1.7), (224, 262, 7.4, +1, (0.0, 9.6), 1.6)]
CORT_COMP = 2.0
def _ponta(x): return MEIO*(x - CAM[0]) + CORT_COMP*.75
def cortador(f):
    """(x, y, sentido) do centro do cortador, ou None fora das passadas. y cresce para a esquerda: sentido -1 = da esquerda para a direita"""
    for a, b, x, s, _, _ in PASSADAS:
        if a <= f <= b: p = _ponta(x); return x, s*(-p + 2*p*(f - a)/(b - a)), s
    return None
def hora_verde(x, y):
    """quadro em que o ponto do chao vira grama nova: a hora em que o cortador passa por y, mais o tempo da onda ate chegar a x"""
    x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); T = np.full(x.shape, 1e9)
    for a, b, xp, s, (x0, x1), q in PASSADAS:
        p = _ponta(xp); t = a + (np.clip(s*y, -p, p) + p)/(2*p)*(b - a) + q*np.abs(x - xp); T = np.where((x >= x0) & (x < x1), t, T)
    return T
def verde(f, x, y, ruido=0.0): return suave(-1.5, 2.5, f - hora_verde(x, y) - 2.5*ruido)   # 0 seco, 1 novo. ruido por touceira, -1 a 1
def luz(f): return float(.72*suave(CORTE + 6, 236, f) + .28*suave(226, NOVA + 4, f))         # 0 = nublado, 1 = sol dourado. Mistura em luz LINEAR
def nuvem(f):                                                                                # deslocamento do ceu em px (1080): camera acelerada na cena 3
    f = np.asarray(f, float); return .25*(f - SECA) + 420*suave(CORTE, NOVA, f)
# ---------- letras. i = ordem da letra, y = centro dela no mundo
def palha(f, i): return mola(f, SECA + 3 + 1.2*i)                                          # SAME HOUSE. : 0 deitada, 1 em pe
def desfaz(y): return float(hora_verde(TEXTO_X, y)) - 1                                    # quadro em que o cortador encosta na letra
def folhagem(f, i): return mola(f, 256 + 1.3*i)                                            # NEW LAWN.
# ---------- vista aerea (camera FINAL de movimento.py, parada de verdade)
CANTEIRO = dict(x0=26.0, alt=22.0, larg=77.1)                                                # area do nome no chao; todo nome cabe aqui dentro
FLOR0, FLOR1, FLOR_DUR = 336, 378, 12
def flor(i, n): return FLOR0 + (FLOR1 - FLOR_DUR - FLOR0)*(i/max(1, n - 1))                  # quadro em que a letra i de n comeca a abrir
TEXTO5 = dict(servico=366, telefone=372, chamada=378, dur=12)                                # tudo parado de 390 a 449: 2 segundos
def base(c):
    r, p, b = (radians(v) for v in c[3:6]); fr = np.array([cos(p)*cos(r), cos(p)*sin(r), sin(p)]); di = np.array([sin(r), -cos(r), 0]); ci = np.cross(di, fr); return fr, cos(b)*di - sin(b)*ci, sin(b)*di + cos(b)*ci
def projeta(P, c=CAM):
    fr, di, ci = base(c); d = np.asarray(P, float) - np.array(c[:3]); z = d @ fr; k = c[6]/SENSOR*H; return W/2 + k*(d @ di)/z, H/2 - k*(d @ ci)/z, z
