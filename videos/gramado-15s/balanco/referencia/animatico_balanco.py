"""Rascunho em movimento, com formas simples. python animatico_balanco.py f0 f1 pasta   (cenas 1 e 5 saem da previa pronta)"""
import sys, os, numpy as np, movimento_balanco as m
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); K = .5; L_, A_ = int(m.W*K), int(m.H*K); rg = np.random.default_rng(7)
fo = lambda n, t: ImageFont.truetype('C:/Windows/Fonts/'+n, t)
mix = lambda a, b, t: np.array(a, float)*(1-t)+np.array(b, float)*t
# mato: laminas espalhadas, mais densas perto
n = 5200; r = 1.0+17*rg.random(n)**1.35; an = np.radians(m.RUMO+(rg.random(n)-.5)*74); O = m.PIVO+(-1.9)*m.DIR; GX, GY = O[0]+r*np.cos(an), O[1]+r*np.sin(an); ok = (GX < 29.6); GX, GY = GX[ok], GY[ok]; GR = rg.uniform(-1, 1, len(GX)); GH = rg.uniform(.14, .42, len(GX)); GI = rg.uniform(-.5, .5, (len(GX), 2)); GC = rg.uniform(.78, 1.18, len(GX))
def caixa(x, y, z, a, b, c): return [np.array(q, float) for q in ([(x, y, z), (x, y+b, z), (x, y+b, z+c), (x, y, z+c)], [(x, y, z), (x+a, y, z), (x+a, y, z+c), (x, y, z+c)], [(x, y+b, z), (x+a, y+b, z), (x+a, y+b, z+c), (x, y+b, z+c)], [(x, y, z+c), (x, y+b, z+c), (x+a, y+b, z+c), (x+a, y, z+c)])]
CASA = []
for z in np.arange(0, 3.2, .32): CASA.append((np.array([(30, -8, z), (30, 8, z), (30, 8, z+.31), (30, -8, z+.31)]), (226, 222, 208)))
CASA += [(np.array([(29.6, -8.4, 3.15), (29.6, 8.4, 3.15), (34.5, 8.4, 7.), (34.5, -8.4, 7.)]), (112, 92, 82)), (np.array([(30, -8, 0), (38, -8, 0), (38, -8, 3.2), (30, -8, 3.2)]), (196, 192, 182)), (np.array([(30, -8, 3.2), (38, -8, 3.2), (34.5, -8, 7.)]), (196, 192, 182))]
JAN = [(29.97, a, b, .95, 2.45) for a, b in ((-6.4, -4.2), (-2.2, 0.2), (3.4, 5.2))]
for x, a, b, c, d in JAN: CASA += [(np.array([(x-.01, y, c), (x-.01, y+.42, c), (x-.01, y+.42, d), (x-.01, y, d)]), (34, 92, 96)) for y in (a-.5, b+.08)]
VAR = [(q, (170, 168, 160)) for q in caixa(28.0, 1.0, 0, 2.0, 4.6, .28)]+[(q, (240, 240, 236)) for y in (1.05, 3.2, 5.4) for q in caixa(28.05, y, .28, .13, .13, 2.5)]+[(q, (214, 210, 200)) for q in caixa(27.8, .8, 2.78, 2.3, 5.0, .14)]
AR = [(rg.normal((x, y, z), (.9, 1.1, .8)), rg.uniform(.35, .75)) for x, y, z in ((33, 11, 5.), (36, 9, 6.), (27.5, -11.5, 4.2)) for _ in range(46)]
CO = [(rg.normal((18.6, -10.4, 6.4), (1.9, 1.7, 1.1)), rg.uniform(.5, 1.)) for _ in range(90)]
def esferas(f):
    """cachorro em bolas: (posicao, raio, cor)"""
    p, ru, cab, pe, cor, fa = m.cao(f); a = np.radians(ru); fr = np.array((np.cos(a), np.sin(a), 0)); la = np.array((-fr[1], fr[0], 0)); w = 2*np.pi*fa; o = []; PELO, CLARO, ESC = (196, 138, 72), (232, 196, 140), (52, 38, 30)
    galope = cor*np.sin(w); alt = m.mist(.17, .47, pe)+.05*cor*np.cos(w); br = m.suave(m.PEGA-2, m.PEGA+10, f); arq = .10*br
    T = lambda s, l, z: p+fr*s+la*l+np.array((0, 0, z))
    for i, s in enumerate(np.linspace(-.34, .20, 8)): o.append((T(s*(1+.12*galope), 0, alt+.10*galope*(s+.07)*2-arq*(i/7)+.06*br*(1-i/7)), .115+.03*np.sin(i/7*np.pi)+(.012 if i > 4 else 0), PELO))
    o += [(T(.25, 0, alt-.03-arq), .125, CLARO), (T(.33, 0, alt+.10*cab-arq*.6), .09, PELO)]; hz = m.mist(.12, alt+.24, cab)-.05*br+.03*cor*np.sin(w+.6); hs = m.mist(.44, .42, cab); o += [(T(hs, 0, hz), .098, PELO), (T(hs+.11, 0, hz-.03), .058, CLARO), (T(hs+.17, 0, hz-.025), .024, ESC)]
    for l in (-1, 1): o += [(T(hs-.02, l*.085, hz+.02-.03*k-(.03*k*(1-cor))), .036, (150, 96, 46)) for k in range(4)]+[(T(hs+.075, l*.04, hz+.03), .014, ESC)]
    for s0, l, df in ((.22, .08, 0), (.22, -.08, .5), (-.30, .09, 2.6), (-.30, -.09, 3.1)):
        an = cor*.95*np.sin(w+df); top = T(s0, l, alt-.06-(arq if s0 > 0 else 0))
        for k in range(1, 6):
            d = .085*k*min(1, max(.25, alt/.47)); q = top+fr*np.sin(an)*d+np.array((0, 0, -np.cos(an)*d)); q[2] = max(q[2], p[2]+.03); o.append((q if pe > .3 else T(s0+.05*k*(1 if s0 > 0 else .5), l*1.3, .05), .042-.002*k, PELO if k < 4 else CLARO))
    ab = (.9*np.sin(f*.95))*(br+.3*cor)
    for k in range(7): o.append((T(-.36-.045*k, .05*k*ab*.7, alt+.05*k*pe*(.5+.8*br)-.02*k*(1-pe)), .034-.002*k, PELO if k < 5 else CLARO))
    return o
def quadro(f):
    c = m.camera(f); l = m.luz(f); fr = m.base(c)[0]; C = np.array(c[:3]); im = Image.new('RGB', (L_, A_)); d = ImageDraw.Draw(im); amb = mix((.60, .63, .68), (1.10, 1.0, .84), l)
    hx = m.projeta(C+np.array((np.cos(np.radians(c[3])), np.sin(np.radians(c[3])), 0))*50, c)[1]*K
    c0, c1 = mix((112, 120, 130), (88, 142, 214), l), mix((178, 182, 186), (255, 214, 160), l)
    for y in range(0, A_, 4): d.rectangle([0, y, L_, y+4], fill=tuple(int(v) for v in mix(c0, c1, float(np.clip(1-(hx-y)/700, 0, 1))**1.6)))
    pr = lambda P: m.projeta(np.asarray(P, float), c); J = []          # (distancia, funcao de desenho)
    if hx < A_: d.rectangle([0, max(0, hx), L_, A_], fill=tuple(int(v) for v in mix((98, 88, 70), (70, 112, 40), float(m.verde(f, 26., 0.)))*amb))
    for x0, x1, co in ((4.8, 3.2, (176, 172, 164)), (3.2, -6., (74, 74, 80))):
        for gy in np.arange(-16, 16, 4.):
            P = np.array([(x0, gy, 0), (x0, gy+4, 0), (x1, gy+4, 0), (x1, gy, 0)]); X, Y, Z = pr(P)
            if Z.min() > .3: d.polygon([(x*K, y*K) for x, y in zip(X, Y)], fill=tuple(int(min(255, v)) for v in np.array(co)*amb))
    # chao em ladrilhos
    for gx in np.arange(5 if f > 262 else 14, 30, 1.):
        for gy in np.arange(-12, 12, 1.):
            P = np.array([(gx, gy, 0), (gx+1, gy, 0), (gx+1, gy+1, 0), (gx, gy+1, 0)]); X, Y, Z = pr(P)
            if Z.min() < .15 or X.max() < 0 or X.min() > m.W or Y.min() > m.H or Y.max() < 0: continue
            g = float(m.verde(f, gx+.5, gy+.5)); fx = 1.10 if int(np.floor((gy+20)/1.5)) % 2 else .94; b = 4*g*(1-g); co = mix((112, 98, 74), np.array((86, 146, 44))*fx, g)*amb; d.polygon([(x*K, y*K) for x, y in zip(X, Y)], fill=tuple(int(min(255, v)) for v in co*(1-.25*b)+np.array((255, 240, 150))*.25*b))
    def poli(P, co, luzp=1., br=0.):
        X, Y, Z = pr(P)
        if Z.min() < .1: return
        k = np.array(co)*(amb if luzp else 1); J.append((np.linalg.norm(P.mean(0)-C)+br, lambda: d.polygon([(x*K, y*K) for x, y in zip(X, Y)], fill=tuple(int(min(255, v)) for v in k))))
    poli(np.array([(30.02, -8, 0), (30.02, 8, 0), (30.02, 8, 3.2), (30.02, -8, 3.2)]), (206, 202, 190), 1, 30)
    for i, (P, co) in enumerate(CASA): poli(P, co, 1, 20-(12 if i >= len(CASA)-6 else 6 if i == 10 else 0))
    for P, co in VAR: poli(P, co)
    jl = max(m.janela(f), .10)
    for x, a, b, e, g in JAN: poli(np.array([(x, a, e), (x, b, e), (x, b, g), (x, a, g)]), mix((66, 72, 80), (255, 206, 120), jl), 0, 6)
    poli(np.array([(29.95, 1.72, .3), (29.95, 2.72, .3), (29.95, 2.72, 2.5), (29.95, 1.72, 2.5)]), mix((28, 70, 76), (44, 120, 122), l), 0, 5)
    def bola(P, r, co, br=0):
        X, Y, Z = pr(P)
        if Z < .12: return
        R = r/Z*c[6]/m.SENSOR*m.H*K; X, Y = X*K, Y*K; k = np.array(co)*amb
        def des():
            d.ellipse([X-R, Y-R, X+R, Y+R], fill=tuple(int(v) for v in np.minimum(255, k*.80))); e = R*.72; d.ellipse([X-R*.22-e, Y-R*.24-e, X-R*.22+e, Y-R*.24+e], fill=tuple(int(v) for v in np.minimum(255, k*1.06)))
        J.append((np.linalg.norm(np.asarray(P)-C)+br, des))
    fol = m.suave(168, 214, f)
    for q, r in AR:
        if fol > .05: bola(q, r*float(fol), (104, 134, 52))
    for q, r, co in esferas(f): bola(q, r, co)
    vb = float(m.verde(f, *m.BOLA_FIM[:2])); bola(m.bola(f), m.R_BOLA*1.25, mix((150, 150, 104), (222, 240, 60), vb))
    if f >= 262:
        for i in range(12): bola((18.2, -9.6+0*i, .35*i), .34-.012*i, (92, 70, 52))
        for i in range(9): bola((18.25, -9.4+.8*i, 4.1+.02*i), .15-.008*i, (92, 70, 52))
        for q, r in CO: bola(q, r, (98, 132, 50))
    # assento e cordas
    r, t = m.eixos(f); S = m.assento(f); y = m.LADO
    for a, b, e, co in ((-.12, .12, 0, (142, 104, 70)), (-.12, -.12, .035, (104, 74, 48))):
        P = np.array([S+t*a-y*.27, S+t*a+y*.27, S+t*b+y*.27+r*e, S+t*b-y*.27+r*e]); poli(P, co)
    for s in (-1, 1):
        p0, p1 = S+y*.25*s, m.PIVO+y*.25*s
        for i in range(14):
            q = np.array([p0+(p1-p0)*i/14, p0+(p1-p0)*(i+1)/14]); X, Y, Z = pr(q)
            if Z.min() > .12: J.append((np.linalg.norm(q.mean(0)-C), lambda X=X, Y=Y, Z=Z: d.line([(X[0]*K, Y[0]*K), (X[1]*K, Y[1]*K)], fill=tuple(int(v) for v in np.array((172, 146, 104))*amb), width=max(1, int(.022/Z.mean()*c[6]/m.SENSOR*m.H*K)))))
    # cortador e palha
    q = m.cortador(f)
    if q:
        for P in caixa(q[0]-.5, q[1]-.9, .18, 1., 1.5, .28): poli(P, (190, 44, 34))
        for P in caixa(q[0]-.2, q[1]-.5, .46, .5, .6, .4): poli(P, (44, 44, 48))
        for a in (-.7, .5): bola((q[0]-.5, q[1]+a, .2), .2, (34, 34, 36))
    if 138 <= f <= 200:
        rr = np.random.default_rng(3)
        for i in range(420):
            y0 = rr.uniform(-9, 9); t0 = 138+(y0+9.5)/19*36; v = rr.normal((-1.2, -.8, 2.6), (1.2, 1.4, .9)); tt = (f-t0)/30
            if 0 < tt < 1.3:
                P = np.array((23.4, y0, .3))+v*tt+np.array((0, 0, -3.2*tt*tt))
                if P[2] > 0: X, Y, Z = pr(P); J.append((np.linalg.norm(P-C), lambda X=X, Y=Y: d.line([(X*K-4, Y*K), (X*K+4, Y*K+2)], fill=tuple(int(v) for v in np.array((226, 200, 132))*amb), width=2)))
    # mato
    g = m.verde(f, GX, GY, GR); h = GH*(1-g)+.075*g; vento = .05*np.sin(f*.12+GX*1.3+GY); B = np.stack([GX, GY, 0*GX], 1); T = B+np.stack([GI[:, 0]*h+vento*h*4, GI[:, 1]*h, h], 1); XB, YB, ZB = pr(B); XT, YT, ZT = pr(T); D = np.linalg.norm(B-C, axis=1)
    for i in np.nonzero((ZB > .25) & (ZT > .25) & (XB > -60) & (XB < m.W+60) & (YT < m.H))[0]:
        co = mix((158, 136, 96), (106, 176, 56), g[i])*GC[i]*amb; J.append((D[i], lambda i=i, co=co: d.line([(XB[i]*K, YB[i]*K), (XT[i]*K, YT[i]*K)], fill=tuple(int(min(255, v)) for v in co), width=max(1, int(.016/ZB[i]*c[6]/m.SENSOR*m.H*K)))))
    if f >= m.NOME0-60: im = nome(im, f, c); d = ImageDraw.Draw(im)
    for _, des in sorted(J, key=lambda q: -q[0]): des()
    if f > m.ALTO-6: e = m.empurra(f); im = im.resize((int(L_*e), int(A_*e)), Image.BICUBIC); a, b = (im.width-L_)//2, (im.height-A_)//2; im = im.crop((a, b, a+L_, b+A_))
    return im
def pronto(i): return Image.open(os.path.join(sys.argv[3], 'pre', '%04d.jpg' % (i+1))).convert('RGB').resize((L_, A_))
NW, NH = 1440, 540
def _nome(txt='VELDA'):
    im = Image.new('L', (NW, NH), 0); t = 900; w = 9999
    while w > NW-30: t -= 6; w = fo('impact.ttf', t).getlength(txt)
    b = fo('impact.ttf', t).getbbox(txt); g = Image.new('L', (b[2]-b[0], b[3]-b[1]), 0); ImageDraw.Draw(g).text((-b[0], -b[1]), txt, font=fo('impact.ttf', t), fill=255); im.paste(g.resize((NW-20, NH-10)), (10, 5)); return np.array(im, float)/255
NM = _nome(); RU = np.random.default_rng(5).random((NH//6+1, NW//6+1)).repeat(6, 0).repeat(6, 1)[:NH, :NW]
def nome(im, f, c):
    n = m.NOME; y = n['meia']-np.arange(NW)/NW*2*n['meia']; ab = m.flor(f, y)
    X, Y, Z = m.projeta(np.array([(n['topo'], n['meia'], 0), (n['topo'], -n['meia'], 0), (n['pe'], -n['meia'], 0), (n['pe'], n['meia'], 0)], float), c)
    if Z.min() < .5 or f <= 320: return im
    D = [(a*K, b*K) for a, b in zip(X, Y)]; O_ = [(0, 0), (NW, 0), (NW, NH), (0, NH)]; M = []
    for (u, v), (x, y2) in zip(O_, D): M += [[x, y2, 1, 0, 0, 0, -u*x, -u*y2], [0, 0, 0, x, y2, 1, -v*x, -v*y2]]
    k = np.linalg.solve(np.array(M, float), np.array([q for p in O_ for q in p], float)); alt = max(2, int(.55/Z.mean()*c[6]/m.SENSOR*m.H*K*.6)); T = lambda a: Image.fromarray((np.clip(a, 0, 1)*255).astype('uint8')).transform(im.size, Image.PERSPECTIVE, tuple(k), Image.BICUBIC)
    vis = m.brota(f); alt = max(1, int(alt*vis)); face = T(NM*min(1, vis*3)); lado = face
    for q in range(alt): im.paste((28, 56, 22), (0, -q), lado) if q else im.paste((20, 40, 16), (3, 3), lado)
    im.paste((66, 112, 44), (0, -alt), face); im.paste((250, 246, 236), (0, -alt), T(NM*np.clip((ab[None, :]*1.5-RU)*3, 0, 1))); return im
def leg(im, t, x, y, fonte, tam, k, cor=(255, 252, 244)):
    if k <= 0: return im
    a = Image.new('L', im.size, 0); ImageDraw.Draw(a).text((x*K, y*K), t, font=fo(fonte, int(tam*K)), fill=int(255*k), anchor='mm'); im.paste((10, 12, 10), (1, 2), a.filter(ImageFilter.GaussianBlur(4))); im.paste(cor, (0, 0), a); return im
def texto(im, f):
    for t, a, b, y in m.TEXTOS: im = leg(im, t, m.W/2, y, 'georgia.ttf', 112, float(m.suave(a-8, a, f)*(1-m.suave(b, b+8, f))))
    F = m.FECHO
    for t, q, y, fo_, tm in (('LAWN & GARDEN', 'servico', 1392, 'arialbd.ttf', 50), ('(305) 555-0142', 'telefone', 1484, 'arialbd.ttf', 96), ('Free estimate', 'chamada', 1582, 'arial.ttf', 58)): im = leg(im, t, m.W/2, y, fo_, tm, float(m.suave(F[q], F[q]+F['dur'], f)))
    ImageDraw.Draw(im).text((10, A_-22), 'rascunho  %.1f s' % (f/30), font=fo('arial.ttf', 14), fill=(255, 255, 255)); return im
if __name__ == '__main__':
    for f in range(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[4]) if len(sys.argv) > 4 else 1): texto(pronto(f) if f < 60 else quadro(f), f).save(os.path.join(sys.argv[3], 'q%04d.jpg' % f), quality=90)
