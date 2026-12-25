"""Rascunho do voo: liga movimento_voo.py na cena que ja existe, sem editar nada de la.
python cena_voo.py LARG AMOSTRAS 0,24,44 [minutos]        ou  0-449  ou  0-449/2        -> cache/rua_qF_LARG_p00.exr"""
import os, sys, time, inspect
VOO = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('CACHE', os.path.join(VOO, 'cache')); sys.path[:0] = [os.path.dirname(VOO), VOO]
from adapta import *
import movimento_voo as mv
mp.camera, mp.raio, mp.largura, mp.luz, mp.P0, mp.IMPACTO = mv.camera, mv.raio, (lambda f: mv.larg(float(mv.raio(f)))), mv.luz, mv.P0, 42          # as pecas antigas perguntam tudo a mp
import onda as O

def grupo():
    """a onda antiga, com o canto esquerdo da casa por ultimo"""
    g = bpy.data.node_groups.get('ONDA')
    if g: return g
    g = bpy.data.node_groups.new('ONDA', 'ShaderNodeTree'); g.interface.new_socket('ruido', in_out='INPUT', socket_type='NodeSocketFloat')
    for n in ('cor', 'q', 'l'): g.interface.new_socket(n, in_out='OUTPUT', socket_type='NodeSocketFloat')
    e, s = g.nodes.new('NodeGroupInput'), g.nodes.new('NodeGroupOutput'); r, l = [no(g, 'ShaderNodeValue') for _ in range(2)]; r.q.node.name, l.q.node.name = 'RAIO', 'LARG'; p = no(g, 'ShaderNodeNewGeometry'); y = separa(g, p)[1]
    d = no(g, 'ShaderNodeVectorMath', {'operation': 'DISTANCE'}, saida=1, i0=p, i1=tuple(float(v) for v in mv.P0)) + (y - 5.5).max(0.).min(6.)*1.95; q = r - d + l*V(g, e.outputs[0])*.8; c = ((q + l)/(l*1.15)).faixa(0., 1.)
    for i, v in enumerate((c, q, l)): g.links.new(v.q, s.inputs[i])
    return g
O.grupo = grupo
def dist_onda(P): return np.linalg.norm(P - mv.P0, axis=1) + 1.95*np.clip(P[:, 1] - 5.5, 0, 6)
import bairro as B, sequencia as Q
def refaz(f_, *trocas):
    s = inspect.getsource(getattr(B, f_))
    for a, b in trocas: assert a in s, a; s = s.replace(a, b)
    B.__dict__['dist_onda'] = dist_onda; exec(s, B.__dict__)
refaz('lascas', ('np.linalg.norm(P - mp.P0, axis=1)', 'dist_onda(P)')); refaz('gramado', ('(7.2, 15., 36.)', '(0., 5., 18.)'))                    # grama mais rala: e rascunho

def simples(nome_, cor, rug=.5, aov=None, esp=.4):
    m, t = material(nome_); fecha(t, principled(t, Base_Color=cor, Roughness=rug, Specular_IOR_Level=esp)); O.grava(t, O.onda(t, 0.)[0] if aov is None else aov); return m
def chapa(nome_, x, y0, y1, z0, z1, m):
    """retangulo de frente para a rua. u anda da esquerda para a direita de quem olha"""
    me = malha(nome_, [(x, y1, z0), (x, y0, z0), (x, y0, z1), (x, y1, z1)], [(0, 1, 2, 3)], m); u = me.uv_layers.new(name='uv'); u.data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1]); return objeto(nome_, me)
def textura(t, im, sem_cor=False): return no(t, 'ShaderNodeTexImage', {'image': im, 'extension': 'EXTEND'}, Vector=no(t, 'ShaderNodeTexCoord', saida=2))

def desenha_aviso():
    from PIL import Image, ImageDraw, ImageFont
    w, h = 525, 1200; im = Image.new('RGB', (w, h), '#F8F5EC'); d = ImageDraw.Draw(im); d.rectangle((0, 0, w, 470), fill=P_['cores']['tinta']); d.ellipse((w/2 - 105, 90, w/2 + 105, 300), fill='#2A2A28')
    def linha(t, y, larg, alt, fonte, cor):
        k = next(k for k in range(400, 10, -2) if (lambda b: b[2] - b[0] <= larg and b[3] - b[1] <= alt)(ImageFont.truetype(os.path.join(FONTES, fonte), k).getbbox(t))); d.text((w/2, y), t, font=ImageFont.truetype(os.path.join(FONTES, fonte), k), fill=cor, anchor='mm')
    linha(P_['nome'], 650, 440, 170, 'ArchivoCond-Black.ttf', P_['cor_do_nome']); linha(P_['servico'], 800, 430, 60, 'Montserrat-800.ttf', P_['cor_do_nome']); linha(P_['telefone'], 1050, 430, 60, 'Montserrat-600.ttf', P_['cor_do_nome']); p = os.path.join(CACHE, 'aviso.png'); im.save(p); return p

def pecas_da_porta():
    y, z, l, a = mv.PLACA['y'], mv.PLACA['z'], mv.PLACA['larg']/2, mv.PLACA['alt']/2; m, t = material('aviso'); fecha(t, principled(t, Base_Color=textura(t, bpy.data.images.load(desenha_aviso())), Roughness=.55, Specular_IOR_Level=.3)); O.grava(t, 1.); chapa('aviso', 29.950, y - l, y + l, z - a, z + a, m)
    M = Monte(); a_ = np.arange(20)*2*pi/20; per = [(30.03, .012), (29.965, .012), (29.955, .022), (29.930, .026), (29.912, .020), (29.906, .0)]; V_ = np.concatenate([np.c_[np.full(20, x), y + r*np.cos(a_), z + a*.68 + r*np.sin(a_)] for x, r in per]); i = np.arange(5)[:, None]*20; j = np.arange(20)[None]; M.poe(V_, np.stack([i + j, i + 20 + j, i + 20 + (j+1) % 20, i + (j+1) % 20], -1).reshape(-1, 4)); m, t = material('macaneta'); fecha(t, principled(t, Base_Color=(.32, .25, .14), Metallic=1., Roughness=.32)); O.grava(t, O.onda(t, 0.)[0]); objeto('macaneta', M.malha('macaneta', [m], True))
    # faixa antiga com as marcas a lapis
    F = mv.FAIXA; m, t = material('faixa'); p = no(t, 'ShaderNodeNewGeometry'); x_, y_, z_ = separa(t, p); im = bpy.data.images.load(os.path.join(os.path.dirname(VOO), 'sombra', 'marcas.png')); im.colorspace_settings.name = 'Non-Color'; topo = no(t, 'ShaderNodeValue'); topo.q.node.name = 'TOPO'
    c = mist(t, ruido(t, p, 14, 5, .62).faixa(.35, .68), (.47, .385, .245), (.36, .280, .165)); c = mist(t, ruido(t, p, 46, 4, .6).faixa(.60, .66)*.5, c, (.30, .215, .13)); c = mist(t, separa(t, textura(t, im), True)[0]*(z_ < topo)*.97, c, (.006, .006, .007)); fecha(t, principled(t, Base_Color=c, Roughness=.7, Specular_IOR_Level=.3)); O.grava(t, O.onda(t, 0.)[0]); chapa('faixa', 29.9435, F['y'] - F['larg']/2, F['y'] + F['larg']/2, F['z'][0], F['z'][1], m)

def sem_veneziana_do_meio(o):
    import bmesh
    me = o.data; k = [i for i, m in enumerate(me.materials) if m.name.split('.')[0] in ('veneziana', 'venez_p')]; b = bmesh.new(); b.from_mesh(me); fora = [q for q in b.faces if q.material_index in k and q.calc_center_median().x < -3.5 and abs(q.calc_center_median().y) < 1.72]; print('venezianas do meio: %d faces fora' % len(fora)); bmesh.ops.delete(b, geom=fora, context='FACES'); b.to_mesh(me); b.free(); me.update()

def sem_correio():
    """a caixa de correio deste lote ficava no meio do quadro na meia volta"""
    import bmesh
    me = bpy.data.objects['miudezas'].data; b = bmesh.new(); b.from_mesh(me); fora = [q for q in b.faces if (lambda c: abs(c.x - 18.97) < .7 and abs(c.y - 8.4) < .7)(q.calc_center_median())]; bmesh.ops.delete(b, geom=fora, context='FACES'); b.to_mesh(me); b.free(); me.update(); print('caixa de correio: %d faces fora' % len(fora))

def fita(f):
    """fita azul: desenrola de cima para baixo no comeco do recuo; na camera lenta solta de baixo para cima, enrolando para fora, e vai embora"""
    o = bpy.data.objects.get('fita')
    if o: me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
    if not 46 <= f < 268: return
    m = bpy.data.materials.get('fita_azul') or simples('fita_azul', tuple(FITA), .55); z0, z1 = mv.FAIXA['z'][0] - .02, mv.FAIXA['z'][1] + .02; l = mv.FAIXA['larg']/2 + .004; x = 29.9415
    if f < 200: z = z1 + (z0 - z1)*float(mv.e(45, 57, f)); P = [(x, z1), (x, min(z, z1 - .004))]
    else:
        d = max(mv.descola(f), z0); s = np.linspace(0, max(min(d, z1) - z0, 0), 40); R = .045; a = np.minimum(s/R, 2.35); r = s - a*R; go = max(0., (mv.tau(f) - mv.tau(243))/30); P = [(x, z1)] if d < z1 else []; P += [(x - (R*(1 - cos(q)) + e*sin(q)) - .9*go, min(d, z1) - R*sin(q) - e*cos(q) + 1.5*go - .8*go*go + .03*sin(e*9 + go*8)) for q, e in zip(a, r)]
    P = np.array(P); n = len(P)
    if n < 2: return
    V_ = np.concatenate([np.c_[P[:, 0], np.full(n, mv.FAIXA['y'] + s_*l), P[:, 1]] for s_ in (1, -1)]); i = np.arange(n - 1); objeto('fita', malha('fita', V_, np.stack([i, i + 1, i + 1 + n, i + n], 1), m))

_v = {}
def voando(f):
    """lascas soltas perto da lente enquanto a frente da tinta passa: nascem na parede quando a cor chega e caem no tempo do mundo"""
    o = bpy.data.objects.get('voando')
    if o: g = o.modifiers[0].node_group; me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me); bpy.data.node_groups.remove(g)
    if not 98 <= f <= 262: return
    if not _v:
        r = np.random.default_rng(21); n = 1500; y = r.uniform(1.2, 8., n); z = r.uniform(.55, 3.0, n); P = np.c_[np.full(n, 29.95), y, z]; q = np.arange(60, 300); R = np.array([float(mv.raio(k)) for k in q]); _v.update(P=P, t0=np.interp(np.interp(dist_onda(P) - .05, R, q), mv._q, mv._tau), v=np.c_[-r.gamma(2.2, .42, n), r.normal(-.35, .45, n), r.normal(.55, .55, n)], g=r.normal(0, 3., (n, 3)), r0=r.uniform(0, 6.28, (n, 3)), e=r.lognormal(np.log(.027), .5, n).clip(.009, .070), k=r.integers(0, 8, n))
    t = (mv.tau(f) - _v['t0'])/30; v = (t > 0) & (t < 4.); t = t[v][:, None]; P = _v['P'][v] + _v['v'][v]*(1 - np.exp(-1.5*t))/1.5 - np.array([0, 0, 1.])*.62*(t - (1 - np.exp(-3*t))/3) + .05*np.sin(_v['r0'][v] + 2.4*t); ok = P[:, 2] > .37
    if ok.any(): espalha('voando', P[ok], (_v['r0'][v] + _v['g'][v]*t)[ok], (_v['e'][v]*np.clip(t[:, 0]*12, 0, 1))[ok], _v['k'][v][ok], bpy.data.collections['lascas'])

def camera_viva(s):
    from mathutils import Matrix
    d = bpy.data.cameras.new('cam'); d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.sensor_width = 20.25; d.clip_start = .004; d.clip_end = 5000; d.dof.use_dof = True; o = objeto('cam', d); o.rotation_mode = 'QUATERNION'; ant = None; s.camera = o
    for q in range(0, 451):
        c = mv.camera(q); fr, di, ci = mv.base(c); r = Matrix(((di[0], ci[0], -fr[0]), (di[1], ci[1], -fr[1]), (di[2], ci[2], -fr[2]))).to_quaternion()
        if ant is not None and r.dot(ant) < 0: r.negate()
        ant = r; o.location = c[:3]; o.rotation_quaternion = r; d.lens = c[6]; d.dof.focus_distance = mv.foco(q); [o.keyframe_insert(k, frame=q) for k in ('location', 'rotation_quaternion')]; d.keyframe_insert('lens', frame=q); d.dof.keyframe_insert('focus_distance', frame=q)

def mundo(f0):
    t = time.time(); s = zera(); s.render.fps = 30; O.quadro(f0); cams = [mv.camera(f) for f in range(52, 450, 6)] + [mv.camera(449)]; sem_veneziana_do_meio(B.casa_principal()); pecas_da_porta(); B.lascas(f0); B.vizinhas(); B.ruas(); B.miudezas(); sem_correio(); B.gramado(cams); B.plantas(cams); Q.luz_viva(s); camera_viva(s); bpy.data.materials['telha_p'].node_tree.nodes['AMARELO'].outputs[0].default_value = 0.; print('MUNDO %.0fs' % (time.time() - t), flush=True); return s
def poe(s, f):
    O.quadro(f); Q.acende(s, mv.luz(f)); fita(f); voando(f); bpy.data.materials['faixa'].node_tree.nodes['TOPO'].outputs[0].default_value = 9. if f > 290 else 1.415
    if 44 <= f <= 262: B.lascas(f)
    s.camera.data.dof.aperture_fstop = mv.diafragma(f); O.completa(s); s.frame_set(int(f))

if __name__ == '__main__':
    larg, am = int(sys.argv[1]), int(sys.argv[2]); q = sys.argv[3]; mi = float(sys.argv[4]) if len(sys.argv) > 4 else 8.; fs = []
    for p in q.split(','): p, k = (p.split('/') + ['1'])[:2]; a, b = (p.split('-') + [p])[:2]; fs += list(range(int(a), int(b) + 1, int(k)))
    arq = lambda f: os.path.join(CACHE, 'rua_q%d_%d_p00.exr' % (f, larg)); fila = [f for f in fs if not os.path.exists(arq(f))]; t0 = time.time()
    if not fila: print('NADA A FAZER'); sys.exit()
    s = mundo(fila[0]); render.ajusta(s, larg, am or 8, .5); s.render.film_transparent = True; s.view_layers[0].use_pass_position = True; s.cycles.diffuse_bounces = 1; s.cycles.max_bounces = 4; s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'; s.cycles.denoising_prefilter = 'FAST'
    for f in fila:
        if time.time() - t0 > mi*60: print('PAUSA', flush=True); break
        if os.path.exists(arq(f)): continue
        t = time.time(); poe(s, f); t1 = time.time(); s.cycles.samples = am or (8 if f < 58 or 194 < f < 252 or f > 326 and f < 390 else 12); s.cycles.seed = 1000 + f; s.render.filepath = arq(f)[:-4] + '_tmp.exr'; bpy.ops.render.render(write_still=True); os.replace(s.render.filepath, arq(f)); print('Q %d %.1fs (preparo %.1f)' % (f, time.time() - t, t1 - t), flush=True)
