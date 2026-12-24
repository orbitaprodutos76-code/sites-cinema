"""O MUNDO SE DOBRA. Todo o movimento do filme, em funcao pura do quadro f (aceita quebrado).
Metros. x = para a frente, y = para a esquerda, z = para cima. 24 fps, quadros 0 a 431. So precisa de numpy.
No Blender: importar este arquivo e copiar os valores; nao refazer curva a olho."""
import numpy as np
from math import pi, sin, cos, radians, degrees, atan2, hypot
FPS, N, W, H, SENSOR = 24, 432, 1080, 1920, 36.0          # sensor de 36 mm na VERTICAL
# ---------- marcos
IMPACTO, ONDA_FIM, BORDA, PANCADA, DECOLA, SOBE, TOPO = 48, 78, 146, 166, 180, 318, 370
# ---------- pagina (mundo morto): vai de x=PG0 a x=PG1 e enrola num cilindro de raio R, de longe para perto
PG0, PG1, R, MEIA_LARG, ESPESSURA = 4.8, 98.0, 11.0, 17.0, 0.6
CASA_X, TEXTO_X = 66.0, 13.0
GOTA_X, GOTA_R = 4.766, .007                                 # gota de 14 mm, a 14,6 cm da lente
def _pchip(xs, ys):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float); h = np.diff(xs); d = np.diff(ys) / h; m = np.zeros_like(ys)
    for i in range(1, len(xs) - 1):
        if d[i-1] * d[i] > 0:
            a, b = 2*h[i] + h[i-1], h[i] + 2*h[i-1]; m[i] = (a + b) / (a / d[i-1] + b / d[i])
    def F(x):
        x = np.clip(x, xs[0], xs[-1]); i = int(np.clip(np.searchsorted(xs, x) - 1, 0, len(h) - 1)); t = (x - xs[i]) / h[i]
        return float((2*t**3 - 3*t**2 + 1)*ys[i] + (t**3 - 2*t**2 + t)*h[i]*m[i] + (3*t**2 - 2*t**3)*ys[i+1] + (t**3 - t**2)*h[i]*m[i+1])
    return F
# onde a pagina se solta do chao. Rapido, quase para com a casa sobre a cabeca, rapido.
frente = _pchip([70, 80, 98, 109, 137, 146, 154, 166, 176], [99, 96, 50, 31, 17.5, 3.5, -12, -38, -60])
def pagina(s, f, alt=0.0):
    """ponto da pagina que estava em x=s, altura alt -> (x, z, giro em radianos em torno de y). giro 0 = deitado, pi = de cabeca para baixo"""
    c = frente(f); d = s - c
    if d <= 0: return s, alt, 0.0
    if d < pi * R: a = d / R; x, z = c + R*sin(a), R*(1 - cos(a))
    else: a = pi; x, z = c - (d - pi*R), 2*R
    return x - alt*sin(a), z + alt*cos(a), a
def suave(a, b, v): t = np.clip((v - a) / (b - a), 0, 1); return float(t*t*(3 - 2*t))
def mola(f, f0, dur=10, passa=.10):                        # 0 -> 1 com um passo a mais so, peso de terra
    t = (f - f0) / dur
    return 0.0 if t <= 0 else float(1 - np.exp(-4.2*t) * (np.cos(3.6*t) + 1.1*np.sin(3.6*t))) if t < 3 else 1.0
def texto_velho(f, i):                                     # letra i de SAME HOUSE. : 0 deitada na grama, 1 em pe
    cai = suave(TEXTO_X + 11, TEXTO_X + 5, frente(f)); return mola(f, 58 + 1.1*i) * (1 - cai)
def texto_novo(f, i): return mola(f, PANCADA - 6 + .6*i, 8) * (1 - suave(DECOLA + 13, DECOLA + 21, f))
# ---------- jardim com o nome: cada letra e um bloco de cerca viva, u = direita, v = para cima (vista do alto)
ALT, TR, VAO, PE, CERCA = 22.0, 3.2, 4.6, 26.0, 4.2        # altura da letra, traco, corredor, x da base, altura da cerca
def cresce(f, x): return mola(f, 177 + .30*(x - (PE - VAO)), 11)   # paredes sobem do chao, em onda, da entrada para o fundo: 0 rente a grama, 1 inteira
def floresce(f, u): return suave(0, 12, f - 326 - .28*u)            # o topo das letras abre em flor branca, da esquerda para a direita, com a camera ja subindo
def _q(*p): return [np.array(p, float)]
def glifo(ch):
    T, A = TR, ALT
    if ch == 'V': return 13.5, _q((0,A),(3.7,A),(8.6,0),(4.9,0)) + _q((9.8,A),(13.5,A),(8.6,0),(4.9,0))
    if ch == 'A': return 13.5, _q((4.9,A),(8.6,A),(3.7,0),(0,0)) + _q((4.9,A),(8.6,A),(13.5,0),(9.8,0)) + _q((2.9,4.6),(10.6,4.6),(9.8,7.8),(3.7,7.8))
    if ch == 'E': return 10., _q((0,0),(T,0),(T,A),(0,A)) + [np.array([(0,v),(10-e,v),(10-e,v+T),(0,v+T)], float) for v, e in ((0,0),(9.4,1.2),(A-T,0))]
    if ch == 'L': return 9.5, _q((0,0),(T,0),(T,A),(0,A)) + _q((0,0),(9.5,0),(9.5,T),(0,T))
    if ch == 'D':
        o = [(0,0),(6.5,0),(10.4,1.6),(12.2,5),(12.2,A-5),(10.4,A-1.6),(6.5,A),(0,A)]; n = [(T,T),(5.9,T),(8.1,4.2),(9,6.3),(9,A-6.3),(8.1,A-4.2),(5.9,A-T),(T,A-T)]
        return 12.2, [np.array([o[i], o[(i+1)%8], n[(i+1)%8], n[i]], float) for i in range(8)]
    raise KeyError(ch)
def palavra(nome='VELDA'):
    u, out = 0.0, []
    for ch in nome: w, ps = glifo(ch); out.append((ch, u, u + w, [p + [u, 0] for p in ps])); u += w + VAO
    return out, u - VAO
LETRAS, LARG = palavra()
def uv(u, v): return PE + v, LARG/2 - u                    # planta -> mundo (x, y)
CX, CY = PE + ALT/2, 0.0
# ---------- voo por dentro do nome: vao E|L para cima, por cima do L, vao L|D para baixo, por baixo do D, vao D|A para cima
def _rota():
    g = [(LETRAS[i][2] + LETRAS[i+1][1]) / 2 for i in range(4)]; m = VAO/2
    p = [(g[1],-6),(g[1],ALT+m-.2),(g[2]-.2,ALT+m-.2),(g[2]-.2,-m),(g[3]-.2,-m),(g[3]+.5,ALT*.62)]
    P = [(-.8, 0.), (6., 0.4)] + [uv(*q) for q in p]; den = []
    for a, b in zip(P, P[1:]):
        k = max(2, int(hypot(b[0]-a[0], b[1]-a[1]) / .1)); den += [(a[0]+(b[0]-a[0])*i/k, a[1]+(b[1]-a[1])*i/k) for i in range(k)]
    q = np.array(den + [P[-1]]); e = 26; pad = np.vstack([2*q[0] - q[3*e:0:-1], q, 2*q[-1] - q[-2:-3*e-2:-1]]); g_ = np.exp(-.5*(np.arange(-3*e, 3*e+1)/e)**2); g_ /= g_.sum()
    q = np.stack([np.convolve(pad[:, k], g_, 'valid') for k in (0, 1)], 1); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; S = np.arange(0, s[-1], .1)
    q = np.stack([np.interp(S, s, q[:, k]) for k in (0, 1)], 1); d = np.gradient(q, axis=0); an = np.unwrap(np.arctan2(d[:,1], d[:,0])); cur = np.gradient(an, S)
    vmax = np.minimum(.80, np.sqrt(.040 / np.maximum(np.abs(cur), 1e-4)))              # m por quadro: freia na curva, solta na reta
    vmax = np.minimum(vmax, .06 + .10*S**.9)
    for _ in range(2):
        for r in (range(1, len(S)), range(len(S)-2, -1, -1)):
            for i in r: j = i-1 if r.step > 0 else i+1; vmax[i] = min(vmax[i], (vmax[j]**2 + 2*.055*.1)**.5)
    t = np.r_[0, np.cumsum(.1 / ((vmax[1:] + vmax[:-1]) / 2))]; return q, an, cur, S, t, vmax
_Q, _AN, _CUR, _S, _T, _V = _rota(); VOO = _T[-1]
def _alisa(a, e):
    g = np.exp(-.5*(np.arange(-3*e, 3*e+1)/e)**2); return np.convolve(np.pad(a, 3*e, 'edge'), g/g.sum(), 'valid')
_FF = np.arange(DECOLA, SOBE + .01, .25); _u = (_FF - DECOLA)/(SOBE - DECOLA)*VOO; _s = np.interp(_u, _T, _S); _esc = VOO/(SOBE - DECOLA)
_vq = np.interp(_s, _S, _V)*_esc; _rumo = np.degrees(_alisa(np.interp(np.minimum(_s + 2.2, _S[-1]), _S, _AN), 17)); _rumo -= _rumo[0]*np.exp(-(_FF - DECOLA)/8)
_tombo = np.clip(_alisa(np.degrees(np.arctan(_vq**2*np.interp(_s, _S, _CUR)*FPS*FPS/9.8))*.62, 14), -38, 38)
def _voo(f):
    s = np.interp(f, _FF, _s); return tuple(float(np.interp(s, _S, _Q[:, k])) for k in (0, 1)) + tuple(float(np.interp(f, _FF, a)) for a in (_rumo, _tombo, _vq))
# ---------- quadro final: o nome inteiro visto do alto
LENTE_F, INCL, OCUPA = 24.0, 60.0, .84
_dist = (LARG * (LENTE_F/SENSOR*H) / (W*OCUPA)); ALVO = (CX - 9.0, -1.4)          # mira abaixo do nome: o nome fica no terco de cima
FINAL = (ALVO[0] - _dist*cos(radians(INCL)), ALVO[1], _dist*sin(radians(INCL)))
def camera(f):
    """(x, y, z, rumo, inclinacao, tombo, lente). graus; inclinacao + olha para cima; tombo + inclina para a esquerda"""
    if f < DECOLA:
        k = suave(IMPACTO - 2, ONDA_FIM, f); x = 4.62*(1 - k) - .8*k; y = 0.0; z = .36 - .20*suave(34, 47, f)*(1-k) + (1.30-.36)*k; L = 90*(18/90)**k
        olha = _pchip([0, 78, 100, 118, 134, 146, 156, 170], [0, 2, 12, 26, 34, 22, 7, 3]); amplo = suave(84, 108, f) - suave(140, 158, f); torto = suave(92, 120, f) - suave(136, 154, f); empurra = .8*suave(PANCADA, PANCADA+4, f)
        tr = np.exp(-max(0, f-IMPACTO)/7)*(f >= IMPACTO)*.5 + np.exp(-max(0, f-PANCADA)/8)*(f >= PANCADA)*1.3
        return x, y - 2.2*torto, z - .35*torto, tr*.6*sin(f*2.3) + 2.5*torto, olha(f) + tr*sin(f*1.9), tr*.5*sin(f*1.3) + 9*torto, L - 4.5*amplo
    if f < SOBE:
        x, y, an, to, _ = _voo(f); z = 1.30 + .35*suave(DECOLA, DECOLA+26, f)
        return x, y, z, an, 2 - 3*suave(DECOLA, DECOLA+20, f), to, 18.0
    x0, y0, an, to, v0 = _voo(SOBE); t = min(1, (f - SOBE) / (TOPO - SOBE)); w = 1 - (1 - t)**1.5; k = w**3*(w*(6*w - 15) + 10)
    ir = v0*7*(1 - np.exp(-(f - SOBE)/7)); xi, yi = x0 + ir*cos(radians(an)), y0 + ir*sin(radians(an))      # o embalo continua enquanto sobe
    q = 1 - .04*suave(TOPO - 6, N, f)                                                                        # no fim ainda chega 4% mais perto
    P = np.array([xi + (FINAL[0] - xi)*k, yi + (FINAL[1] - yi)*k, 1.65 + (FINAL[2] - 1.65)*k]); A = np.array([ALVO[0], ALVO[1], 0.]); P = A + (P - A)*(1 - (1 - q)*k)
    return P[0], P[1], P[2], an*(1 - suave(0, .75, t)), -1 - (INCL - 1)*suave(0, .7, t), to*(1 - suave(0, .4, t)), 18 + (LENTE_F - 18)*k
def base(cam):
    r, p, b = (radians(v) for v in cam[3:6]); fr = np.array([cos(p)*cos(r), cos(p)*sin(r), sin(p)]); di = np.array([sin(r), -cos(r), 0]); ci = np.cross(di, fr)
    return fr, cos(b)*di - sin(b)*ci, sin(b)*di + cos(b)*ci
def projeta(p, cam):
    """mundo -> (px, py, profundidade)"""
    fr, di, ci = base(cam); d = np.asarray(p, float) - cam[:3]; z = d @ fr; k = cam[6]/SENSOR*H
    return W/2 + k*(d @ di)/z, H/2 - k*(d @ ci)/z, z
