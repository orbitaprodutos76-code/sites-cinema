"""Montagem do rascunho: python monta_voo.py LARG 0,24,44  (ou 0-449/2)  -> cache/fotos_LARG/qNNN.png"""
import os, sys, time; VOO = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('CACHE', os.path.join(VOO, 'cache')); sys.path[:0] = [os.path.dirname(VOO), VOO]
from adapta import *
import movimento_voo as mv, cv2
mp.camera, mp.raio, mp.luz, mp.P0, mp.IMPACTO = mv.camera, mv.raio, mv.luz, mv.P0, 42
import filme as F; from PIL import Image, ImageDraw, ImageFont
def camada(n):
    """a foto ja sai limpa do render"""
    d = {k.split('.', 1)[-1]: v for k, v in pos.le(os.path.join(CACHE, n + '_p00.exr')).items()}; c = d['Combined']; return dict(cor=np.maximum(c[..., :3], 0).astype(np.float32), a=np.clip(c[..., 3:], 0, 1).astype(np.float32), z=d['Denoising Depth.Z'].astype(np.float32), p=np.stack([d['Position.' + e] for e in 'XYZ'], -1).astype(np.float32))
F.camada = camada
PX = 250; Y0, Y1, Z0, Z1 = -.9, 2.9, .3, 3.0                                     # recorte da parede em metros
def _uv(Y, Z): return (Y - Y0)*PX, (Z1 - Z)*PX
def _pessoa(P, esc, borra):
    P = np.array(P); X = -.16 + (P[:, 0] + .16)*esc - .007; m = np.zeros((int((Z1 - Z0)*PX), int((Y1 - Y0)*PX)), np.uint8); u, v = _uv(1.47 - X, mv.PISO + P[:, 1]*esc); cv2.fillPoly(m, [np.round(np.c_[u, v]*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = cv2.copyMakeBorder(m[:int((Z1 - .83)*PX)], 0, m.shape[0] - int((Z1 - .83)*PX), 0, 0, cv2.BORDER_REPLICATE); return cv2.GaussianBlur(m, (0, 0), borra*PX).astype(np.float32)/255
_g = {}
def raio_de_sol(p, a, f):
    """um raio de sol entra na varanda e bate na parede do batente; as pessoas tapam. Devolve quanto multiplicar a luz de cada pixel"""
    # o sol abre antes das pessoas e fecha depois: quem aparece e some em 6 quadros e a sombra
    s1 = 1 - mv.e(50, 72, f); s2 = mv.e(318, 336, f)*(1 - .55*mv.e(388, 420, f)); sol = max(s1, s2)
    if sol <= .002: return 1., 0.
    if not _g:
        import json; J = json.load(open(os.path.join(VOO, 'sombras.json'))); _g.update(pequeno=_pessoa(J['menino'], 1.02/1.22, .007), menino=_pessoa(J['menino'], 1., .007), mae=_pessoa(J['mae'], 1., .010)); h, w = _g['mae'].shape
        r = np.random.default_rng(3); fo = np.zeros((h, w), np.float32)
        for _ in range(150): u, v = _uv(r.normal(.55, .75), 2.42 + r.normal(0, .16)); cv2.ellipse(fo, (int(u), int(v)), (int(r.uniform(9, 20)), int(r.uniform(5, 9))), float(r.uniform(0, 180)), 0, 360, 1., -1)
        Yg, Zg = np.meshgrid(Y0 + np.arange(w)/PX, Z1 - np.arange(h)/PX); area = mv.b.suave(-.85, -.35, Yg)*mv.b.suave(2.58, 2.44, Zg + .10*(Yg - 1)); _g['luz'] = (area*(1 - .85*cv2.GaussianBlur(fo, (0, 0), 6))).astype(np.float32)
    j1 = mv.e(mv.SOMBRA1[0], mv.SOMBRA1[0] + 6, f)*(1 - mv.e(mv.SOMBRA1[1] - 6, mv.SOMBRA1[1], f)); j2 = mv.e(mv.SOMBRA2[0], mv.SOMBRA2[0] + 6, f)*(1 - mv.e(mv.SOMBRA2[1] - 6, mv.SOMBRA2[1], f)); g = _g['pequeno']*j1 if f < 200 else np.maximum(_g['menino'], _g['mae'])*j2
    M = _g['luz']*(1 - g); u, v = _uv(p[..., 1], p[..., 2]); m = cv2.remap(M, u.astype(np.float32), v.astype(np.float32), cv2.INTER_LINEAR, borderValue=0); perto = np.clip((.16 - np.abs(p[..., 0] - 30.))/.03, 0, 1)*(a[..., 0] > .5); return sol, (m*perto)[..., None]
def textos(px, f):
    h, w = px.shape[:2]; k = w/1080; S = 3
    if f < min(v[3] for v in mv.TXT.values()): return px
    for n, (yc, lm, am, ini) in mv.TXT.items():
        t = float(mv.e(ini, ini + mv.DUR, f))
        if t <= 0: continue
        fo = os.path.join(FONTES, 'ArchivoCond-Black.ttf' if n == 'nome' else 'Montserrat-800.ttf' if n == 'telefone' else 'Montserrat-600.ttf'); T = P_[n]; c = next(c for c in range(420, 8, -2) if (lambda b: b[2] - b[0] <= lm and b[3] - b[1] <= am)(ImageFont.truetype(fo, c).getbbox(T))); ft = ImageFont.truetype(fo, max(int(c*k*S), 4)); b = ft.getbbox(T); im = Image.new('L', (w*S, h*S), 0); ImageDraw.Draw(im).text(((w*S - b[2] + b[0])/2 - b[0], (yc + 18*(1 - t))*k*S - (b[3] + b[1])/2), T, font=ft, fill=255); m = np.asarray(im.resize((w, h), Image.LANCZOS), np.float32)/255
        s = cv2.GaussianBlur(m, (0, 0), 14*k); s2 = cv2.GaussianBlur(m, (0, 0), 3*k); px = px*(1 - np.clip(.42*s + .30*s2, 0, .6)*t)[..., None]; px = px*(1 - m[..., None]*t) + np.array([1., .985, .95])*m[..., None]*t
    return px
def quadro(f, larg):
    im, a, ce, c = F.base(f, larg); L = mv.luz(f); r = raio_de_sol(c['p'], a, f)
    if not np.isscalar(r[1]):
        sol, m = r; g = 1.5*larg/360; m = cv2.GaussianBlur(m[..., 0], (0, 0), g)[..., None]                 # a posicao do pixel vem de uma amostra so: alisa a beira
        im = im*(1 + sol*(m*1.0 - .50)) if f < 200 else im*(1 + sol*(m*.68 - .63*np.clip(cv2.GaussianBlur(np.clip((.16 - np.abs(c['p'][..., 0] - 30.))/.03, 0, 1)*(c['p'][..., 1] < 2.0), (0, 0), g), 0, 1)[..., None]))                # no fim o sol da cena ja bate na parede: aqui so escurece onde tem gente
    im = im + ce*(1 - a); varanda = float(max(1 - mv.e(48, 80, f), mv.e(196, 206, f)*(1 - mv.e(240, 262, f)), mv.e(318, 336, f)*(1 - mv.e(382, 402, f)))); expo = .95 - .20*L - (.20 if f < 90 else .10 if f < 280 else .75)*varanda
    tmp = os.path.join(CACHE, 'tmp%d.png' % os.getpid()); F.acaba(im, larg, f, tmp, expo, luz_=L, tela=1.10 + .10*L); px = np.asarray(Image.open(tmp).convert('RGB'), np.float32)/255; os.remove(tmp); return (np.clip(textos(px, f), 0, 1)*255 + .5).astype(np.uint8)
if __name__ == '__main__':
    larg = int(sys.argv[1]); D = os.path.join(CACHE, 'fotos_%d' % larg); os.makedirs(D, exist_ok=True); fs = []; render.CACHE = os.path.join(CACHE, 'tmp_%d' % os.getpid()); os.makedirs(render.CACHE, exist_ok=True); t = time.time()
    for p in sys.argv[2].split(','): p, k = (p.split('/') + ['1'])[:2]; a, b = (p.split('-') + [p])[:2]; fs += list(range(int(a), int(b) + 1, int(k)))
    for f in fs: Image.fromarray(quadro(f, larg)).save(os.path.join(D, 'q%03d.png' % f))
    import shutil; shutil.rmtree(render.CACHE); print('MONTOU %d quadros, %.2fs cada' % (len(fs), (time.time() - t)/len(fs)), flush=True)
