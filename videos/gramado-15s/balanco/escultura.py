"""Esculpir por conta: volumes simples presos a ossos, fundidos com dobra macia, e a pele tirada do resultado. So numpy."""
import numpy as np
from math import cos, sin, radians

def Rx(a): a = radians(a); return np.array([[1, 0, 0], [0, cos(a), -sin(a)], [0, sin(a), cos(a)]])
def Ry(a): a = radians(a); return np.array([[cos(a), 0, sin(a)], [0, 1, 0], [-sin(a), 0, cos(a)]])
def Rz(a): a = radians(a); return np.array([[cos(a), -sin(a), 0], [sin(a), cos(a), 0], [0, 0, 1]])
def giro(inc=0, rumo=0, tombo=0): return Rz(rumo) @ Ry(-inc) @ Rx(tombo)                        # inc + = frente para cima; em perna pendurada, + = para a frente

# ---------------------------------------------------------------- volumes. Tudo medido no corpo em repouso; o osso leva para a pose
def cone(osso, a, b, ra, rb, k=.02, lado=1., **q): return dict(t='cone', o=osso, a=np.array(a, float), b=np.array(b, float), ra=ra, rb=rb, k=k, l=lado, **q)
def ovo(osso, c, r, inc=0., rumo=0., tombo=0., k=.02, **q): return dict(t='ovo', o=osso, a=np.array(c, float), r=np.array(r, float), R=giro(inc, rumo, tombo), k=k, **q)
def espelha(p):
    """o mesmo volume do outro lado"""
    q = dict(p); S = np.array([1, -1, 1.]); q['o'] = p['o'].replace('_E', '_D'); q['a'] = p['a']*S
    if 'b' in p: q['b'] = p['b']*S
    if 'R' in p: M = np.diag(S); q['R'] = M @ p['R'] @ M
    if p.get('fluxo') is not None: q['fluxo'] = np.asarray(p['fluxo'], float)*S
    return q

def dist(p, X):
    """distancia ate a casca, X ja nas medidas de repouso"""
    if p['t'] == 'ovo':
        u = (X - p['a']) @ p['R']; r = p['r']; k0 = np.sqrt(((u/r)**2).sum(-1)); k1 = np.sqrt(((u/r**2)**2).sum(-1)); return k0*(k0 - 1)/np.maximum(k1, 1e-6)
    s = np.array([1, 1/p['l'], 1]); a, b = p['a']*s, p['b']*s; Y = X*s; ab = b - a; L2 = ab @ ab; t = np.clip(((Y - a) @ ab)/L2, 0, 1); v = Y - a - t[..., None]*ab; n = np.maximum(np.sqrt((v*v).sum(-1)), 1e-6)
    return (n - (p['ra'] + (p['rb'] - p['ra'])*t))/np.maximum(np.sqrt((((v/n[..., None])*s)**2).sum(-1)), 1e-6)*1.

def caixa(p, M):
    pts = np.stack([p['a'], p.get('b', p['a'])]); r = max(p['ra'], p['rb'])*max(1, p['l']) if p['t'] == 'cone' else p['r'].max(); W = pts @ M[0].T + M[1]; return W.min(0) - r, W.max(0) + r

def funde(D, d, k): h = np.clip(.5 + .5*(D - d)/k, 0, 1); return D + (d - D)*h - k*h*(1 - h)
def cava(D, d, k): h = np.clip(.5 - .5*(D + d)/k, 0, 1); return D + (-d - D)*h + k*h*(1 - h)

def valor(X, prims, M, cavas=()):
    """distancia em pontos soltos (n,3) do mundo do cachorro"""
    D = np.full(len(X), 1., np.float64)
    for p in prims: R, t = M[p['o']]; D = funde(D, dist(p, (X - t) @ R), p['k'])
    for f in cavas: D = f(X, D)
    return D

def grade(lo, hi, passo, prims, M, cavas=()):
    lo = np.asarray(lo, float); n = np.ceil((np.asarray(hi, float) - lo)/passo).astype(int) + 1; ax = [lo[i] + passo*np.arange(n[i]) for i in range(3)]; D = np.full(n, 1., np.float32)
    for p in prims:
        a, b = caixa(p, M[p['o']]); m = p['k']*1.2 + .02; i0 = np.clip(np.floor((a - m - lo)/passo).astype(int), 0, n); i1 = np.clip(np.ceil((b + m - lo)/passo).astype(int) + 1, 0, n)
        if (i1 <= i0).any(): continue
        s = tuple(slice(u, v) for u, v in zip(i0, i1)); X = np.stack(np.meshgrid(*[ax[i][s[i]] for i in range(3)], indexing='ij'), -1); R, t = M[p['o']]; D[s] = funde(D[s], dist(p, (X - t) @ R), p['k'])
    if cavas:
        q = np.argwhere(np.abs(D) < .03); X = lo + q*passo; d = D[tuple(q.T)].astype(float)
        for f in cavas: d = f(X, d)
        D[tuple(q.T)] = d
    return lo, passo, D

def pele(lo, passo, D):
    """malha pela rede de superficie: um ponto por celula cruzada, um quadrado por aresta cruzada"""
    I = D < 0; nx, ny, nz = D.shape; c = sum(I[i:nx-1+i, j:ny-1+j, k:nz-1+k].astype(np.int8) for i in (0, 1) for j in (0, 1) for k in (0, 1)); q = np.argwhere((c > 0) & (c < 8)); idx = np.full((nx-1, ny-1, nz-1), -1, np.int64); idx[tuple(q.T)] = np.arange(len(q))
    C = np.array([(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]); v = np.stack([D[tuple((q + o).T)] for o in C], 1); S, N = np.zeros((len(q), 3)), np.zeros(len(q))
    for a in range(8):
        for b in range(a + 1, 8):
            if np.abs(C[a] - C[b]).sum() != 1: continue
            x = (v[:, a] < 0) != (v[:, b] < 0); t = np.where(x, v[:, a]/np.where(x, v[:, a] - v[:, b], 1), 0); S += x[:, None]*(C[a] + t[:, None]*(C[b] - C[a])); N += x
    V = lo + (q + S/N[:, None])*passo; F = []
    for e in range(3):
        u, w = [(1, 2), (2, 0), (0, 1)][e]; sl0 = [slice(1, -1)]*3; sl0[e] = slice(0, -1); sl1 = list(sl0); sl1[e] = slice(1, None); A, B = I[tuple(sl0)], I[tuple(sl1)]; r = np.argwhere(A != B); de = A[tuple(r.T)]; r = r + 1; r[:, e] -= 1; f = []
        for du, dw in ((-1, -1), (0, -1), (0, 0), (-1, 0)): o = r.copy(); o[:, u] += du; o[:, w] += dw; f.append(idx[tuple(o.T)])
        f = np.stack(f, 1); f[~de] = f[~de][:, ::-1]; F.append(f)
    return V, np.concatenate(F)

def normal(X, fn, e=.0012):
    g = np.stack([fn(X + np.eye(3)[i]*e) - fn(X - np.eye(3)[i]*e) for i in range(3)], 1); return g/np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-9)
