"""JARDIM 15 s, roteiro de camera do dono do projeto (25/12). Funcao pura do quadro f. 30 fps, 0 a 449. So numpy.
Metros: x para a casa, y para a esquerda, z para cima. Casa em x=30, porta em y=2.2, gramado de x=4.8 a 30. Uma camera so, sem corte, sem tombo, sem tremor."""
import numpy as np
FPS, N, W, H, SENSOR, LENTE = 30, 450, 1080, 1920, 36., 28.
C1, C2, C3, C4, C5, PAROU = 0, 60, 150, 240, 315, 390                 # inicio de cada cena; a grua para no 390 (13,0 s)
MARGEM = .08
CLIENTE = dict(nome='VELDA', logo=None, telefone='(305) 555-0142')       # troca por cliente. nome comprido quebra sozinho
def e(a, b, f): t = np.clip((np.asarray(f, float)-a)/(b-a), 0, 1); return t*t*t*(t*(6*t-15)+10)     # ease in-out: velocidade e aceleracao zero nas pontas
def soma(v, L, f): return float(v + sum(d*e(a, b, f) for a, b, d in L))
# ---------- tempo do mundo (cortador, grama que voa, vento): cai para 25% e volta
_vel = 1 - .75*e(230, 246, np.arange(-1, 461)) + .75*e(261, 279, np.arange(-1, 461)); _tau = np.concatenate([[0], np.cumsum((_vel[1:]+_vel[:-1])/2)]) - 1
def tau(f): return float(np.interp(f, np.arange(-1, 461), _tau))
def velocidade(f): return float(np.interp(f, np.arange(-1, 461), _vel))
# ---------- cortador: uma passada, da esquerda para a direita, por cima da linha do texto
TX, V, COMP = 13.2, .085, 2.0; _t0 = tau(178)
def cortador_y(f): return 4.65 - V*(tau(f)-_t0)                          # centro. bico em y-1
def cortador_visivel(f): return 150 <= f <= 330
# ---------- textos em pe, em duas linhas empilhadas, altura da letra .64
ALT, VAO = .64, .07
TEXTOS = dict(velho=dict(linhas=('SAME', 'HOUSE.'), larg=(1.75, 2.30), y=2.40, sobe=(64, 84)), novo=dict(linhas=('NEW', 'LAWN.'), larg=(1.50, 2.05), y=-.60, sobe=(272, 289), desce=(326, 333)))
def cai(y):                                                              # quadro em que o bico encosta na letra que esta em y (as duas linhas caem juntas)
    F = np.arange(150, 330); return float(np.interp(-y, [-(cortador_y(f)-1) for f in F], F))
# ---------- virada: verde e ceu acompanham o cortador, dentro da camera lenta
def hora_verde(x, y): x, y = np.asarray(x, float), np.asarray(y, float); return 240 + 3.6*np.abs(x-TX) + 2.0*np.clip(1.5-y, -3, 9)      # frente nasce no cortador e abre para os lados
def verde(f, x, y, ruido=0.): return e(-3, 5, f - np.minimum(hora_verde(x, y), 282) - 2.5*ruido)
def ceu(f): return float(e(240, 288, f))                                 # 0 cinza, 1 azul dourado; abre da esquerda para a direita
# ---------- camera
def camera(f):
    """x, y, z, rumo, inclinacao, tombo, lente"""
    x = soma(5.4, [(60, 150, 3.4), (146, 186, -.8), (315, 390, .9)], f)
    z = soma(.20, [(60, 130, 1.75), (146, 188, -1.57), (254, 302, 1.22), (311, 390, 16.6)], f)
    seg = float(e(172, 236, f)*(1-e(238, 282, f))); y = 2.4; ym = cortador_y(f)
    y = 2.4 + (ym-2.4)*float(e(172, 236, f)); y = y*(1-float(e(234, 284, f))) + -.60*float(e(234, 284, f)); y += .60*float(e(318, 390, f))
    p = soma(4., [(60, 132, -9.5), (146, 188, 5.5), (254, 302, -5.), (322, 390, -63.)], f); return x, y, z, 0., p, 0., LENTE
def foco(f):                                                             # distancia em metros. F 1,8 so na cena 1; depois F 4
    a = soma(np.log(.35), [(24, 54, np.log(24.6)-np.log(.35)), (70, 110, np.log(TX-8.4)-np.log(24.6)), (330, 380, np.log(18.)-np.log(TX-8.4))], f); return float(np.exp(a))
def diafragma(f): return soma(1.8, [(60, 100, 2.2), (330, 380, 4.)], f)
FOLHA = (5.75, .05, .20)                                                 # folha seca nitida da cena 1 (y medido a partir do eixo da camera, que comeca em 2,4)
# ---------- nome cortado na grama: cabe numa caixa; so comeca a ser cortado quando a caixa inteira ja esta dentro da margem
CAIXA = dict(x=16.2, larg=10.2, alt=5.1); CORTA = (373, 389); FONE = dict(y=1500, sobe=(384, 390))
def linhas_nome(nome):
    p = nome.split()
    if len(nome) <= 9 or len(p) == 1: return [nome]
    k = min(range(1, len(p)), key=lambda i: max(len(' '.join(p[:i])), len(' '.join(p[i:])))); return [' '.join(p[:k]), ' '.join(p[k:])]
def base(c): r, p = np.radians(c[3]), np.radians(c[4]); fr = np.array([np.cos(p)*np.cos(r), np.cos(p)*np.sin(r), np.sin(p)]); di = np.array([np.sin(r), -np.cos(r), 0]); return fr, di, np.cross(di, fr)
def projeta(P, c): fr, di, ci = base(c); d = np.asarray(P, float)-np.array(c[:3]); z = d@fr; k = c[6]/SENSOR*H; zz = np.where(np.abs(z) < 1e-6, 1e-6, z); return W/2+k*(d@di)/zz, H/2-k*(d@ci)/zz, z
def caixa_texto(q, f):
    """cantos na tela das letras que ainda estao de pe"""
    t = TEXTOS[q]; P = []
    if f < t['sobe'][0]+2 or f > t.get('desce', (0, 999))[1]: return None
    for i, l in enumerate(t['larg']):
        z0 = (1-i)*(ALT+VAO); n = len(t['linhas'][i])
        for k in range(n):
            a = t['y']+l/2-l*k/n; b = a-l/n
            if q == 'velho' and f >= cai(a): continue
            P += [(TX, a, z0), (TX, b, z0), (TX, a, z0+ALT), (TX, b, z0+ALT)]
    return None if not P else projeta(np.array(P), camera(f))[:2]
if __name__ == '__main__':
    C = np.array([camera(f) for f in range(N)]); v = np.linalg.norm(np.diff(C[:, :3], axis=0), axis=1); a = np.abs(np.diff(C, 2, axis=0)); print('passo max %.2f m q%d | aceleracao max pos %.3f, inclinacao %.3f grau | giro max %.2f grau/q | parada: %.5f' % (v.max(), v.argmax(), a[:, :3].max(), a[:, 4].max(), np.abs(np.diff(C[:, 4])).max(), v[390:].max()))
    m0, m1 = W*MARGEM, W*(1-MARGEM); ruim = []
    for q in TEXTOS:
        B = {f: caixa_texto(q, f) for f in range(N)}; B = {f: (x.min(), x.max(), y.min(), y.max()) for f, p in B.items() if p is not None for x, y in [p]}; fora = [f for f, b in B.items() if b[0] < m0 or b[1] > m1 or b[2] < H*.05 or b[3] > H*.95]; ruim += fora
        a, b = min(B), max(B); print(q, 'q%d a q%d' % (a, b), '| fora da margem:', (min(fora), max(fora), len(fora)) if fora else 'nenhum', '|', {f: tuple(int(i) for i in B[f]) for f in (a, 100, 149, 170, 185, 195, 296, 315, 330, 340, b) if f in B})
    print('letras caem:', [round(cai(y)) for y in (3.55, 2.4, 1.25)], '| cortador limpa NEW LAWN no quadro', next(f for f in range(280, 400) if cortador_y(f)+1.0 < -.6-1.03))
    for f in (150, 165, 178, 190, 204, 220, 240, 256, 270, 284, 300, 312): c = camera(f); x, _, z = projeta(np.array([(TX, cortador_y(f)+s, .5) for s in (1, 0, -1)]), c); print('q%d vel %.2f cam (%.1f,%.1f,%.2f) p%.0f | cortador %d a %d, centro %d' % (f, velocidade(f), *c[:3], c[4], x[0], x[2], x[1]))
    K = CAIXA; Q = np.array([(K['x']+s*K['alt']/2, t*K['larg']/2, 0) for s in (1, -1) for t in (1, -1)])
    for f in (340, 355, 362, 368, 375, 390, 449): x, y, _ = projeta(Q, camera(f)); print('nome q%d x %d a %d, y %d a %d | casa y %d' % (f, x.min(), x.max(), y.min(), y.max(), projeta(np.array((30., 0, 0)), camera(f))[1]))
    print('nome comprido:', linhas_nome('TALLOWBRIDGE & SONS'))
