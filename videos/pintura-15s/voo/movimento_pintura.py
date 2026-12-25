"""PINTURA 15s. Todo o movimento em funcao pura do quadro f. Metros; x para longe da rua, y para a esquerda de quem olha da rua, z para cima.
30 fps, quadros 0 a 449. So precisa de numpy. Importar daqui; nunca refazer numero a olho."""
import numpy as np
from math import sin, cos, radians, degrees, atan2, asin, pi
FPS, N, W, H, SENSOR = 30, 450, 1080, 1920, 36.0
GOTA, CASA, RUA, FITA, FIM = 0, 75, 180, 270, 390                 # primeiro quadro de cada cena. De 0 a 269 e um plano so, sem corte
IMPACTO = 70
# ---------- bairro (a casa e a de casa.monta, origem em CASA_XY; telhado da frente: z = 3,2 + 0,76*(x_local + 4,5))
CASA_XY = (34.0, 0.0); LOTE = 22.0
VIZINHAS = [(34.0, k*LOTE) for k in (2, 1, -1, -2, -3, -4, -5, -6)]; FRENTE = [(-9.0, 11 + k*LOTE) for k in (0, -1, -2, -3, -4, -5, -6)]   # estas olham para +x
RUA_X, CALCADAS = (8.0, 17.0), ((17.15, 18.75), (6.25, 7.85))        # rua de bairro, 9 m. Gramado da casa: de 18,75 a 30
ARVORES = [(22.4, -33.0+k*LOTE) for k in range(0, -6, -1)] + [(2.6, k*LOTE) for k in range(0, -7, -1)]   # so na beira da rua, entre os lotes. Nada em pe na frente da casa: -20 < y < 32
def telhado(x): xl = x - CASA_XY[0]; return 3.2 + .76*(xl + 4.5) if xl < .5 else 3.2 + (5 - xl)*3.8/4.5
P0 = np.array([32.4, -1.5, telhado(32.4)])                          # onde a gota bate
# ---------- curvas
def _pchip(xs, ys):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float); h = np.diff(xs); d = np.diff(ys)/h; m = np.zeros_like(ys)
    for i in range(1, len(xs)-1):
        if d[i-1]*d[i] > 0: a, b = 2*h[i]+h[i-1], h[i]+2*h[i-1]; m[i] = (a+b)/(a/d[i-1]+b/d[i])
    m[-1] = 0 if ys[-1] == ys[-2] else d[-1]
    def F(x):
        x = np.clip(np.asarray(x, float), xs[0], xs[-1]); i = np.clip(np.searchsorted(xs, x)-1, 0, len(h)-1); t = (x-xs[i])/h[i]
        return (2*t**3-3*t**2+1)*ys[i]+(t**3-2*t**2+t)*h[i]*m[i]+(3*t**2-2*t**3)*ys[i+1]+(t**3-t**2)*h[i]*m[i+1]
    return F
def suave(a, b, v): t = np.clip((np.asarray(v, float)-a)/(b-a), 0, 1); return t*t*(3-2*t)
# ---------- a gota: cai em arco na direcao da casa. Rapida, e quase para nos ultimos 12 quadros
SOBRE_CASA = 9.0                                                    # graus: a gota fica acima do centro e a fachada aparece embaixo dela
GOTA_R, GOTA_D = .009, .078                                         # raio; distancia ate a lente (24 mm, tipo sonda)
_A = np.array([8.5, -2.6, 16.0]); _cai = _pchip([0, 28, 54, 60, IMPACTO], [0, .40, .965, .986, 1.0])
def gota(f):
    t = float(_cai(f)); return np.array([_A[0]+(P0[0]-_A[0])*(1.18*t-.18*t*t), _A[1]+(P0[1]-_A[1])*t, _A[2]+(P0[2]+GOTA_R-_A[2])*(.72*t+.28*t*t)])
def _mira_gota(f): d = np.array([.74, .02, -.67]); return P0 + d*2.0   # a lente olha para um ponto logo depois do impacto: a casa fica no centro
def _cam_gota(f):
    g = gota(f); d = _mira_gota(f)-g; d /= np.linalg.norm(d); lado = np.cross(d, [0, 0, 1.]); lado /= np.linalg.norm(lado); ci = np.cross(lado, d); e = radians(SOBRE_CASA)
    return g - (d*cos(e)+ci*sin(e))*GOTA_D, d
# ---------- a camera do 70 ao 269: chaves (quadro, posicao, alvo, lente)
_c70, _d70 = _cam_gota(IMPACTO)
_K = [(70, _c70, _c70+_d70*3), (78, P0+[-.34, .03, .36], P0+[.6, .0, -.75]), (92, (29.6, -.9, 7.9), P0+[-.2, .2, -.5]), (112, (22.6, 1.2, 8.4), (31.2, -1.0, 3.9)), (136, (17.4, 5.6, 5.4), (31.0, -.4, 2.9)),
      (160, (16.0, 10.4, 3.2), (31.0, -.2, 2.7)), (182, (14.8, 14.6, 3.4), (30.4, -1.4, 2.8)), (214, (10.6, 22.8, 7.0), (26.4, -7.0, 2.6)), (244, (7.4, 29.6, 11.0), (24.2, -10.0, 2.2)), (269, (6.4, 33.4, 13.4), (23.2, -10.0, 2.0))]     # revisao 1: a casa amarela fica inteira no quadro final
def _serie():
    fs = np.arange(IMPACTO, FITA, 1.0); kf = [k[0] for k in _K]; P = np.stack([_pchip(kf, [k[1][i] for k in _K])(fs) for i in range(3)], 1); A = np.stack([_pchip(kf, [k[2][i] for k in _K])(fs) for i in range(3)], 1)
    def alisa(a):                                                    # tira a quina das chaves; solta aos poucos depois do impacto e chega parando
        o = a.copy(); n = len(a)
        for i in range(n):
            e = min(6.0, .35*i, .55*(n-1-i)+.01)
            if e > .4: j = np.arange(max(0, i-18), min(n, i+19)); w = np.exp(-.5*((j-i)/e)**2); o[i] = (a[j]*w[:, None]).sum(0)/w.sum()
        return o
    return fs, alisa(P), alisa(A)
_FS, _P, _AL = _serie()
def _ang(d): return degrees(atan2(d[1], d[0])), degrees(asin(d[2]/np.linalg.norm(d)))
def camera(f):
    """(x, y, z, rumo, inclinacao, tombo, lente). Vale do 0 ao 269"""
    if f <= IMPACTO: p, d = _cam_gota(f); r, i = _ang(d); return p[0], p[1], p[2], r, i, 2.5*(1-suave(0, 60, f)), 24.0
    p = [float(np.interp(f, _FS, _P[:, k])) for k in range(3)]; a = [float(np.interp(f, _FS, _AL[:, k])) for k in range(3)]; r, i = _ang(np.array(a)-p); tr = np.exp(-(f-IMPACTO)/5)*.9
    return p[0], p[1], p[2], r+tr*sin(f*2.1), i+tr*sin(f*1.7), -4*float(suave(110, 150, f)-suave(170, 215, f)), 24.0-1.0*float(suave(182, 262, f))
# ---------- a onda: raio, em linha reta, a partir do impacto
raio = _pchip([70, 72, 84, 100, 118, 140, 162, 180, 205, 235, 262, 269], [0, .02, .9, 3.0, 4.6, 6.6, 8.9, 11.6, 27, 74, 150, 175])
def largura(f): return float(np.interp(raio(f), [0, .5, 3, 12, 60, 175], [.02, .06, .22, .40, 2.0, 5.0]))      # espessura da frente molhada
def cor(P, f, ruido=0.0):
    """0 = preto e branco, descascado; 1 = cor, pintura nova. P = posicao no mundo (…,3). ruido de -1 a 1"""
    d = np.linalg.norm(np.asarray(P, float)-P0, axis=-1); l = largura(f); return suave(-l, l*.15, float(raio(f)) - d + .8*l*ruido) if f >= IMPACTO else np.zeros_like(d)
def luz(f): return float(suave(176, 258, f))                        # 0 nublado, 1 fim de tarde. O ceu abre com a mesma curva, do lado do sol
SOL_LADO, SOL_ALTO = 205.0, 21.0                                     # graus: vem do lado da rua, a direita da camera final. Bate de frente nas fachadas e estica a sombra das arvores no gramado
# ---------- cenas 4 e 5: parede. Plano x (direita), y (para cima), z (sai da parede). Origem no centro do NOME. Metros
QUADRO_L, LENTE4, CENTRO_PX = .62, 50.0, 860                         # largura visivel; lente; linha do centro do nome, em px, a partir do topo
MM = QUADRO_L/W                                                      # metros por pixel, no plano da parede
CAM4 = (0.0, -(H/2 - CENTRO_PX)*MM, LENTE4/SENSOR*H*MM)             # camera de frente, parada
TABUA = .34                                                          # altura de cada tabua: o nome cabe inteiro na do meio
FITA_ALT, NOME_L, NOME_A = .225, .530, .185                          # altura da fita; caixa do nome
CURVA_R, VOLTA = .017, radians(152)                                  # raio da dobra da fita; quanto ela vira sobre si mesma (sai pela direita, vindo para a lente)
def descola(f):
    """x da linha onde a fita se solta. Anda da esquerda para a direita, com pequenos trancos de cola"""
    b = float(_pchip([282, 296, 332, 358, 368], [-.40, -.29, .06, .32, .46])(f)); return b + .0028*sin(f*1.9)*float(suave(286, 296, f)-suave(352, 364, f))
INCLINA = radians(7)                                                 # a linha de descolar e inclinada: a ponta solta sobe 14 graus e deixa ver a fita ainda colada
def fita(s, y, f):
    """ponto da fita que estava colado em (s, y) -> (x, y, z, giro). giro 0 = colada; o lado da cola aparece quando giro > pi/2"""
    n = (cos(INCLINA), sin(INCLINA)); q = s*n[0]+y*n[1]; u = descola(f)-q
    if u <= 0: return s, y, 0.0, 0.0
    a = min(u/CURVA_R, VOLTA); r = max(0.0, u-CURVA_R*VOLTA); dq = descola(f)-CURVA_R*sin(a)-r*cos(a)-q; return s+dq*n[0], y+dq*n[1], CURVA_R*(1-cos(a))+r*sin(a), a
TEXTO = dict(logo=386, telefone=390, chamada=394, dur=9)              # entram e param. Do 403 ao 449 nada se mexe
# ---------- projecao
def base(c):
    r, p, b = (radians(v) for v in c[3:6]); fr = np.array([cos(p)*cos(r), cos(p)*sin(r), sin(p)]); di = np.array([sin(r), -cos(r), 0]); ci = np.cross(di, fr); return fr, cos(b)*di-sin(b)*ci, sin(b)*di+cos(b)*ci
def projeta(P, c):
    fr, di, ci = base(c); d = np.asarray(P, float)-np.array(c[:3]); z = d@fr; k = c[6]/SENSOR*H; zz = np.where(np.abs(z) < 1e-6, 1e-6, z); return W/2+k*(d@di)/zz, H/2-k*(d@ci)/zz, z
