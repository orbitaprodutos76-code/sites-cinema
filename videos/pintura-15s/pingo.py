"""Cena 1: a gota e uma camada separada. O bairro visto da posicao dela vira panoramica em preto e branco, e e isso que aparece refletido na tinta.
python pingo.py pano 12          o que a gota reflete (uma vez por trecho da queda)
python pingo.py gota LARG AM 12  a gota e as goticulas, fundo transparente
python pingo.py monta 12 LARG saida.jpg"""
import sys, time; from adapta import *
import bairro as B, onda as O, filme as F
from jardim import ceu
from mathutils import Vector

def pano(f):
    g = os.path.join(CACHE, 'reflexo_q%d.npy' % f)
    if os.path.exists(g): return
    s = B.cena(f); c = bpy.data.cameras.new('p'); c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR'; c.clip_start = .05; c.clip_end = 5000; render.ajusta(s, 2048, 16, 0); s.render.film_transparent = False; s.render.resolution_x, s.render.resolution_y = 2048, 1024; s.camera = objeto('p', c, loc=tuple(mp.gota(f)), rot=(pi/2, 0, -pi/2)); render.passadas(s, 'refl_q%d' % f, 16, 16, 99)
    a = pos.le(os.path.join(CACHE, 'refl_q%d_p00.exr' % f)); im = a[next(k for k in a if k.endswith('Combined'))][..., :3]; np.save(g, F.pb(im.astype(np.float32)))

def corpo(f, R, sem, rabo=True):
    """gota de tinta num perfil so, sem pescoco: z = R cos t, r = R sen t sen(t/2)^m, ponta em cima. m vai a zero no quadro 20 (vira bola) e o volume nao muda. Oscila entre achatada e comprida. Eixo z = para baixo"""
    n, m_ = 300, 200; m = float(np.interp(f, [0, 6, 12, 20], [1.6, 1.3, .8, 0.])) if rabo else 0.; t = np.linspace(0, pi, n); z, r = np.cos(t), np.sin(t)*np.sin(t/2)**m; vol = -np.sum((r[1:]**2 + r[:-1]**2)/2*np.diff(z))*pi; e = (4*pi/3/vol)**(1/3); z, r = z*e, r*e
    amp = .06 + (.02 - .06)*min(f/58., 1); a2 = amp*cos(f*2*pi/11. + sem); r, z = r*(1 - .5*a2), z*(1 + a2); ph = np.arange(m_)*2*pi/m_; el = 1 + .010*np.cos(2*ph + .3 + f*.13)
    P = np.stack([r[:, None]*np.cos(ph)*el, r[:, None]*np.sin(ph)*el, np.repeat(-z[:, None], m_, 1)], -1).reshape(-1, 3)*R; i = np.arange(n - 1)[:, None]*m_; j = np.arange(m_)[None]; return P, np.stack([i+j, i+m_+j, i+m_+(j+1) % m_, i+(j+1) % m_], -1).reshape(-1, 4)

def mat_tinta():
    """tinta grossa: cor cheia, pele lisa, um pouco de luz atravessando a beira"""
    m, t = material('tinta_gota'); g = ruido(t, no(t, 'ShaderNodeTexCoord', saida=3), 60., 2, .4); fecha(t, principled(t, Base_Color=tuple(TINTA*[1., .97, 1.]), Roughness=.10, Specular_IOR_Level=.30, Subsurface_Weight=.35, Subsurface_Radius=(1., .55, .12), Subsurface_Scale=.0035, Coat_Weight=.7, Coat_Roughness=.012, Coat_IOR=1.45, Normal=relevo(t, g, .025, .0004))); return m

def espelho(a):
    """o que a tinta espelha: ceu contido e horizonte macio, para a linha reta nao partir a gota em duas cores. O desenho da rua e da casa continua"""
    import cv2; a = a/(1 + .9*np.maximum(a, 0)); h = a.shape[0]; m = cv2.GaussianBlur(a, (0, 0), sigmaX=h*.012, sigmaY=h*.050, borderType=cv2.BORDER_REFLECT); return (m*.62 + a*.38).astype(np.float32)

def anda(o, f, dq):
    """a gota cai junto com a camera: sem as chaves, o borrao de movimento apaga ela"""
    for q in (f - 1, f, f + 1): q = max(q, 0); o.location = tuple(mp.gota(q) + dq(q)); o.keyframe_insert('location', frame=q)

PANOS = [0, 26, 44, 58, 67]
def vizinhos(f):
    """as duas panoramicas em volta do quadro e quanto ja passou de uma para a outra. A imagem parada do 12 tem a sua"""
    if os.path.exists(os.path.join(CACHE, 'reflexo_q%d.npy' % f)): return f, f, 0.
    a = max(p for p in PANOS if p <= f); b = min([p for p in PANOS if p >= f] or [a]); return a, b, (f - a)/max(b - a, 1)
def le_reflexo(f): a, b, u = vizinhos(f); A = np.load(os.path.join(CACHE, 'reflexo_q%d.npy' % a)); return A if a == b else A*(1 - u) + np.load(os.path.join(CACHE, 'reflexo_q%d.npy' % b))*u

def cena(f):
    s = zera(); s.render.fps = 30; m = mat_tinta(); g = mp.gota(f); v = mp.gota(f + .5) - mp.gota(max(f - .5, 0)); v /= np.linalg.norm(v); e = v*.35 + np.array([0, 0, -.65]); q = Vector(e/np.linalg.norm(e)).to_track_quat('Z', 'Y'); P, Fa = corpo(f, mp.GOTA_R, 0.); o = objeto('gota', malha('gota', P, Fa, m), loc=tuple(g)); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q; anda(o, f, lambda q: 0.)
    c = mp.camera(f); fr, di, ci = mp.base(c)
    for k, (a, b, d, r) in enumerate(((-.021, .034, .020, .0017), (.024, .047, .050, .0011), (.017, -.040, .035, .0013), (-.026, -.018, .075, .0020))):            # goticulas: a mais de 3 cm, giram um nada em volta da grande
        P, Fa = corpo(f + 17*k, r, 1.3*k, False); o = objeto('gotinha%d' % k, malha('gt%d' % k, P, Fa, m))
        def dq(q, a=a, b=b, d=d, k=k): fr, di, ci = mp.base(mp.camera(q)); w = q*.006 + k; return di*(a + .0015*sin(w)) + ci*(b - .00016*q) + fr*d
        anda(o, f, dq)
    fr, di, ci = mp.base(c); w = bpy.data.worlds.new('refl'); s.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); n = t.nodes.new('ShaderNodeTexEnvironment'); n.image = render.imagem('refl', refl_ := le_reflexo(f)); co = no(t, 'ShaderNodeTexCoord', saida=0); liga(t, n.inputs[0], co)
    # o que a tinta espelha: a casa esta na frente da gota e so apareceria espremida na beirada. No reflexo o bairro gira meia volta, para a casa cair na barriga dela. E um pequeno brilho de janela de luz
    n2 = t.nodes.new('ShaderNodeTexEnvironment'); n2.image = render.imagem('espelho', espelho(refl_)); liga(t, n2.inputs[0], no(t, 'ShaderNodeMapping', i0=co, i2=(0, 0, pi))); h_ = -fr - di*.36 + ci*.03; h_ /= np.linalg.norm(h_); lz = -2*float(h_@fr)*h_ + fr; l = bpy.data.lights.new('janela', 'SUN'); l.energy = 1.0; l.angle = radians(9.5); o = objeto('janela', l); o.visible_diffuse = False; o.rotation_euler = Vector(lz).to_track_quat('Z', 'Y').to_euler(); esp = V(t, n2.outputs[0]); gl = no(t, 'ShaderNodeLightPath', saida='Is Glossy Ray'); bg = no(t, 'ShaderNodeBackground', Color=mist(t, gl, V(t, n.outputs[0]), esp), Strength=gl*-.40 + 1.60); ou = t.nodes.new('ShaderNodeOutputWorld'); t.links.new(bg.q, ou.inputs[0]); w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 512
    B.camera(s, f, foco=mp.GOTA_D - mp.GOTA_R*.5, fstop=22.); O.completa(s); s.frame_set(int(f)); return s

def foto(f, larg, am): s = cena(f); render.ajusta(s, larg, 32, .5); s.render.film_transparent = True; return render.passadas(s, 'gota_q%d_%d' % (f, larg), am, 32, 8)

def disco(im, d):
    import cv2; r = d/2; n = int(np.ceil(r))*2 + 1; y, x = np.mgrid[:n, :n] - n//2; k = np.clip(r + .5 - np.hypot(x, y), 0, 1).astype(np.float32); return cv2.filter2D(im.astype(np.float32), -1, k/k.sum(), borderType=cv2.BORDER_REPLICATE)
DESFOQUE = 15.          # px em 1080. A conta da lente a f/22 da 26: a casa sumiria
def sombra(f, larg):
    """a gota chegando: mancha macia embaixo dela, que fecha e escurece ate encostar"""
    alt = float((mp.gota(f) - mp.P0)@np.array([-.76, 0, 1.])/np.hypot(.76, 1.)) - mp.GOTA_R
    if alt > .09: return 1.
    c = mp.camera(f); x, y, z = mp.projeta(mp.P0, c); k = larg/W; e = c[6]/mp.SENSOR*H*k/float(z); r = (mp.GOTA_R*.80 + max(alt, 0)*.75)*e; X, Y = np.meshgrid(np.arange(larg) + .5 - float(x)*k, np.arange(larg*H//W) + .5 - float(y)*k); d2 = X*X + (Y*1.25)**2; return (1 - .82*(mp.GOTA_R/(mp.GOTA_R + max(alt, 0)*1.1))**1.5*np.exp(-d2/(2*(r*.75)**2)))[..., None].astype(np.float32)
def monta(f, larg, saida, fundo=540):
    import cv2; im, a, ce, c = F.base(f, fundo); im = im + ce*(1 - a); im = im*sombra(f, fundo); z = np.where(F.dist(c) > 0, F.dist(c), 300.); z = cv2.GaussianBlur(z.astype(np.float32), (0, 0), 2.); q = np.clip((z - mp.GOTA_D)/z, 0, 1); niv = np.linspace(0, 1, 6); pilha = [im.astype(np.float32)] + [disco(im, DESFOQUE*v*fundo/1080.) for v in niv[1:]]; t = np.clip(q*5, 0, 4.999); i0 = t.astype(int); u = (t - i0)[..., None].astype(np.float32); P = np.stack(pilha); yy, xx = np.indices(i0.shape); im = P[i0, yy, xx]*(1 - u) + P[i0 + 1, yy, xx]*u
    im = cv2.resize(im, (larg, larg*H//W), interpolation=cv2.INTER_CUBIC); g = camada('gota_q%d_%d' % (f, larg)); im = im*(1 - g['a']) + g['cor']; return F.acaba(im, larg, f, saida, .95)
W, H = mp.W, mp.H
if __name__ == '__main__':
    a = sys.argv[1:]; t = time.time()
    if a[0] == 'pano': [pano(int(f)) for f in a[1:]]
    elif a[0] == 'gota': [foto(int(f), int(a[1]), int(a[2])) for f in a[3:]]
    elif a[0] == 'monta': monta(int(a[1]), int(a[2]), a[3])
    print('PRONTO %s %.1fs' % (' '.join(a), time.time() - t), flush=True)
