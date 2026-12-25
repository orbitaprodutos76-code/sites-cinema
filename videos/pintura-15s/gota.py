"""Cena 1: a gota e uma camada separada. O bairro visto da posicao dela vira panoramica em preto e branco, e e isso que aparece refletido na tinta.
python gota.py pano 12          o que a gota reflete (uma vez por trecho da queda)
python gota.py gota LARG AM 12  a gota e as goticulas, fundo transparente
python gota.py monta 12 LARG saida.jpg"""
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
    """gota de tinta: barriga embaixo e um rabicho fino em cima, que se recolhe ate o 14. Oscila entre achatada e comprida. Eixo z = para baixo"""
    n, m = 300, 200; amp = .06 + (.02 - .06)*min(f/58., 1); a2 = amp*cos(f*2*pi/11. + sem); a3 = amp*.35*sin(f*2*pi/6.2 + sem*2); k = max(0., 1 - f/14.)**.55 if rabo else 0.; topo = 1 + 2.1*k; t_ = (1 - np.cos(np.linspace(0, pi, n)))/2; h = -1 + (1 + topo)*t_; r = np.sqrt(np.clip(1 - np.minimum(np.abs(h), 1)**2, 0, 1))
    if k > 0: h0 = 1 - .27*k**.5; r0 = np.sqrt(1 - h0*h0); fio = r0*np.exp(-(h - h0)*h0/r0**2) + .028*np.clip((h - h0)/.5, 0, 1); fio = fio*np.sqrt(np.clip(1 - np.clip((h - topo + .12)/.12, 0, 1)**2, 0, 1)); r = np.where(h > h0, fio, r)       # sai da bola na mesma inclinacao e afina: sem quina
    x = np.clip(h, -1, 1); r = r*(1 - .5*a2*(1 - .6*x) + a3*.4*x); z = -h*(1 + a2*np.where(h < 1, 1, .6)); ph = np.arange(m)*2*pi/m; el = 1 + .010*np.cos(2*ph + .3 + f*.13); torto = .10*k*np.clip(h - 1, 0, 9)**1.5
    P = np.stack([r[:, None]*np.cos(ph)*el + torto[:, None], r[:, None]*np.sin(ph)*el, np.repeat(z[:, None], m, 1)], -1).reshape(-1, 3)*R; i = np.arange(n - 1)[:, None]*m; j = np.arange(m)[None]; return P, np.stack([i+j, i+(j+1) % m, i+m+(j+1) % m, i+m+j], -1).reshape(-1, 4)

def mat_tinta():
    """tinta grossa: cor cheia, pele lisa, um pouco de luz atravessando a beira"""
    m, t = material('tinta_gota'); g = ruido(t, no(t, 'ShaderNodeTexCoord', saida=3), 60., 2, .4); fecha(t, principled(t, Base_Color=tuple(TINTA*[1., .97, 1.]), Roughness=.10, Specular_IOR_Level=.60, Subsurface_Weight=.35, Subsurface_Radius=(1., .55, .12), Subsurface_Scale=.0035, Coat_Weight=1., Coat_Roughness=.008, Coat_IOR=1.5, Normal=relevo(t, g, .025, .0004))); return m

def anda(o, f, dq):
    """a gota cai junto com a camera: sem as chaves, o borrao de movimento apaga ela"""
    for q in (f - 1, f, f + 1): q = max(q, 0); o.location = tuple(mp.gota(q) + dq(q)); o.keyframe_insert('location', frame=q)

def cena(f):
    s = zera(); s.render.fps = 30; m = mat_tinta(); g = mp.gota(f); v = mp.gota(f + .5) - mp.gota(max(f - .5, 0)); v /= np.linalg.norm(v); e = v*.35 + np.array([0, 0, -.65]); q = Vector(e/np.linalg.norm(e)).to_track_quat('Z', 'Y'); P, Fa = corpo(f, mp.GOTA_R, 0.); o = objeto('gota', malha('gota', P, Fa, m), loc=tuple(g)); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q; anda(o, f, lambda q: 0.)
    c = mp.camera(f); fr, di, ci = mp.base(c)
    for k, (a, b, d, r) in enumerate(((-.021, .034, .020, .0017), (.024, .047, .050, .0011), (.017, -.040, .035, .0013), (-.026, -.018, .075, .0020))):            # goticulas: a mais de 3 cm, giram um nada em volta da grande
        P, Fa = corpo(f + 17*k, r, 1.3*k, False); o = objeto('gotinha%d' % k, malha('gt%d' % k, P, Fa, m))
        def dq(q, a=a, b=b, d=d, k=k): fr, di, ci = mp.base(mp.camera(q)); w = q*.006 + k; return di*(a + .0015*sin(w)) + ci*(b - .00016*q) + fr*d
        anda(o, f, dq)
    fr, di, ci = mp.base(c); w = bpy.data.worlds.new('refl'); s.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); n = t.nodes.new('ShaderNodeTexEnvironment'); n.image = render.imagem('refl', np.load(os.path.join(CACHE, 'reflexo_q%d.npy' % f))); co = no(t, 'ShaderNodeTexCoord', saida=0); liga(t, n.inputs[0], co)
    # o que a tinta espelha: a casa esta na frente da gota e so apareceria espremida na beirada. No reflexo o bairro gira meia volta, para a casa cair na barriga dela. E um pequeno brilho de janela de luz
    n2 = t.nodes.new('ShaderNodeTexEnvironment'); n2.image = n.image; liga(t, n2.inputs[0], no(t, 'ShaderNodeMapping', i0=co, i2=(0, 0, pi))); lz = -fr*.80 - di*.42 + ci*.62; lz /= np.linalg.norm(lz); X_, Y_, Z_ = separa(t, co); ponto = (X_*float(lz[0]) + Y_*float(lz[1]) + Z_*float(lz[2])).faixa(.9950, .9970); esp = mist(t, ponto, V(t, n2.outputs[0]), (60., 60., 62.)); gl = no(t, 'ShaderNodeLightPath', saida='Is Glossy Ray'); bg = no(t, 'ShaderNodeBackground', Color=mist(t, gl, V(t, n.outputs[0]), esp), Strength=gl*.25 + 1.); ou = t.nodes.new('ShaderNodeOutputWorld'); t.links.new(bg.q, ou.inputs[0]); w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 512
    B.camera(s, f, foco=mp.GOTA_D - mp.GOTA_R*.5, fstop=22.); O.completa(s); s.frame_set(int(f)); return s

def foto(f, larg, am): s = cena(f); render.ajusta(s, larg, 32, .5); s.render.film_transparent = True; return render.passadas(s, 'gota_q%d_%d' % (f, larg), am, 32, 8)

def disco(im, d):
    import cv2; r = d/2; n = int(np.ceil(r))*2 + 1; y, x = np.mgrid[:n, :n] - n//2; k = np.clip(r + .5 - np.hypot(x, y), 0, 1).astype(np.float32); return cv2.filter2D(im.astype(np.float32), -1, k/k.sum(), borderType=cv2.BORDER_REPLICATE)
DESFOQUE = 15.          # px em 1080. A conta da lente a f/22 da 26: a casa sumiria
def monta(f, larg, saida, fundo=540):
    import cv2; im, a, ce, _ = F.base(f, fundo); im = im + ce*(1 - a); im = disco(im, DESFOQUE*fundo/1080.); im = cv2.resize(im, (larg, larg*H//W), interpolation=cv2.INTER_CUBIC); g = camada('gota_q%d_%d' % (f, larg)); im = im*(1 - g['a']) + g['cor']; return F.acaba(im, larg, f, saida, .95)
W, H = mp.W, mp.H
if __name__ == '__main__':
    a = sys.argv[1:]; t = time.time()
    if a[0] == 'pano': [pano(int(f)) for f in a[1:]]
    elif a[0] == 'gota': [foto(int(f), int(a[1]), int(a[2])) for f in a[3:]]
    elif a[0] == 'monta': monta(int(a[1]), int(a[2]), a[3])
    print('PRONTO %s %.1fs' % (' '.join(a), time.time() - t), flush=True)
