"""Junta as camadas de um quadro. Toda conta em luz linear; cor, brilho, lente e grao entram uma vez so, no fim.
python montagem.py 200 540 [saida.jpg]"""
import sys, glob, time; from adapta import *
from PIL import Image
EXPO, CLASSES = .80, dict(chao=1, casa=2, canteiro=3, perto=4, longe=5, rua=6)
NEVOA = dict(cinza=(28., 210., (.60, .66, .72), .55), ouro=(30., 260., (1.02, .74, .46), .42))      # comeco, distancia, cor, forca

def camada(nome_, dados=False):
    """media das passadas ja sem ruido, guardada pronta. dados = posicao e classe de cada passada (nao se tira media de posicao)"""
    arq = sorted(glob.glob(os.path.join(CACHE, nome_ + '_p[0-9][0-9].exr'))); assert arq, nome_; guard = os.path.join(CACHE, nome_ + '_limpa.npz')
    if os.path.exists(guard) and os.path.getmtime(guard) > os.path.getmtime(arq[-1]): z = np.load(guard); return {k: z[k] for k in z.files}
    ds = [pos.le(a) for a in arq]; d = {k.split('.', 1)[-1]: sum(q[k] for q in ds)/len(ds) for k in ds[0] if 'Position' not in k and 'Index' not in k}; nor = np.stack([d['Denoising Normal.' + e] for e in 'XYZ'], -1); bruto = d.get('Noisy Image', d.get('Combined')); alb = d['Denoising Albedo']; limpo = render.tira_ruido(bruto[..., :3], alb, nor); sujo = np.minimum(bruto[..., :3], limpo*3 + .2); a = d['Combined'][..., 3:] if d['Combined'].shape[-1] > 3 else np.ones_like(limpo[..., :1])
    o = dict(cor=np.maximum(limpo*.78 + sujo*.22, 0).astype(np.float32), a=np.clip(a, 0, 1).astype(np.float32), z=d['Denoising Depth.Z'].astype(np.float32) if 'Denoising Depth.Z' in d else np.zeros(limpo.shape[:2], np.float32))
    if dados:
        for i, q in enumerate(ds[:4]):
            q = {k.split('.', 1)[-1]: v for k, v in q.items()}; o['p%d' % i] = np.stack([q['Position.' + e] for e in 'XYZ'], -1).astype(np.float32); m = next(v for k, v in q.items() if 'Index' in k); o['m%d' % i] = np.rint(m.reshape(m.shape[:2] + (-1,))[..., 0]).astype(np.uint8)
    np.savez(guard, **o); return o

def moita(x, y, cel=.12, s=0): i, j = np.floor(x/cel), np.floor(y/cel); return np.modf(np.abs(np.sin(i*127.1 + j*311.7 + s*74.7)*43758.5453))[0]*2 - 1
def ruidinho(h, w, esc, s=0): return morto.campo(*np.meshgrid(np.arange(w)/esc, np.arange(h)/esc), 1., s, 3)

def mascara(f, A, B):
    """0 = quintal seco, 1 = quintal novo, por pixel. Tambem devolve o brilho da grama que acabou de nascer e a sombra da borda"""
    n = len([k for k in A if k[0] == 'p' and k[1:].isdigit()]); M = 0.; novo_ = 0.; som = 0.
    for i in range(n):
        p, c = A['p%d' % i], A['m%d' % i]; q, d = B['p%d' % i], B['m%d' % i]; chao = c == 1; usa = np.where((d == 3)[..., None], q, p); x, y, z = usa[..., 0], usa[..., 1], usa[..., 2]; r = moita(x, y)*.75 + moita(x, y, .02, 3)*.25; T = m15.hora_verde(x, y)
        m = m15.verde(f, x, y, r); cant = d == 3; m = np.where(cant, m15.suave(-1.5, 5., f - T - 9*np.clip(z, 0, 2) - 3*r), m)
        g = moita(q[..., 1]*1. + q[..., 0]*.37, q[..., 2], .85, 7)*.35 + moita(q[..., 1], q[..., 2] + q[..., 0], .11, 5)*.65; perto = (d == 4) | (c == 4); m = np.where(perto & ~chao, m15.suave(-6, 6, f - 197 - 42*g), m); fundo = ((d == 5) | (c == 5)) & ~chao & ~perto; m = np.where(fundo, m15.suave(-6, 6, f - 174 - 14*moita(q[..., 0], q[..., 1], 3.5, 9) - 14*moita(q[..., 1], q[..., 2] + q[..., 0], .3, 4)), m); fixo = (c == 2) | (c == 6); m = np.where(fixo & ~cant, m15.suave(150, 240, f), m); m = np.where((c == 0) & (d == 0), 0., m)
        M = M + m/n; e = f - T - 2.5*r; novo_ = novo_ + np.where(chao, .85 + .15*m15.suave(0, 4, e), 1.)/n; som = som + np.where(chao & (e < 0), np.exp(np.minimum(e + 1.5, 0)/.35), 0.)/n
    return M.astype(np.float32), novo_.astype(np.float32), som.astype(np.float32)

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

def termina(im, larg, f, saida, texto=None, vin=.26, expo=EXPO, cor=None):
    k = larg/1080; im = pos.lente(pos.brilho(im.astype(np.float32), limiar=3.2, forca=.11, esc=k), vin=vin); im = im if cor is None else cor(im); px = render.revela(im, expo); px = texto(px) if texto else px; px = pos.grao(px, .016, semente=int(f)*7 + 1); Image.fromarray((px*255 + .5).astype(np.uint8)).save(saida, quality=93, subsampling=0); print('SALVO', saida, flush=True); return px

def base(f, larg, placas=None):
    A0, A1, B0, B1 = placas or [camada('placa_%s_%s_%d' % (m, l, larg), l == 'cinza') for m in 'AB' for l in ('cinza', 'ouro')]; L = m15.luz(f); za, zb = distancia(A0), distancia(B0); A = com_nevoa(A0['cor'], A0['a'], za, 0)*(1 - L) + com_nevoa(A1['cor'], A1['a'], za, 1)*L; B = com_nevoa(B0['cor'], B0['a'], zb, 0)*(1 - L) + com_nevoa(B1['cor'], B1['a'], zb, 1)*L
    M, no_, so = mascara(f, A0, B0); m = M[..., None]; im = A*(1 - .55*so[..., None])*(1 - m) + B*no_[..., None]*m; a = A0['a']*(1 - m) + B0['a']*m; return por_cima(ceu_do_quadro(f, larg), im*sombra_nuvem(f, A0['p0'], larg), a), dict(A=A0, B=B0, M=M)

def frio_quente(L):
    """acerto final de cor: frio e um pouco sem cor no comeco, cheio no fim. A sombra continua azulada"""
    def c(im): return pos.satura(im, .94 + .16*L)*np.array([.965 + .035*L, 1., 1.06 - .075*L], np.float32)
    return c

def quadro(f, larg, saida, camadas_=()):
    im, _ = base(f, larg)
    for n in camadas_:
        n = '%s_q%d_%d' % (n, f, larg); c = camada(n); x0, x1, y0, y1 = [round(v*larg/1080) for v in json.load(open(os.path.join(CACHE, n + '.json')))]; h, w = min(c['a'].shape[0], im.shape[0] - y0), min(c['a'].shape[1], im.shape[1] - x0); im[y0:y0+h, x0:x0+w] = por_cima(im[y0:y0+h, x0:x0+w], c['cor'][:h, :w], c['a'][:h, :w])
    return termina(im, larg, f, saida, cor=frio_quente(m15.luz(f)))

if __name__ == '__main__': f, l = int(sys.argv[1]), int(sys.argv[2]); t = time.time(); quadro(f, l, sys.argv[3] if len(sys.argv) > 3 else os.path.join(CACHE, 'q%d_%d.jpg' % (f, l)), sys.argv[4].split(',') if len(sys.argv) > 4 and sys.argv[4] not in ('', sys.argv[1]) else ()); print('MONTAGEM %.1fs' % (time.time() - t))
