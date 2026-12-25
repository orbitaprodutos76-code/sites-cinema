"""Cenas 4 e 5 na montagem: parede + sombra de folha + nome pintado + fita + textos. So 2D, por isso trocar de cliente leva segundos.
python final.py 328 LARG props.json saida.jpg [chave do nome no props]"""
import sys, time; from adapta import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = mp.W, mp.H; ARCH = os.path.join(FONTES, 'ArchivoCond-Black.ttf'); CAIXA = (mp.NOME_L/mp.MM, mp.NOME_A/mp.MM); MINIMO = 110; ENTRE = 1.20
_m = {}
def fixa(n):
    if n not in _m: _m[n] = camada(n)
    return _m[n]

def cap(f): b = f.getbbox('E', anchor='ls'); return -b[1]
def encaixa(txt, S=4):
    """uma ou duas linhas, o que der a letra mais alta. Quebra so em espaco ou antes do &. Nunca espreme"""
    txt = txt.strip().upper(); op = [[txt]]; pal = txt.split()
    for i in range(1, len(pal)): op.append([' '.join(pal[:i]), ' '.join(pal[i:])]) if pal[i-1] != '&' else None
    melhor = None
    for l in op:
        a, b = 20, 700
        while b - a > .25:
            t = (a + b)/2; f = ImageFont.truetype(ARCH, t*S); c = cap(f)/S; larg = max(f.getbbox(x, anchor='ls')[2] - f.getbbox(x, anchor='ls')[0] for x in l)/S; ok = larg <= CAIXA[0] and c*(1 + ENTRE*(len(l) - 1)) <= CAIXA[1]; a, b = (t, b) if ok else (a, t)
        f = ImageFont.truetype(ARCH, a*S); c = cap(f)/S
        if melhor is None or c > melhor[0]: melhor = (c, l, a)
    return melhor

def mascara_nome(txt, larg):
    k = larg/W; S = 4; c, linhas, corpo = encaixa(txt); f = ImageFont.truetype(ARCH, corpo*k*S); im = Image.new('L', (larg*S, larg*H//W*S), 0); d = ImageDraw.Draw(im); n = len(linhas)
    for i, l in enumerate(linhas): b = f.getbbox(l, anchor='ls'); y = mp.CENTRO_PX + (i - (n - 1)/2)*c*ENTRE + c/2; d.text((W/2*k*S - (b[0] + b[2])/2, y*k*S), l, font=f, fill=255, anchor='ls')
    return np.asarray(im.resize((larg, larg*H//W), Image.BOX), np.float32)/255, c, linhas

def contraste(a, b): L = lambda c: float(np.dot(c, (.2126, .7152, .0722))); x, y = sorted((L(a), L(b))); return (y + .05)/(x + .05)

def folhagem(f, larg):
    """sombra de folha muito fora de foco, ate 12% de escuro; anda devagar e para no 403"""
    import morto
    if 'folha' not in _m:                                                # um galho so, desenhado grande, depois bem borrado
        rng = np.random.default_rng(12); w, h = 900, 1300; im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im)
        for g in range(5):
            x, y = rng.uniform(-60, 260), rng.uniform(-80, 520); an = rng.uniform(.2, 1.0); d.line([(x, y), (x + 760*cos(an), y + 760*sin(an))], fill=200, width=7)
            for j in range(26): t = rng.uniform(.05, 1)*760; px, py = x + t*cos(an), y + t*sin(an); b = an + rng.choice([-1, 1])*rng.uniform(.4, 1.2); c = rng.uniform(60, 120); q = np.linspace(0, 1, 12); wi = np.sin(q*pi)**.8*c*.27; ex = np.c_[px + q*c*cos(b), py + q*c*sin(b)]; no_ = np.array([-sin(b), cos(b)]); d.polygon([tuple(v) for v in np.r_[ex + no_*wi[:, None], (ex - no_*wi[:, None])[::-1]]], fill=255)
        _m['folha'] = im.filter(ImageFilter.GaussianBlur(17))
    k = larg/W; t = min(f, 403) - 270; v = t - 133*float(mp.suave(300, 403, min(f, 403)))*0; e = 1 - (1 - np.clip(t/133., 0, 1))**2; g = _m['folha'].rotate(1.6*sin(e*5.1), resample=Image.BICUBIC).resize((int(1250*k), int(1800*k)), Image.BICUBIC); cv = Image.new('L', (larg, larg*H//W), 0); cv.paste(g, (int((-190 + 26*e + 9*sin(e*7.3))*k), int((-120 + 14*e)*k))); a = np.asarray(cv, np.float32)/255; return 1 - .125*np.clip(a*1.15, 0, 1)[..., None]

def desl(a, x, y):
    """desloca com fracao de pixel"""
    i, j = int(np.floor(x)), int(np.floor(y)); u, v = x - i, y - j; r = lambda p, q: np.roll(a, (q, p), (0, 1)); return r(i, j)*(1-u)*(1-v) + r(i+1, j)*u*(1-v) + r(i, j+1)*(1-u)*v + r(i+1, j+1)*u*v

def pinta(base, m, cor, larg, B, fio=True):
    """tinta na mesma parede e na mesma luz: cor x luz da parede branca, com o brilho dela. A tinta tem 0,3 mm: um fio claro na beira de cima e um fio de sombra embaixo"""
    k = larg/W; m3 = m[..., None]; tin = np.array(cor, np.float32)*B['difusa']*1.02 + B['brilho']*.80; o = base*(1 - m3) + tin*m3
    if fio: lz = np.clip(m - desl(m, .75*k, .95*k), 0, 1)[..., None]; so = np.clip(desl(m, .9*k, 1.25*k) - m, 0, 1)[..., None]; o = o*(1 - .34*so) + lz*B['difusa']*np.array((.085, .092, .105), np.float32)
    return o

def textos(f, larg, pr):
    """mascara dos textos de fechamento: sobem 16 px e param"""
    k = larg/W; S = 3; X = mp.TEXTO; im = Image.new('L', (larg*S, larg*H//W*S), 0); d = ImageDraw.Draw(im)
    def linha(t, peso, corpo, y, ini, esp=0., alfa=1.):
        u = 1. if ini is None else 1 - (1 - np.clip((f - ini)/X['dur'], 0, 1))**4
        if u <= 0: return
        fo = ImageFont.truetype(os.path.join(FONTES, 'Montserrat-%d.ttf' % peso), corpo*k*S); L = sum(fo.getlength(c) + esp*k*S for c in t) - esp*k*S; x = (W*k*S - L)/2; c0 = -fo.getbbox('E', anchor='ls')[1]/2
        for c in t: d.text((x, (y + 16*(1 - u))*k*S + c0), c, font=fo, fill=int(255*u*alfa), anchor='ls'); x += fo.getlength(c) + esp*k*S
    if not pr.get('logo'): linha(pr['servico'], 800, 62, 470, X['logo'], 7)
    linha(pr['telefone'], 800, 104, 1290, X['telefone']); linha(pr['chamada'], 600, 66, 1420, X['chamada']); linha(pr['aviso'], 600, 25, 250, X['telefone'], .4, .80); return np.asarray(im.resize((larg, larg*H//W), Image.BOX), np.float32)/255

def quadro(f, larg, pr, saida, nome=None):
    nome = nome or pr['nome']; A, B = fixa('parede_%d' % larg), fixa('parede_branca_%d' % larg); cor = linear(pr['cor_do_nome'])
    if contraste(cor, TINTA) < 4.5: print('AVISO: cor do nome com pouco contraste (%.1f). Usando a padrao.' % contraste(cor, TINTA)); cor = linear('#16263A')
    k = 'nome_' + nome + str(larg)
    if k not in _m:
        _m[k] = mascara_nome(nome, larg); print('NOME %s: %s, letra de %d px%s' % (nome, _m[k][2], _m[k][1], '' if _m[k][1] >= MINIMO else '  AVISO: abaixo do minimo de %d' % MINIMO), flush=True)
    im = pinta(A['cor'], _m[k][0], cor, larg, B); t = textos(f, larg, pr); im = pinta(im, t, cor, larg, B, False); im = im*folhagem(f, larg); lg = pr.get('logo'); u = 1 - (1 - np.clip((f - mp.TEXTO['logo'])/mp.TEXTO['dur'], 0, 1))**4
    if lg and u > 0: L = Image.open(lg).convert('RGBA'); e = min(150*larg/W/L.height, 760*larg/W/L.width); L = np.asarray(L.resize((int(L.width*e), int(L.height*e)), Image.LANCZOS), np.float32)/255; y0, x0 = int((470 + 16*(1 - u))*larg/W - L.shape[0]/2), (larg - L.shape[1])//2; q = np.s_[y0:y0+L.shape[0], x0:x0+L.shape[1]]; a = L[..., 3:]*u; im[q] = im[q]*(1 - a) + np.where(L[..., :3] > .04045, ((L[..., :3] + .055)/1.055)**2.4, L[..., :3]/12.92)*B['difusa'][q]*a
    if 0 < f < 377:
        F = fita(max(f, 281), larg); im = im*(1 - F['a']) + F['cor']
    return acaba(im, larg, f, saida)

def fita(f, larg):
    """a faixa do filme, no lugar dela; ou a imagem parada inteira"""
    n = 'tira_q%d_%d' % (f, larg)
    if not os.path.exists(os.path.join(CACHE, n + '.json')): return camada('fita_q%d_%d' % (f, larg))
    c = camada(n); x0, _, y0, _ = json.load(open(os.path.join(CACHE, n + '.json'))); h, w = c['cor'].shape[:2]; o = {k: np.zeros((larg*H//W, larg, v), np.float32) for k, v in (('cor', 3), ('a', 1))}
    for k in o: o[k][y0:y0+h, x0:x0+w] = c[k]
    return o

def acaba(im, larg, f, saida, expo=.50, sat=1.06, vin=.20, cor_tela=1.34):
    im = pos.lente(pos.brilho(im.astype(np.float32), limiar=3., forca=.08, esc=larg/W), k=0., vin=vin, crom=.0003); px = render.revela(pos.satura(im, sat), expo); px = np.minimum(pos.satura(px, cor_tela), 1); px = pos.grao(px, .0042, semente=int(f)*7 + 1); Image.fromarray((px*255 + .5).astype(np.uint8)).save(saida, quality=94, subsampling=0); print('SALVO', saida, flush=True); return px

if __name__ == '__main__': a = sys.argv; pr = json.load(open(a[3], encoding='utf-8')); t = time.time(); quadro(int(a[1]), int(a[2]), pr, a[4], pr[a[5]] if len(a) > 5 else None); print('MONTAGEM %.1fs' % (time.time() - t))
