"""Junta um quadro da camera nova: seco e verde misturados por touceira, ceu, nevoa, po, texto do fim. Conta em luz linear; cor e grao so no fim.
python junta_grua.py 360 0-449 [nome]     salva cache/fotos_360/q000.png ..."""
import sys, time; from adapta_grua import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter
EXPO = MT.EXPO; LON, LAT = 34., (-4., 48.)
ruim = lambda a: np.nan_to_num(a, nan=0, posinf=0, neginf=0)

def le(q, f, larg, suf=''):
    d = pos.le(os.path.join(CACHE, 'g%s_%03d_%d%s_p00.exr' % (q, f, larg, suf))); d = {k.split('.', 1)[-1]: v for k, v in d.items()}; c = ruim(d['Combined']); no_ = ruim(d.get('Noisy Image', d['Combined'])); p = np.stack([d['Position.' + e] for e in 'XYZ'], -1) if 'Position.X' in d else d['Position']; m = next(v for k, v in d.items() if 'Index' in k); m = np.rint(m.reshape(m.shape[:2] + (-1,))[..., 0]).astype(np.uint8)
    a = np.clip(c[..., 3], 0, 1); no_ = c if f < 60 else no_
    cru = .45 if f >= g.CORTA[0] else .14; cor = c[..., :3]*(1 - cru) + np.minimum(no_[..., :3], c[..., :3]*2.5 + .1)*cru
    return dict(cor=np.maximum(cor, 0), a=a[..., None], p=p[..., :3].astype(np.float32), m=m)

def nevoa(C, c, L, f=999):
    """nevoa pela distancia. A distancia vem de uma amostra so por pixel: onde a lente desfoca, alisa antes de usar"""
    d = np.linalg.norm(C['p'] - np.array(c[:3], np.float32), axis=-1); d = np.where(C['m'] > 0, d, 0); d = d if C['a'].min() > .999 else np.where(d > 0, d, cv2.dilate(d.astype(np.float32), np.ones((5, 5)))); im = C['cor']; k = im.shape[1]/360; s = (.6 + 6.5*(1 - float(g.e(30, 52, f))))*k
    for l, w in (('cinza', 1 - L), ('ouro', L)):
        if w > 0: i, e, cor, fo = MT.NEVOA[l]; n = cv2.GaussianBlur(((1 - np.exp(-np.clip(d - i, 0, 4000)/e))*fo*w).astype(np.float32), (0, 0), s)[..., None]; im = im*(1 - n) + np.array(cor, np.float32)*n*C['a']
    return im

# ---------------------------------------------------------------- ceu
_ceu = {}
def raio(c, h, w): fr, di, ci = g.base(c); foc = c[6]/g.SENSOR*h; U, V_ = np.meshgrid((np.arange(w) + .5 - w/2)/foc, (h/2 - np.arange(h) - .5)/foc); D = fr + U[..., None]*di + V_[..., None]*ci; return D/np.linalg.norm(D, axis=-1)[..., None]
def ceu_do_quadro(f, c, h, w):
    """os dois ceus andam devagar com o vento. O azul abre por buracos, da esquerda para a direita, junto com o cortador"""
    if not _ceu: [_ceu.update({l: np.load(os.path.join(CACHE, 'ceu_%s.npy' % l))}) for l in ('cinza', 'azul')]
    D = raio(c, h, w); lon = np.degrees(np.arctan2(-D[..., 1], D[..., 0])); lat = np.degrees(np.arcsin(D[..., 2])); H, W = _ceu['cinza'].shape[:2]; X = ((lon + .010*g.tau(f) - 2 + LON)/(2*LON)*W - .5).astype(np.float32); Y = ((LAT[1] - lat)/(LAT[1] - LAT[0])*H - .5).astype(np.float32); k = max(1., 2*LON/W and (np.degrees(1/(c[6]/g.SENSOR*h)))/(2*LON/W)); G, O = [cv2.remap(cv2.GaussianBlur(_ceu[l], (0, 0), .45*k) if k > 1.3 else _ceu[l], X, Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for l in ('cinza', 'azul')]
    L = g.ceu(f)
    if L <= 0: return G
    if L >= 1: return O
    zz = np.maximum(D[..., 2], 0) + .13; px, py = D[..., 0]/zz, D[..., 1]/zz; n = morto.campo(px*1.25 + 3., py*1.25, 1., 8, 6)*.72 + morto.campo(px*.5, py*.5, 1., 4, 2)*.28; lado = np.clip((lon + 21)/42, 0, 1); lim = 1.75*L - .20 - .62*lado*(1 - L); m = np.clip((lim - (n - .26)/.46*.75)/.34 + .3, 0, 1); m = (m*m*(3 - 2*m))[..., None].astype(np.float32); return (G*(1 - m) + O*m + (4*m*(1 - m))**2*np.array([.17, .15, .12], np.float32)*L).astype(np.float32)

# ---------------------------------------------------------------- virada
_t = None
def copa(p, perto):
    """quadro em que cada tufo de folha aparece nas arvores: de dentro para fora"""
    global _t
    import quintal as Q
    if _t is None: _t = MT._troncos_longe()
    r = np.zeros(len(p)); r[perto] = MT._do_tronco(p[perto], [t[:4] for t in Q.PERTO + Q.FORA]); r[~perto] = MT._do_tronco(p[~perto], _t); cel = np.where(perto, .5, 1.05); n = MT.moita(p[:, 1] + p[:, 0]*.7, p[:, 2], .5, 3); return 246 + np.where(perto, 30*np.clip(r, 0, 1.7)/1.7, 26*np.clip(r, 0, 1.15)) - .5*np.clip(p[:, 1], -15, 15) + 3*n
def mascara(f, A, B, c):
    """0 seco, 1 verde. No chao manda a hora em que a onda do cortador chega na touceira; casa e cortador acendem com o sol"""
    a, b, pa, pb = A['m'], B['m'], A['p'], B['p']; chao = (a == 1) & ((b == 1) | (b == 0) | (b == 3)); x, y = pa[..., 0], pa[..., 1]; d = np.hypot(x - c[0], y - c[1]); r = np.where(d < 11, MT.moita(x, y)*.7 + MT.moita(x, y, .025, 3)*.3, MT.moita(x, y, .34, 5)); r = np.where(d > 34, np.clip((morto.campo(x*.5, y, 2.6, 41, 2) - .5)*3, -1, 1), r); on = 2.2*(morto.campo(x, y, 1.3, 32, 2) - .5)*3
    alto = np.clip(pa[..., 2] - .04, 0, .5); T = np.minimum(g.hora_verde(x, y), 280) + on + 9*alto; m = g.e(-3, 5, f - T - 2.5*r); L = float(g.e(242, 270, f)); luz = np.clip(g.e(242, 272, f + .35*np.clip(pb[..., 1], -14, 14)), 0, 1); M = np.where(chao, m, np.where((b == 7), 1., luz)); cant = b == 3; M = np.where(cant, g.e(-3, 7, f - 262 - 8*np.clip(pb[..., 2], 0, 2) - 3*MT.moita(pb[..., 0], pb[..., 1], .3, 7)), M); M = np.where((a == 1) & (b == 7), 1., M)
    pt = ((a == 4) | (b == 4)); lo = ((a == 5) | (b == 5)) & ~pt; arv = pt | lo
    if arv.any(): q = np.where((b == 4) [..., None] | (b == 5)[..., None], pb, pa)[arv].astype(np.float64); M[arv] = np.clip((f - copa(q, pt[arv]))/3. + .5, 0, 1)
    M = np.where((a == 0) & (b == 0), luz.mean(), M); maq = (a == 9) | (b == 9); M = np.where(maq, float(g.e(241, 256, f)), M); viva = np.where(chao, np.clip(m*(1 - m)*4, 0, 1), 0.); som = np.where(chao & (m < .5), np.exp(-np.clip(T - f, 0, 40)/1.6)*np.clip(1.4 - d/14, 0, 1)*.45, 0.)
    voa = (a == 8) | (b == 8); k = M.shape[1]/360; w = cv2.dilate(voa.astype(np.uint8), np.ones((3, 3))) == 0      # o que voa segue o fundo em volta: escolher por pixel deixava a apara desfocada pontilhada
    if not w.all(): w = w.astype(np.float32); bl = lambda q: cv2.GaussianBlur(q.astype(np.float32), (0, 0), 3.5*k) + 1e-4*cv2.GaussianBlur(q.astype(np.float32), (0, 0), 25*k); M = np.where(w > 0, M, bl(M*w)/np.maximum(bl(w), 1e-6))
    M = cv2.GaussianBlur(M.astype(np.float32), (0, 0), .55*M.shape[1]/360); return M, cv2.GaussianBlur(viva.astype(np.float32), (0, 0), .8), cv2.GaussianBlur(som.astype(np.float32), (0, 0), .8)

# ---------------------------------------------------------------- po do cortador, em 3D e em tau
def poeira(f, c, im, L):
    if not 150 <= f <= 360: return im
    h, w = im.shape[:2]; k = w/1080; rng = np.random.default_rng(6); T0, T1 = g.tau(152), g.tau(268); n = 330; t0 = np.linspace(T0, T1, n) + rng.uniform(-1, 1, n); u = (g.tau(f) - t0)/34.; x = g.TX - .35 + rng.normal(0, .35, n); y0 = 4.65 - g.V*(t0 - g._t0) + rng.uniform(.6, 1.5, n); z = .14 + rng.uniform(.25, 1.0, n)*np.clip(u, 0, 1)**.7; r = (.18 + .75*np.clip(u, 0, 1)**.8)*rng.uniform(.7, 1.3, n); x = x - .9*np.clip(u, 0, 1)*rng.uniform(.3, 1.3, n); y = y0 - .9*np.clip(u, 0, 1); A = np.zeros((h, w), np.float32); T = morto.campo(*np.meshgrid(np.arange(w)/(105*k) + g.tau(f)*.03, np.arange(h)/(84*k) + g.tau(f)*.05), 1., 21, 4)
    for i in np.nonzero((u > 0) & (u < 1))[0]:
        X, Y, d = g.projeta((x[i], y[i], z[i]), c)
        if d < .5: continue
        R = r[i]*c[6]/g.SENSOR*h/float(d); X, Y = float(X)*k, float(Y)*k; x0, x1, y0_, y1 = [int(np.clip(v, 0, q)) for v, q in ((X - 2.6*R, w), (X + 2.6*R, w), (Y - 2.2*R, h), (Y + 2.2*R, h))]
        if x1 <= x0 or y1 <= y0_: continue
        yy, xx = np.mgrid[y0_:y1, x0:x1]; A[y0_:y1, x0:x1] += .050*np.sin(np.pi*u[i]**.55)*np.exp(-.5*(((xx - X)/R)**2 + ((yy - Y)/(R*.72))**2))
    A = ((1 - np.exp(-A))*np.clip((T - .12)/.60, .3, 1.05)*(.40 - .27*L))[..., None]; cor = np.array((.285, .245, .195), np.float32)*(1 - L) + np.array((.86, .66, .42), np.float32)*L; return im*(1 - A) + cor*A

# ---------------------------------------------------------------- fim: telefone embaixo do nome, logo se houver, aviso pequeno
def textos(f, pr):
    a, b = g.FONE['sobe']; t = float(g.e(a, b, f))
    if t <= 0: return None
    def poe(px):
        h, w = px.shape[:2]; k = w/1080; S = 3; cam = Image.new('L', (w*S, h*S), 0); d = ImageDraw.Draw(cam)
        def linha(txt, peso, corpo, topo, esp=0.):
            F = lambda c: ImageFont.truetype(os.path.join(VELHO, 'fontes', 'Montserrat-%d.ttf' % peso), c*k*S); f_ = F(corpo); larg = lambda q, c: sum(q.getlength(x) + esp*c/corpo*k*S for x in txt) - esp*k*S; lim = w*S*(1 - 2*g.MARGEM - .02)
            if larg(f_, corpo) > lim: corpo = corpo*lim/larg(f_, corpo); f_ = F(corpo)      # nunca encosta na borda: diminui
            x = (w*S - larg(f_, corpo))/2
            for ch in txt: d.text((x, (topo + 26*(1 - t))*k*S), ch, font=f_, fill=255, anchor='ls'); x += f_.getlength(ch) + esp*k*S
        y = g.FONE['y']; linha(pr['telefone'], 800, 104, y + 36, 1.); linha(pr['aviso'], 600, 32, 1716, .6); q = cam.resize((w, h), Image.LANCZOS); a_ = np.asarray(q, np.float32)[..., None]/255; so = np.asarray(q.filter(ImageFilter.GaussianBlur(16*k)), np.float32)[..., None]/255; s2 = np.asarray(q.filter(ImageFilter.GaussianBlur(5*k)), np.float32)[..., None]/255; px = px*(1 - t*np.clip(so*.85 + s2*.5, 0, .72)); px = px*(1 - a_*t) + np.array([1., .985, .955], np.float32)*a_*t
        if pr.get('logo'): lo = Image.open(pr['logo']).convert('RGBA'); e = min(110*k/lo.height, 700*k/lo.width); lo = np.asarray(lo.resize((int(lo.width*e), int(lo.height*e)), Image.LANCZOS), np.float32)/255; y0, x0 = int(1395*k) - lo.shape[0], (w - lo.shape[1])//2; z = lo[..., 3:]*t; px[y0:y0+lo.shape[0], x0:x0+lo.shape[1]] = px[y0:y0+lo.shape[0], x0:x0+lo.shape[1]]*(1 - z) + lo[..., :3]*z
        return px
    return poe

_fim = {}
def quadro(f, larg, saida, pr=P_, suf=''):
    c = g.camera(f); q = min(f, g.PAROU); tem = f < 290, f >= 240; L = float(g.e(242, 272, f)); A = le('A', q, larg) if tem[0] else None
    if f > g.PAROU and 'im' in _fim: im, B = _fim['im'], _fim['B']; M = None
    else:
        B = le('B', q, larg, suf if q >= g.CORTA[0] else '') if tem[1] else None; h, w = (A or B)['cor'].shape[:2]
        if A is not None and B is not None: M, viva, som = mascara(f, A, B, c); m = M[..., None]; ia, ib = nevoa(A, c, L, f), nevoa(B, c, L, f); im = ia*(1 - som[..., None])*(1 - m) + ib*(1 + .22*viva[..., None])*m; a = A['a']*(1 - m) + B['a']*m
        else: C_ = A or B; im, a = nevoa(C_, c, L, f), C_['a']
        im = im + ceu_do_quadro(q, c, h, w)*(1 - a) if (a < .999).any() else im; im = poeira(f, c, im, L)
        if f == g.PAROU: _fim.update(im=im, B=B)
    if f > g.PAROU: im = vento(f, im, B, c)
    im = clarao(f, im)
    so_ceu = cv2.GaussianBlur(((A or B)['m'] == 0).astype(np.float32), (0, 0), 1.)[..., None]; MT.termina(np.maximum(im, 0).astype(np.float32), larg, f, saida, ceu_=so_ceu*1.6, vin=.24, cor=MT.frio_quente(L), expo=EXPO + .25*(1 - L) + .38*float(g.e(312, 385, f)), texto=textos(f, pr))

def clarao(f, im):
    """a luz que entra com o sol: um clarao largo e morno vindo da esquerda, so durante a camera lenta"""
    k = float(g.e(242, 260, f)*(1 - g.e(266, 296, f)))
    if k <= 0: return im
    h, w = im.shape[:2]; X, Y = np.meshgrid((np.arange(w) + .5)/w, (np.arange(h) + .5)/w); d = np.hypot(X + .22, (Y - .34)*.9); return im + k*(.17*np.exp(-(d/.40)**2) + .035*np.exp(-(d/.90)**2))[..., None]*np.array([1.25, .92, .55], np.float32)

def vento(f, im, B, c):
    """quadro parado: so o ar mexe a ponta da grama alta e a copa das arvores, comecando do zero"""
    h, w = im.shape[:2]; t = (f - g.PAROU)/30.; e = float(g.e(0, 24, f - g.PAROU)); p = B['p']; m = B['m']; d = np.maximum(np.linalg.norm(p - np.array(c[:3], np.float32), axis=-1), 4); fo = np.where((m == 4) | (m == 5), .05, np.where(m == 1, .016, 0.))/d*c[6]/g.SENSOR*h; fo = cv2.GaussianBlur(fo.astype(np.float32), (0, 0), 1.5*w/360); fa = cv2.GaussianBlur((p[..., 1]*1.7 + p[..., 0]*1.1).astype(np.float32), (0, 0), 1.5); dx = e*fo*(.62 + .38*np.sin(fa*.23 - t*1.7))*(.6*np.sin(fa - t*3.4) + .3*np.sin(fa*1.7 - t*6.1 + 1.1)); X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); return cv2.remap(im.astype(np.float32), X + dx.astype(np.float32), Y + (.3*np.abs(dx)).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

if __name__ == '__main__':
    larg = int(sys.argv[1]); nome_ = sys.argv[3] if len(sys.argv) > 3 else P_['nome']; suf = '' if nome_ == P_['nome'] else '_' + ''.join(ch for ch in nome_ if ch.isalnum())[:14]; pasta = os.path.join(CACHE, 'fotos_%d%s' % (larg, suf)); os.makedirs(pasta, exist_ok=True); from cena_faixa import faixa; t = time.time(); n = 0
    for f in faixa(sys.argv[2]): quadro(f, larg, os.path.join(pasta, 'q%03d.png' % f), dict(P_, nome=nome_), suf); n += 1
    print('JUNTOU %d quadros, %.2fs cada' % (n, (time.time() - t)/max(n, 1)))
