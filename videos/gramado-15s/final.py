"""Montagem da cena 5: fundo + nome que floresce + textos.  python final.py 440 540 props.json saida.jpg"""
import sys, time; from montagem import *; from montagem import _mem
import aerea
from PIL import ImageDraw, ImageFont, ImageFilter
NEV = (95., 420., (.34, .25, .19), .5)

def textos(q, pr):
    """logo ou servico, telefone e chamada, linha por linha; aviso fixo no alto, fora da area que os aplicativos cobrem"""
    T = m15.TEXTO5
    def poe(px):
        h, w = px.shape[:2]; k = w/1080; S = 2; cam = Image.new('L', (w*S, h*S), 0); d = ImageDraw.Draw(cam); logo = None
        def linha(txt, peso, corpo, topo, espaco=0., ini=None, alfa=1.):
            f = ImageFont.truetype(os.path.join(VELHO, 'fontes', 'Montserrat-%d.ttf' % peso), corpo*k*S); e = espaco*k*S; larg = sum(f.getlength(c) + e for c in txt) - e; t = 1. if ini is None else 1 - (1 - np.clip((q - ini)/T['dur'], 0, 1))**4; x = (w*S - larg)/2
            for c in txt: d.text((x, (topo + 24*(1 - t))*k*S), c, font=f, fill=int(255*alfa*t), anchor='ls'); x += f.getlength(c) + e
        if pr.get('logo'):
            logo = Image.open(pr['logo']).convert('RGBA'); e = min(110*k/logo.height, 760*k/logo.width); logo = logo.resize((int(logo.width*e), int(logo.height*e)), Image.LANCZOS); linha(pr['servico'] + '   |   ' + pr['chamada'], 600, 38, 1500, 3, T['chamada'])
        else: linha(pr['servico'], 600, 52, 1316, 9, T['servico']); linha(pr['chamada'], 500, 48, 1500, 1, T['chamada'])
        linha(pr['telefone'], 800, 84, 1418, 1, T['telefone']); linha(pr['aviso'], 600, 31, 315, 1.)                       # na rua escura de tras, entre as arvores: nenhuma casa clara por baixo
        a = np.asarray(cam.resize((w, h), Image.LANCZOS), np.float32)[..., None]/255; som = np.asarray(cam.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(7*k)), np.float32)[..., None]/255; som2 = np.asarray(cam.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(13*k)), np.float32)[..., None]/255; som2[int(420*k):] = 0; px = px*(1 - .42*np.clip(som*1.5, 0, 1))*(1 - .62*np.clip(som2*2.6, 0, 1)); px = px*(1 - a) + np.array([1., .985, .955], np.float32)*a
        if logo is not None: g = np.asarray(logo, np.float32)/255; t = float(1 - (1 - np.clip((q - T['servico'])/T['dur'], 0, 1))**4); y0 = int(1322*k) - logo.height; x0 = (w - logo.width)//2; b = g[..., 3:]*t; px[y0:y0+logo.height, x0:x0+logo.width] = px[y0:y0+logo.height, x0:x0+logo.width]*(1 - b) + g[..., :3]*b
        return px
    return poe

def abre(f, txt, C):
    """0 a 1 por pixel: cada flor nasce do proprio centro em 4 quadros; a letra i comeca em flor(i, n)"""
    j = json.load(open(os.path.join(CACHE, 'nome_%s.json' % aerea.ficha(txt)))); p = C['p0']; x, y = p[..., 0], p[..., 1]; n = len(j['x']); i = np.argmin([(x - a)**2*.6 + (y - b)**2 for a, b in zip(j['x'], j['y'])], 0); cel = .20; cx, cy = (np.floor(x/cel) + .5)*cel, (np.floor(y/cel) + .5)*cel; r = np.hypot(x - cx, y - cy)/(cel*.75); t = f - m15.flor(i, n) - (moita(x, y, cel, 11)*.5 + .5)*(m15.FLOR_DUR - 4); return m15.suave(-.15, .15, np.clip(t/4., 0, 1.3) - r)

def nevoa(C, z): f_ = ((1 - np.exp(-np.clip(z - NEV[0], 0, 4000)/NEV[1]))*NEV[3])[..., None]; return C['cor']*(1 - f_) + np.array(NEV[2], np.float32)*f_*C['a']

def clareia(larg, forma, quanto=.38):
    """o gramado dentro da moldura do nome um pouco mais claro, com beirada macia"""
    K = m15.CANTEIRO; k = larg/1080; q = [m15.projeta((K['x0'] + a, b, aerea.BASE), aerea.CAM)[:2] for a, b in ((-1., -K['larg']/2), (-1., K['larg']/2), (K['alt'] + 1., K['larg']/2), (K['alt'] + 1., -K['larg']/2))]; m = Image.new('L', (forma[1], forma[0]), 0); ImageDraw.Draw(m).polygon([(float(x)*k, float(y)*k) for x, y in q], fill=255); return 1 + quanto*np.asarray(m.filter(ImageFilter.GaussianBlur(14*k)), np.float32)[..., None]/255

def asfalto_neutro(im, larg):
    """asfalto em cinza de verdade: tira o marrom e as manchas azuis da rua da frente, e so o azul da rua de tras"""
    h, w = im.shape[:2]; k = larg/1080; y = (np.arange(h) + .5)/k; faixa = np.clip(np.minimum(y - 1262, 1544 - y)/4., 0, 1)[:, None, None]; l = im@np.array([.2126, .7152, .0722], np.float32); g = l[..., None]*np.array([1.02, 1., .985], np.float32); m = np.maximum(im[..., 0], im[..., 1]); azul = np.clip((im[..., 2]/np.maximum(m, 1e-5) - 1.0)/.12, 0, 1)*(l < .12); return (im*(1 - (q := np.maximum(faixa*.92, azul[..., None]))) + g*q).astype(np.float32)
LUZ5 = 1.12                                                        # a vista aerea vinha escura depois do sol da cena 4. A flor fica como estava, para o branco nao estourar

def _pecas5(larg, pr):
    """fundo e nome com nevoa e clareado: iguais em todos os quadros da cena"""
    fo = aerea.ficha(pr['nome']); k = 'p5_%s_%d' % (fo, larg)
    if k not in _mem: F = camada('aerea_fundo_%d' % larg); im = nevoa(F, F['z']); im = asfalto_neutro(im*clareia(larg, im.shape), larg)*LUZ5; V0, V1 = [camada('nome_%s_%s_%d' % (fo, t, larg), True) for t in ('folha', 'flor')]; d = np.linalg.norm(V1['p0'] - np.array(aerea.CAM[:3], np.float32), axis=-1); _mem[k] = im, nevoa(V0, d)*LUZ5, V0['a'], nevoa(V1, d), V1['a'], V1
    return _mem[k]

def quadro5(f, larg, pr, saida):
    T = m15.TEXTO5; fim = max(T['servico'], T['telefone'], T['chamada']) + T['dur']; par = 'fim_%s_%d' % (aerea.ficha(pr['nome']), larg) if f >= fim else None; cor = lambda q: pos.satura(q, 1.12)*np.array([1.01, 1., .985], np.float32)
    if par in _mem: return termina(None, larg, f, saida, parado=par)
    im, c0, a0, c1, a1, V1 = _pecas5(larg, pr); m = np.ones(im.shape[:2]) if f >= m15.FLOR1 else abre(f, pr['nome'], V1); m = np.where(V1['p0'][..., 2] > aerea.BASE + .9, m, 1 if f >= m15.FLOR1 else 0)[..., None].astype(np.float32); im = por_cima(im, c0*(1 - m) + c1*m, a0*(1 - m) + a1*m); return termina(im, larg, f, saida, textos(f, pr), vin=.35, expo=1.15, cor=cor, parado=par)

if __name__ == '__main__': f, l = int(sys.argv[1]), int(sys.argv[2]); pr = json.load(open(sys.argv[3])); pr['nome'] = pr[sys.argv[5]] if len(sys.argv) > 5 else pr['nome']; t = time.time(); quadro5(f, l, pr, sys.argv[4]); print('MONTAGEM5 %.1fs' % (time.time() - t))
