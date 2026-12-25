"""Desenho em caixas para conferir enquadramento e onda. python animatico_pintura.py"""
import os, numpy as np, movimento_pintura as m
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); K = .36
PRETO, TINTA = np.array((92, 92, 94.)), np.array((240, 176, 32.))
def malha(a, b, c, nu, nv):                                          # retangulo a, a+b, a+c em nu x nv pedacos
    a, b, c = map(lambda v: np.array(v, float), (a, b, c)); u, v = np.linspace(0, 1, nu+1), np.linspace(0, 1, nv+1); return [np.array([a+b*u[i]+c*v[j], a+b*u[i+1]+c*v[j], a+b*u[i+1]+c*v[j+1], a+b*u[i]+c*v[j+1]]) for i in range(nu) for j in range(nv)]
def casa(cx, cy, s, cor, fino):
    f = lambda q: np.stack([cx+s*q[:, 0], cy+q[:, 1], q[:, 2]], 1); n = 2 if fino else 1; o = []
    for a, b, c, k, co in [((-4, -8, 0), (0, 16, 0), (0, 0, 3.2), (8*n, 2*n), cor), ((-4, 8, 0), (9, 0, 0), (0, 0, 3.2), (4*n, 2*n), np.array(cor)*.82), ((-4, -8, 0), (9, 0, 0), (0, 0, 3.2), (4*n, 2*n), np.array(cor)*.82), ((-4.5, -8.4, 3.2), (0, 16.8, 0), (5, 0, 3.8), (8*n, 3*n), (108, 74, 58)), ((5, -8.4, 3.2), (0, 16.8, 0), (-4.5, 0, 3.8), (6, 1), (96, 66, 52))]: o += [(f(q), co) for q in malha(a, b, c, *k)]
    o += [(f(np.array([(-4, y, 3.2), (5, y, 3.2), (.5, y, 7.0), (.5, y, 7.0)], float)), np.array(cor)*.82) for y in (-8, 8)]
    if fino:
        for y0, y1 in ((-5, -3), (-1, 1), (3.4, 5.4)): o.append((f(np.array([(-4.04, y0, .95), (-4.04, y1, .95), (-4.04, y1, 2.45), (-4.04, y0, 2.45)], float)), (210, 214, 216)))
        o.append((f(np.array([(-4.04, 1.75, .4), (-4.04, 2.75, .4), (-4.04, 2.75, 2.5), (-4.04, 1.75, 2.5)], float)), (30, 84, 92)))
    return o
C = casa(*m.CASA_XY, 1, TINTA, True); TI = [(168, 190, 200), (206, 120, 92), (150, 176, 140), (226, 216, 196), (120, 140, 170), (198, 164, 120), (176, 96, 84), (208, 204, 190)]
for i, (x, y) in enumerate(m.VIZINHAS): C += casa(x, y, 1, TI[i % 8], False)
for i, (x, y) in enumerate(m.FRENTE): C += casa(x, y, -1, TI[(i+3) % 8], False)
G = [(q, (96, 142, 54)) for q in malha((18.75, -150, 0), (45, 0, 0), (0, 200, 0), 15, 80)] + [(q, (96, 142, 54)) for q in malha((-45, -150, 0), (51.25, 0, 0), (0, 200, 0), 8, 40)] + [(q, (70, 70, 76)) for q in malha((8, -150, -.05), (9, 0, 0), (0, 200, 0), 3, 80)] + [(q, (186, 180, 170)) for x in (17.0, 6.25) for q in malha((x, -150, 0), (1.75, 0, 0), (0, 200, 0), 1, 80)]
AR = []
for x, y in m.ARVORES: AR += [(np.array([(x-2.3, y-1.5, 2.8), (x+2.3, y+1.5, 2.8), (x+1.8, y+1.2, 7.8), (x-1.8, y-1.2, 7.8)]), (74, 116, 44)), (np.array([(x, y-.15, 0), (x, y+.15, 0), (x, y+.15, 2.8), (x, y-.15, 2.8)]), (90, 70, 52))]
C += AR
def quadro(f):
    c = m.camera(f); l = m.luz(f); im = Image.new('RGB', (int(m.W*K), int(m.H*K)), tuple(int(a+(b-a)*l) for a, b in zip((158, 160, 164), (150, 186, 226)))); d = ImageDraw.Draw(im); L = []
    T = G + C; cen = np.array([q.mean(0) for q, _ in T]); fr = m.base(c)[0]; z = (cen-np.array(c[:3]))@fr; g = m.cor(cen, f)
    plano = np.array([i < len(G) and abs(T[i][0][:, 2]).max() < .2 for i in range(len(T))]); dist = np.linalg.norm(cen-np.array(c[:3]), axis=1)+plano*1e4
    for i in np.argsort(-dist):
        q, co = T[i]; X, Y, Z = m.projeta(q, c)
        if Z.min() < .3 or X.max() < -50 or X.min() > m.W+50 or Y.max() < -50 or Y.min() > m.H+50: continue
        cz = np.dot(co, (.3, .59, .11))*.80; k = np.array((cz, cz, cz*1.03))*(1-g[i])+np.array(co)*g[i]*(1+.10*l); borda = 4*g[i]*(1-g[i]); k = k*(1-.4*borda)+np.array((255, 236, 170))*.4*borda; d.polygon([(a*K, b*K) for a, b in zip(X, Y)], fill=tuple(int(min(255, v)) for v in k))
    if f <= m.IMPACTO: X, Y, Z = m.projeta(m.gota(f), c); r = m.GOTA_R/Z*c[6]/m.SENSOR*m.H; d.ellipse([(X-r)*K, (Y-r)*K, (X+r)*K, (Y+r)*K], fill=(240, 176, 32))
    d.text((6, 4), 'q%d  %.1fs' % (f, f/30), fill=(0, 0, 0)); return im
def parede(f, nome=('VELDA',)):
    from PIL import ImageFont
    im = Image.new('RGB', (int(m.W*K), int(m.H*K)), (238, 178, 44)); d = ImageDraw.Draw(im); px = lambda x: (m.W/2+x/m.MM)*K; py = lambda y: (m.CENTRO_PX-y/m.MM)*K
    for j in (-3, -1, 1, 3): y = py(j*m.TABUA/2); d.rectangle([0, y, im.width, y+4], fill=(176, 122, 22))
    try: fo = lambda t: ImageFont.truetype('arialbd.ttf', t)
    except Exception: fo = None
    n = len(nome); t = 300
    while max(fo(t).getlength(x) for x in nome) > m.NOME_L/m.MM*K or t*.72*n*1.18 > m.NOME_A/m.MM*K: t -= 1
    for i, x in enumerate(nome): d.text((im.width/2, py(0)+(i-(n-1)/2)*t*.72*1.22), x, font=fo(t), fill=(22, 38, 58), anchor='mm')
    ss = np.linspace(-.40, .75, 160); cam = np.array(m.CAM4); PP = []
    for a, b in zip(ss, ss[1:]):
        P = []
        for s, y in ((a, m.FITA_ALT/2), (b, m.FITA_ALT/2), (b, -m.FITA_ALT/2), (a, -m.FITA_ALT/2)): x, y2, z, g = m.fita(s, y, f); e = cam[2]/(cam[2]-z); P.append((px(cam[0]+(x-cam[0])*e), py(cam[1]+(y2-cam[1])*e)))
        PP.append((z, P, g))
    for z, P, g in sorted(PP, key=lambda q: q[0]): d.polygon(P, fill=(44, 120, 196) if g < 1.4 else (132, 182, 226))
    if f >= 403: d.text((im.width/2, 470*K), '[ LOGO ]', font=fo(int(90*K)), fill=(22, 38, 58), anchor='mm'); d.text((im.width/2, 1290*K), '(305) 555-0142', font=fo(int(104*K)), fill=(22, 38, 58), anchor='mm'); d.text((im.width/2, 1420*K), 'Free estimate', font=fo(int(66*K)), fill=(22, 38, 58), anchor='mm')
    d.text((6, 4), 'q%d  %.1fs' % (f, f/30), fill=(0, 0, 0)); return im
if __name__ == '__main__':
    I = [quadro(f) for f in (4, 30, 52, 82, 100, 116, 134, 160, 182, 206, 232, 262)]+[parede(276), parede(328), parede(328, ('TALLOWBRIDGE', '& SONS')), parede(440)]
    w, h = I[0].size; S = Image.new('RGB', (8*(w+6), 2*(h+6)), (12, 12, 12)); [S.paste(i, ((k % 8)*(w+6), (k//8)*(h+6))) for k, i in enumerate(I)]; S.save(os.path.join(A, 'provas', 'animatico.jpg'), quality=86)
