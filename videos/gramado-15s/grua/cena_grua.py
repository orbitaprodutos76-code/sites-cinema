"""A camera nova dentro do quintal de verdade: um mundo montado uma vez, a camera e o que se mexe trocados a cada quadro.
python cena_grua.py A 360 16 0-289      A = seco no ceu cinza (quadros 0 a 289)
python cena_grua.py B 360 16 237-390    B = verde no sol (237 a 390). Na virada, os dois sao fotografados e a montagem mistura
Todo numero de camera, tempo e texto vem de movimento_grua.py. Quadro ja feito e pulado: se cair, rode de novo."""
import os, sys, time, json
AQ = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('CACHE', os.path.join(AQ, 'cache')); sys.path[:0] = [AQ, os.path.dirname(AQ)]
from adapta import *
import movimento_grua as g
from math import pi, sin, cos
from mathutils import Matrix
m15.CAM = g.camera(150); m15.TEXTO_X = g.TX
import quintal as Q, letreiro as L, cortador as C
CAMS = np.array([g.camera(f) for f in range(g.N)]); TAU = np.array([g.tau(f) for f in range(-1, 461)])
OBTURA = .25                                                             # 90 graus, so para o que tem velocidade propria. A camera entra parada em cada quadro: nao borra o cenario
MX, S_ = 1.12, g.ALT/1.12                                                # as letras sao as mesmas do filme anterior (1,12 m), reduzidas
Y0 = 2.4                                                                 # eixo da camera na cena 1. FOLHA vem medida a partir dele

def poe_attr(o, nome_, a):
    q = o.data.attributes[nome_]; q.data.foreach_set('vector' if q.data_type == 'FLOAT_VECTOR' else 'value', np.asarray(a, np.float32).ravel()); o.data.update(); o.update_tag()
def dist(P, a, b):
    """menor distancia de cada ponto ate a camera entre os quadros a e b"""
    d = np.full(len(P), 9e9)
    for c in CAMS[a:b:4]: d = np.minimum(d, np.sqrt(((P - c[:3])**2).sum(1)))
    return d
def visada(P, f0, f1, alvo=.06):
    """altura que o mato pode ter em cada ponto sem tapar o pe do texto (TX, alvo) em nenhum quadro de f0 a f1"""
    h = np.full(len(P), 9.)
    for c in CAMS[f0:f1:6]: t = np.clip((P[:, 0] - c[0])/(g.TX - c[0]), 0, 1); h = np.minimum(h, np.where(P[:, 0] > c[0], c[2] + (alvo - c[2])*t, 9.))
    return h

# ---------------------------------------------------------------- mundo seco
_secos = Q.pontos_secos
def pontos_secos():
    """mesmos pontos de antes, com o detalhe escolhido pela camera inteira do filme (sem troca de peca no meio) e o caminho da lente limpo"""
    D = _secos(); G, M, F = D['grama'], D['mato'], D['folhas']; d = dist(G['P'], 0, 290); G['I'] = G['I'] % 16 + 16*np.digitize(d, (7.5, 15.)); E = np.repeat(G['E'][:, None], 3, 1); P = G['P']; rn = np.random.default_rng(3).random(len(P)); cheio = np.where(d < 3.4, 3, np.where((d < 7.5) & (rn < .7), 1, 0)); nv = np.maximum(G['I'] % 16 // 4, cheio); G['I'] = G['I'] // 16 * 16 + nv*4 + G['I'] % 4      # perto da lente nao fica clareira: terra rachada de perto parece piso
    f0 = np.hypot(P[:, 0] - 5.4, P[:, 1] - Y0) < 1.0; E[f0, 2] *= .42                                          # em volta da lente na cena 1: rala e baixa, quem aparece e a folha
    frente = (P[:, 0] > 8.2) & (P[:, 0] < g.TX - .4) & (np.abs(P[:, 1] - 1.2) < 3.8); E[frente, 2] *= .62; G['E'] = E      # na frente do texto e do cortador
    P = M['P']; h = np.full(len(P), 9.)
    for c in CAMS[:290:3]: r = np.hypot(P[:, 0] - c[0], P[:, 1] - c[1]); h = np.minimum(h, np.where(r < 1.3, c[2]*.55, 9.))    # nunca na lente
    olho = (np.abs(P[:, 1] - Y0) < .30*(P[:, 0] - 5.4) + .35) & (P[:, 0] < 12.8); h = np.where(olho, np.minimum(h, np.maximum(visada(P, 84, 150), .10)), h); lado = (P[:, 0] < 12.6) & (P[:, 0] > 5) & (np.abs(P[:, 1] - .8) < 5.); h = np.where(lado, np.minimum(h, .30), h); M['E'] = np.minimum(M['E'], h/.60)
    k = ~((np.abs(P[:, 0] - g.TX) < .8) & (P[:, 1] < 6)); D['mato'] = {a: b[k] for a, b in M.items()}; return D
_novos = Q.pontos_novos
def pontos_novos():
    D = _novos(); c = D['P'] + np.c_[np.full(len(D['P']), .65), np.where(D['E'][:, 1] < 0, -.65, .65), np.zeros(len(D['P']))]; D['I'] = D['I'] % 12 + 12*np.digitize(dist(c, 237, g.N), (6.5, 13., 30.)); return D
Q.pontos_secos, Q.pontos_novos, Q.ve = pontos_secos, pontos_novos, lambda P, *a: np.ones(len(P), bool)

def realca(cond, k):
    """multiplica a cor de um material ja pronto. No material a beirada sai lisa; na montagem, por indice, virava chuvisco"""
    for m in bpy.data.materials:
        if not cond(m): continue
        t = m.node_tree
        for n in [n for n in t.nodes if n.type in ('BSDF_PRINCIPLED', 'BSDF_TRANSLUCENT')]:
            s = n.inputs['Base Color' if n.type == 'BSDF_PRINCIPLED' else 'Color']; c = V(t, s.links[0].from_socket) if s.links else tuple(s.default_value)[:3]; liga(t, s, mist(t, 1., c, k, 'MULTIPLY'))
def terra_torta():
    """a rachadura da terra era um favo certinho, que de perto parece piso: entorta o desenho e deixa so parte dela"""
    t = bpy.data.materials['solo_morto'].node_tree; v = next(n for n in t.nodes if n.type == 'TEX_VORONOI'); p = V(t, v.inputs['Vector'].links[0].from_socket); n1, n2 = ruido(t, p, 4.5, 6, .7), ruido(t, junta(t, *[c + 7.3 for c in separa(t, p)]), 4.5, 6, .7); x, y, z = separa(t, p); liga(t, v.inputs['Vector'], junta(t, x + (n1 - .5)*.42, y + (n2 - .5)*.42, z))
def ceu_na_cena(f):
    """ate a virada comecar o ceu cinza entra na propria foto (so a lente ve): o recorte desfocado sai limpo"""
    w = bpy.context.scene.world; t = w.node_tree
    if 'ceu_x' not in t.nodes:
        o = next(n for n in t.nodes if n.type == 'OUTPUT_WORLD'); velho_ = V(t, o.inputs[0].links[0].from_socket); a = np.load(os.path.join(CACHE, 'ceu_cinza.npy')); im = render.imagem('ceu_cinza', a); x, y, z = separa(t, no(t, 'ShaderNodeTexCoord', saida=0)); m = lambda op, *k: no(t, 'ShaderNodeMath', {'operation': op}, **{'i%d' % i: q for i, q in enumerate(k)}); vv = t.nodes.new('ShaderNodeValue'); vv.name = 'ceu_x'; g_ = 57.29578; u = (m('ARCTAN2', y*-1., x)*g_ + V(t, vv.outputs[0]) + 34.)/68.; v = (m('ARCSINE', z)*g_ + 4.)/52.; te = t.nodes.new('ShaderNodeTexImage'); te.image = im; te.extension = 'EXTEND'; liga(t, te.inputs[0], junta(t, u, v, 0.)); liga(t, o.inputs[0], no(t, 'ShaderNodeMixShader', i0=no(t, 'ShaderNodeLightPath'), i1=velho_, i2=no(t, 'ShaderNodeBackground', Color=V(t, te.outputs[0]))))
    t.nodes['ceu_x'].outputs[0].default_value = .010*g.tau(f) - 2.

def balanco(P, f, forca):
    """sopro que anda pelo quintal: inclinacao em radianos para cada lado do mundo"""
    t = g.tau(f)/30.; fa = P[:, 0]*1.1 + P[:, 1]*1.7; ra = .62 + .38*np.sin(fa*.23 - t*1.7); return forca*ra*(.5*np.sin(fa - t*3.4) + .3*np.sin(fa*1.7 - t*6.1 + 1.1)), -forca*ra*(.55 + .45*np.sin(fa*.9 - t*2.6))
def gira(R, ix, iy):
    """inclina no mundo uma peca que ja tem giro proprio em z"""
    c, s = np.cos(R[:, 2]), np.sin(R[:, 2]); lx, ly = ix*c + iy*s, -ix*s + iy*c; return np.c_[R[:, 0] - ly, R[:, 1] + lx, R[:, 2]]

def folha_heroi(mat):
    """a folha seca da cena 1: uma folha so, larga, com nervura, beirada enrolada, rasgo e mancha, na distancia exata do foco"""
    x, dy, z = g.FOLHA; n = 90; m = 13; t = np.linspace(0, 1, n); w = np.linspace(-1, 1, m); comp = .36; ang = .10 + .10*t + 1.25*np.clip((t - .55)/.45, 0, 1)**1.7; dt = comp/(n - 1); ey = -np.cumsum(np.sin(ang))*dt; ez = np.cumsum(np.cos(ang))*dt; rng = np.random.default_rng(8)
    la = .0062*(.55 + .45*np.minimum(1, t/.25))*np.clip(1 - t**4.5, .02, 1); tor = .5 + 1.3*t**2 + .15*np.sin(t*9); ner = .00022*np.cos(w*pi*5.5); enr = .55 + .5*np.sin(t*5 + 1)**2
    V_ = []
    for i in range(n):
        tg = np.array([0, -np.sin(ang[i]), np.cos(ang[i])]); a = np.array([0, np.cos(ang[i]), np.sin(ang[i])]); b = np.array([1., 0, 0]); l_, no_ = a*np.cos(tor[i]) + b*np.sin(tor[i]), -a*np.sin(tor[i]) + b*np.cos(tor[i]); beira = la[i]*(1 + .05*np.sin(i*1.7) + .04*rng.normal(size=m)*(np.abs(w) > .9)); beira = beira*np.where((w > .55) & (abs(i - 47) < 3), .72, 1.) ; V_.append(np.array([0, ey[i], ez[i]]) + l_*(w*beira)[:, None] + no_*(la[i]*enr[i]*np.abs(w)**2.2*.75 + ner)[:, None])
    V_ = np.concatenate(V_); k = np.argmin(np.abs(ez - z)); V_ -= [0, ey[k], 0]; i = np.arange(n - 1)[:, None]*m; j = np.arange(m - 1)[None]; F = np.stack([i+j, i+j+1, i+m+j+1, i+m+j], -1).reshape(-1, 4); D = np.zeros((n*m, 4)); D[:, 0] = .5; D[:, 1] = np.repeat(t, m); D[:, 2] = np.tile(w*.5 + .5, n); D[:, 3] = 1.
    mt, q = material('folha_heroi'); r, u, v = separa(q, atributo(q, 'dados'), True); p = no(q, 'ShaderNodeTexCoord', saida=3); lo = no(q, 'ShaderNodeMapping', i0=p, i3=(90, 90, 9)); fi = ruido(q, lo, 6., 6, .7); ma = ruido(q, p, 38., 5, .62); c = rampa(q, fi*.55 + ma*.5, [(.30, (.16, .105, .052)), (.46, (.40, .30, .165)), (.62, (.62, .50, .30)), (.78, (.72, .62, .42))]); c = mist(q, ma.faixa(.60, .70)*.75, c, (.11, .060, .028)); c = mist(q, (v - .5).abs().faixa(.0, .035, 1., 0.)*.6, c, (.78, .70, .50)); c = mist(q, u.faixa(.80, 1.), c, (.13, .075, .040)); be = relevo(q, fi + (v*70.).sen()*.25, .5, .0006)
    fecha(q, no(q, 'ShaderNodeMixShader', i0=.36, i1=principled(q, Base_Color=c, Roughness=.62, Specular_IOR_Level=.32, Normal=be), i2=no(q, 'ShaderNodeBsdfTranslucent', Color=mist(q, 1., c, (1.25, 1.05, .72), 'MULTIPLY'), Normal=be))); mt.pass_index = 1
    return objeto('heroi', malha('heroi', V_, F, mt, dict(dados=('POINT', 'FLOAT_COLOR', D))), loc=(x, Y0 + dy, 0))

def capim_perto(pc):
    """capim solto do primeiro metro, tufo por tufo, para o vento mexer em cada um"""
    rng = np.random.default_rng(91); n = 420; x = 5.65 + 4.2*rng.random(n)**1.5; y = Y0 + rng.uniform(-1, 1, n)*(.35 + .55*(x - 5.4)); d = np.hypot(x - 5.4, y - Y0); E = rng.uniform(.10, .30, n)*np.clip(.45 + d*.5, 0, 1.2); lat = np.abs(y - Y0)/(x - 5.4); E = np.where((lat < .16) & (x < 6.6), np.minimum(E, .13), E); k = np.hypot(x - g.FOLHA[0], y - Y0 - .05) > .10; P = np.c_[x, y, Q.relevo(x, y)][k]; n = len(P); R = np.c_[rng.normal(0, .12, (n, 2)), rng.random(n)*2*pi]; o = espalha('capim_perto', P, R, E[k], rng.integers(0, 8, n), pc, dict(viz=rng.random(n))); return o, P, R

# ---------------------------------------------------------------- letras
class Letra:
    """um pedaco em pe do letreiro: objetos deitados na origem, levantados juntos por uma altura"""
    def __init__(s, objs, y, w, z0, ordem): s.objs, s.y, s.w, s.z0, s.ordem = objs, y, w, z0, ordem; [setattr(o, 'rotation_mode', 'QUATERNION') for o in objs]
    def poe(s, dz, tomba=0.):
        """tomba = quanto a letra ja caiu para o lado em que o cortador empurra, girando no pe direito; a de cima vai junto com a de baixo"""
        h = s.z0 if s.z0 > .3 else 0.; pe = Matrix.Translation((0, -s.w, 0)); M = Matrix.Translation((g.TX, s.y - h*sin(tomba), s.z0 + dz - h*(1 - cos(tomba)))) @ Matrix.Rotation(-pi/2, 4, 'Y') @ pe @ Matrix.Rotation(-tomba, 4, 'Z') @ pe.inverted() @ Matrix.Scale(S_, 4)
        for o in s.objs: o.matrix_world = M
def subida(q, ordem, f):
    """0 embaixo da terra, 1 em pe. As letras sobem quase juntas, com um quadro de diferenca"""
    t = g.TEXTOS[q]; a, b = t['sobe']; u = float(g.e(a + ordem*.5, b - 4 + ordem*.5, f)); d = t.get('desce'); return u*(1 - float(g.e(d[0], d[1], f))) if d else u

def emenda(larg, mats, verde):
    """o que segura a linha de cima na de baixo: um torrao recuado, na sombra, com raiz (ou folha). Texto nenhum flutua"""
    w = larg/S_*.985; h = (g.VAO + .05)/S_; rng = np.random.default_rng(5); nu, nv = int(w/.035), 6; U, V_ = np.meshgrid(np.linspace(-w/2, w/2, nu), np.linspace(0, h, nv), indexing='ij'); f = lambda z: np.stack([V_, U, np.full(U.shape, z) + rng.normal(0, .010, U.shape)], -1).reshape(-1, 3); a, b = f(-.065), f(-.19); i = (np.arange(nu - 1)[:, None]*nv + np.arange(nv - 1)).ravel(); q = np.stack([i, i+1, i+nv+1, i+nv], 1); n = nu*nv; bo = np.r_[np.arange(nu)*nv, np.arange(nu)*nv + nv - 1]; F = [q, q[:, ::-1] + n]
    for b0 in (0, nv - 1): j = np.arange(nu - 1)*nv + b0; F.append(np.stack([j, j+nv, j+nv+n, j+n], 1))
    P = np.r_[a, b]; o = objeto('emenda', malha('emenda', P, np.concatenate(F), mats[0], dict(ref=('POINT', 'FLOAT_VECTOR', P - [0, 0, .12])), liso=False)); k = 3200 if verde else 900; p = np.c_[rng.uniform(-w/2, w/2, k), rng.uniform(0, h, k)]
    if verde: X, Y = L.folha_solta(rng, np.c_[p[:, 1], p[:, 0], np.full(k, -.055) - rng.random(k)*.02], np.tile([0, 0, 1.], (k, 1)), (.022, .036)); D = np.zeros((k, 6, 4)); D[..., 0] = rng.random(k)[:, None]*.5; D[..., 1] = .5; D[..., 2] = [.5, 0, 0, .5, 1, 1]; q = objeto('emenda_f', malha('emenda_f', X, Y, mats[1], dict(dados=('POINT', 'FLOAT_COLOR', D.reshape(-1, 4)))))
    else: X = gr.laminas(rng, np.c_[p[:, 1], p[:, 0]], rng.normal(pi, .5, k), np.abs(rng.normal(1.2, .25, k)), np.full(k, .3), rng.uniform(.05, .11, k), np.full(k, .0045), 3, None, seco=np.full(k, 1.)); q = objeto('emenda_f', malha('emenda_f', X[0] - [0, 0, .062], X[1], mats[1], dict(dados=('POINT', 'FLOAT_COLOR', X[2]))))
    return [o, q]

def palha():
    """SAME / HOUSE.: bloco do gramado seco, em duas linhas"""
    corte, raiz, solo = morto.mat_corte(), morto.mat_raiz(), morto.mat_solo(); mg = morto.mat_grama_morta(True); mg.name = 'palha_clara'; t = g.TEXTOS['velho']; out = []; letras.ALTURA = MX
    for i, (txt, larg) in enumerate(zip(t['linhas'], t['larg'])):
        z0 = (1 - i)*(g.ALT + g.VAO) + .03; r = letras.letreiro(txt, False, [solo, corte, mg, raiz], semente=3 + 40*i, larg_total=larg/S_)
        for j, objs, y, w, cs in r: e = Letra(list(objs), t['y'] + y*S_, w*S_, z0, j); e.cs, e.lam, e.bate = cs, (1, 12, 28), g.cai(e.y); out.append(e)
    e = Letra(emenda(min(t['larg']), (corte, mg), False), t['y'], min(t['larg']), g.ALT + .03 - .025, 1); e.cs, e.lam = None, (1, 12); e.adianta = 3; out.append(e); return out

def folhagem():
    """NEW / LAWN.: folha de buxo com flor miuda, em duas linhas"""
    t = g.TEXTOS['novo']; out = []; velho_ = L.em_pe
    for i, (txt, larg) in enumerate(zip(t['linhas'], t['larg'])):
        P_['texto_novo'] = txt; m15.TEXTO_ALT, m15.TEXTO_LARG = MX, larg/S_; pega = {}; L.em_pe = lambda o, f, y, k, z=.03: pega.setdefault(round(y, 5), []).append(o); L.folhagem(0); ys = sorted(pega, reverse=True); flores = [o for v in pega.values() for o in v if o.name.startswith('florzinha')]; pega = {y: [o for o in v if o not in flores] for y, v in pega.items()}; [bpy.data.objects.remove(o) for o in flores]; [out.append(Letra(pega[y], t['y'] + y*S_, 0., (1 - i)*(g.ALT + g.VAO) + .02, j)) for j, y in enumerate(ys)]
    L.em_pe = velho_; mb = [m for m in bpy.data.materials if m.name.startswith('buxo_letra')][0]; mi = nome.mat_miolo(); out.append(Letra(emenda(min(t['larg']), (mi, mb), True), t['y'], 0., g.ALT + .02 - .025, 1)); [setattr(m, 'pass_index', 7) for e in out for o in e.objs for m in o.data.materials]; return out

def hora_quebra(yw, h):
    """quadro em que cada pedaco da letra se solta: quando o bico encosta, com beirada irregular"""
    yw, h = np.asarray(yw, float), np.asarray(h, float); F = np.arange(150, 331); r = morto.campo(yw, h, 9., 3, 3) - .5; return np.interp(-yw, [-(g.cortador_y(f) - .92) for f in F], F) + 2.4*r + 1.2*np.clip(h, 0, 1.3)
def tira(e, f):
    """apaga da letra as faces que ja se soltaram. Os quadros sao feitos em ordem, entao basta ir tirando"""
    import bmesh
    for o, por in zip(e.objs, e.lam):
        me = o.data; n = len(me.vertices)
        if not n: continue
        V_ = np.empty(n*3, np.float32); me.vertices.foreach_get('co', V_); V_ = V_.reshape(-1, 3)*S_
        if 'T' not in me.attributes: a = me.attributes.new('T', 'FLOAT', 'FACE'); T = hora_quebra(e.y + V_[:, 1], V_[:, 0] + e.z0) - getattr(e, 'adianta', 0); lt = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('loop_start', lt); li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); v0 = li[lt]; a.data.foreach_set('value', T[(v0//por)*por].astype(np.float32))
        T = np.empty(len(me.polygons), np.float32); me.attributes['T'].data.foreach_get('value', T); fora = T < f
        if fora.any(): b = bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[b.faces[i] for i in np.nonzero(fora)[0]], context='FACES'); b.to_mesh(me); b.free(); me.update()

# ---------------------------------------------------------------- o que voa. Tudo nasce, anda e cai em tau, o tempo do mundo
soltos = []
def solta(nome_, P, v, R, e, idx, pc, f):
    """v em m/s do mundo; na camera lenta o borrao encolhe junto"""
    if len(P): soltos.append(L.solta(nome_, P, v*g.velocidade(f), R, e, idx, pc, f)); soltos[-1].pass_index = 9
def limpa():
    for o in soltos: me, gs = o.data, [m.node_group for m in o.modifiers if m.type == 'NODES']; bpy.data.objects.remove(o); bpy.data.meshes.remove(me); [bpy.data.node_groups.remove(q) for q in gs]
    soltos.clear()

def pecas_voo(mundo):
    ma = gr.mat_grama('picada', (.95, 1., .75)); ma.pass_index = 8; lam = lambda j, c, l, s: gr.laminas(np.random.default_rng(j), np.zeros((1, 2)), np.zeros(1), np.full(1, 1.5), np.random.default_rng(j).normal(0, .7, 1), np.full(1, c), np.full(1, l), 4, None, seco=np.full(1, s)); ps = []
    for j in range(10): q = lam(j, .042, .0042, (.9 if j < 8 else .3) if mundo == 'A' else (.05 if j < 7 else .75)); ps.append(malha('pic%d' % j, q[0] - q[0].mean(0), q[1], ma, dict(dados=('POINT', 'FLOAT_COLOR', q[2]))))
    out = dict(pic=pecas('picadas', ps)); mg = bpy.data.materials.get('palha_clara') or morto.mat_grama_morta(True); mg.pass_index = 8
    out['fio'] = pecas('fios', [malha('fio%d' % k, *(lambda q: (q[0], q[1], mg, dict(dados=('POINT', 'FLOAT_COLOR', q[2]))))(L.fio(np.random.default_rng(k)))) for k in range(12)])
    V0, F0 = gr.esfera(2); mt = morto.mat_corte(); mt.pass_index = 8; out['torrao'] = pecas('torroes_p', [malha('tp%d' % j, V0*(1 + .3*np.sin(V0[:, :1]*3.1 + j) + .22*np.sin(V0[:, 1:2]*4.7 + j*2) + np.random.default_rng(j).normal(0, .07, (len(V0), 1))), F0, mt, dict(ref=('POINT', 'FLOAT_VECTOR', V0*.05 - [0, 0, .1])), liso=False) for j in range(6)]); return out

def livre(P, f):
    """1 = aparece, 0 = some. Some o que, visto da camera, cairia em cima do corpo da maquina (prato, motor e roda), com beirada macia. O que ja chegou perto da lente continua"""
    if not g.cortador_visivel(f): return np.ones(len(P))
    c = CAMS[f]; k = (g.TX - .66 - c[0])/np.maximum(P[:, 0] - c[0], .05); y = c[1] + (P[:, 1] - c[1])*k - g.cortador_y(f); z = c[2] + (P[:, 2] - c[2])*k; r = lambda v, a: np.clip(v/a, 0, 1); out = np.ones(len(P)); fundo = r(P[:, 0] - c[0] - 1.5, .5)*r(g.TX + .8 - P[:, 0], .1)
    for y0, y1, topo in ((-1.12, .10, .46), (-.22, 1.0, .92)): out *= 1 - .97*r(y - y0 + .08, .10)*r(y1 + .08 - y, .10)*r(topo - z, .10)*fundo
    return out

def lote(nome_, f, t0, p0, v0, k_, esc, idx, pc, rng, some=.35, giro=10., filtro=None, chao=.035):
    """pecas que nascem na hora t0 (em tau), voam com arrasto e somem depois de pousar. Sorteio feito inteiro antes do corte: cada peca e a mesma em todos os quadros"""
    n = len(t0); g0, g1 = rng.random((n, 3))*6.28, rng.normal(0, giro, (n, 3)); dt = (g.tau(f) - t0)/30.; P, v, ch = L.voa(p0, v0, np.maximum(dt, 0), k_, chao); po = L.voa.pouso; e_ = esc*np.clip((po + some - dt)/.30, 0, 1)*livre(P, f); k = (dt > 0) & (e_ > .02*esc)
    if filtro is not None: k &= filtro(P, dt)
    if k.any(): solta(nome_, P[k], v[k], g0[k] + g1[k]*np.minimum(np.maximum(dt, 0), po)[k][:, None], e_[k], idx[k], pc, f)

def voo(f, mundo, V_, bl):
    c = CAMS[f]; T0, T1 = g.tau(150), g.tau(330); longe_ = lambda P, dt: ((P - np.array(c[:3]))**2).sum(1) > .30**2          # nada cola na lente
    if 150 <= f <= 330 + 40:
        yt = lambda t: 4.65 - g.V*(t - g._t0); vy = -g.V*30
        rng = np.random.default_rng(11); n = 15000; t = np.sort(rng.uniform(T0, T1, n)); lote('jato', f, t, np.c_[np.full(n, g.TX - .66), yt(t) + .30 + rng.uniform(-.2, .2, n), .20 + rng.uniform(-.05, .05, n)], np.c_[-rng.uniform(.6, 5.4, n), vy*.32 + rng.normal(0, 1.25, n), rng.uniform(.7, 3.7, n)], rng.uniform(2.0, 5., n), rng.uniform(.6, 1.5, n), rng.integers(0, 10, n), V_['pic'], rng, filtro=longe_)
        rng = np.random.default_rng(12); n = 26000; t = np.sort(rng.uniform(T0, T1, n)); lote('perto', f, t, np.c_[np.full(n, g.TX - .70), yt(t) + .25 + rng.uniform(-.2, .2, n), .25 + rng.uniform(-.05, .1, n)], np.c_[-rng.uniform(4.5, 8.8, n), vy*rng.uniform(.3, 1.0, n) + rng.normal(0, .8, n), rng.uniform(1.9, 4.6, n)], rng.uniform(.5, 1.2, n), rng.uniform(.8, 1.9, n), rng.integers(0, 10, n), V_['pic'], rng, filtro=longe_)      # as que chegam na frente da camera
        rng = np.random.default_rng(13); n = 1500; t = np.sort(rng.uniform(T0, T1, n)); lote('resto', f, t, np.c_[g.TX + rng.uniform(-.68, .68, n), yt(t) - rng.uniform(.2, .95, n), np.full(n, .08)], np.c_[rng.normal(0, 1.1, n), vy*.3 - rng.uniform(.3, 2.6, n), rng.uniform(.4, 2.2, n)], rng.uniform(2., 5., n), rng.uniform(.35, .8, n), rng.integers(0, 12, n), V_['fio' if mundo == 'A' else 'pic'], rng)
    if mundo == 'A' and bl and f >= 172:                                 # as letras se desfazem em palha e torrao
        rng = np.random.default_rng(77); PP, VV_, TT = [], [], []
        for e in bl:
            if e.cs is None: continue
            n = int(9000*e.w); q = np.stack([rng.uniform(0, e.w, n*2), rng.uniform(0, g.ALT, n*2)], 1); q = q[letras.dentro(q/S_, e.cs)][:n]; n = len(q); PP.append(np.c_[g.TX - rng.uniform(-.02, .13, n), e.y - q[:, 0], q[:, 1] + e.z0]); TT.append(np.interp(hora_quebra(e.y - q[:, 0], q[:, 1] + e.z0), np.arange(-1, 461), TAU) + rng.exponential(.7, n)); b = rng.beta(1.6, 2.4, n); al = rng.random(n) < .16; VV_.append(np.c_[rng.normal(-.9, 1.3, n), -(1.2 + 4.6*b) + rng.normal(0, .8, n), np.where(al, rng.uniform(1.8, 4.2, n), rng.uniform(-.8, 1.5, n))])
        p0, v0, t0 = np.concatenate(PP), np.concatenate(VV_), np.concatenate(TT); n = len(p0); yc = g.cortador_y(f); fora = lambda P, dt: ~((np.abs(P[:, 1] - yc) < 1.0) & (P[:, 0] < g.TX + .62) & (P[:, 0] > g.TX - 1.7) & (P[:, 2] < .95) & (np.random.default_rng(4).random(len(P)) < .90)); lote('palha_voa', f, t0, p0, v0, rng.uniform(.8, 2.4, n), rng.uniform(.5, 1.05, n), rng.integers(0, 12, n), V_['fio'], rng, .45, 9., fora)
        j = rng.choice(n, 2200, replace=False); lote('torrao_voa', f, t0[j], p0[j], v0[j]*[.8, .62, 1.] - np.c_[np.zeros((2200, 2)), .6*np.maximum(v0[j][:, 2], 0)], np.full(2200, .7), rng.lognormal(np.log(.008), .6, 2200).clip(.003, .028), rng.integers(0, 6, 2200), V_['torrao'], rng, .45, 4., fora)
    q = 'velho' if mundo == 'A' else 'novo'; a, b = g.TEXTOS[q]['sobe']      # terra e fiapos que a letra empurra ao sair do chao
    if a <= f <= b + 30:
        rng = np.random.default_rng(21); n = 1500; t = np.interp(rng.uniform(a - 1, b - 5, n), np.arange(-1, 461), TAU); la = max(g.TEXTOS[q]['larg'])/2 + .06; y = g.TEXTOS[q]['y'] + rng.uniform(-la, la, n); s = rng.choice([-1, 1], n, p=[.7, .3]); lote('terra', f, t, np.c_[g.TX + .05 + s*rng.uniform(.06, .16, n), y, np.full(n, .05)], np.c_[s*rng.uniform(.1, 1.1, n), rng.normal(0, .5, n), rng.uniform(.5, 2.1, n)], rng.uniform(.6, 1.4, n), rng.lognormal(np.log(.007), .6, n).clip(.003, .024), rng.integers(0, 6, n), V_['torrao'], rng, .6, 5.); n = 1100; t = np.interp(rng.uniform(a - 1, b - 3, n), np.arange(-1, 461), TAU); y = g.TEXTOS[q]['y'] + rng.uniform(-la, la, n); lote('fiapo', f, t, np.c_[g.TX - rng.uniform(.05, .22, n), y, np.full(n, .08)], np.c_[-rng.uniform(.1, 1.2, n), rng.normal(0, .6, n), rng.uniform(.6, 2.6, n)], rng.uniform(1.5, 3.5, n), rng.uniform(.4, .9, n), rng.integers(0, 10, n), V_['pic'], rng, .5)
    if CORTOU and g.CORTA[0] <= f <= 392: borrifo(f, V_)

# ---------------------------------------------------------------- cortador
def anda(o, f):
    y_ = g.cortador_y; o.pai.rotation_mode = 'XYZ'
    for q in (f - 1, f, f + 1):
        y = y_(q); d = -y; t = g.tau(q); o.pai.location = (g.TX + .015*sin(d*.9), y, .012 + .008*sin(d*2.3) + .006*sin(d*5.1 + 1) + .002*sin(t*9.7)); o.pai.rotation_euler = (.010*sin(d*1.7) + .003*sin(t*11.3), .012*sin(d*2.9 + 2), -pi/2 + .012*sin(d*.6)); [o.pai.keyframe_insert(k, frame=q) for k in ('location', 'rotation_euler')]
        for r_, r in o.rodas: r_.rotation_euler = (0, d/r, 0); r_.keyframe_insert('rotation_euler', frame=q)
        for i, c in enumerate(o.soltos): c.rotation_euler = (.010*sin((t - 2)*3.1 + i), 0, 0); c.keyframe_insert('rotation_euler', frame=q)

# ---------------------------------------------------------------- nome cortado na grama
CORTOU = None
def desenho(txt):
    """contornos do nome no chao: (v = para a casa, u = para a direita), dentro da CAIXA, uma ou duas linhas"""
    K = g.CAIXA; ls = g.linhas_nome(txt); cap = letras.contornos(FONTE, 'E')[2]; vao = .62; n = len(ls); alt = (K['alt'] - vao*(n - 1))/n; esp = .10
    larg = lambda l, k: sum(letras.contornos(FONTE, c)[1] for c in l)*k/cap + esp*k*(len(l) - 1); k = min([alt] + [K['larg']/larg(l, 1.) for l in ls]); ex = min(1.22, min(K['larg']/larg(l, k) for l in ls)); alto = min(1.42 if n == 1 else 1.75, alt/k); ka = k*alto; tot = n*ka + vao*(n - 1); out = []      # nome curto: a letra estica para cima e enche a caixa
    for i, l in enumerate(ls):
        u = -larg(l, k)*ex/2; v = K['x'] + tot/2 - ka - i*(ka + vao)
        for c in l:
            cs, w, _ = letras.contornos(FONTE, c, 14); cs = [L.ENE] if c == 'N' else cs; cs and out.append((c, [np.c_[u + q[:, 0]*k/cap*ex, v + q[:, 1]*ka/cap] for q in cs])); u += (w*k/cap + esp*k)*ex
    return out

def mapa_nome(D, sulco=.10, px=.006):
    """R = dentro da letra, G = hora do corte (0 a 1, da esquerda para a direita, com beirada irregular), B = sulco em volta"""
    import cv2; K = g.CAIXA; m = .5; x0, y0 = K['x'] - K['alt']/2 - m, -K['larg']/2 - m; w, h = int((K['larg'] + 2*m)/px), int((K['alt'] + 2*m)/px); im = np.zeros((h, w), np.uint8)
    for _, cs in D: cv2.fillPoly(im, [np.round(np.c_[(q[:, 0] - y0)/px, (q[:, 1] - x0)/px]).astype(np.int32) for q in cs], 255)
    u = (np.arange(w) + .5)*px + y0; v = (np.arange(h) + .5)*px + x0; U, Vv = np.meshgrid(u, v); r = morto.campo(U, Vv, 7., 3, 3) - .5; im = cv2.GaussianBlur(im.astype(np.float32)/255, (0, 0), 1.2); im = np.clip((cv2.GaussianBlur(im, (0, 0), .016/px) - .5 + .62*(morto.campo(U, Vv, 15., 9, 3) - .5) + .30*(np.random.default_rng(2).random(im.shape) - .5))*5 + .5, 0, 1); t = np.clip((U + K['larg']/2)/K['larg'], 0, 1)*.86 + .07 + .10*r + .03*np.sin(Vv*4.8); fora = cv2.GaussianBlur((im > .5).astype(np.float32), (0, 0), sulco/px); return np.stack([im, np.clip(t, 0, .98), np.clip(fora*2.2, 0, 1)*(1 - im)], -1).astype(np.float32), (y0, x0, w*px, h*px)

class Corte:
    """o nome: dentro da letra a grama e aparada rente e fica clara; em volta sobra uma beirada alta que faz sombra. So muda o material do gramado e nasce a beirada: o resto do quintal e o mesmo"""
    ALTO = .020
    def __init__(s, txt):
        s.D = desenho(txt); s.fino = float(np.clip(min(np.ptp(np.concatenate(q)[:, 1]) for c, q in s.D if c.isalnum())/3.6, .42, 1)); a, (u0, x0, lu, lx) = mapa_nome(s.D, .10*s.fino); im = render.imagem('nome', a[::-1], False); s.val = []; s.mapa = a
        for m in [m for m in bpy.data.materials if m.name.split('.')[0] in ('grama_viva', 'longe')]:
            t = m.node_tree; saida = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL' and n.inputs[0].links); velho_ = V(t, saida.inputs[0].links[0].from_socket); p = no(t, 'ShaderNodeNewGeometry'); x, y, z = separa(t, p); uv = junta(t, (y*-1. - u0)/lu, (x - x0)/lx, 0.); te = t.nodes.new('ShaderNodeTexImage'); te.image = im; te.extension = 'CLIP'; te.interpolation = 'Linear'; liga(t, te.inputs[0], uv); r, q, b = separa(t, V(t, te.outputs[0]), True); vv = t.nodes.new('ShaderNodeValue'); s.val.append(vv.outputs[0]); pr = V(t, vv.outputs[0]); den = r.faixa(.45, .55, suave=False)*((pr - q)*40.).faixa(0, 1, suave=False); sorte = separa(t, atributo(t, 'dados'), True)[0] if 'viva' in m.name else ruido(t, p, 40., 4)
            if 'viva' not in m.name: velho_ = no(t, 'ShaderNodeMixShader', i0=.75, i1=velho_, i2=principled(t, Base_Color=mist(t, ruido(t, p, 2.2, 5), (.016, .034, .007), (.040, .076, .015)), Roughness=.9, Specular_IOR_Level=.2))      # vista de cima, entre as laminas aparecia terra marrom
            tufo = ruido(t, p, 11., 3, .75); passe = ((y*46. + ruido(t, p, 1.2, 3)*5.).sen()*.5 + .5); cor = rampa(t, (sorte*.42 + tufo.faixa(.30, .70)*.42 + passe*.16), [(0, (.050, .095, .016)), (.32, (.170, .245, .045)), (.62, (.330, .410, .090)), (1, (.560, .600, .190))]); novo_ = principled(t, Base_Color=cor, Roughness=.75, Specular_IOR_Level=.2); perto = b*pr.faixa(0, .3); esc = no(t, 'ShaderNodeBsdfDiffuse', Color=(.012, .026, .007)); f_ = no(t, 'ShaderNodeMixShader', i0=perto*.30, i1=velho_, i2=esc); f_ = no(t, 'ShaderNodeMixShader', i0=den, i1=f_, i2=novo_)
            if 'viva' in m.name: f_ = no(t, 'ShaderNodeMixShader', i0=den*(z - (CHAO_NOVO + s.ALTO)).faixa(0, .002, suave=False), i1=f_, i2=no(t, 'ShaderNodeBsdfTransparent'))
            liga(t, saida.inputs[0], f_)
        s.beira()
    def beira(s):
        """capim alto e escuro que sobrou rente a cada letra, do lado de fora"""
        rng = np.random.default_rng(44); s.b = []; ma = gr.mat_grama('grama_beira', (.55, .66, .55)); ma.pass_index = 1; todas = [q for _, cs in s.D for q in cs]
        for c, cs in s.D:
            B, N_ = [], []
            for q in cs:
                a, b = q, np.roll(q, -1, 0); l_ = np.linalg.norm(b - a, axis=1)
                for i in range(len(q)):
                    if l_[i] < 1e-6: continue
                    n = rng.poisson(l_[i]*2900); t = rng.random(n)[:, None]; d = (b[i] - a[i])/l_[i]; nn = np.array([d[1], -d[0]]); m = (a[i] + b[i])/2 + nn*.02; nn = -nn if letras.dentro(m[None], cs)[0] else nn; B.append(a[i] + (b[i] - a[i])*t + nn*(.004 + .10*s.fino*rng.random(n)**1.3)[:, None]); N_.append(np.tile(nn, (n, 1)))
            B = np.concatenate(B); n = len(B); u0 = B[:, 0].mean(); P, F, D, _ = gr.laminas(rng, np.c_[B[:, 1], -B[:, 0]], rng.random(n)*2*pi, np.abs(rng.normal(.10, .14, n)), np.abs(rng.normal(.35, .3, n)), rng.uniform(.060, .105, n)*(.45 + .55*s.fino), .0075*rng.lognormal(0, .2, n), 3, None); z = Q.relevo(P[:, 0], P[:, 1])*.55 + CHAO_NOVO; P[:, 2] += z; s.b.append((objeto('beira', malha('beira', P, F, ma, dict(dados=('POINT', 'FLOAT_COLOR', D)))), float(np.clip((u0 + g.CAIXA['larg']/2)/g.CAIXA['larg'], 0, 1)*.86 + .07)))
    def poe(s, f):
        p = float(np.clip((f - g.CORTA[0])/(g.CORTA[1] - g.CORTA[0]), 0, 1)); s.p = p*1.06 - .02 if f >= g.CORTA[0] else -1.
        for v in s.val: v.default_value = s.p
        for o, t in s.b: k = float(g.e(t - .12, t + .10, p)) if p < 1 else 1.; o.scale = (1, 1, max(k, .001)); o.location.z = -.03*(1 - k); o.hide_render = k < .01

def borrifo(f, V_):
    """aparas que saltam da linha do corte enquanto o nome aparece"""
    a, b = g.CORTA; K = g.CAIXA; rng = np.random.default_rng(31); n = 9000; q = rng.random(n); u = -K['larg']/2 + q*K['larg']; p = np.c_[u, K['x'] + rng.uniform(-.5, .5, n)*K['alt']]; k = np.zeros(n, bool)
    for _, cs in CORTOU.D: k |= letras.dentro(p, cs)
    p, q = p[k], q[k]; n = len(p); t = np.interp(a + (q*.86 + .07)*(b - a) + rng.uniform(-.6, .6, n), np.arange(-1, 461), TAU); lote('aparas', f, t, np.c_[p[:, 1], -p[:, 0], np.full(n, .03)], np.c_[rng.normal(0, .7, n), -rng.uniform(.2, 1.8, n), rng.uniform(.8, 3.0, n)], rng.uniform(2., 5., n), rng.uniform(.8, 1.7, n), rng.integers(0, 10, n), V_['pic'], rng, .3)

# ---------------------------------------------------------------- montagem do mundo e fila de quadros
class Mundo:
    def __init__(s, qual, txt=None):
        global CORTOU
        s.q = qual; s.s = zera(); s.s.render.fps = 30; quintal(); (Q.seco if qual == 'A' else Q.novo)(); Q.fixo(4.2); s.cam = camera_parada(s.s, g.camera(0)); s.cam.data.dof.use_dof = True; s.cam.data.dof.aperture_blades = 9
        with classe(8): s.pc = pecas_voo(qual)
        with classe(7): s.letras = palha() if qual == 'A' else folhagem()
        with classe(9): s.maq = C.monta(); C.grudada(s.maq)
        if qual == 'A':
            D = Q.pontos_secos(); s.mato, s.G = D['mato'], D['grama']; s.og, s.om = bpy.data.objects['grama_seca'], bpy.data.objects['mato_alto']; terra_torta(); s.heroi = folha_heroi(None); s.cp = capim_perto(bpy.data.collections['mato'])
        if qual == 'A': realca(lambda m: m.pass_index == 7 and 'corte' not in m.name and 'solo' not in m.name, (1.62, 1.44, 1.06)); realca(lambda m: m.pass_index == 8 and 'corte' not in m.name, (1.4, 1.28, 1.)); realca(lambda m: m.name.startswith('verm'), (1.7, 1.3, 1.3))
        else: realca(lambda m: m.name.startswith('buxo_letra'), (2.05, 1.95, 1.5))
        CORTOU = Corte(txt or P_['nome']) if qual == 'B' else None; Q.apaga(); (Q.luz_cinza if qual == 'A' else Q.luz_ouro)()
    def maquina(s, sim):
        for o in [s.maq.pai] + list(s.maq.pai.children_recursive): o.hide_render = not sim
    def quadro(s, f):
        c = g.camera(f); d = s.cam.data; d.lens = c[6]; fr, di, ci = m15.base(c); s.cam.matrix_world = Matrix(((di[0], ci[0], -fr[0], c[0]), (di[1], ci[1], -fr[1], c[1]), (di[2], ci[2], -fr[2], c[2]), (0, 0, 0, 1))); d.dof.focus_distance = g.foco(f); d.dof.aperture_fstop = g.diafragma(f)
        limpa(); s.maquina(g.cortador_visivel(f)); g.cortador_visivel(f) and anda(s.maq, f); q = 'velho' if s.q == 'A' else 'novo'; t = g.TEXTOS[q]; tem = (t['sobe'][0] - 1 <= f <= 214) if s.q == 'A' else (t['sobe'][0] - 1 <= f <= t['desce'][1])
        for e in s.letras:
            [setattr(o, 'hide_render', not tem) for o in e.objs]
            if tem: e.poe(-(1 - subida(q, e.ordem, f))*(2*g.ALT + g.VAO + .16), 0. if s.q == 'B' or e.cs is None or f < 150 else .46*float(g.e(e.bate - 3, e.bate + 7, f))); s.q == 'A' and f >= 172 and tira(e, f)
        if s.q == 'A':
            P, R = s.mato['P'], s.mato['R']; poe_attr(s.om, 'rot', gira(R, *balanco(P, f, .085)))
            if f < 150: o, P, R = s.cp; poe_attr(o, 'rot', gira(R, *balanco(P, f, .13)))
            s.cp[0].hide_render = f >= 190; w = balanco(np.array([[g.FOLHA[0], Y0, 0]]), f, .06); s.heroi.rotation_euler = (float(-w[1][0]) - .03, float(w[0][0])*.35, 0); s.heroi.hide_render = f > 120
            if f >= 150: P = s.G['P']; E = s.G['E'].copy(); k = (np.abs(P[:, 0] - g.TX) < .62) & (P[:, 1] > g.cortador_y(f) + .1); E[k, 2] *= .36; poe_attr(s.og, 'esc', E)      # a faixa por onde ele ja passou fica aparada
        elif CORTOU: CORTOU.poe(f)
        voo(f, s.q, s.pc, s.letras if s.q == 'A' else None); s.s.frame_set(f)

from cena_faixa import faixa
if __name__ == '__main__':
    qual, larg, am, lista = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), faixa(sys.argv[4]); txt = sys.argv[5] if len(sys.argv) > 5 else None; suf = '' if not txt or txt == P_['nome'] else '_' + ''.join(ch for ch in txt if ch.isalnum())[:14]; lim = float(os.environ.get('MINUTOS', 99)); lista = [f for f in sorted(set(lista)) if (f < 290 if qual == 'A' else f >= 237) and not os.path.exists(os.path.join(CACHE, 'g%s_%03d_%d%s_p00.exr' % (qual, f, larg, suf)))]
    if not lista: print('NADA A FAZER'); sys.exit()
    t0 = time.time(); W = Mundo(qual, txt); s = W.s; render.ajusta(s, larg, am, OBTURA); vl = s.view_layers[0]; vl.use_pass_position = vl.use_pass_material_index = vl.use_pass_z = True; s.render.film_transparent = True; c = s.cycles; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'FAST'; print('MUNDO %s montado %.1fs' % (qual, time.time() - t0), flush=True)
    for f in lista:
        t = time.time(); c.samples = am*4//3 if f < 60 else 96 if f == g.PAROU else am*2 if f >= g.CORTA[0] else am; W.quadro(f); dentro_ = qual == 'A' and f < 237; s.render.film_transparent = not dentro_; dentro_ and ceu_na_cena(f); s.render.use_motion_blur = 60 <= f <= 335; c.transparent_max_bounces = 24 if qual == 'B' and f >= g.CORTA[0] else 4; t1 = time.time(); s.cycles.seed = 1000 + f; n = os.path.join(CACHE, 'g%s_%03d_%d%s_p00' % (qual, f, larg, suf)); s.render.filepath = n + '_tmp.exr'; bpy.ops.render.render(write_still=True); os.replace(n + '_tmp.exr', n + '.exr'); print('Q%s %d %.1fs (preparo %.1f)' % (qual, f, time.time() - t, t1 - t), flush=True)
        if time.time() - t0 > lim*60: print('PAUSA'); break
