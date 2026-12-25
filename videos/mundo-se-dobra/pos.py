"""Acabamento: junta passadas, tira ruido, aplica lente, cor e grao. O resto e fotografia."""
import numpy as np, OpenEXR, os, glob

def le(cam):
    with OpenEXR.File(cam, separate_channels=False) as f:
        out = {}
        for p in f.parts:                                       # o Blender grava um passe por parte
            for k, c in p.channels.items(): out[k] = np.array(c.pixels, np.float32)
        return out

def media(arqs):
    ac, n = None, 0
    for a in arqs:
        d = le(a)
        ac = {k: v.copy() for k, v in d.items()} if ac is None else {k: ac[k] + d[k] for k in ac}; n += 1
    return {k: v/n for k, v in ac.items()}

def borra(a, s):
    """desfoque gaussiano separavel, em numpy, para brilho de lente (s em pixels)"""
    if s < .3: return a
    r = int(s*3); k = np.exp(-.5*(np.arange(-r, r+1)/s)**2); k = (k/k.sum()).astype(np.float32); n = a.shape
    def eixo(a, e):
        L = a.shape[e] + 2*r; fk = np.fft.rfft(k, L); f = np.fft.rfft(np.pad(a, [(r, r) if i == e else (0, 0) for i in range(3)], 'edge'), axis=e); sh = [1, 1, 1]; sh[e] = -1
        o = np.roll(np.fft.irfft(f*fk.reshape(sh), L, axis=e), -r, axis=e); return np.take(o, range(r, r + n[e]), axis=e)
    return eixo(eixo(a, 0), 1).astype(np.float32)

def brilho(im, limiar=3.0, forca=.10, esc=1.0):
    """so o que estoura brilha: sol, janela, agua"""
    l = im.max(-1, keepdims=True); q = im*np.clip((l - limiar)/np.maximum(l, 1e-6), 0, 1); q = np.minimum(q, 30.); return im + forca*(.55*borra(q, 5*esc) + .30*borra(q, 18*esc) + .15*borra(q, 60*esc))

def sol_na_lente(im, x, y, forca=1., cor=(1., .60, .27)):
    """clarao do sol dentro da lente: so existe se o disco estiver a vista, e lava o contraste em volta dele"""
    h, w = im.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); cx, cy = x*w, y*h; r = np.hypot(X - cx, Y - cy)/w; vis = float(np.clip((im.max(-1)[r < .012] > 6).mean()*1.6, 0, 1)); g = 2.6*np.exp(-r/.022) + .62*np.exp(-r/.09) + .10*np.exp(-r/.30); print('SOL visivel %.2f' % vis); return im + forca*vis*g[..., None]*np.array(cor, np.float32)

def lente(im, k=-.018, vin=.30, crom=.0006):
    h, w = im.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); R_ = np.hypot(w, h)/2; dx, dy = (x - (w-1)/2)/R_, (y - (h-1)/2)/R_; r2 = dx*dx + dy*dy; out = np.empty_like(im[..., :3])
    for c, e in enumerate((1 + crom, 1., 1 - crom)):
        s = (1 + k*r2 - k*.0)*e/(1 + max(0, k) + crom); out[..., c] = amostra(im[..., c], dx*s*R_ + (w-1)/2, dy*s*R_ + (h-1)/2)
    return out*(1 - vin*r2**1.3)[..., None]

def amostra(a, x, y):
    h, w = a.shape; x = np.clip(x, 0, w - 1.001); y = np.clip(y, 0, h - 1.001); i, j = x.astype(int), y.astype(int); u, v = x - i, y - j
    return a[j, i]*(1-u)*(1-v) + a[j, i+1]*u*(1-v) + a[j+1, i]*(1-u)*v + a[j+1, i+1]*u*v

def grao(px, forca=.018, semente=1):
    """px 0..1 ja com cor. Grao de filme: mais forte no meio-tom, levemente macio"""
    g = np.random.default_rng(semente).normal(0, 1, (*px.shape[:2], 1)).astype(np.float32); c = np.random.default_rng(semente + 1).normal(0, 1, px.shape).astype(np.float32); g = borra(g, .6)*1.7*.85 + borra(c, .6)*1.7*.35
    l = px.mean(-1, keepdims=True); return np.clip(px + g*forca*(.35 + 2.6*l*(1 - l)), 0, 1)

def satura(im, k):
    l = im @ np.array([.2126, .7152, .0722], np.float32); return np.maximum(l[..., None] + (im - l[..., None])*k, 0)
