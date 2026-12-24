"""Letras que levantam do chao: bloco recortado do proprio gramado, com terra e raiz na lateral e buraco de onde saiu."""
from math import pi, sin, cos, radians
from mathutils import Matrix, geometry, Vector
from nucleo import *
import grama as gr, movimento as mv
ALTURA, ESP, LARG_T, PASSO = 1.5, .25, 10.4, None

def contornos(fonte, ch, px=6):
    """contorno da letra em unidades do quadro da fonte (0..1), com curvas quebradas em retas"""
    from fontTools.ttLib import TTFont; from fontTools.pens.recordingPen import DecomposingRecordingPen
    f = TTFont(fonte); gs = f.getGlyphSet(); g = gs[f.getBestCmap()[ord(ch)]]; pen = DecomposingRecordingPen(gs); g.draw(pen); u = f['head'].unitsPerEm; cs, c = [], []
    for op, a in pen.value:
        a = [np.array(p, float)/u for p in a if p is not None]
        if op == 'moveTo': c = [a[0]]
        elif op == 'lineTo': c.append(a[0])
        elif op == 'qCurveTo':
            pts = [c[-1]] + a
            for i in range(1, len(pts) - 1):
                p0 = c[-1]; p1 = pts[i]; p2 = pts[i+1] if i == len(pts) - 2 else (pts[i] + pts[i+1])/2; t = np.linspace(0, 1, px + 1)[1:, None]; c += list((1-t)**2*p0 + 2*t*(1-t)*p1 + t*t*p2)
        elif op == 'curveTo': p0 = c[-1]; t = np.linspace(0, 1, px + 1)[1:, None]; c += list((1-t)**3*p0 + 3*t*(1-t)**2*a[0] + 3*t*t*(1-t)*a[1] + t**3*a[2])
        elif op in ('closePath', 'endPath'):
            c = np.array(c); c = c[:-1] if np.allclose(c[0], c[-1]) else c; cs.append(c)
    return cs, g.width/u, f['OS/2'].sCapHeight/u

def dentro(P, cs):
    """par-impar: ponto dentro da letra"""
    r = np.zeros(len(P), bool)
    for c in cs:
        a, b = c, np.roll(c, -1, 0)
        for (x0, y0), (x1, y1) in zip(a, b):
            if y0 == y1: continue
            k = ((y0 > P[:, 1]) != (y1 > P[:, 1])); r ^= k & (P[:, 0] < (x1 - x0)*(P[:, 1] - y0)/(y1 - y0) + x0)
    return r

def refina(c, passo, rng, tremor):
    out = []
    for a, b in zip(c, np.roll(c, -1, 0)): n = max(1, int(np.linalg.norm(b - a)/passo)); out += [a + (b - a)*i/n for i in range(n)]
    out = np.array(out); return out + rng.normal(0, tremor, out.shape)

def bloco(ch, fonte, escx, rng, vivo):
    """bloco deitado: u para a direita (0..larg), v para cima da letra (0..1.5), topo em 0 e fundo em -ESP"""
    cs, larg, cap = contornos(fonte, ch); k = ALTURA/cap; cs = [c*[k*escx, k] for c in cs]; larg *= k*escx
    cs = [refina(c, .05, rng, .004) for c in cs]; fino = [Vector((*p, 0)) for c in cs for p in c]; tri = geometry.tessellate_polygon([[Vector((*p, 0)) for p in c] for c in cs]); n = len(fino); T = np.array([list(t) for t in tri]); P = np.concatenate(cs)
    m = Monte(); m.poe(np.c_[P, np.zeros(n)], T, 0); m.poe(np.c_[P*1., np.full(n, -ESP)] + np.c_[np.zeros((n, 2)), rng.normal(0, .018, n)], T, 1); k0 = 0; NZ = 7
    for c in cs:
        q = len(c); Z = np.linspace(0, -ESP, NZ); tg = np.roll(c, -1, 0) - np.roll(c, 1, 0); nn = np.stack([tg[:, 1], -tg[:, 0]], 1); nn /= np.linalg.norm(nn, axis=1)[:, None] + 1e-9
        V_ = np.concatenate([np.c_[c - nn*(np.abs(rng.normal(0, .010 if i else 0, q)) + .012*(i/NZ))[:, None], np.full(q, z)] for i, z in enumerate(Z)]); i = np.arange(NZ-1)[:, None]*q; j = np.arange(q)[None]; j2 = (j + 1) % q; m.poe(V_, np.stack([i+j, i+j2, i+q+j2, i+q+j], -1).reshape(-1, 4), 1)
    return m, cs, larg

def grama_na_face(cs, larg, rng, vivo):
    """laminas plantadas na frente da letra, mais fechadas que as do chao para a letra ler de longe"""
    n = int((15000 if vivo else 9000)*larg*ALTURA); p = np.stack([rng.uniform(0, larg, n), rng.uniform(-.02, ALTURA + .02, n)], 1); p = p[dentro(p, cs)]; n = len(p); a = rng.random(n)*2*pi
    if vivo: L = gr.laminas(rng, p, a, np.abs(rng.normal(.35, .3, n)), np.abs(rng.normal(.5, .4, n)), rng.uniform(.03, .062, n), .0042*rng.lognormal(0, .2, n), 3, .05)
    else: L = gr.laminas(rng, p, a, np.abs(rng.normal(.8, .4, n)), np.abs(rng.normal(.5, .5, n)), rng.uniform(.04, .10, n), .0045*rng.lognormal(0, .25, n), 3, None, seco=np.full(n, 1.))
    return L

def raizes(rng, pts, nor, comp, r0=.0016):
    """fios de raiz: tubinhos de 4 lados que caem e se torcem. nor = direcao de saida (n,3)"""
    n = len(pts); S = 7; t = np.linspace(0, 1, S); P = np.empty((n, S, 3)); d = nor + rng.normal(0, .35, (n, 3)); P[:, 0] = pts
    for i in range(1, S): d = d + rng.normal(0, .28, (n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; P[:, i] = P[:, i-1] + d*(comp/(S-1))[:, None]
    r = r0*rng.uniform(.5, 2.2, n)[:, None]*(1 - .85*t[None]); a = np.array([1, 0, 0.])[None, None]; b = np.array([0, 1., 0])[None, None]; c = np.array([0, 0, 1.])[None, None]
    V_ = np.stack([P + a*r[..., None], P + b*r[..., None], P - (a*.6 + c*.6)*r[..., None], P - (b*.6 - c*.6)*r[..., None]], 2).reshape(-1, 3); i = (np.arange(n)[:, None, None]*S*4 + np.arange(S-1)[None, :, None]*4 + np.arange(4)[None, None]).ravel(); j = (np.arange(n)[:, None, None]*S*4 + np.arange(S-1)[None, :, None]*4 + (np.arange(4)[None, None]+1) % 4).ravel()
    return V_, np.stack([i, j, j+4, i+4], 1)

def letreiro(txt, vivo, mats, semente=3, larg_total=LARG_T):
    """devolve [(indice, objeto-bloco, objeto-grama, y inicial, largura, contornos)]. Local: x = v (para a frente, deitada), y = -u, z = para cima"""
    from os.path import join, dirname, abspath; fonte = join(dirname(abspath(__file__)), 'fontes', 'ArchivoCond-Black.ttf'); larg = sum(contornos(fonte, c)[1] for c in txt)*ALTURA/contornos(fonte, 'E')[2]; ex = larg_total/larg; y = larg_total/2; out = []
    for i, ch in enumerate(txt):
        rng = np.random.default_rng(semente*100 + i)
        if ch == ' ': y -= contornos(fonte, ch)[1]*ALTURA/contornos(fonte, 'E')[2]*ex; continue
        m, cs, w = bloco(ch, fonte, ex, rng, vivo); L = lambda V_: np.stack([V_[:, 1], -V_[:, 0], V_[:, 2]], 1); m.V = [L(v) for v in m.V]; o = objeto('letra%02d' % i, m.malha('letra%02d' % i, mats[:2], liso=False)); G = grama_na_face(cs, w, rng, vivo)
        g = objeto('letra_grama%02d' % i, malha('lg%02d' % i, L(G[0]), G[1], mats[2], dict(dados=('POINT', 'FLOAT_COLOR', G[2]))))
        q = np.concatenate(cs); k = rng.integers(0, len(q), int(14*w*ALTURA*6)); cen = np.array([w/2, ALTURA/2]); d = q[k] - cen; d /= np.linalg.norm(d, axis=1)[:, None]; rz = raizes(rng, np.c_[q[k], rng.uniform(-ESP, -.03, len(k))], np.c_[d, np.full(len(k), -.3)], rng.uniform(.04, .16, len(k))); r = objeto('letra_raiz%02d' % i, malha('lr%02d' % i, L(rz[0]), rz[1], mats[3])); out.append((i, (o, g, r), y, w, cs)); y -= w
    return out
