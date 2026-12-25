"""Junta as camadas de um quadro. Toda conta em luz linear; cor, brilho, lente e grao entram uma vez so, no fim.
python montagem.py 200 540 [saida.jpg]"""
from PIL import ImageFilter
import sys, glob, time, cv2; from adapta import *
from PIL import Image
EXPO, CLASSES = .80, dict(chao=1, casa=2, canteiro=3, perto=4, longe=5, rua=6)
NEVOA = dict(cinza=(28., 210., (.60, .66, .72), .55), ouro=(30., 260., (1.02, .74, .46), .42))      # comeco, distancia, cor, forca

_mem = {}
def camada(nome_, dados=False):
    """o que e fixo no filme (placas, ceus, aerea, nome) fica na memoria"""
    if nome_ in _mem: return _mem[nome_]
    o = _camada(nome_, dados)
    if nome_.startswith(('placa', 'ceu', 'aerea', 'nome', 'gota_fundo')): _mem[nome_] = o
    return o

def _camada(nome_, dados=False):
    """media das passadas ja sem ruido, guardada pronta. dados = posicao e classe de cada passada (nao se tira media de posicao)"""
    arq = sorted(glob.glob(os.path.join(CACHE, nome_ + '_p[0-9][0-9].exr'))); assert arq, nome_; guard = os.path.join(CACHE, nome_ + '_limpa.npz')
    if os.path.exists(guard) and os.path.getmtime(guard) > os.path.getmtime(arq[-1]): z = np.load(guard); return {k: z[k] for k in z.files}
    ds = [pos.le(a) for a in arq]; d = {k.split('.', 1)[-1]: sum(q[k] for q in ds)/len(ds) for k in ds[0] if 'Position' not in k and 'Index' not in k}; nor = np.stack([d['Denoising Normal.' + e] for e in 'XYZ'], -1); bruto = d.get('Noisy Image', d.get('Combined')); alb = d['Denoising Albedo']; limpo = render.tira_ruido(bruto[..., :3], alb, nor); sujo = np.minimum(bruto[..., :3], limpo*3 + .2); a = d['Combined'][..., 3:] if d['Combined'].shape[-1] > 3 else np.ones_like(limpo[..., :1])
    o = dict(cor=np.maximum(limpo*.78 + sujo*.22, 0).astype(np.float32), a=np.clip(a, 0, 1).astype(np.float32), z=d['Denoising Depth.Z'].astype(np.float32) if 'Denoising Depth.Z' in d else np.zeros(limpo.shape[:2], np.float32))
    if dados:
        for i, q in enumerate(ds[:4]):
            q = {k.split('.', 1)[-1]: v for k, v in q.items()}; o['p%d' % i] = np.stack([q['Position.' + e] for e in 'XYZ'], -1).astype(np.float32); m = next((v for k, v in q.items() if 'Index' in k), np.ones(limpo.shape[:2])); o['m%d' % i] = np.rint(m.reshape(m.shape[:2] + (-1,))[..., 0]).astype(np.uint8)
    np.savez(guard, **o); return o

def moita(x, y, cel=.12, s=0): i, j = np.floor(x/cel), np.floor(y/cel); return np.modf(np.abs(np.sin(i*127.1 + j*311.7 + s*74.7)*43758.5453))[0]*2 - 1
def ruidinho(h, w, esc, s=0): return morto.campo(*np.meshgrid(np.arange(w)/esc, np.arange(h)/esc), 1., s, 3)

_brota, _borda = {}, {}
def _longe(A, i, x, y):
    """ao longe cada pixel cobre varias touceiras: manchas largas, senao vira pontilhado"""
    k = (id(A), i, 'l')
    if k not in _borda: _borda[k] = morto.campo(x*.5, y, 2.6, 41, 3)
    return _borda[k]
def _fixa(A, i, x, y, z):
    """camera parada: a divisa irregular so precisa ser calculada uma vez"""
    k = (id(A), i)
    if k not in _borda: _borda[k] = borda_viva(x, y, z)
    return _borda[k]
def _troncos_longe():
    """os mesmos sorteios de quintal.longe(): pe, escala e porte de cada arvore do fundo"""
    rng = np.random.default_rng(66); n = 260; x = rng.uniform(56, 210, n); y = rng.uniform(-.55, .55, n)*x; k = ~((np.abs(np.abs(y) - 25) < 11) & (x < 92)); x, y = x[k], y[k]; n = len(x); rng.normal(0, .03, (n, 2)); rng.random(n); return list(zip(x, y, rng.uniform(.75, 1.35, n), rng.integers(0, 6, n)))
def _do_tronco(p, troncos):
    """0 no meio da copa, 1 na beirada, como a camera ve: a casca da copa esta toda a mesma distancia do centro, entao so contam lado e altura"""
    import arvores
    o, r2 = np.full(len(p), 9e9), np.zeros(len(p)); c = m15.CAM
    for x, y, e, q in troncos: h = arvores.PORTES[int(q)][0]*e; R = .42*h; d = np.hypot(np.hypot(p[:, 0] - x, p[:, 1] - y), p[:, 2] - .58*h)/R; k = (p[:, 0] - c[0])/(x - c[0]); r = np.hypot(p[:, 1] - y*k, (p[:, 2] - c[2])/k + c[2] - .52*h)/R; g = d < o; o = np.where(g, d, o); r2 = np.where(g, r, r2)
    return r2
def brota(B, i, q, perto, arv):
    """quadro em que cada grupo de folhas aparece: pedacos irregulares de copa (meio metro nas de perto), de dentro para fora. A camera e parada, entao a conta e feita uma vez so"""
    k = (id(B), i)
    if k in _brota: return _brota[k]
    p = q[arv].astype(np.float64); pt = perto[arv]; cel = np.where(pt, .52, 1.05)[:, None]; o = np.stack([morto.campo(p[:, 1] + p[:, 0]*.7, p[:, 2] + 9.*e, .16, 21 + e, 2) - .5 for e in range(3)], 1)*cel*.9; v = (p + o)/cel; b = np.floor(v); melhor = np.full(len(p), 9e9); sorte = np.zeros(len(p))
    h = lambda c, s: np.modf(np.abs(np.sin(c[:, 0]*127.1 + c[:, 1]*311.7 + c[:, 2]*74.7 + s*19.3)*43758.5453))[0]
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dz in (-1, 0, 1): c = b + (dx, dy, dz); r = ((v - c - np.stack([h(c, 1), h(c, 2), h(c, 3)], 1))**2).sum(1); g = r < melhor; melhor = np.where(g, r, melhor); sorte = np.where(g, h(c, 4), sorte)
    import quintal as Q
    raio = np.zeros(len(p)); raio[pt] = _do_tronco(p[pt], [t[:4] for t in Q.PERTO + Q.FORA]); longe = np.zeros(len(p)); longe[~pt] = _do_tronco(p[~pt], _troncos_longe()); T = np.full(perto.shape, 1e6); T[arv] = np.where(pt, 170 + 33*np.clip(raio, 0, 1.9)/1.9 + 4*sorte, 161 + 25*np.clip(longe, 0, 1.15) + 7*sorte); _brota[k] = T; return T

def mascara(f, A, B):
    """0 = quintal seco, 1 = quintal novo, por pixel. Tambem devolve o brilho da grama que acabou de nascer e a sombra da borda"""
    n = len([k for k in A if k[0] == 'p' and k[1:].isdigit()]); M = 0.; novo_ = 0.; som = 0.
    beira = np.any([B['m%d' % i] == 3 for i in range(n)], 0); beira = np.asarray(Image.fromarray(beira.astype(np.uint8)*255).filter(ImageFilter.MaxFilter(5))) > 0      # pe da casa, na borda dos arbustos: vira junto com eles
    for i in range(n):
        p, c = A['p%d' % i], A['m%d' % i]; q, d = B['p%d' % i], B['m%d' % i]; chao = c == 1; usa = np.where((d == 3)[..., None], q, p); x, y, z = usa[..., 0], usa[..., 1], usa[..., 2]; di_ = np.hypot(x - m15.CAM[0], y); r = np.where(di_ < 11, moita(x, y)*.75 + moita(x, y, .02, 3)*.25, moita(x, y, .34, 5)); r = np.where(di_ > 38, np.clip((_longe(A, i, x, y) - .5)*3, -1, 1), r); xb = np.where(chao, _fixa(A, i, x, y, z), x); T = m15.hora_verde(xb, y); divisa = chao & (T > f) & (m15.hora_verde(xb + .11, y) <= f)
        m = m15.verde(f, xb, y, r); cant = (d == 3) | (beira & (c == 2) & (d == 2)); m = np.where(cant, m15.suave(-1.5, 5., f - T - 9*np.clip(z, 0, 2) - 3*r), m)
        perto = ((d == 4) | (c == 4)) & ~chao; fundo = ((d == 5) | (c == 5)) & ~chao & ~perto; arv = perto | fundo; m = np.where(arv, np.clip((f - brota(B, i, q, perto, arv))/2., 0, 1), m)
        fixo = ((c == 2) | (c == 6)) & ~cant & ~perto & ~fundo; m = np.where(fixo, m15.suave(150, 240, f), m); m = np.where((c == d) & ~cant & ((c == 2) | (c == 6)), 1., m); m = np.where((c == 0) & (d == 0), 0., m)
        M = M + m/n; e = f - T - 2.5*r; novo_ = novo_ + np.where(chao, .85 + .15*m15.suave(0, 4, e), 1.)/n; som = som + np.where(chao & (e < 0), np.exp(np.minimum(e + 1.5, 0)/.35)*np.clip(1.6 - di_/12., 0, 1), 0.)/n + divisa*.62/n
    som = np.minimum(som, 1.); return M.astype(np.float32), novo_.astype(np.float32), som.astype(np.float32)

def distancia(C, c=m15.CAM):
    """distancia media so do que existe no pixel: folha fina contra o ceu nao pode virar nevoa clara"""
    n = [k for k in C if k[0] == 'p' and k[1:].isdigit()]; s = w = 0.
    for k in n: e = (C['m' + k[1:]] > 0).astype(np.float32); s = s + np.linalg.norm(C[k] - np.array(c[:3], np.float32), axis=-1)*e; w = w + e
    d = np.where(w > 0, s/np.maximum(w, 1), 0.); f = d.copy()
    for e in (0, 1): f = np.max([np.roll(f, j, e) for j in (-2, -1, 0, 1, 2)], 0)
    return np.where(w > 0, d, f)

def com_nevoa(im, a, z, Lz):
    out = 0.
    for k, w in (('cinza', 1 - Lz), ('ouro', Lz)): i, e, c, fo = NEVOA[k]; f_ = ((1 - np.exp(-np.clip(z - i, 0, 4000)/e))*fo)[..., None]; out = out + w*(im*(1 - f_) + np.array(c, np.float32)*f_*a)
    return out

def por_cima(baixo, c, a): return baixo*(1 - a) + c

def ceu_do_quadro(f, larg):
    """dois ceus largos correndo; o dourado aparece por buracos que crescem no cinza, da esquerda para a direita"""
    h = larg*16//9; k = larg/1080; C = [camada('ceu_%s_%d' % (l, larg))['cor'] for l in ('cinza', 'ouro')]; W = C[0].shape[1]; dx = (W - larg) - float(m15.nuvem(f))*k; x = np.clip(np.arange(larg) + dx, 0, W - 1.001); i = x.astype(int); u = (x - i)[None, :, None].astype(np.float32); G, O = [c[:, i]*(1 - u) + c[:, i + 1]*u for c in C]
    # a mascara mora no mesmo plano das nuvens: buraco comprido e baixo perto do horizonte, aberto e largo no alto
    fr, di, ci = m15.base(m15.CAM); foc = m15.CAM[6]/m15.SENSOR*h; U, V_ = np.meshgrid((np.arange(larg) + dx - W/2)/foc, (h/2 - np.arange(h))/foc); D = fr + U[..., None]*di + V_[..., None]*ci; D /= np.linalg.norm(D, axis=-1)[..., None]; zz = np.maximum(D[..., 2], 0) + .13; px, py = D[..., 0]/zz, D[..., 1]/zz; n = morto.campo(px*1.25 + 3., py*1.25, 1., 8, 7)*.72 + morto.campo(px*.5, py*.5, 1., 4, 2)*.28
    L = m15.luz(f); lim = 1.30*L - .12 + .42*L*(1 - L)*(1 - 2*np.arange(larg)[None]/larg); m = np.clip((lim - (n - .26)/.46)/.46 + .5, 0, 1); m = (m*m*(3 - 2*m))[..., None].astype(np.float32); borda = (4*m*(1 - m))**2*np.array([.20, .145, .085], np.float32)*L*(.4 + n[..., None])      # a beira da nuvem acende quando o sol chega
    return (G*(1 - m) + O*m + borda).astype(np.float32)

def sombra_nuvem(f, p, w):
    """duas sombras largas e macias que correm pelo gramado durante a passagem do cortador"""
    x, y = p[..., 0], p[..., 1]; t = float(m15.nuvem(f))/420.; e = .5*(1 - np.cos(2*np.pi*np.clip((f - 135)/150., 0, 1))); s = 0.
    for c, l in ((-16. + 44*t, 5.5), (-34. + 52*t, 7.)): s = s + np.exp(-((y + c - .35*(x - 15) + 1.6*np.sin(x*.4))/l)**2)
    return 1 - .18*e*np.clip(s, 0, 1)[..., None]

def poeira(f, larg, im, quais=(True, False)):
    """po que o cortador levanta do chao seco: sopros que nascem atras dele, crescem, sobem e somem"""
    for p in m15.PASSADAS:                                               # cada passada tem o seu po, e ele vive 30 quadros: nada de apagar o de uma quando a outra comeca
        if p[0] <= f <= p[1] + 31 and (f <= p[1]) in quais: im = _po(p, f, larg, im)
    return im
def _po(p, f, larg, im):
    a, b, xp, s, _, _ = p; h, w = im.shape[:2]; k = w/1080; rng = np.random.default_rng(int(a)); n = 150; t0 = np.linspace(a, b, n) + rng.uniform(-1, 1, n); id_ = f - t0; ok = (id_ > 0) & (id_ < 30); pa = m15._ponta(xp); y = s*(-pa + 2*pa*(t0 - a)/(b - a)) - s*(.9 + rng.uniform(0, .8, n)); u = id_/30.; x = xp + rng.normal(0, .35, n); z = .16 + rng.uniform(.3, 1.5, n)*np.clip(u, 0, 1)**.7; r = (.20 + .95*np.clip(u, 0, 1)**.8)*rng.uniform(.7, 1.3, n); y = y + s*.5*np.clip(u, 0, 1) - 1.2*np.clip(u, 0, 1)
    A = np.zeros((h, w), np.float32); T = morto.campo(*np.meshgrid(np.arange(w)/(105*k)*xp/12. + f*.03, np.arange(h)/(84*k)*xp/12. + f*.05), 1., 21, 4)
    for i in np.nonzero(ok)[0]:
        X, Y, d = m15.projeta((x[i], y[i], z[i])); R = r[i]*m15.CAM[6]/m15.SENSOR*m15.H/float(d)*k; X, Y = float(X)*k, float(Y)*k; x0, x1, y0, y1 = [int(np.clip(v, 0, q)) for v, q in ((X - 2.6*R, w), (X + 2.6*R, w), (Y - 2.2*R, h), (Y + 2.2*R, h))]
        if x1 <= x0 or y1 <= y0: continue
        yy, xx = np.mgrid[y0:y1, x0:x1]; A[y0:y1, x0:x1] += .115*np.sin(np.pi*min(u[i]**.55, 1))*np.exp(-.5*(((xx - X)/R)**2 + ((yy - Y)/(R*.72))**2))
    A = ((1 - np.exp(-A))*np.clip((T - .12)/.60, .32, 1.05)*{24.: .62, 12.: .36, 7.4: .32}[xp])[..., None]; L = m15.luz(f); c = np.array((.285, .245, .195), np.float32)*(1 - L) + np.array((.86, .60, .36), np.float32)*L; return im*(1 - A) + c*A

def termina(im, larg, f, saida, texto=None, vin=.26, expo=EXPO, cor=None, ceu_=None, parado=None):
    """parado = nome de um quadro que nao muda mais: so o grao e novo"""
    k = larg/1080
    if parado is None or parado not in _mem:
        im = pos.lente(pos.brilho(im.astype(np.float32), limiar=3.2, forca=.11, esc=k), vin=vin); im = im if cor is None else cor(im); px = render.revela(im, expo); px = texto(px) if texto else px
        if parado: _mem[parado] = px
    else: px = _mem[parado]
    g = pos.grao(px, .0112, semente=int(f)*7 + 1); px = g if ceu_ is None else px + (g - px)*(1 - .4*ceu_); Image.fromarray((px*255 + .5).astype(np.uint8)).save(saida, quality=93, subsampling=0); return px

def _fundos(larg):
    """as quatro placas ja com nevoa e a forca do vento em cada pixel: nada disso muda com o quadro"""
    k = 'fundos_%d' % larg
    if k in _mem: return _mem[k]
    A0, A1, B0, B1 = [camada('placa_%s_%s_%d' % (m, l, larg), l == 'cinza') for m in 'AB' for l in ('cinza', 'ouro')]; za, zb = distancia(A0), distancia(B0); foc = m15.CAM[6]/m15.SENSOR*m15.H*larg/1080; V_ = []
    for D, z in ((A0, za), (B0, zb)):                                    # quanto a ponta anda, em px: capim alto e folha balancam, pe de grama e casa nao
        p, c = D['p0'], D['m0']; d = np.maximum(z, 4.); alt = np.clip(p[..., 2], 0, 9); m = np.where((c == 1) | (c == 3), .105*np.clip(alt, 0, .45), np.where((c == 4) | (c == 5), .012 + .0042*alt, 0.))/d*foc; m = np.where(c == 0, 0, np.minimum(m, 3.2*larg/1080)); casa_ = cv2.dilate(((c == 2) | (c == 6)).astype(np.float32), np.ones((5, 5))); V_.append(cv2.GaussianBlur((m*(1 - casa_)).astype(np.float32), (0, 0), 1.6*larg/1080 + .5))
    fase = [np.where(D['m0'] == 0, 0, D['p0'][..., 1]*1.9 + D['p0'][..., 0]*1.1 + D['p0'][..., 2]*.9).astype(np.float32) for D in (A0, B0)]; fase = [cv2.GaussianBlur(q, (0, 0), 2.) for q in fase]
    _mem[k] = A0, B0, [com_nevoa(A0['cor'], A0['a'], za, 0), com_nevoa(A1['cor'], A1['a'], za, 1), com_nevoa(B0['cor'], B0['a'], zb, 0), com_nevoa(B1['cor'], B1['a'], zb, 1)], V_, fase; return _mem[k]

def vento(f, C, forca, fase):
    """entorta a foto com um sopro que anda; a camera e parada, entao so o que e leve se mexe"""
    t = f/30.; rajada = .62 + .38*np.sin(fase*.23 - t*1.7); dx = forca*rajada*(.58*np.sin(fase - t*3.6) + .30*np.sin(fase*1.7 - t*7.3 + 1.1) + .12*np.sin(fase*3.1 - t*12.5 + 2.)); h, w = dx.shape; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); X, Y = (X + dx).astype(np.float32), (Y + .22*np.abs(dx)).astype(np.float32)
    return [cv2.remap(np.asarray(c, np.float32), X, Y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) for c in C]

def base(f, larg):
    A0, B0, (a0, a1, b0, b1), V_, fase = _fundos(larg); L = m15.luz(f); A = a0*(1 - L) + a1*L; B = b0*(1 - L) + b1*L; aA, aB = A0['a'][..., 0], B0['a'][..., 0]; A, aA = vento(f, (A, aA), V_[0], fase[0]); B, aB = vento(f, (B, aB), V_[1], fase[1]); A, B = np.maximum(A, 0), np.maximum(B, 0); aA, aB = np.clip(aA, 0, 1)[..., None], np.clip(aB, 0, 1)[..., None]
    M, no_, so = mascara(f, A0, B0); m = M[..., None]; im = A*(1 - .55*so[..., None])*(1 - m) + B*no_[..., None]*m; a = aA*(1 - m) + aB*m; return por_cima(ceu_do_quadro(f, larg), im*sombra_nuvem(f, A0['p0'], larg), a), dict(A=A0, B=B0, M=M, ceu=1 - a)

def polen(f, larg, im):
    """cena 4: poucos graos de polen fora de foco, acesos contra a luz"""
    e = float(m15.suave(238, 284, f))
    if e <= 0: return im
    rng = np.random.default_rng(5); h, w = im.shape[:2]; k = w/1080; n = 34; t = f/30.; d = rng.uniform(.4, 1., n); x = ((rng.random(n) + t*rng.uniform(.010, .035, n)/d) % 1.1 - .05)*w; y = (rng.uniform(.16, .92, n) + .012*np.sin(t*rng.uniform(.5, 1.3, n) + rng.random(n)*6) - t*.004)*h; r = 5.2*k/d**1.6; A = np.zeros((h, w), np.float32)
    for i in range(n):
        R = int(r[i]*2 + 3); x0, y0 = int(x[i]), int(y[i]); xa, xb, ya, yb = max(0, x0 - R), min(w, x0 + R), max(0, y0 - R), min(h, y0 + R);
        if xb <= xa or yb <= ya: continue                # po fora do quadro
        g = np.hypot(*np.meshgrid(np.arange(xa, xb) - x[i], np.arange(ya, yb) - y[i])); A[ya:yb, xa:xb] += np.clip((r[i] - g)/1.6 + .5, 0, 1)*.16*d[i]**2*(.6 + .4*np.sin(t*2.1 + i))
    return im + e*A[..., None]*np.array([1.25, .92, .52], np.float32)

def frio_quente(L):
    """acerto final de cor: frio e um pouco sem cor no comeco, cheio no fim. A sombra continua azulada"""
    def c(im): return pos.satura(im, .94 + .16*L)*np.array([.965 + .035*L, 1., 1.06 - .075*L], np.float32)
    return c

def pe_da_letra(im, a, x0, y0, larg):
    """verde em cima de verde: o gramado atras e embaixo da letra escurece com a sombra dela"""
    k = larg/1080; h, w = im.shape[:2]; cheia = np.zeros((h, w), np.float32); b = (a[..., 0] > .97).astype(np.float32)[:h - y0, :w - x0]; cheia[y0:y0 + b.shape[0], x0:x0 + b.shape[1]] = b; e = lambda s, dx, dy: np.asarray(Image.fromarray((np.roll(cheia, (round(dy*k), round(dx*k)), (0, 1))*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s*k)), np.float32)/255
    return im*(1 - np.clip(.42*e(9, 7, 4) + .42*e(26, 16, 14), 0, .62))[..., None]

def pronta(n, f, larg):
    """uma camada ja recortada e o canto dela na tela. None = a janela caiu fora do quadro"""
    n = '%s_q%d_%d' % (n, f, larg); j = json.load(open(os.path.join(CACHE, n + '.json')))
    if j[1] - j[0] < 16: return None
    x0, x1, y0, y1 = [round(v*larg/1080) for v in j]; c = dict(camada(n)); h, w = c['a'].shape[:2]; r = max(4, 14*larg//1080); f = lambda n_, a, b: np.minimum(1. if a else np.clip((np.arange(n_) + .5)/r, 0, 1), 1. if b else np.clip((n_ - np.arange(n_) - .5)/r, 0, 1))*np.ones(n_)
    m = (f(h, j[2] <= 0, j[3] >= m15.H)[:, None]*f(w, j[0] <= 0, j[1] >= m15.W)[None])[..., None].astype(np.float32); c['cor'], c['a'] = c['cor']*m, c['a']*m; return c, x0, y0                                    # beira macia: sombra fraca nao termina em linha

def quadro(f, larg, saida, camadas_=(), fonte=pronta):
    im, D = base(f, larg); L = m15.luz(f); po = False
    im = poeira(f, larg, im, (False,))                                   # o po da passada anterior fica atras da maquina
    if 'corta' not in camadas_: im = poeira(f, larg, im, (True,)); po = True
    for n in camadas_:
        q = fonte(n, f, larg)
        if q is not None:
            c, x0, y0 = q
            if n == 'letra' and f < 230: c['cor'] = c['cor']*(1 + .24*(1 - L))                 # palha um pouco mais clara no cinza
            if n == 'letra' and f > 254: im = pe_da_letra(im, c['a'], x0, y0, larg)
            h, w = min(c['a'].shape[0], im.shape[0] - y0), min(c['a'].shape[1], im.shape[1] - x0); im[y0:y0+h, x0:x0+w] = por_cima(im[y0:y0+h, x0:x0+w], c['cor'][:h, :w], c['a'][:h, :w])
        if n == 'corta' and not po: im = poeira(f, larg, im, (True,)); po = True
    im = polen(f, larg, im); t = f - m15.SECA
    if 0 <= t < 7: dx, dy = 8*larg/1080*np.exp(-t/2.2)*np.array([np.sin(t*2.3 + .4), np.cos(t*1.9)]); im = cv2.warpAffine(im.astype(np.float32), np.float32([[1, 0, dx], [0, 1, dy]]), (im.shape[1], im.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)      # tranco do impacto da gota
    return termina(np.maximum(im, 0), larg, f, saida, cor=frio_quente(L), expo=EXPO + .25*(1 - L), ceu_=D['ceu'])

if __name__ == '__main__': f, l = int(sys.argv[1]), int(sys.argv[2]); t = time.time(); quadro(f, l, sys.argv[3] if len(sys.argv) > 3 else os.path.join(CACHE, 'q%d_%d.jpg' % (f, l)), sys.argv[4].split(',') if len(sys.argv) > 4 and sys.argv[4] not in ('', sys.argv[1]) else ()); print('MONTAGEM %.1fs' % (time.time() - t))
