"""Montagem do rascunho: cinza onde a tinta ou o sol nao chegou, ceu, cor de filme e letreiro.
python monta_gota.py LARG 3.2,5.8   ou   0-20/12        -> cache/fotos_LARG/qNNNN.png
python monta_gota.py video LARG FPS saida.mp4"""
import os, sys, time
AQUI_G = os.path.dirname(os.path.abspath(__file__)); PECAS = os.environ.get('PECAS', os.path.dirname(AQUI_G)); os.environ.setdefault('CACHE', os.path.join(AQUI_G, 'cache')); sys.path[:0] = [AQUI_G, PECAS]
from adapta import *
import cv2, movimento_gota as g; U = g.U
mp.camera = lambda f: g.camera(f/U); mp.base = g.base; mp.luz = lambda f: g.luz(f/U); mp.P0 = g.P0; mp.IMPACTO = int(g.TOQUE*U)
import filme as F; from PIL import Image, ImageDraw, ImageFont
P_ = json.load(open(os.path.join(AQUI_G, 'props.json'), encoding='utf-8')); FO = os.path.join(AQUI_G, '..', 'marcas', 'fontes'); FO = FO if os.path.isdir(FO) else FONTES
def le(n):
    d = {k.split('.', 1)[-1]: v for k, v in pos.le(os.path.join(CACHE, n + '_p00.exr')).items()}; c = d['Combined']; m = next(v for k, v in d.items() if k.split('.')[-1] == 'cor' or k.startswith('cor')); m = m if m.ndim == 2 else m[..., 0]
    return dict(cor=np.maximum(c[..., :3], 0).astype(np.float32), a=np.clip(c[..., 3:], 0, 1).astype(np.float32), z=d['Denoising Depth.Z'].astype(np.float32), m=np.clip(m, 0, 1)[..., None].astype(np.float32))
def fonte(arq, T, lm, am, k):
    c = next(c for c in range(460, 8, -2) if (lambda b: b[2]-b[0] <= lm and b[3]-b[1] <= am)(ImageFont.truetype(arq, c).getbbox(T))); return ImageFont.truetype(arq, max(int(round(c*k)), 6))
def escrito(T, arq, yc, lm, am, w, h, S=4):
    k = w/1080*S; ft = fonte(arq, T, lm, am, k); b = ft.getbbox(T); im = Image.new('L', (w*S, h*S), 0); ImageDraw.Draw(im).text(((w*S-b[2]+b[0])/2-b[0], yc*k-(b[3]+b[1])/2), T, font=ft, fill=255); return np.asarray(im, np.float32)/255
_t = {}
def _nome(w, h):
    """o nome nasce como a parede: a tinta entra por cima de cada letra e escorre ate encher"""
    if 'nome' not in _t:
        S = 4; yc, lm, am, ini = g.TXT['nome']; M = escrito(P_['nome'], os.path.join(FO, 'ArchivoCond-Black.ttf'), yc, lm, am, w, h); ys, xs = np.where(M > .5); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max(); r = np.random.default_rng(5); n = M.shape[1]; q = lambda s: (lambda v: v/v.std())(cv2.GaussianBlur(r.normal(size=(1, n)).astype(np.float32), (0, 0), s*w/480*S)[0]); _t['nome'] = (M, y0, y1, x0, x1, .11*q(2.2)+.10*q(7.), ini)
    return _t['nome']
def letreiro(px, t):
    h, w = px.shape[:2]; k = w/1080; S = 4
    if t < g.TXT['nome'][3]: return px
    AZ = np.array([int(P_['cor_do_nome'][i:i+2], 16) for i in (1, 3, 5)], np.float32)/255; BR = np.array([1., .985, .95], np.float32); red = lambda A: cv2.resize(A, (w, h), interpolation=cv2.INTER_AREA)
    M, y0, y1, x0, x1, atr, ini = _nome(w, h); X = np.arange(w*S); ordem = .26*(X-x0)/max(x1-x0, 1); u = np.clip((t-ini-ordem-np.abs(atr)*.55)/.62, 0, 1.2); frente = y0-3*S+(y1-y0+8*S)*(u**1.7); Y = np.arange(h*S)[:, None]; cheio = (Y <= frente[None]).astype(np.float32)*M; bord = np.clip(1-np.abs(Y-frente[None]+4*S)/(5*S), 0, 1)*cheio*(u[None] < 1.1); m = red(cheio)[..., None]; b = red(bord)[..., None]; so = cv2.GaussianBlur(m[..., 0], (0, 0), 16*k)[..., None]; px = px*(1-.30*so); px = px*(1-m)+BR*m; px = px*(1-b*.35)+np.array([1., .74, .16], np.float32)*b*.35
    yc, lm, am, ini = g.TXT['telefone']; v = float(g.e(ini, ini+.32, t))
    if v > 0:
        if 'tel' not in _t: _t['tel'] = red(escrito(P_['telefone'], os.path.join(FO, 'Montserrat-800.ttf'), yc, lm, am, w, h))
        m = np.roll(_t['tel'], int(round((1-v)*26*k)), 0)[..., None]*v; so = cv2.GaussianBlur(m[..., 0], (0, 0), 12*k)[..., None]; px = px*(1-.34*so); px = px*(1-m)+BR*m
    yc, lm, am, ini = g.TXT['chamada']; v = float(g.e(ini, ini+.32, t))
    if v > 0:                                                             # botao amarelo com letra azul: le em cima de ceu, nuvem ou arvore
        if 'bot' not in _t:
            A = escrito(P_['chamada'], os.path.join(FO, 'Montserrat-800.ttf'), yc, lm, am, w, h); xs = np.where(A.max(0) > .5)[0]; q = k*S; B = Image.new('L', (w*S, h*S), 0); ImageDraw.Draw(B).rounded_rectangle((xs.min()-44*q, (yc-46)*q, xs.max()+44*q, (yc+46)*q), 46*q, fill=255); _t['bot'] = (red(np.asarray(B, np.float32)/255), red(A))
        B, A = (np.roll(x, int(round((1-v)*26*k)), 0)[..., None]*v for x in _t['bot']); so = cv2.GaussianBlur(B[..., 0], (0, 0), 14*k)[..., None]; px = px*(1-.25*so); px = px*(1-B)+np.array([.965, .72, .14], np.float32)*B; px = px*(1-A)+AZ*A
    v = float(g.e(18., 18.5, t))*.8
    if v > 0:
        if 'aviso' not in _t: _t['aviso'] = red(escrito(P_['aviso'], os.path.join(FO, 'Montserrat-800.ttf'), g.AVISO_Y, 560, 22, w, h))
        px = px*(1-_t['aviso'][..., None]*v)+_t['aviso'][..., None]*v
    return px
def quadro(f, larg):
    t = f/U; c = le('rua_q%d_%d' % (f, larg)); L = g.luz(t); C = np.clip(c['m']/np.maximum(c['a'], .02), 0, 1); so_ = float(g.e(11.6, 12.8, t)); pre = 1-.52*so_*(1-float(g.e(15.2, 16.8, t)))-.36*so_*float(g.e(15.2, 16.8, t)); im = F.pb(c['cor']*pre)*(1-C) + F.amarelo(F.ombro(c['cor']*pre*(1-.13*float(g.e(2.6, 3.2, t))*(1-so_))), L)*C; ce = F.ceu_do_quadro(f, larg)
    im = F.nevoa(im, c['a'], F.dist(c), L); im = im + ce*(1-c['a']); perto = float(g.e(11.6, 12.8, t)*(1-g.e(15., 16.6, t))); expo = .95-.12*L-.05*perto; tmp = os.path.join(CACHE, 'tmp%d.png' % os.getpid()); so = sys.stdout; sys.stdout = open(os.devnull, 'w')
    try: F.acaba(im, larg, f, tmp, expo, luz_=L, tela=1.10+.08*L)
    finally: sys.stdout = so
    px = np.asarray(Image.open(tmp).convert('RGB'), np.float32)/255; os.remove(tmp); return (np.clip(letreiro(px, t), 0, 1)*255+.5).astype(np.uint8)
if __name__ == '__main__':
    if sys.argv[1] == 'video':
        import subprocess; larg, fps, o = int(sys.argv[2]), sys.argv[3], sys.argv[4]; D = os.path.join(CACHE, 'fotos_%d' % larg); fs = sorted(x for x in os.listdir(D) if x.endswith('.png')); l = os.path.join(CACHE, 'lista.txt'); open(l, 'w').write(''.join("file '%s'\nduration %.6f\n" % (os.path.join(D, x), 1/float(fps)) for x in fs)); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-r', fps, '-f', 'concat', '-safe', '0', '-i', l, '-r', fps, '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', o], check=True); print('VIDEO', o, len(fs), 'quadros', os.path.getsize(o)//1024, 'KB'); sys.exit()
    larg = int(sys.argv[1]); D = os.path.join(CACHE, 'fotos_%d' % larg); os.makedirs(D, exist_ok=True); ts = []
    for p in sys.argv[2].split(','):
        if '-' in p: a, r = p.split('-'); b, k = r.split('/'); ts += [float(a)+i/float(k) for i in range(int(round((float(b)-float(a))*float(k))))]
        else: ts.append(float(p))
    fs = [int(round(t*U)) for t in ts]
    if os.environ.get('PARTE'): a, b = map(int, os.environ['PARTE'].split('/')); fs = fs[a::b]
    render.CACHE = os.path.join(CACHE, 'tmp_%d' % os.getpid()); os.makedirs(render.CACHE, exist_ok=True); t0 = time.time(); n = 0
    for f in fs:
        o = os.path.join(D, 'q%04d.png' % f)
        if os.path.exists(o) and not os.environ.get('REFAZ') or not os.path.exists(os.path.join(CACHE, 'rua_q%d_%d_p00.exr' % (f, larg))): continue
        Image.fromarray(quadro(f, larg)).save(o); n += 1
    import shutil; shutil.rmtree(render.CACHE); print('MONTOU %d em %.0fs' % (n, time.time()-t0))
