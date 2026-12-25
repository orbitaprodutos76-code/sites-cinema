"""O BALANCO, 15 s. Todo o movimento em funcao pura do quadro f. Metros; x para a casa, y para a esquerda, z para cima.
30 fps, quadros 0 a 449. So precisa de numpy. No Blender e na montagem: importar daqui, nunca refazer numero a olho."""
import numpy as np
from math import sin, cos, radians, degrees, atan2, hypot, pi
FPS, N, W, H, SENSOR, LENTE = 30, 450, 1080, 1920, 36.0, 35.0
# ---------- cenas (primeiro quadro)
GOTA, BALANCO, SOLTA, ALTO = 0, 60, 242, 344         # gota na bolinha; camera presa no balanco; camera se solta e sobe SEM CORTE; parada no alto. Do 60 ao 449 e um plano so
BATE = 56                                            # a gota bate na bolinha velha, que esta no assento
# ---------- balanco: pendulo preso num galho. angulo + = para a frente (rumo a casa)
PIVO, CORDA, RUMO = np.array((18.3, -3.0, 4.0)), 3.3, 26.0
DIR = np.array((cos(radians(RUMO)), sin(radians(RUMO)), 0.)); LADO = np.array((-DIR[1], DIR[0], 0.)); CIMA = np.array((0, 0, 1.))
PICOS = [(60, 0.), (80, -8.), (132, 17.), (187, -25.), (242, 36.)]   # meia oscilacao = 55 quadros: o tempo real de uma corda de 3,3 m
def suave(a, b, v): t = np.clip((np.asarray(v, float) - a)/(b - a), 0, 1); return t*t*(3 - 2*t)
def mist(a, b, t): return a + (b - a)*t
def angulo(f):
    f = float(max(f, 60))
    if f > 242: return 36*cos(pi*(f - 242)/55)*float(np.exp(-(f - 242)/160))                          # depois que a camera se solta, o balanco volta sozinho
    for (a, x), (b, y) in zip(PICOS, PICOS[1:]):
        if f <= b: return x + (y - x)*(1 - cos(pi*(f - a)/(b - a)))/2
def eixos(f): t = radians(angulo(f)); return sin(t)*DIR - cos(t)*CIMA, cos(t)*DIR + sin(t)*CIMA     # raio (da corda para baixo), tangente (para a frente)
def assento(f): return PIVO + CORDA*eixos(f)[0]
# ---------- bolinha: fica no assento, rola para fora no fim da primeira ida, quica e para no mato
CAI, S_FIM, L_FIM, R_BOLA = 128, 4.1, .95, .034
def bola(f):
    if f < CAI: r, t = eixos(f); return assento(f) - r*(.02 + R_BOLA) + t*(-.02 + .12*suave(112, CAI, f))
    p0 = bola(CAI - .001); s0 = float((p0 - PIVO) @ DIR); t = (f - CAI)/FPS; z0 = p0[2]; v = 0; tz = t
    k = 1 - (1 - min(1, t/1.5))**2.2; s = mist(s0, S_FIM, k); l = L_FIM*k*k
    q = np.sqrt(2*(z0 - R_BOLA)/9.81)
    if tz <= q: z = z0 - 4.905*tz*tz
    else:
        tz -= q; v = 9.81*q*.62; z = R_BOLA
        for _ in range(4):
            d = 2*v/9.81
            if tz <= d: z = R_BOLA + v*tz - 4.905*tz*tz; break
            tz -= d; v *= .55
    return np.array((*(PIVO + s*DIR + l*LADO)[:2], z))
BOLA_FIM = np.array((*(PIVO + S_FIM*DIR + L_FIM*LADO)[:2], R_BOLA))
# ---------- cachorro: deitado na porta, ergue a cabeca, levanta, corre ate a bolinha, brinca
PORTA = np.array((28.3, 1.9, .30)); OUVE, LEVANTA, CORRE, PEGA, VOLTA, NOME0, NOME1, DEITA = 150, 168, 182, 226, 266, 340, 388, 408
NOME = dict(pe=7.6, topo=13.0, meia=7.2)             # nome em flores deitado no gramado: base e topo em x, meia largura em y (y+ = esquerda da tela)
_a = np.array((*(BOLA_FIM[:2] + .42*(PORTA[:2] - BOLA_FIM[:2])/np.linalg.norm(PORTA[:2] - BOLA_FIM[:2])), 0.))
def _hermite(p, q, vp, vq, t): t2, t3 = t*t, t*t*t; return (2*t3-3*t2+1)*p + (t3-2*t2+t)*vp + (3*t2-2*t3)*q + (t3-t2)*vq
_c0, _c1 = np.array((6.7, NOME['meia'] - .9, 0.)), np.array((6.5, -NOME['meia'] + 1.6, 0.)); _v = (_c1 - _c0)/(NOME1 - NOME0)           # metros por quadro ao lado do nome
def _chao(f):
    if f <= CORRE: return PORTA*(1, 1, 0)
    if f <= PEGA: t = (f - CORRE)/(PEGA - CORRE); return mist(PORTA*(1, 1, 0), _a, min(1., t*t*(1.9 - .9*t)))
    if f <= VOLTA: return _a
    if f <= NOME0: t = (f - VOLTA)/(NOME0 - VOLTA); return _hermite(_a, _c0, np.array((-10., 8., 0)), _v*(NOME0 - VOLTA)*.4, t)
    if f <= NOME1: return _c0 + _v*(f - NOME0)
    t = min(1., (f - NOME1)/14.); return _c1 + _v*14*(t - t*t/2)*.55
def cao(f):
    """(pos do chao embaixo do peito, rumo em graus, cabeca 0 no chao a 1 erguida, em pe 0 a 1, corrida 0 a 1, fase da passada em voltas)"""
    p = _chao(f).copy(); p[2] = .30*(1 - float(suave(CORRE + 2, CORRE + 11, f))); r0 = degrees(atan2(_a[1] - PORTA[1], _a[0] - PORTA[0]))
    if f <= VOLTA: r = r0 % 360
    elif f < NOME1 + 2: d = _chao(f + .5) - _chao(f - .5); r = degrees(atan2(d[1], d[0])); r = mist(r0 % 360, r % 360, float(suave(VOLTA, VOLTA + 12, f)))
    else: r = mist(270., 200., float(suave(NOME1 + 2, DEITA, f)))
    pe = float(suave(LEVANTA, CORRE, f)*(1 - .85*suave(DEITA - 8, DEITA + 8, f))); cor = float(suave(CORRE, CORRE + 6, f)*(1 - suave(PEGA - 4, PEGA + 6, f)) + suave(VOLTA, VOLTA + 8, f)*(1 - suave(NOME1, NOME1 + 12, f)))
    g = np.arange(CORRE, max(CORRE, f) + 1, 1.); an = sum(float(np.linalg.norm(_chao(b) - _chao(a))) for a, b in zip(g, g[1:])); return p, r, float(.75*suave(OUVE, OUVE + 9, f) + .25*suave(LEVANTA, CORRE, f)), pe, cor, an/2.1
def brota(f): return float(suave(320, 342, f))        # as letras de folhagem sobem do gramado logo depois que ele passa
def flor(f, y): return suave(-1, 9, f - (NOME0 - 4 + (NOME['meia'] - np.asarray(y, float))/(2*NOME['meia'])*(NOME1 - NOME0)))                  # a flor abre quando ele passa por ela
# ---------- cortador: UMA passada, longe do cachorro, da direita para a esquerda; o verde nasce atras e corre para a camera
CORT = (138, 174, 25.0)
def cortador(f): a, b, x = CORT; return (x, mist(-9.5, 9.5, (f - a)/(b - a)), +1) if a <= f <= b else None
def hora_verde(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); a, b, xc = CORT; return a + (np.clip(y, -9.5, 9.5) + 9.5)/19*(b - a) + np.where(x > xc, 1.4, 4.2)*np.abs(x - xc)
def verde(f, x, y, ruido=0.): return suave(-2, 4, f - hora_verde(x, y) - 3*ruido)
def luz(f): return float(suave(140, 214, f))         # 0 nublado, 1 sol dourado. Mistura em luz LINEAR
def janela(f): return float(suave(176, 186, f))      # luz da varanda acende quando ele levanta
# ---------- camera: x, y, z, rumo, inclinacao, tombo, lente
def _presa(f):
    r, t = eixos(f); g = angulo(f); p = assento(f) - 1.25*t - .52*r; return p, RUMO - .4 + 1.0*sin(f/31.), -7.0 + .46*g, .9*sin(f/23.)
_FIM, _ALVO = np.array((-5.2, 0., 22.)), np.array((11.8, 0., 0.))
def camera(f):
    p, ru, inc, tomb = _presa(min(f, SOLTA)); a = cao(f)[0] + np.array((0, 0, .38))
    if f > SOLTA:                                    # solta no alto, flutua, sai pela esquerda da corda, sobe de costas para a rua e o cachorro vem atras
        u = min(1., (f - SOLTA)/(ALTO - SOLTA)); u = float(suave(0, 1, u**1.35))            # parte devagar, chega macio
        q1, q2 = p + np.array((-4., .5, 1.)), np.array((-4., .5, 14.)); p = (1-u)**3*p + 3*(1-u)**2*u*q1 + 3*(1-u)*u*u*q2 + u**3*_FIM + LADO*.95*float(suave(SOLTA, 262, f)*(1 - suave(285, ALTO, f)))
    al = mist(a, _ALVO, float(suave(262, 335, f))); d = al - p; w = float(suave(218, 262, f)); ru = mist(ru, degrees(atan2(d[1], d[0])), w); inc = mist(inc, degrees(atan2(d[2], hypot(d[0], d[1]))) + 5*float(1 - suave(256, 296, f)), w); return (*p, ru, inc, tomb*(1 - w) + 5*float(suave(256, 296, f)*(1 - suave(300, ALTO, f))), mist(LENTE, 28.5, float(suave(268, ALTO, f))))
def empurra(f): return 1 + .035*float(suave(ALTO - 6, 449, f))                                     # escala 2D bem lenta depois que a camera chega: nunca morta. Os textos nao entram nela
TEXTOS = [('He remembers.', 82, 134, 330), ('Welcome back.', 248, 290, 1500)]               # frase, inteira de, ate (mais 8 para entrar e 8 para sair), altura na tela
FECHO = dict(servico=380, telefone=384, chamada=388, dur=10)                     # tudo parado do 398 ao 449
def base(c):
    r, p, b = (radians(v) for v in c[3:6]); fr = np.array([cos(p)*cos(r), cos(p)*sin(r), sin(p)]); di = np.array([sin(r), -cos(r), 0]); ci = np.cross(di, fr); return fr, cos(b)*di - sin(b)*ci, sin(b)*di + cos(b)*ci
def projeta(P, c):
    fr, di, ci = base(c); d = np.asarray(P, float) - np.array(c[:3]); z = d @ fr; k = c[6]/SENSOR*H; zz = np.maximum(z, 1e-3); return W/2 + k*(d @ di)/zz, H/2 - k*(d @ ci)/zz, z
if __name__ == '__main__':
    C = np.array([camera(f)[:6] for f in range(60, 360)]); v = np.linalg.norm(np.diff(C[:, :3], axis=0), axis=1); a = np.linalg.norm(np.diff(C[:, :3], 2, axis=0), axis=1); w = np.abs(np.diff(C[:, 3:], axis=0)).max(1); D = np.array([_chao(f) for f in range(180, 410)]); vd = np.linalg.norm(np.diff(D, axis=0), axis=1); R = np.array([cao(f)[1] for f in range(180, 410)])
    print('camera: passo %.3f m q%d | tranco %.4f q%d | giro %.2f grau/q q%d | altura min %.2f' % (v.max(), 60 + v.argmax(), a.max(), 61 + a.argmax(), w.max(), 60 + w.argmax(), C[:, 2].min()))
    print('cao: %.1f m/s no q%d | giro %.1f grau/q no q%d' % (vd.max()*30, 180 + vd.argmax(), np.abs(np.diff(R)).max(), 180 + np.abs(np.diff(R)).argmax()))
    for f in (62, 105, 132, 170, 187, 210, 225, 234, 242, 255, 270, 285, 300, 315, 330, 345, 370, 420):
        c = camera(f); q = cao(f)[0]; X, Y, Z = projeta(np.array([q + (0, 0, .35), bola(f), assento(f), (30, 2.25, 1.4)]), c); print('q%d ang %6.1f z %5.2f inc %5.1f | cao (%4d,%4d) %3dpx a %.1fm | bola (%4d,%4d) | assento (%4d,%4d) z%.1f | porta (%4d,%4d)' % (f, angulo(f), c[2], c[4], X[0], Y[0], .75/Z[0]*c[6]/SENSOR*H, Z[0], X[1], Y[1], X[2], Y[2], Z[2], X[3], Y[3]))
    c = camera(400); n = NOME; print('nome:', [tuple(int(v) for v in np.array(projeta(np.array((x, y, .6)), c)[:2])) for x, y in ((n['topo'], n['meia']), (n['topo'], -n['meia']), (n['pe'], n['meia']), (n['pe'], -n['meia']))], '| rua (x 3 a -3):', [int(projeta(np.array((x, 0, 0)), c)[1]) for x in (4.8, 3., 0., -3.)], '| parede da casa:', int(projeta(np.array((30., 0, 0)), c)[1]))
