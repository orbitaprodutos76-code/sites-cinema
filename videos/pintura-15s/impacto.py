"""Quadros 70 a 82: a gota bate na telha e abre uma coroa baixa. Forma pronta, sem simulacao. Cresce, cai e vira a beira amarela da onda."""
from adapta import *
import grama as gr
N_ = np.array([-.76, 0, 1.])/np.hypot(.76, 1.); X_ = np.array([1., 0, .76])/np.hypot(.76, 1.); Y_ = np.array([0, 1., 0]); BASE = np.stack([X_, Y_, N_], 1)      # plano do telhado da frente
T = [0, 1, 2, 3, 4, 6, 8, 11]; RAIO = [.0085, .0125, .0185, .0245, .0300, .0390, .0460, .0540]; ALTO = [.0030, .0085, .0135, .0150, .0130, .0070, .0025, .0]
_v = {}
def chao(X, Y):
    """altura da telha de verdade embaixo de cada ponto (medida para fora do telhado, a partir do ponto da batida)"""
    if 'arv' not in _v:
        from mathutils.bvhtree import BVHTree
        o = bpy.data.objects['casa']; me = o.data; n = len(me.vertices); co = np.empty(n*3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3) + np.array(o.location, np.float32); perto = np.linalg.norm(co - mp.P0, axis=1) < .9; F = [tuple(p.vertices) for p in me.polygons if any(perto[v] for v in p.vertices)]; u = sorted({v for f in F for v in f}); ix = {v: i for i, v in enumerate(u)}; _v['arv'] = BVHTree.FromPolygons([tuple(map(float, co[v])) for v in u], [tuple(ix[v] for v in f) for f in F])
    P = mp.P0 + X.ravel()[:, None]*X_ + Y.ravel()[:, None]*Y_ + N_*.25; o = np.zeros(len(P))
    for i, p in enumerate(P): h = _v['arv'].ray_cast(tuple(p), tuple(-N_), .5); o[i] = .25 - h[3] if h[0] is not None else 0.
    return o.reshape(X.shape)

def dedos(th, n, semente):
    """pontas da coroa: cada uma com lugar, largura e altura proprios. Nada de serrinha"""
    q = np.random.default_rng(semente); c = (np.arange(n) + q.uniform(-.36, .36, n))*2*pi/n; l = q.uniform(.05, .14, n); h = q.uniform(.25, 1.3, n); d = (th[:, None] - c + pi) % (2*pi) - pi; o = (h*np.exp(-(np.abs(d)/l)**1.5)).max(1); k = np.exp(-.5*(np.arange(-6, 7)/2.2)**2); return np.convolve(np.r_[o[-6:], o, o[:6]], k/k.sum(), 'valid')

def coroa(t):
    """parede fina que sobe, abre em 14 pontas e cai. Espessura e altura em metros"""
    r0, h0 = float(np.interp(t, T, RAIO)), float(np.interp(t, T, ALTO)); m, n = 288, 20; th = np.arange(m)*2*pi/m; lob = dedos(th, 15, 5); torto = 1 + .05*np.sin(th*2 + 1) + .03*np.sin(th*5); u = np.linspace(0, 1, n)[:, None]; f = min(1., t/3.)
    ext = lambda e: np.stack([(r0*torto*(.80 + .20*u**.7) + e*(1 - .5*u) + np.sign(e)*.0006*np.exp(-((u - .95)/.10)**2) + .0060*u**2*lob*f)*c for c in (np.cos(th), np.sin(th))] + [h0*u*(.55 + .75*lob*u) + e*.0], -1); P = np.concatenate([ext(.0013), ext(-.0011)[::-1]]); k = len(P); i = np.arange(k - 1)[:, None]*m; j = np.arange(m)[None]; j2 = (j + 1) % m; F = np.stack([i+j, i+j2, i+m+j2, i+m+j], -1).reshape(-1, 4); return P.reshape(-1, 3), F
def poca(t):
    """disco de tinta grossa dentro da coroa: beira redonda, meio afundado"""
    r0 = float(np.interp(t, T, RAIO))*1.02; m, n = 224, 26; th = np.arange(m)*2*pi/m; rng = np.random.default_rng(9); s = np.linspace(0, 1, n)[:, None]; bor = 1 + .05*np.sin(th*2 + 1) + .03*np.sin(th*5) + .035*np.sin(th*9 + 2)*min(1, t/5); e = float(np.interp(t, [0, 1, 2, 4, 7, 12], [.0105, .0050, .0024, .0019, .0014, .0007])); ex = float(np.interp(t, [0, 1, 3], [2., 3., 6.])); z = e*np.sqrt(np.clip(1 - s**ex, 0, 1))*(1 - min(t, 3)*.15*(1 - s**2)); X, Y = r0*s*bor*np.cos(th), r0*s*bor*np.sin(th); P = np.stack([X, Y, np.repeat(z, m, 1) + chao(X, Y) + .0002], -1); i = np.arange(n - 1)[:, None]*m; j = np.arange(m)[None]; return P.reshape(-1, 3), np.stack([i+j, i+m+j, i+m+(j+1) % m, i+(j+1) % m], -1).reshape(-1, 4)
def goticulas(t):
    """26 goticulas: sobem do anel, abrem e caem. Tempo esticado, como a camera lenta da queda"""
    v = 26; rng = np.random.default_rng(8); an = np.arange(v)*2*pi/v + rng.normal(0, .12, v); vr, vz = rng.uniform(.30, .95, v), rng.uniform(.35, 1.10, v); s = t/52.; E, Fe = gr.esfera(3); m = Monte()
    for a, x, y, e in zip(an, vr, vz, rng.lognormal(np.log(.0014), .45, v).clip(.0006, .0030)):
        z = .004 + y*s - 4.9*s*s
        if z > .0005: m.poe(E*e*[1, 1, 1.18] + [(.010 + x*s)*cos(a), (.010 + x*s)*sin(a), z], Fe)
    return m
def tinta_poca():
    """a mesma tinta, ja encostada na telha: menos espelho que a gota no ar, para nao virar um olho claro no meio da mancha"""
    import onda as O
    if 'tinta_poca' in bpy.data.materials: return bpy.data.materials['tinta_poca']
    m, t = material('tinta_poca'); g = ruido(t, no(t, 'ShaderNodeNewGeometry'), 60., 3, .5); fecha(t, principled(t, Base_Color=mist(t, g, tuple(TINTA*1.02), tuple(TINTA*[.80, .72, .6])), Roughness=.24, Specular_IOR_Level=.35, Normal=relevo(t, g, .15, .0010))); O.grava(t, 1.); return m
def poe(f, mat):
    """tira o do quadro anterior e poe o deste. Entre 70 e 81"""
    for o in [o for o in bpy.data.objects if o.name.startswith('batida')]: me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
    if not mp.IMPACTO <= f <= mp.IMPACTO + 11: return
    from mathutils import Matrix
    t = f - mp.IMPACTO; m = goticulas(t)
    if t < 9: C, F = coroa(t); C[:, 2] += chao(C[:, 0], C[:, 1]); m.poe(C, F)
    if t < 6: m.poe(*poca(t), 1)                                           # do 76 em diante a mancha da telha ja cobre tudo
    if t > 0 and not m.V: return
    o = objeto('batida', m.malha('batida', [mat, tinta_poca()])); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; M = np.eye(4); M[:3, :3] = BASE; M[:3, 3] = mp.P0; o.matrix_world = Matrix(M.tolist())
