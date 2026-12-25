"""Confere os numeros do filme e desenha a planta em perspectiva. python regua15.py"""
import os, numpy as np, movimento15 as m
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); R = []; ok = lambda t, v, c: R.append(('ok   ' if c else 'FALHA') + ' ' + t + ': ' + str(v))
py = lambda x, z=0, y=0: float(m.projeta((x, y, z))[1]); px = lambda x, y, z=0: float(m.projeta((x, y, z))[0])
hz = py(1e6); larg = px(m.FRENTE_X, -8) - px(m.FRENTE_X, 8); ok('horizonte em y', round(hz), 800 < hz < 1000); ok('casa, largura px', round(larg), 640 < larg < 860)
cum = py(m.CASA_X + .5, 7); ok('cumeeira em y', round(cum), cum > 560)
tl = px(m.TEXTO_X, -m.TEXTO_LARG/2) - px(m.TEXTO_X, m.TEXTO_LARG/2); ta = py(m.TEXTO_X) - py(m.TEXTO_X, m.TEXTO_ALT); ok('letras, largura px', round(tl), 860 < tl < 950); ok('letras, altura px', round(ta), ta > 115)
fol = py(m.TEXTO_X, m.TEXTO_ALT) - py(m.FRENTE_X); ok('folga entre a casa e o topo das letras px', round(fol), fol > 20)
ok('gramado, de y a y', (round(py(m.FRENTE_X)), round(py(m.GRAMA_X0))), py(m.GRAMA_X0) - py(m.FRENTE_X) > 550)
for a, b, x, s, _, _ in m.PASSADAS:
    y0, y1 = m.cortador(a)[1], m.cortador(b)[1]; e = [px(x, y0 + k) for k in (-1, 1)]; g = [px(x, y1 + k) for k in (-1, 1)]; fora = lambda q: max(q) < 0 or min(q) > m.W
    c = m.CORT_COMP*m.projeta((x, 0, 0))[2]; comp = abs(px(x, 1) - px(x, -1)); v = abs(px(x, y1) - px(x, y0))/(b - a); ok('passada x=%.1f: cortador px, borrao px por quadro (180 graus)' % x, (round(comp), round(v/2)), fora(e) and fora(g) and v/2 < comp*.25)
g = np.meshgrid(np.linspace(4.8, 30, 90), np.linspace(-12, 12, 90), indexing='ij'); vis = np.abs(g[1]) < m.MEIO*(g[0] - m.CAM[0]); T = m.hora_verde(*g)[vis]; ok('verde termina no quadro', round(float(T.max())), T.max() < m.NOVA); ok('verde comeca no quadro', round(float(T.min())), T.min() >= m.CORTE)
d = [m.desfaz(y) for y in np.linspace(m.TEXTO_LARG/2, -m.TEXTO_LARG/2, 10)]; ok('letras desfazem do quadro ao quadro', (round(d[0]), round(d[-1])), all(np.diff(d) > 0)); ler = d[0] - (m.SECA + 3 + 1.2*9 + 10); ok('SAME HOUSE. em pe, segundos', round(ler/30, 2), ler/30 > 1.5)
ler = m.NOME - (256 + 1.3*7 + 10); ok('NEW LAWN. em pe, segundos', round(ler/30, 2), ler/30 > 1.3); L = [m.luz(f) for f in range(450)]; ok('luz so cresce, 0 a 1', (L[60], L[300]), min(np.diff(L)) >= 0 and L[60] == 0 and L[300] > .999)
ok('nome todo aberto, 5 letras e 17 letras', (m.flor(4, 5) + 12, m.flor(16, 17) + 12), m.flor(16, 17) + 12 <= m.FLOR1); fim = m.TEXTO5['chamada'] + m.TEXTO5['dur']; ok('tudo parado no fim, segundos', (m.N - fim)/30, (m.N - fim)/30 >= 2); ok('duracao', m.N/m.FPS, m.N/m.FPS == 15)
s = np.array([np.cos(np.radians(m.SOL_ALTO))*np.cos(np.radians(m.SOL_LADO)), np.cos(np.radians(m.SOL_ALTO))*np.sin(np.radians(m.SOL_LADO)), np.sin(np.radians(m.SOL_ALTO))]); ok('sol na frente das letras (0 a 1)', round(-s[0], 2), -s[0] > .35)
print('\n'.join(R)); print('TUDO OK' if all(r[0] == 'o' for r in R) else 'TEM FALHA'); open(os.path.join(A, 'provas', 'regua15.txt'), 'w', encoding='utf-8').write('\n'.join(R))
# ---- desenho
K = .5; Q = [120, 160, 200, 244, 310]; im = Image.new('RGB', (int(m.W*K)*5 + 40, int(m.H*K)), (12, 12, 12)); xs = np.linspace(4.8, 30, 64); ys = np.linspace(-14, 14, 72)
mis = lambda a, b, t: tuple(int(u + (v - u)*t) for u, v in zip(a, b))
def caixa(d, a, b, cor):
    v = [(x, y, z) for x in (a[0], b[0]) for y in (a[1], b[1]) for z in (a[2], b[2])]; p = [m.projeta(q)[:2] for q in v]; X = [q[0]*K for q in p]; Y = [q[1]*K for q in p]; d.rectangle([min(X), min(Y), max(X), max(Y)], fill=cor)
for j, f in enumerate(Q):
    t = Image.new('RGB', (int(m.W*K), int(m.H*K))); d = ImageDraw.Draw(t); l = m.luz(f); d.rectangle([0, 0, t.width, hz*K], fill=mis((150, 156, 166), (246, 196, 140), l)); d.rectangle([0, hz*K, t.width, t.height], fill=mis((90, 90, 92), (170, 150, 125), l))
    P = np.stack(np.meshgrid(xs, ys, indexing='ij'), -1); X, Y, _ = m.projeta(np.concatenate([P, np.zeros(P.shape[:2] + (1,))], -1)); G = m.verde(f, P[..., 0], P[..., 1])
    for a in range(len(xs) - 2, -1, -1):
        for b in range(len(ys) - 1):
            e = 1 + .16*((int(xs[a]/1.3) % 2) - .5) + .10*((int((ys[b] + 40)/1.3) % 2) - .5); seco, novo = mis((112, 102, 78), (160, 128, 78), l), mis((52, 88, 40), (104, 142, 44), l); c = mis(seco, tuple(int(v*e) for v in novo), G[a, b])
            d.polygon([(X[i, k]*K, Y[i, k]*K) for i, k in ((a, b), (a + 1, b), (a + 1, b + 1), (a, b + 1))], fill=c)
    caixa(d, (30, -8, 0), (30, 8, 3.2), mis((150, 148, 140), (240, 220, 190), l)); d.polygon([tuple(v*K for v in m.projeta(q)[:2]) for q in ((29.5, 8, 3.2), (29.5, -8, 3.2), (34.5, -8, 7), (34.5, 8, 7))], fill=(74, 72, 78))
    n = 10; ps = np.linspace(m.TEXTO_LARG/2, -m.TEXTO_LARG/2, n + 1)
    for i in range(n):
        yc = (ps[i] + ps[i + 1])/2; vivo = f > m.desfaz(yc); alt = float(m.folhagem(f, i) if f > 240 else 0 if vivo else m.palha(f, i))*m.TEXTO_ALT
        if alt > .05: caixa(d, (m.TEXTO_X, ps[i] - .08, 0), (m.TEXTO_X, ps[i + 1] + .08, alt), (38, 78, 34) if f > 240 else (214, 196, 148))
    c = m.cortador(f)
    if c: caixa(d, (c[0], c[1] - 1, .1), (c[0], c[1] + 1, .62), (168, 34, 26)); s_ = -c[2]; caixa(d, (c[0], c[1] + s_*.95, .5), (c[0], c[1] + s_*.75, 1.1), (30, 30, 30))
    d.text((8, 6), 'q%d  %.1fs' % (f, f/30), fill=(0, 0, 0)); im.paste(t, (j*(t.width + 10), 0))
im.save(os.path.join(A, 'provas', 'planta15.jpg'), quality=88)
