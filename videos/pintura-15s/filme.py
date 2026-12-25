"""Cenas 1 a 3 na montagem: preto e branco fora da onda, nevoa, ceu que gira com a camera, cor. Toda conta em luz linear.
python filme.py 134 LARG saida.jpg"""
import sys, time, cv2, glob; from adapta import *
from PIL import Image
W, H = mp.W, mp.H; _m = {}
NEVOA = dict(cinza=(40., 260., (.60, .64, .68), .50), ouro=(55., 250., (1.10, .80, .48), .58))

def mascara(n):
    """a passada 'cor', media das fotos"""
    arq = sorted(glob.glob(os.path.join(CACHE, n + '_p[0-9][0-9].exr'))); o = 0.
    for a in arq: d = pos.le(a); k = next(k for k in d if k.split('.')[-1] == 'cor' or '.cor.' in k); v = d[k]; o = o + (v if v.ndim == 2 else v[..., 0])/len(arq)
    return np.clip(o, 0, 1)[..., None].astype(np.float32)

def ceu_do_quadro(f, larg):
    """o ceu vem da panoramica pelo rumo de cada pixel. O dourado abre em buracos que crescem do lado do sol"""
    c = mp.camera(f); fr, di, ci = mp.base(c); h = larg*H//W; k = c[6]/mp.SENSOR*h; X, Y = np.meshgrid((np.arange(larg) + .5 - larg/2)/k, (h/2 - np.arange(h) - .5)/k); D = fr + X[..., None]*di + Y[..., None]*ci; D /= np.linalg.norm(D, axis=-1)[..., None]
    if 'ceu' not in _m: _m['ceu'] = [np.load(os.path.join(CACHE, 'ceu_fundo_%s.npy' % l)).astype(np.float32) for l in ('cinza', 'ouro')]
    S, O_ = _m['ceu']; hh, ww = S.shape[:2]; anda = .00006*f; u = ((.5 - np.arctan2(D[..., 1], D[..., 0])/(2*pi) + anda) % 1.)*ww - .5; v = (.5 - np.arcsin(np.clip(D[..., 2], -1, 1))/pi)*hh - .5; g = lambda A: cv2.remap(A, u.astype(np.float32), v.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); L = mp.luz(f); a, b = g(S), g(O_)
    if L <= 0: return a
    if L >= 1: return b
    import morto; zz = np.maximum(D[..., 2], 0) + .13; n = morto.campo(D[..., 0]/zz*1.1 + 3, D[..., 1]/zz*1.1, 1., 8, 7)*.72 + morto.campo(D[..., 0]/zz*.45, D[..., 1]/zz*.45, 1., 4, 2)*.28; s = radians(mp.SOL_LADO); lado = D[..., 0]*cos(s) + D[..., 1]*sin(s); m = np.clip((1.30*L - .12 + .25*L*(1 - L)*lado*4 - (n - .26)/.46)/.46 + .5, 0, 1); m = (m*m*(3 - 2*m))[..., None].astype(np.float32); return a*(1 - m) + b*m

def pb(im): l = im@np.array([.2126, .7152, .0722], np.float32); l = .20*(np.maximum(l, 0)/.20)**.72*1.16 + .012; return l[..., None]*np.array([.96, 1.00, 1.05], np.float32)
def ombro(im):
    """segura o claro sem mudar a cor. Quanto mais viva a cor, mais segura: no sol, o amarelo continua amarelo em vez de estourar para pessego"""
    m = im.max(-1, keepdims=True); v = np.clip((m - im.min(-1, keepdims=True))/np.maximum(m, 1e-5), 0, 1)**4; f = lambda a, b: np.where(m > a, a + (m - a)/(1 + np.maximum(m - a, 0)/b), m); return im*(f(.80, .60)*(1 - v) + f(.42, .22)*v)/np.maximum(m, 1e-5)
def amarelo(im, L):
    """o sol da tarde puxa o amarelo da tinta para o laranja: devolve o tom, so nas cores vivas"""
    m = im.max(-1, keepdims=True); v = np.clip((m - im.min(-1, keepdims=True))/np.maximum(m, 1e-5), 0, 1)**4; return im*(1 + v*L*np.array([-.10, .11, 0], np.float32))
def nevoa(im, a, z, L):
    o = 0.
    for k, w in (('cinza', 1 - L), ('ouro', L)):
        if w: i, e, c, fo = NEVOA[k]; q = ((1 - np.exp(-np.clip(z - i, 0, 4000)/e))*fo)[..., None]; o = o + w*(im*(1 - q) + np.array(c, np.float32)*q*a)
    return o
def dist(c):
    """distancia so do que existe no pixel: folha fina contra o ceu nao vira nevoa clara"""
    z, a = c['z'], c['a'][..., 0]; z = z/np.maximum(a, .25); return np.where(z > 3000, 300., z)

def base(f, larg):
    n = 'rua_q%d_%d' % (f, larg); c = camada(n); C = mascara(n)/np.maximum(c['a'], .02); C = np.clip(C, 0, 1); C = 1 - (1 - C)**2 if f < 100 else C; L = mp.luz(f); im = c['cor']; im = pb(im)*(1 - C) + amarelo(ombro(im), L)*C; ce = ceu_do_quadro(f, larg); im = nevoa(im, c['a'], dist(c), L); return im, c['a'], ce, c

def acaba(im, larg, f, saida, expo, sat=1.0, tela=1.10, vin=.24, luz_=0.):
    k = larg/W; im = pos.lente(pos.brilho(im.astype(np.float32), limiar=3.2, forca=.10, esc=k), vin=vin, crom=.0004); im = pos.satura(im, sat)*np.array([.985 + .02*luz_, 1., 1.03 - .04*luz_], np.float32); px = render.revela(im, expo); px = np.minimum(pos.satura(px, tela), 1); px = pos.grao(px, .0105, semente=int(f)*7 + 1); Image.fromarray((px*255 + .5).astype(np.uint8)).save(saida, quality=94, subsampling=0); print('SALVO', saida, flush=True); return px

def amplia(im, larg):
    """aumenta com o claro comprimido, para o Lanczos nao deixar anel em volta do branco"""
    if im.shape[1] == larg: return im
    q = im/(1 + im); q = cv2.resize(q, (larg, larg*H//W), interpolation=cv2.INTER_LANCZOS4); q = np.clip(q, 0, .98); q = q[..., None] if q.ndim == 2 else q; return q/(1 - q)
def quadro(f, larg, saida, menor=None):
    m = menor or larg; im, a, ce, _ = base(f, m); L = mp.luz(f)
    if m != larg: im, ce = amplia(im, larg), ceu_do_quadro(f, larg); a = np.clip(cv2.resize(a, (larg, larg*H//W), interpolation=cv2.INTER_CUBIC), 0, 1)[..., None]
    im = im + ce*(1 - a); return acaba(im, larg, f, saida, .95 - .20*L, luz_=L, tela=1.10 + .10*L)

if __name__ == '__main__': t = time.time(); quadro(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]); print('MONTAGEM %.1fs' % (time.time() - t))
