"""Cena 1, quadros 0 a 59: a gota incha, solta no 27, cai em camera lenta e bate no 56.
python gota_anima.py pano|fundo|gota|perto LARG [minutos]     retomavel: quadro pronto nao e refeito
  pano   o mundo visto do lugar da gota, em duas alturas (uma vez)
  fundo  o quintal desfocado atras dela: um quadro parado (0 a 27) e a queda (28 a 43), em meia resolucao porque ja esta fora de foco
  gota   folha e gota com fundo transparente, 0 a 43. A gota refrata a panoramica
  perto  chegada ao chao e respingo, 44 a 59: cena inteira"""
import sys, time; from adapta import *
import gota as G, cv2
from math import exp, log, radians, sin, cos, pi
from mathutils import Matrix, Vector
su = lambda a, b, v: float(m15.suave(a, b, v)); S, B_ = m15.SOLTA, m15.BATE; GX, R = mv.GOTA_X, mv.GOTA_R; Z0 = .0                                       # altura do torrao onde ela cai
BASE_F = np.array([.004, .052, .050]); CORTE_ = 44; R0, Z_0 = G.perfil(); I1 = 45; TOPO = Z_0[-1]

def teta(f):
    """a folha cede com o peso, treme, e volta como mola quando a gota solta"""
    if f <= S: return radians(2.)*su(0, 26, f) + radians(.10)*sin(f*1.15)*su(2, 14, f)
    t = f - S; return radians(-.7) + radians(2.7)*exp(-t/8.)*cos(t*.78)
def ponta(f): a = teta(f); y, z = -BASE_F[1], -BASE_F[2]; return np.array([0, y*cos(a) - z*sin(a) - y, y*sin(a) + z*cos(a) - z])
def estica(f): return .0046*su(15, S, f)
Z27 = .36 + ponta(S)[2] - estica(S); Y27 = ponta(S)[1]
def gota_z(f): return .36 + ponta(f)[2] - estica(f) if f <= S else Z27 - (Z27 - Z0 - R*.80)*min(1., (f - S)/(B_ - S))**1.75
def gota_y(f): return ponta(f)[1] if f <= S else Y27
def camera(f):
    w = .36 if f <= S else gota_z(f) + .36 - Z27 + .0030*su(S + 1, 42, f); m = Z0 + .031; s = .007; z = m + s*log(1 + exp(min((w - m)/s, 60.))); return (4.62, Y27*.5*su(6, 34, f), z, 0., .6 - 6.4*su(43, 55, f), 0., 90.)

def perfil(f):
    """pendurada: barriga que incha e pescoco que afina. Solta: esfera que vibra entre achatada e comprida e vai perdendo forca"""
    q = min(f, S); s = np.clip((Z_0 - Z_0[I1])/(TOPO - Z_0[I1]), 0, 1); inc = .91 + .09*su(0, 23, q); tr = 1 + .020*sin(q*.95)*(.35 + .65*su(8, 25, q)); e = estica(q); r = R0*(inc + (1 - inc)*s)/np.sqrt(tr); z = (Z_0 - TOPO)*(inc*tr*(1 - s) + s) + TOPO; fino = 1 - .80*su(16, S, q)*np.sin(pi*np.clip(s, 0, 1)**1.05)**1.6; r = r*fino; z = z + e*s**1.6
    if f <= S: return r, z
    a = np.linspace(-pi/2, pi/2, len(R0)); t = f - S; am = .20*exp(-t/12.)*cos(2*pi*t/8.6 + .3); c = np.sin(a); rr = R*1.03*(1 + am*(1.5*c*c - .5)); b = su(S, S + 5.5, f); return r*(1 - b) + rr*np.cos(a)*b, z*(1 - b) + rr*c*b

def corpo(r, z, m=96):
    th = np.arange(m)*2*pi/m; n = len(r); r = np.maximum(r, 1e-6); V_ = np.stack([r[:, None]*np.cos(th), r[:, None]*np.sin(th), np.repeat(z[:, None], m, 1)], -1).reshape(-1, 3); i = np.arange(n-1)[:, None]*m; j = np.arange(m)[None]; j2 = (j + 1) % m; Q = np.stack([i+j, i+j2, i+m+j2, i+m+j], -1).reshape(-1, 4); k = len(V_); V_ = np.r_[V_, [[0, 0, z[-1] + 1e-5]]]; T = np.stack([np.arange(m) + (n-1)*m, (np.arange(m)+1) % m + (n-1)*m, np.full(m, k)], 1); return V_, [Q, T]

def agua(): return bpy.data.materials.get('agua') or gr.mat_agua()
def troca(nome_, V_, F, loc, chaves=None):
    """refaz a malha do objeto neste quadro"""
    o = bpy.data.objects.get(nome_)
    if o: me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
    o = objeto(nome_, malha(nome_, V_, F, agua()), loc=loc)
    if chaves:
        for q, l in chaves: o.location = l; o.keyframe_insert('location', frame=q)
    return o

def some(*n):
    for x in n:
        o = bpy.data.objects.get(x)
        if o: bpy.data.objects.remove(o)

def poe_gota(f):
    loc = lambda q: (GX, gota_y(q), gota_z(q)); some('respingo', 'pinga', 'resto_agua', 'gota')
    fo = bpy.data.objects['folha_macro']; p0 = Vector((GX, 0, .36 + TOPO - .0034)); b = Vector(BASE_F)
    fo.rotation_mode = 'QUATERNION'
    for q in (f - 1, f, f + 1): M = Matrix.Translation(p0 + b) @ Matrix.Rotation(teta(q), 4, 'X') @ Matrix.Translation(-b); fo.location, fo.rotation_quaternion = M.translation, M.to_quaternion(); fo.keyframe_insert('location', frame=q); fo.keyframe_insert('rotation_quaternion', frame=q)
    if f <= B_: r, z = perfil(f); troca('gota', *corpo(r, z), loc(f), [(q, loc(q)) for q in (f - 1, f, f + 1)] if S < f < B_ else None)
    a = np.linspace(-pi/2, pi/2, 24)
    if f > S:                                                             # um resto de agua fica na ponta da folha, e uma gotinha do pescoco cai atras
        t = f - S; w = 1 + .30*exp(-t/6.)*cos(t*1.3); d = ponta(f); troca('resto_agua', *corpo(.0019*np.cos(a)/np.sqrt(w), .0021*w*np.sin(a), 48), (GX, d[1], .36 + TOPO - .0030 + d[2]))
        if f >= S + 2: l2 = lambda q: (GX, Y27, gota_z(q - 2.6) + .0062); w = 1 + .22*exp(-t/9.)*cos(t*1.9); troca('pinga', *corpo(.00105*np.cos(a)/np.sqrt(w), .00105*w*np.sin(a), 32), l2(f), [(q, l2(q)) for q in (f - 1, f, f + 1)])
    if f > B_: respinga(f)

def dedos(th, n, semente):
    """pontas da coroa: cada uma com lugar, largura e altura proprios. Nada de serrinha"""
    q = np.random.default_rng(semente); c = (np.arange(n) + q.uniform(-.36, .36, n))*2*pi/n; l = q.uniform(.045, .13, n); h = q.uniform(.25, 1.35, n); d = (th[:, None] - c + pi) % (2*pi) - pi; o = (h*np.exp(-(np.abs(d)/l)**1.5)).max(1); k = np.exp(-.5*(np.arange(-6, 7)/2.2)**2); return np.convolve(np.r_[o[-6:], o, o[:6]], k/k.sum(), 'valid')

def respinga(f):
    """coroa baixa e 26 goticulas; quadros 57 a 59"""
    t = f - B_; rng = np.random.default_rng(8); m = 288; th = np.arange(m)*2*pi/m; r0, h0 = [(.0112, .0078), (.0165, .0088), (.0225, .0095)][int(t) - 1]; lob2 = dedos(th, 17, 21); torto = 1 + .07*np.sin(th*2 + 1.1) + .04*np.sin(th*3 + 4) + .02*np.sin(th*7); n = 20; u = np.linspace(0, 1, n)
    rolo = lambda e: e*(1 - .62*u[:, None]) + np.sign(e)*.00055*np.exp(-((u[:, None] - .95)/.10)**2)                                         # a beira de cima junta agua: um cordao mais grosso que a parede
    ext = lambda e: np.stack([(r0*torto*(.62 + .38*u[:, None]**.7) + rolo(e) + .0040*u[:, None]**2*lob2)*c for c in (np.cos(th), np.sin(th))] + [h0*u[:, None]*(.50 + .85*lob2*u[:, None]) - .0008], -1)
    P = np.concatenate([ext(.0011), ext(-.0005)[::-1]]); k = len(P); i = np.arange(k - 1)[:, None]*m; j = np.arange(m)[None]; j2 = (j + 1) % m; V_ = P.reshape(-1, 3); F = np.stack([i+j, i+j2, i+m+j2, i+m+j], -1).reshape(-1, 4); a = (k - 1)*m + np.arange(m); b = np.arange(m); F = np.r_[F, np.stack([a, np.roll(a, -1), np.roll(b, -1), b], 1)]
    v = 26; an = np.arange(v)*2*pi/v + rng.normal(0, .12, v); vr, vz = rng.uniform(.28, .85, v), rng.uniform(.25, 1.0, v); s = t/60.; E, Fe = gr.esfera(3); Vs, Fs = [V_], [F]; c0 = len(V_); mm = Monte(); mm.poe(V_, F)
    for a_, x, y, e in zip(an, vr, vz, rng.lognormal(np.log(.00088), .42, v).clip(.0004, .0017)): mm.poe(E*e*[1, 1, 1.15] + [(.009 + x*s)*cos(a_), (.009 + x*s)*sin(a_), .004 + y*s - 4.9*s*s], Fe)
    o = objeto('respingo', mm.malha('respingo', [agua()]), loc=(GX, Y27, Z0)); [setattr(p, 'use_smooth', True) for p in o.data.polygons]

def torrao():
    """o pedaco de terra rachada onde ela cai: placas secas de 3 a 5 cm, graos e palha"""
    x, y = np.arange(4.60, 5.62, .0016), np.arange(-.36, .36, .0016); X, Y = np.meshgrid(x, y, indexing='ij'); rng = np.random.default_rng(4); c = .030; gx, gy = np.meshgrid(np.arange(4.4, 5.8, c), np.arange(-.5, .5, c), indexing='ij'); P = np.c_[gx.ravel(), gy.ravel()] + rng.uniform(-.40, .40, (gx.size, 2))*c; wx, wy = X + .012*(morto.campo(X, Y, .03, 5, 3) - .5), Y + .012*(morto.campo(X, Y, .03, 6, 3) - .5); d1, d2, q = np.full(X.shape, 9.), np.full(X.shape, 9.), np.zeros(X.shape); alt = rng.normal(0, .0016, len(P))
    for k, (a, b) in enumerate(P): d = np.hypot(wx - a, wy - b); m = d < d1; d2 = np.where(m, d1, np.minimum(d2, d)); q = np.where(m, alt[k], q); d1 = np.minimum(d1, d)
    r = m15.suave(.0004, .0036, d2 - d1); Z_ = Z0 + q*r - .0100*(1 - r) + .0030*(morto.campo(X, Y, .05, 7, 4) - .5) + .0011*(morto.campo(X, Y, .006, 8, 3) - .5) - .10*m15.suave(.20, .36, np.abs(Y)) - .10*m15.suave(5.35, 5.62, X); V_ = np.stack([X, Y, Z_], -1).reshape(-1, 3); a, b = X.shape; i = (np.arange(a-1)[:, None]*b + np.arange(b-1)).ravel(); D = np.zeros((len(V_), 4)); D[:, 0] = r.ravel(); D[:, 1] = np.hypot(X - GX, Y - Y27).ravel(); D[:, 3] = 1
    m, t = material('torrao'); ra, di, _ = separa(t, atributo(t, 'dados'), True); p = no(t, 'ShaderNodeNewGeometry'); g = ruido(t, p, 38, 6, .65); fi = ruido(t, p, 420, 5, .7); co = rampa(t, g*.6 + fi*.45, [(.30, (.150, .112, .080)), (.55, (.270, .212, .158)), (.80, (.400, .330, .255))]); co = mist(t, ra*-1. + 1., co, (.020, .014, .010)); mo = no(t, 'ShaderNodeValue'); mo.q.node.name = 'molha' if hasattr(mo, 'q') else 'molha'; ze = (di + (g - .5)*.012 - mo).faixa(-.0015, .0015, 1., 0.); fecha(t, principled(t, Base_Color=mist(t, ze, co, (.050, .034, .024)), Roughness=ze*-.62 + .94, Specular_IOR_Level=.35, Normal=relevo(t, g*.5 + fi, .55, .0012))); objeto('torrao', malha('torrao', V_, np.stack([i, i+b, i+b+1, i+1], 1), m, dict(dados=('POINT', 'FLOAT_COLOR', D)))); molha(0.)
    n = 46; px = rng.uniform(4.72, 5.5, n); py = rng.uniform(-.2, .2, n); k = np.hypot(px - GX, py) > .035; px, py = px[k], py[k]; import letreiro as L; mg = bpy.data.materials.get('grama_morta') or morto.mat_grama_morta(True); pc = pecas('palhinha', [malha('ph%d' % j, *(lambda q: (q[0], q[1], mg, dict(dados=('POINT', 'FLOAT_COLOR', q[2]))))(L.fio(np.random.default_rng(j), .035))) for j in range(6)]); espalha('palhinhas', np.c_[px, py, np.full(len(px), Z0 + .0022)], np.c_[rng.normal(0, .08, (len(px), 2)), rng.random(len(px))*6.28], rng.uniform(.4, 1.1, len(px)), rng.integers(0, 6, len(px)), pc)
def molha(v): next(n for n in bpy.data.materials['torrao'].node_tree.nodes if n.bl_idname == 'ShaderNodeValue').outputs[0].default_value = v

def poe_camera(s, f):
    o = s.camera; o.animation_data_clear(); o.data.animation_data_clear(); o.rotation_mode = 'QUATERNION'; o.data.lens = 90
    for q in (f - 1, f, f + 1): c = camera(min(q, B_) if f <= B_ else q); fr, di, ci = m15.base(c); r = Matrix(((di[0], ci[0], -fr[0]), (di[1], ci[1], -fr[1]), (di[2], ci[2], -fr[2]))).to_quaternion(); o.location = c[:3]; o.rotation_quaternion = r; o.keyframe_insert('location', frame=q); o.keyframe_insert('rotation_quaternion', frame=q)
    s.frame_set(int(f))

def cheia(larg): s = cena.monta(24, larg); s.render.fps = 30; torrao(); return s
def falta(nome_, passe=1): return not all(os.path.exists(os.path.join(CACHE, '%s_p%02d.exr' % (nome_, i))) for i in range(passe))
FUNDO = [26] + list(range(S + 1, CORTE_))

def roda(etapa, larg, minutos=8.):
    t0 = time.time(); acabou = lambda: time.time() - t0 > minutos*60
    if etapa == 'pano':
        W_ = 4096 if larg >= 1080 else 2048; fila = [(i, z) for i, z in enumerate((.36, .235)) if falta('gota_pano%d_%d' % (i, W_))]
        if not fila: return True
        s = cheia(larg); render.ajusta(s, larg, 48, 0); O = bpy.data.objects; [setattr(O[n], 'hide_render', True) for n in ('gota', 'folha_macro', 'hastes')]; O['casa'].visible_camera = False; O['casa_na_gota'].visible_camera = True; d = bpy.data.cameras.new('pano'); d.type = 'PANO'; d.panorama_type = 'EQUIRECTANGULAR'; d.clip_start = .02; d.clip_end = 4000; o = objeto('pano', d); o.rotation_euler = (pi/2, 0, -pi/2); s.camera = o; s.render.resolution_x, s.render.resolution_y = W_, W_//2
        for i, z in fila: o.location = (GX, 0, z); render.passadas(s, 'gota_pano%d_%d' % (i, W_), 48, 48, 99)
    if etapa == 'fundo':
        l = larg//2; fila = [f for f in FUNDO if falta('gota_fundo_q%d_%d' % (f, l))]
        if not fila: return True
        s = cheia(l); render.ajusta(s, l, 48, .5); [setattr(bpy.data.objects[n], 'hide_render', True) for n in ('gota', 'folha_macro')]
        for f in fila:
            if acabou(): return False
            poe_camera(s, f); render.passadas(s, 'gota_fundo_q%d_%d' % (f, l), 48, 48, 99)
    if etapa == 'gota':
        fila = [f for f in range(0, CORTE_) if falta('gota_q%d_%d' % (f, larg))]
        if not fila: return True
        s = cena.monta(24, larg); s.render.fps = 30; render.ajusta(s, larg, 48, .5); s.render.film_transparent = True; fica = ('gota', 'folha_macro', 'reflexo', 'cam')
        for o in list(bpy.data.objects):
            if not o.name.startswith(fica): bpy.data.objects.remove(o)
        from montagem import camada; W_ = 4096 if larg >= 1080 else 2048; w = bpy.data.worlds.new('pano'); s.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); e = []
        for i in (0, 1): n = t.nodes.new('ShaderNodeTexEnvironment'); n.image = render.imagem('gp%d' % i, camada('gota_pano%d_%d' % (i, W_))['cor']); e.append(n)
        mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; t.links.new(e[0].outputs[0], mx.inputs[6]); t.links.new(e[1].outputs[0], mx.inputs[7]); b = t.nodes.new('ShaderNodeBackground'); u = t.nodes.new('ShaderNodeOutputWorld'); t.links.new(mx.outputs[2], b.inputs[0]); t.links.new(b.outputs[0], u.inputs[0])
        for f in fila:
            if acabou(): return False
            mx.inputs[0].default_value = float(np.clip((.36 - gota_z(f))/.125, 0, 1)); poe_gota(f); poe_camera(s, f); render.passadas(s, 'gota_q%d_%d' % (f, larg), 48, 48, 99)
    if etapa == 'perto':
        fila = [f for f in range(CORTE_, 60) if falta('gota_perto_q%d_%d' % (f, larg))]
        if not fila: return True
        s = cheia(larg); render.ajusta(s, larg, 48, .5)
        for f in fila:
            if acabou(): return False
            poe_gota(f); molha({57: .010, 58: .016, 59: .021}.get(f, 0.)); poe_camera(s, f); render.passadas(s, 'gota_perto_q%d_%d' % (f, larg), 48, 48, 99)
    return True

def po_do_impacto(f, im):
    """anel de poeira que abre do ponto da batida e enche o quadro no ultimo quadro antes do corte"""
    if f <= B_: return im
    h, w = im.shape[:2]; t = f - B_; X, Y = np.meshgrid(np.arange(w)/w - .5, (np.arange(h) - h*.60)/w); r = np.hypot(X, Y*1.7); n = morto.campo(X*2.2 + 5, Y*2.2 + 5, .22, 9, 5); al = {1: .10, 2: .34, 3: .72}[t]; R_ = {1: .26, 2: .52, 3: .95}[t]; a = al*np.clip(1.25 - np.abs(r - R_*.7)/(R_*.75), 0, 1)*(.35 + 1.1*n); a = np.clip(a + (.32 if t == 3 else 0), 0, .93)[..., None].astype(np.float32); return im*(1 - a) + np.array((.150, .122, .098), np.float32)*(.65 + .7*n[..., None])*a

def monta(f, larg, saida):
    from montagem import camada, por_cima; from PIL import Image
    if f < CORTE_: g = camada('gota_fundo_q%d_%d' % (f if f > S else 26, larg//2))['cor']; h = larg*16//9; im = cv2.resize(g, (larg, h), interpolation=cv2.INTER_CUBIC); c = camada('gota_q%d_%d' % (f, larg)); im = por_cima(np.maximum(im, 0), c['cor'], c['a'])
    else: im = camada('gota_perto_q%d_%d' % (f, larg))['cor']
    im = po_do_impacto(f, im).astype(np.float32); im = pos.lente(pos.brilho(im, forca=.20, esc=larg/1080), vin=.30); px = render.revela(cena.gota_(im), 1.1); px = pos.grao(px, .0112, semente=int(f)*7 + 1); Image.fromarray((px*255 + .5).astype(np.uint8)).save(saida, quality=93, subsampling=0); return px

if __name__ == '__main__': a = sys.argv; t = time.time(); ok = roda(a[1], int(a[2]), float(a[3]) if len(a) > 3 else 8.); print('OK' if ok else 'PAUSA', 'GOTA %s %.1fs' % (a[1], time.time() - t), flush=True)
