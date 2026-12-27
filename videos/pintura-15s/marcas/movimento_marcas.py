"""PINTURA 15 s, "As marcas do filho". Todo o movimento em funcao do tempo t (segundos). So numpy.
Metros. x direita, y altura, z sai da parede para a camera. A parede da historia esta em z=0."""
import numpy as np
DUR = 15.
def e(a, b, t):                                    # entrada e saida macias
    k = np.clip((t-a)/(b-a), 0, 1); return float(k*k*k*(k*(6*k-15)+10))
def bate(a, b, t):                                 # chega rapido, passa do ponto e assenta
    k = np.clip((t-a)/(b-a), 0, 1); return float(1-(1-k)**3*np.cos(k*5.2)) if k > 0 else 0.
def liga(K, t):                                    # curva suave monotona (Fritsch-Carlson): nunca passa do ponto sozinha
    T = np.array([k[0] for k in K], float); V = np.array([k[1:] for k in K], float); h = np.diff(T)[:, None]; d = np.diff(V, axis=0)/h; m = np.zeros_like(V)
    for i in range(1, len(T)-1):
        w1, w2 = 2*h[i]+h[i-1], h[i]+2*h[i-1]; a, b = d[i-1], d[i]
        with np.errstate(divide='ignore', invalid='ignore'): m[i] = np.where(a*b > 0, (w1+w2)/(w1/a+w2/b), 0)
    i = int(np.clip(np.searchsorted(T, t, 'right')-1, 0, len(T)-2)); H = h[i]; s = np.clip((t-T[i])/H, 0, 1)
    return (2*s**3-3*s**2+1)*V[i]+(s**3-2*s**2+s)*H*m[i]+(-2*s**3+3*s**2)*V[i+1]+(s**3-s**2)*H*m[i+1]
# ---------- as marcas
IDADE = {3: .95, 4: 1.02, 5: 1.09, 6: 1.15, 7: 1.22}
RISCO = {3: (-2, -1), 4: (.22, .55), 5: (.98, 1.28), 6: (1.68, 1.98), 7: (9.98, 10.42)}      # quando cada marca e riscada
def risco(i, t): return e(*RISCO[i], t)
def altura(t): return .955+.065*e(-.30, .15, t)+.07*e(.62, .92, t)+.06*e(1.34, 1.62, t)+.07*e(2.8, 3., t)      # o menino cresce diante de quem ve
def piscada(t): return 1.-.62*(np.exp(-((t-.76)/.10)**2)+np.exp(-((t-1.48)/.10)**2))                         # um ano passa: a luz cai e volta
# ---------- fita
FITA = (1.45, .78)                                 # alto e baixo
def cola(t): return FITA[0]+(FITA[1]-FITA[0])*e(2.32, 2.98, t)                                               # onde esta o rolinho de fita
def solta(t): return FITA[0]+(FITA[1]-FITA[0])*(.16*e(7.92, 8.06, t)+.20*e(8.17, 8.28, t)+.64*e(8.40, 8.62, t))      # agarra, cede, agarra, cede, sai
def voa(t): return e(8.60, 8.95, t)
# ---------- rolo de pintura: sobe em x=.53, vira no alto, desce em x=.07
XS, XD, LR = .53, .07, .46; Y0, Y1, Y2 = .80, 2.28, .12
def rolo(t):
    sobe = liga([(4.40, Y0), (4.62, Y0+.06), (6.02, Y1)], np.clip(t, 4.4, 6.02))[0]; desce = liga([(6.48, Y1), (6.70, Y1-.06), (8.15, Y2)], np.clip(t, 6.48, 8.15))[0]
    y = sobe if t < 6.25 else desce; x = XS+(XD-XS)*e(5.98, 6.50, t); fora = .34*(1-e(3.95, 4.40, t))+.10*np.sin(np.pi*np.clip((t-6.0)/.5, 0, 1))+.5*e(8.10, 8.5, t); y += -.42*(1-e(3.85, 4.40, t))
    return x, y, .032+fora
def tinta(t): return (-9. if t < 4.42 else rolo(min(t, 6.02))[1]) if t < 6.25 else 9., 9. if t < 6.48 else rolo(min(t, 8.15))[1]      # ate onde subiu; ate onde desceu
def sol(t): return .30+.70*e(4.6, 8.0, t)
# ---------- gente
def gente(t):
    if t < 5: k = altura(t)/1.22; ida = e(2.05, 2.75, t); toca = max(np.exp(-((t-c)/.22)**2) for c in (.38, 1.13, 1.83)); return dict(men=dict(dx=1.0*ida, vira=1., s=k, cab=-4*ida, ponta=0, braco=0, pulo=.025*abs(np.sin(ida*9))), mae=dict(dx=.05*(1-toca)+1.15*e(2.1, 2.8, t), dy=altura(t)-1.22+.018*(1-toca), solta=e(2.08, 2.35, t), afaga=0))
    vem = 1-e(8.20, 8.98, t); mv = 1-e(8.85, 9.62, t); pe = .055*(e(9.42, 9.62, t)-e(9.84, 9.97, t)); fel = bate(10.52, 10.88, t)
    return dict(men=dict(dx=.95*vem, vira=-1+2*e(9.02, 9.24, t), s=1., cab=9*e(9.45, 9.65, t)*(1-e(9.86, 10.0, t))+15*fel, ponta=pe, braco=fel, pulo=.028*abs(np.sin(vem*9))+.05*max(0, np.sin(np.pi*np.clip((t-10.56)/.32, 0, 1)))+.03*max(0, np.sin(np.pi*np.clip((t-10.98)/.26, 0, 1)))),
                mae=dict(dx=1.15*mv, dy=.055*(1-e(9.74, 9.92, t))+pe*.6+.03*fel, solta=1-e(8.98, 9.36, t), afaga=fel))
# ---------- pancadas: o balde cai, o rolo encosta, a fita solta. A camera sente
def queda(t):                                      # altura do balde acima do banco
    if t < 3.50: return .62*(1-np.clip((t-3.26)/.24, 0, 1)**2)
    return .035*max(0, np.sin(np.pi*np.clip((t-3.50)/.16, 0, 1)))+.010*max(0, np.sin(np.pi*np.clip((t-3.66)/.09, 0, 1)))
def tranco(t): return sum(a*np.exp(-(t-c)*9)*np.sin((t-c)*46) for c, a in ((3.50, .012), (4.42, .007), (8.62, .005)) if t > c)
# ---------- o nome no fim
NOME = (12.30, 13.12)
def nome(t): return e(*NOME, t)
def acende(i, t): return bate(12.1+.32*i, 12.4+.32*i, t)
# ---------- camera: posicao, alvo, tombo em graus. Uma tomada so
LENTE = 36.; FIM_ALVO = np.array([.30, 1.04, 0.]); FIM_CAM = np.array([3.7, 4.4, 15.])
_K = [ #  t     camera              alvo              tombo
 (0.00,  .17, 1.03, 1.30,   .03, 1.03, 0,    0), (1.10,  .14, 1.06, 1.13,  .0, 1.06, 0,   0), (2.20,  .14, 1.07, .92,  -.05, 1.07, .0,   0),
 (2.74,  .27, 1.02, .80,   -.12, 1.02, .02,   1.5), (3.40,  .50, .76, 1.30,   .57, .55, .42,   0), (4.12,  .47, .72, 1.20,   .56, .58, .36,   0),
 (4.55,  .27, .70, .78,    .50, .88, .05,  -5), (5.35,  .21, 1.32, .72,   .49, 1.60, .03,  -7), (6.02,  .24, 2.00, .72,   .44, 2.22, .03,  -2), (6.45,  .36, 2.32, .74,   .16, 2.22, .03,   5),
 (7.20,  .38, 1.92, .78,    .06, 1.52, .03,   6), (7.90,  .20, 1.30, .92,  -.12, 1.13, .0,   1), (8.42,  .04, 1.17, .88,   -.165, 1.12, .0,   0),
 (9.35,  .09, 1.20, 1.54,   .045, 1.18, 0,   0), (11.05, .06, 1.20, 1.33,   .045, 1.185, 0,   0)]
P0, P1 = 11.05, 12.90
def camera(t):
    if t <= P0: v = liga(_K, t); k = tranco(t); return v[:3]+[0, k*.5, 0], v[3:6]+[0, k, 0], float(v[6])
    k = _K[-1]; c0, a0 = np.array(k[1:4]), np.array(k[4:7]); s = e(P0, P1, t)*.55+.45*(1-(1-np.clip((t-P0)/(P1-P0), 0, 1))**2.4)*e(P0, P0+.6, t)
    z = np.exp(np.log(c0[2])+(np.log(FIM_CAM[2])-np.log(c0[2]))*s); w = (z-c0[2])/(FIM_CAM[2]-c0[2]); c = c0+(FIM_CAM-c0)*w; a = a0+(FIM_ALVO-a0)*w; c = a+(c-a)*(1-.03*np.clip((t-P1+.5)/2.2, 0, 1)**1.5)
    return c, a, 0.
if __name__ == '__main__':
    T = np.arange(0, DUR, 1/60); C = np.array([camera(t)[0] for t in T]); v = np.linalg.norm(np.diff(C, axis=0), axis=1)*60; A = np.array([camera(t)[1] for t in T]); D = np.linalg.norm(C-A, axis=1); zoom = np.diff(np.log(D))*60
    perto = T[1:] < P0; print('pico perto da parede %.2f m/s em %.2f s' % (v[perto].max(), T[1:][perto][v[perto].argmax()]), '| pico do recuo: escala x%.2f por segundo' % np.exp(zoom.max()))
    par = (v < .02) & (np.linalg.norm(np.diff(A, axis=0), axis=1)*60 < .02); print('segundos com camera parada: %.2f' % (par.sum()/60), T[1:][par][:3])
    J = np.linalg.norm(np.diff(C, 2, axis=0), axis=1)*3600; print('maior aceleracao perto %.1f m/s2 em %.2f' % (J[T[2:] < P0].max(), T[2:][T[2:] < P0][J[T[2:] < P0].argmax()]))
