"""O bairro das cenas 1 a 3, ja com as cores finais. A casa do meio tem dois estados no material: tinta velha descascada e tinta nova, separados pela frente da onda.
python bairro.py ceus                         os dois ceus em panoramica (uma vez)
python bairro.py foto LARG AMOSTRAS 134 262   um quadro inteiro, com transparencia no lugar do ceu
python bairro.py gota LARG AMOSTRAS 12        so a gota, refletindo o bairro"""
import sys, time; from adapta import *
import jardim; from jardim import arvores, quintal, morto, ceu, casa, rua, gr, vivo
import onda as O
CX, CY = mp.CASA_XY; LADO = quintal.LADO; quintal.TOM = (1.55, 1.50, 1.05)          # grama um pouco mais clara que no filme do jardim: aqui ela aparece de longe
TINTAS = [(.250, .390, .215), (.130, .265, .430), (.780, .650, .400), (.400, .095, .050), (.480, .330, .190), (.300, .420, .440)]      # salvia, azul, creme, tijolo, areia, verde-agua acinzentado
ORDEM = [2, 3, 0, 2, 1, 3, 0, 4, 1, 2, 3, 0, 2, 1, 3]                    # vizinhas (do 0 ao 7) e casas da frente (do 8 em diante): duas iguais nunca lado a lado
TELHAS = [(1.5, 1.05, .82), (1., 1., 1.08), (1.6, 1.1, .8), (.9, .9, .95), (1.25, 1.05, .95), (1.4, 1., .78)]

# ---------------------------------------------------------------- a casa do meio
def tinta_de_casa(nome_, nova, velha, vao=.40, ripa=.165, rug=.38):
    """dois estados no mesmo material. velho: tinta desbotada, placas soltas, madeira cinza. novo: esmalte acetinado. No meio, um cordao de tinta molhada"""
    m, t = material(nome_); p = no(t, 'ShaderNodeTexCoord', saida=3); x, y, z = separa(t, p); r = no(t, 'ShaderNodeNewGeometry', saida='Random Per Island'); r2 = (r*7.13).fr(); M = lambda a, b, c: no(t, 'ShaderNodeMapping', i0=p, i3=(a, a, b), i1=(c, c, c))
    # frente: cada tabua anda no seu passo, e a beira vai riscada pelas cerdas
    cerda = ruido(t, M(1.1, 95., 0.), 1., 3, .6); larga = ruido(t, p, 1.3, 3); C, q, l = O.onda(t, (r*2. - 1.)*.80 + (larga - .5)*.9); q = q + l*.20 + (cerda - .5)*l*.55; novo = q.faixa(-.006, .006); O.grava(t, novo)
    # velho
    pl = ruido(t, M(.62, 1.7, 3.), .62, 6, .60); me = ruido(t, M(1., 3.4, 7.), 3.4, 6, .66); fi = ruido(t, M(1., 1.6, 0.), 21., 4, .7); baixo = z.faixa(.35, 1.5, .13, 0.) + z.faixa(2.7, 3.2, 0., .05); h = pl*.70 + me*.22 + fi*.08 + (r - .5)*.13 + baixo; lim = .655 - vao*.30; solta = h.faixa(lim, lim + .010); aro = h.faixa(lim - .020, lim - .004)*(1. - solta); pre = h.faixa(lim - .085, lim - .02)*(1. - solta)
    veio = ruido(t, M(1.4, 150., 0.), 1., 5, .65); veio2 = ruido(t, M(.5, 40., 5.), 1., 4, .6); mad = mist(t, veio, (.060, .053, .046), (.205, .186, .160)); mad = mist(t, veio2.faixa(.5, .75)*.5, mad, (.070, .060, .050)); trinca = no(t, 'ShaderNodeTexVoronoi', {'feature': 'DISTANCE_TO_EDGE'}, Vector=M(9., 38., 2.), Scale=1.).faixa(.0, .055, 1., 0.); escor = ruido(t, M(7., .5, 1.), 1., 4, .6).faixa(.52, .74)*z.faixa(.4, 3.0, 1., .25)
    tv = mist(t, r2*.40, tuple(velha), tuple(np.array(velha)*.74)); tv = mist(t, escor*.45, tv, (.17, .15, .12)); tv = mist(t, trinca*(pre*.85 + .10), tv, (.07, .06, .05)); tv = mist(t, aro*.7, tv, tuple(np.minimum(np.array(velha)*1.35, .85))); cv = mist(t, solta, tv, mad); sombra = q.faixa(-.075, -.030, 0., .86); cv = mist(t, sombra, cv, (.012, .011, .010)); av = (1. - solta)*.9 + aro*.5 - trinca*(pre*.6 + .1) + veio*.18
    # novo
    seca = q.faixa(.0, 1.5, 1., 0.); rolo = ruido(t, p, 160., 3, .55); fina = ruido(t, M(2., 240., 1.), 1., 3, .6); lab = q.faixa(.0, .020)*q.faixa(.055, .105, 1., 0.); fundo_ = q.faixa(.06, .13)*q.faixa(.16, .42, 1., 0.); cn = mist(t, r2*.10, tuple(nova), tuple(np.array(nova)*.86)); cn = mist(t, seca*.35, cn, tuple(np.array(nova)*[.90, .84, .8])); cn = mist(t, fundo_*.42, cn, tuple(np.array(nova)*[.62, .56, .6])); cn = mist(t, lab*.88, cn, tuple(np.minimum(np.array(nova)*1.35 + .16, .97))); molh = q.faixa(.0, .03)*q.faixa(.10, .75, 1., 0.); gomo = ruido(t, M(2.2, 17., 5.), 1., 3, .55); ralo = q.faixa(.0, .30, 1., 0.)*cerda.faixa(.50, .62)*.40; cn = mist(t, ralo, cn, mist(t, .55, cv, cn)); an = rolo*.10 + fina*.16 + lab*5.0 + molh*gomo*5.5 + .9
    fecha(t, principled(t, Base_Color=mist(t, novo, cv, cn), Roughness=mist_f(t, novo, .92, seca*-(rug - .10) + rug), Specular_IOR_Level=mist_f(t, novo, .22, molh*.45 + .45), Normal=relevo(t, mist_f(t, novo, av, an), .85, .0055))); return m
def mist_f(t, f, a, b):
    n = t.nodes.new('ShaderNodeMix'); n.data_type = 'FLOAT'; n.clamp_factor = True; liga(t, n.inputs[0], f); liga(t, n.inputs[2], a); liga(t, n.inputs[3], b); return V(t, n.outputs[0])

def telha_dupla():
    """velha: clara, seca, com musgo. nova: marrom quente. Vira telha por telha, com brilho molhado na chegada"""
    m, t = material('telha_p'); r = no(t, 'ShaderNodeNewGeometry', saida='Random Per Island'); p = no(t, 'ShaderNodeTexCoord', saida=3); g = ruido(t, p, 120, 3, .7); mu = ruido(t, p, .75, 7, .62); me = ruido(t, p, 6., 5, .7); C, q, l = O.onda(t, (r*2. - 1.)*.85 + (ruido(t, p, 9., 3) - .5)*.9); novo = q.faixa(-.02, .02); O.grava(t, novo)
    cv = rampa(t, r, [(0, (.105, .100, .095)), (.5, (.165, .158, .148)), (1, (.245, .235, .215))]); cv = mist(t, (mu*.7 + me*.3).faixa(.50, .62)*.75, cv, (.060, .068, .036)); cv = mist(t, me.faixa(.55, .75)*.4, cv, (.30, .29, .27)); cn = rampa(t, r, [(0, (.070, .034, .022)), (.5, (.125, .060, .036)), (1, (.190, .098, .060))]); mo = q.faixa(.0, 1.2, 1., 0.); cn = mist(t, mo*.35, cn, mist(t, 1., cn, (.55, .5, .5), 'MULTIPLY')); c = mist(t, novo, cv, cn); c = mist(t, g*.45, c, mist(t, 1., c, (.35, .35, .35), 'MULTIPLY'))
    perto = no(t, 'ShaderNodeCameraData', saida=2).faixa(.25, 2.2, 1., 0.); vg = lambda s_: no(t, 'ShaderNodeTexVoronoi', saida=s_, Vector=p, Scale=720.); dg, cg = vg(0), separa(t, vg(1), True); c = mist(t, perto*.75, c, mist(t, 1., c, rampa(t, cg[0], [(0, (.35, .34, .34)), (.5, (.95, .93, .90)), (1, (2.1, 2.0, 1.85))]), 'MULTIPLY')); c = mist(t, perto*dg.faixa(.38, .72)*.85, c, (.016, .014, .013))
    fr = no(t, 'ShaderNodeValue'); fr.q.node.name = 'AMARELO'; rala = (q/(fr + .0001) + (r - .5)*.55 + (ruido(t, p, 14., 5, .65) - .5)*1.3).faixa(.72, .86, 1., 0.); tin = q.faixa(-.004, .004)*rala; c = mist(t, tin, c, mist(t, (ruido(t, p, 26., 5, .6)*.6 + (1. - perto*(1. - dg))*.4).faixa(.30, .75)*.75, tuple(TINTA*1.02), tuple(TINTA*[.70, .60, .5])))
    fecha(t, principled(t, Base_Color=c, Roughness=mist_f(t, tin, mist_f(t, novo, .95, mo*-.62 + .80), .24), Specular_IOR_Level=mist_f(t, tin, mist_f(t, novo, .2, .4), .35), Normal=relevo(t, mist_f(t, tin, g + me*.4*(1. - novo) + perto*(1. - dg)*.35, g*.35 + perto*(1. - dg)*.22 + ruido(t, p, 26., 5, .6)*.5 + 1.3), .6, .003))); return m

def cortina(forca):
    """atras do vidro: cortina clara em pregas, com um pouco de luz do dia"""
    m, t = material('cortina'); p = no(t, 'ShaderNodeTexCoord', saida=3); x, y, z = separa(t, p); u = y + x; g = ruido(t, p, 2.2, 3); pr = ((u*42. + g*5.).sen()*.5 + .5); vao = (u*1.55 + .32).fr().faixa(.0, .30)*(u*1.55 + .32).fr().faixa(.70, 1., 1., 0.); e = no(t, 'ShaderNodeEmission', Color=mist(t, vao, mist(t, pr, (.34, .32, .29), (.62, .59, .53)), (.030, .028, .026)), Strength=forca); fecha(t, e); return m

def descola_faces(me, passo=.0009, semente=4):
    """pecas que se cruzam no mesmo plano davam quadradinho preto no canto da janela: cada pedaco anda menos de 1 mm"""
    n = len(me.vertices); co = np.empty(n*3, np.float32); me.vertices.foreach_get('co', co); e = np.empty(len(me.edges)*2, np.int32); me.edges.foreach_get('vertices', e); e = e.reshape(-1, 2); r = np.arange(n)
    for _ in range(60):
        a = np.minimum(r[e[:, 0]], r[e[:, 1]]); v = r.copy(); np.minimum.at(v, e[:, 0], a); np.minimum.at(v, e[:, 1], a)
        if (v == r).all(): break
        r = v
    d = np.random.default_rng(semente).uniform(-passo, passo, (n, 3))[r]; me.vertices.foreach_set('co', (co.reshape(-1, 3) + d).ravel().astype(np.float32)); me.update()

def casa_principal():
    me = casa.monta('viva', tinta=tuple(TINTA)); me.name = 'casa_pintada'; descola_faces(me); G = linear(P_['cores']['guarnicao']); D = linear(P_['cores']['porta'])
    troca = dict(tabua=tinta_de_casa('pintada', TINTA*[1., 1., 1.], (.70, .68, .64), .46), guarnicao=tinta_de_casa('guarn', np.minimum(G, .86), (.74, .72, .68), .46), porta=tinta_de_casa('porta_p', D, (.24, .24, .23), .36, rug=.30), veneziana=tinta_de_casa('venez_p', D, (.28, .28, .27), .40), telha=telha_dupla(), luz=cortina(.55))
    for i, m in enumerate(list(me.materials)):
        k = m.name.split('.')[0]
        if k in troca: me.materials[i] = troca[k]
    return objeto('casa', me, loc=(CX, CY, 0))

def _pecas_lasca(pc):
    m, t = material('lasca'); lado_ = no(t, 'ShaderNodeNewGeometry', saida=6); r = no(t, 'ShaderNodeObjectInfo', saida=4); fecha(t, principled(t, Base_Color=mist(t, lado_, mist(t, r, (.36, .35, .33), (.58, .57, .53)), (.26, .24, .21)), Roughness=.9)); O.grava(t, 0.)
    for j in range(8):
        q = np.random.default_rng(j); a = np.linspace(0, 1, 7); b = np.linspace(-.5, .5, 6); A, B = np.meshgrid(a, b, indexing='ij'); cur = q.uniform(1.2, 2.6); R = 1/cur; X = R*np.sin(A*cur); Zs = R*(1 - np.cos(A*cur)); w = q.uniform(.5, 1.1)*(1 - .25*A + .10*np.sin(A*9 + j)); P = np.stack([Zs, B*w + .06*np.sin(A*5 + j), X], -1).reshape(-1, 3); i = (np.arange(6)[:, None]*6 + np.arange(5)).ravel(); pc.append(malha('lasca%d' % j, P, np.stack([i, i+6, i+7, i+1], 1), m))

def lascas(f):
    """2.200 lascas de tinta curvadas para fora, mais juntas no beiral, embaixo das janelas e no rodape. Encolhem quando a onda chega"""
    rng = np.random.default_rng(6); n = 7600; lado = rng.random(n); y = rng.uniform(-7.9, 7.9, n); z = .46 + 2.7*rng.random(n); x = np.full(n, -4.042); no_ = np.tile([-1., 0, 0], (n, 1)); k = lado > .74; x = np.where(k, rng.uniform(-3.9, 4.9, n), x); y = np.where(k, 8.042, y); no_[k] = [0, 1., 0]
    jan = [(-5, -3), (-1, 1), (3.4, 5.4)]; dens = .30 + .45*mp.suave(1.2, .5, z)*1. + .4*mp.suave(2.85, 3.15, z) + sum(.45*((y > a - .1) & (y < b + .1) & (z < .95) & (z > .55)) for a, b in jan)*~k; dentro = np.any([(y > a - .12) & (y < b + .12) & (z > .84) & (z < 2.56) for a, b in jan + [(1.75, 2.75)]], 0) & ~k; g = morto.campo(y + x, z*2.2, .55, 14, 4); ok = (rng.random(n) < dens*np.clip((g - .36)*5, 0, 1.6)) & ~dentro; x, y, z, no_ = x[ok], y[ok], z[ok], no_[ok]; n = len(x)
    velho = bpy.data.objects.get('lascas')
    if velho: g = velho.modifiers[0].node_group; me = velho.data; bpy.data.objects.remove(velho); bpy.data.meshes.remove(me); bpy.data.node_groups.remove(g)
    pc = [] if 'lascas' not in bpy.data.collections else None
    if pc is not None: _pecas_lasca(pc); pecas('lascas', pc)
    P = np.c_[x + CX, y + CY, z]; falta = np.linalg.norm(P - mp.P0, axis=1) - (mp.raio(f) if f >= mp.IMPACTO else -999); s = mp.suave(-.10, .12, falta); w = 1 - np.clip(falta/rng.uniform(.5, 1.3, n), 0, 1); e = rng.lognormal(np.log(.026), .45, n).clip(.010, .060)*s*(1 + .5*w); v = s > .02; giro = np.where(no_[:, 0] < 0, pi, pi/2); peca = rng.integers(0, 8, n)
    P = P + no_*(.16*w**2*rng.uniform(.3, 1., n))[:, None] - np.array([0, 0, 1.])*(.10*w**3*rng.random(n))[:, None]; R_ = np.c_[rng.normal(0, .5, n), rng.normal(0, .25, n), giro + rng.normal(0, .35, n)] + rng.normal(0, 1.6, (n, 3))*w[:, None]**1.5       # a lasca abre, solta e some quando a tinta chega
    if v.any(): espalha('lascas', P[v], R_[v], e[v], peca[v], bpy.data.collections['lascas'])

# ---------------------------------------------------------------- o resto da rua
def vizinhas():
    V_ = {}
    def malha_(k):
        if k not in V_: V_[k] = casa.monta('viva', semente=11 + k, luz=.5, tinta=TINTAS[k])
        return V_[k]
    i = 0
    for (x, y), rot in [(p, 0.) for p in mp.VIZINHAS] + [(p, pi) for p in mp.FRENTE]:
        k = ORDEM[i]; o = objeto('viz%02d' % i, malha_(k), loc=(x, y, 0), rot=(0, 0, rot)); o.color = (*TELHAS[k], 1); i += 1
    for m in bpy.data.materials:                                          # a frente passa em cada casa num pedaco so, com pouca irregularidade
        if m.name.split('.')[0] in ('tabua', 'guarnicao', 'telha', 'porta', 'veneziana') and not any(n.bl_idname == 'ShaderNodeOutputAOV' for n in m.node_tree.nodes): t = m.node_tree; O.grava(t, O.onda(t, (no(t, 'ShaderNodeNewGeometry', saida='Random Per Island')*2. - 1.)*.5)[0])

def ruas(ate=-230.):
    """asfalto, meio-fio, calcada em placas, entradas de carro e caminho da porta"""
    x0, x1 = mp.RUA_X; y0, y1 = ate, 70.; m, t = mat_rua(); objeto('asfalto', malha('asfalto', [(x0, y0, -.13), (x1, y0, -.13), (x1, y1, -.13), (x0, y1, -.13)], [(0, 1, 2, 3)], m)); mc = concreto(); M = Monte(); rng = np.random.default_rng(3)
    def laje(a, b, c, d, h=0.): e = rng.normal(0, .003, 4); g = .010; M.poe(np.array([(a, c, -.25), (b, c, -.25), (b, d, -.25), (a, d, -.25), (a, c, h - g), (b, c, h - g), (b, d, h - g), (a, d, h - g), (a + g, c + g, h + e[0]), (b - g, c + g, h + e[1]), (b - g, d - g, h + e[2]), (a + g, d - g, h + e[3])]), [(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(5,6,10,9),(6,7,11,10),(7,4,8,11),(8,9,10,11)])
    entradas = [k*mp.LOTE + 10.9 for k in range(-9, 4)]
    for y in np.arange(y0, y1, 1.6):
        for a, b in mp.CALCADAS: laje(a, b, y + .006, y + 1.594)
    for y in np.arange(y0, y1, 3.2):
        ab = any(abs(y + 1.6 - e) < 2.4 for e in entradas)
        for a, b in ((x1, x1 + .15), (x0 - .15, x0)): laje(a, b, y + .004, y + 3.196, -.09 if ab else .012)
    for e in entradas:
        q = np.linspace(18.76, 34.2, 6); [laje(a, b - .02, e - 1.5, e + 1.5, .008) for a, b in zip(q, q[1:])]
        laje(17.15, 18.75, e - 1.5, e + 1.5, .006)
        q = np.linspace(-9., 6.24, 6); [laje(a, b - .02, e - 1.9, e + 1.1, .008) for a, b in zip(q, q[1:])]; laje(6.25, 7.85, e - 1.9, e + 1.1, .006)
    for k in range(-9, 3):
        for x in np.arange(18.76, 27.5, 1.25): laje(x, x + 1.2, k*mp.LOTE + 1.65, k*mp.LOTE + 2.85, .010)
        for x in np.arange(-2.4, 6.2, 1.25): laje(x, x + 1.2, 11 + k*mp.LOTE - 2.85, 11 + k*mp.LOTE - 1.65, .010)
    objeto('calcada', M.malha('calcada', [mc]))

def mat_rua():
    """asfalto de bairro: cinza, remendo, trinca selada, um pouco de brilho rasante"""
    m, t = material('asfalto'); p = no(t, 'ShaderNodeNewGeometry'); x, y, z = separa(t, p); g = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(1., .30, 1.)), .35, 6, .6); f = ruido(t, p, 95., 4, .75); me = ruido(t, p, 3., 6, .65); c = rampa(t, g*.5 + me*.3 + f*.25, [(.32, (.050, .049, .047)), (.55, (.084, .081, .076)), (.78, (.135, .129, .118))]); roda = ((x - 10.6).abs().faixa(.0, .75, 1., 0.) + (x - 14.4).abs().faixa(.0, .75, 1., 0.)); c = mist(t, roda*.35, c, (.034, .034, .035)); tr = no(t, 'ShaderNodeTexVoronoi', {'feature': 'DISTANCE_TO_EDGE'}, Vector=no(t, 'ShaderNodeVectorMath', i0=p, i1=ruido(t, p, .9, 5, cor=True)), Scale=.13).faixa(.0015, .0045, 1., 0.)*ruido(t, p, .10, 2).faixa(.50, .58); c = mist(t, tr*.5, c, (.012, .012, .013)); bei = (x - 12.5).abs().faixa(4.0, 4.5); c = mist(t, bei*me.faixa(.4, .7)*.6, c, (.10, .085, .062))
    fecha(t, principled(t, Base_Color=c, Roughness=me*.16 + roda*-.10 + .56, Specular_IOR_Level=.45, Normal=relevo(t, f + me*.5, .6, .004))); return m, t
def concreto():
    m, t = material('calcada'); p = no(t, 'ShaderNodeNewGeometry'); r = no(t, 'ShaderNodeNewGeometry', saida='Random Per Island'); g = ruido(t, p, 1.3, 7, .65); f = ruido(t, p, 70, 4, .7); c = rampa(t, g*.65 + r*.35, [(.25, (.225, .210, .185)), (.55, (.335, .318, .288)), (.85, (.430, .412, .378))]); c = mist(t, ruido(t, p, 5., 6, .7).faixa(.52, .72)*.5, c, (.15, .135, .11)); fecha(t, principled(t, Base_Color=mist(t, f*.25, c, (.15, .14, .12)), Roughness=.9, Normal=relevo(t, g*.5 + f*.4, .5, .005))); return m

def no_lote(x, y):
    """1 onde nao pode nascer grama: casa, varanda, entrada de carro, caminho, canteiro"""
    k = np.round(y/mp.LOTE); u = y - k*mp.LOTE; k2 = np.round((y - 11)/mp.LOTE); u2 = y - 11 - k2*mp.LOTE; e1 = np.abs(((y - 10.9 + 11) % mp.LOTE) - 11); e2 = np.abs(((y - 10.5 + 11) % mp.LOTE) - 11)
    a = (x > 29.6) & (x < 39.2) & (np.abs(u) < 8.1); a |= (x > 27.6) & (x < 30.) & (u > .9) & (u < 6.); a |= (e1 < 1.72) & (x > 18) & (x < 36.5); a |= (u > 1.5) & (u < 3.) & (x > 18) & (x < 28)
    a |= (x < -4.6) & (x > -14.2) & (np.abs(u2) < 8.1); a |= (x < -2.6) & (x > -5.) & (u2 < -.9) & (u2 > -6.); a |= (e2 < 1.72) & (x < 7) & (x > -9.5); a |= (u2 < -1.5) & (u2 > -3.) & (x > -3) & (x < 7); return a

def ve(P, cams, *a):
    o = vivo.visivel(P, cams[0], *a)
    for c in cams[1:]: o |= vivo.visivel(P, c, *a)
    return o

def gramado(cams):
    rng = np.random.default_rng(5); i, j = np.meshgrid(np.arange(-46, 48), np.arange(-150, 50), indexing='ij'); x, y = i.ravel()*LADO + 12.5, j.ravel()*LADO; i, j = i.ravel(), j.ravel(); c = np.c_[x + LADO/2, y + LADO/2]; ok = ((c[:, 0] > 18.75 + .62) | (c[:, 0] < 6.25 - .62)) & ~no_lote(c[:, 0], c[:, 1]); d = np.min([np.linalg.norm(np.c_[c, np.zeros(len(c))] - np.array(q[:3]), axis=1) for q in cams], 0); nv = np.digitize(d, (7.2, 15., 36.)); var = np.array([q[4] for q in quintal.NIVEIS])[nv]; sx, sy = np.where(j % 2 == 0, 1, -1), np.where(i % 2 == 0, 1, -1); esp = rng.random(len(x)) < .5; sent = np.where(sx > 0, 0, 2) + np.where(sy*np.where(esp, -1, 1) > 0, 0, 1)
    P = np.c_[x, y + np.where(esp, LADO, 0), .015*(morto.campo(x, y, .2, 1, 2) - .5) - .012]; ok &= ve(np.c_[c, np.zeros(len(c))], cams, 1.08, 1.6) & (d < 150); usa = tuple(np.unique(nv[ok])); ma = quintal.pecas_novas(usa); espalha('grama', P[ok], np.zeros((ok.sum(), 3)), np.c_[np.full(len(x), 1.03), np.where(esp, -1.03, 1.03), rng.uniform(.94, 1.10, len(x))][ok], (nv*12 + sent*3 + (rng.random(len(x))*var).astype(int))[ok], ma); print('GRAMA', ok.sum(), 'placas, niveis', usa)
    m, t = material('capim_longe'); p = no(t, 'ShaderNodeNewGeometry'); g = ruido(t, p, .10, 6, .6); h = ruido(t, p, 7., 5, .7); dd = no(t, 'ShaderNodeCameraData', saida=2); ver = rampa(t, g*.5 + h*.5, [(.3, (.056, .086, .017)), (.6, (.104, .136, .028)), (.8, (.160, .176, .048))]); fecha(t, principled(t, Base_Color=mist(t, dd.faixa(60., 120.), mist(t, h, (.018, .026, .008), (.040, .056, .016)), ver), Roughness=.95, Specular_IOR_Level=.1)); [objeto('terra%d' % k, malha('terra%d' % k, [(a, -600, -.022), (b, -600, -.022), (b, 160, -.022), (a, 160, -.022)], [(0, 1, 2, 3)], m)) for k, (a, b) in enumerate(((18.74, 500.), (-500., 6.26)))]
    objeto('terra_fim', malha('terra_fim', [(6.2, -600, -.03), (18.8, -600, -.03), (18.8, -229.9, -.03), (6.2, -229.9, -.03)], [(0, 1, 2, 3)], m))

def plantas(cams):
    """arvores da rua, arbustos no pe das casas e a mata do fundo dos lotes"""
    rng = np.random.default_rng(8); pc = pecas('arv_rua', arvores.malhas(True, 70000, .09)); L = np.array(mp.ARVORES + [(.5, 4.), (1.2, 14.)]); n = len(L);          # as duas ultimas ficam fora do quadro, so para a sombra comprida atravessar o asfalto da frente
    espalha('arvores_rua', np.c_[L + rng.normal(0, .35, (n, 2)), np.full(n, -.05)], np.c_[np.zeros((n, 2)), rng.random(n)*6.28], rng.uniform(.74, .96, n), np.resize([0, 3, 0, 4, 3, 1], n), pc)
    n = 620; y = rng.uniform(-330, 62, n); x = np.where(rng.random(n) < .5, rng.uniform(47, 110, n), rng.uniform(-130, -52, n)); y = np.r_[y, rng.uniform(-420, -245, 260)]; x = np.r_[x, rng.uniform(-90, 110, 260)]; n = len(x); k = ve(np.c_[x, y, np.full(n, 4.)], cams, 1.25, 7.); x, y = x[k], y[k]; n = len(x); espalha('mata', np.c_[x, y, np.full(n, -.2)], np.c_[rng.normal(0, .03, (n, 2)), rng.random(n)*6.28], rng.uniform(.75, 1.40, n), rng.integers(0, 6, n), pecas('arv_mata', arvores.malhas(True, 34000, .15, semente=350)))
    A = []
    for (cx, cy), s in [(p, 1) for p in [mp.CASA_XY] + mp.VIZINHAS] + [(p, -1) for p in mp.FRENTE]:
        for u in np.r_[np.arange(-7.6, .9, .82), np.arange(6.3, 8.1, .82)]: A.append((cx + s*(-4.62 + rng.normal(0, .08)), cy + s*(u + rng.normal(0, .12)), rng.uniform(.060, .088) if (cx, cy) == mp.CASA_XY else rng.uniform(.075, .13)))
    A = np.array(A); k = ve(A*[1, 1, 0], cams, 1.1, 2.); A = A[k]; n = len(A); espalha('arbustos', np.c_[A[:, :2], np.full(n, -.62*A[:, 2]*3.2)], np.c_[np.zeros((n, 2)), rng.random(n)*6.28], np.c_[A[:, 2]*1.35, A[:, 2]*1.35, A[:, 2]], rng.choice([2, 4], n), pecas('arb', arvores.malhas(True, 42000, .30, semente=390)))

def miudezas():
    """caixa de correio, hidrante, poste de madeira com fio: rua de bairro americano, sem marca"""
    def mt(nome_, cor, rug=.5): m, t = material(nome_); g = ruido(t, no(t, 'ShaderNodeNewGeometry'), 9., 5); fecha(t, principled(t, Base_Color=mist(t, g*.4, cor, tuple(np.array(cor)*.55)), Roughness=rug)); return m
    mad, pre, ver, bra, fio = mt('poste', (.115, .082, .058), .9), mt('preto_f', (.020, .021, .023), .4), mt('hidr', (.42, .055, .030), .45), mt('claro', (.70, .69, .66), .5), mt('fio', (.012, .012, .013), .6); M = Monte(); mats = [mad, pre, ver, bra, fio]
    def tubo(c, raios, m, n=14, eixo=2): a = np.arange(n)*2*pi/n; V_ = np.concatenate([np.roll(np.c_[r*np.cos(a), r*np.sin(a), np.full(n, h)], eixo + 1, 1) + c for h, r in raios]); i = np.arange(len(raios) - 1)[:, None]*n; j = np.arange(n)[None]; M.poe(V_, np.stack([i+j, i+(j+1) % n, i+n+(j+1) % n, i+n+j], -1).reshape(-1, 4), m)
    for k in range(-8, 3):
        for x, s, y in ((17.02 + 1.95, 1, k*mp.LOTE + 8.4), (6.0, -1, k*mp.LOTE + 8.0)):
            M.caixa((x - .05, y - .05, -.1), (x + .05, y + .05, 1.08), 3); a = np.linspace(0, pi, 11); per = np.r_[[(-.11, 0)], np.c_[-.11*np.cos(a), .12 + .11*np.sin(a)], [(.11, 0)]]; n = len(per); V_ = np.concatenate([np.c_[np.full(n, x + e), y + per[:, 0], 1.08 + per[:, 1]] for e in (-.26, .26)]); i = np.arange(n); M.poe(V_, np.stack([i, (i+1) % n, n+(i+1) % n, n+i], 1), 1); [M.poe(np.r_[V_[b:b+n], [V_[b:b+n].mean(0)]], np.stack([i, (i+1) % n, np.full(n, n)], 1), 1) for b in (0, n)]; M.caixa((x + .10, y + .112, 1.18), (x + .13, y + .124, 1.42), 2)
    for y in (-15.2, -81.2, -147.): x = 17.95 + 1.35; tubo((x, y, 0), [(-.1, .16), (.03, .16), (.04, .11), (.52, .105), (.54, .135), (.58, .135), (.60, .11), (.68, .085), (.74, .035), (.78, .03), (.78, .0)], 2, 20); tubo((x, y, .42), [(-.20, .045), (.20, .045)], 2, 12, 1); tubo((x, y, .42), [(-.23, .06), (-.20, .06)], 3, 12, 1); tubo((x, y, .42), [(.20, .06), (.23, .06)], 3, 12, 1)
    ys = [-44. - 44.*k for k in range(5)]; X = 19.55          # do lado das casas, no meio do vao entre duas arvores e na frente delas
    for y in ys: tubo((X, y, 0), [(-.3, .17), (9.6, .115), (9.6, 0)], 0); M.caixa((X - 1.15, y - .05, 8.75), (X + 1.15, y + .05, 8.88), 0); [tubo((X + u, y, 8.88), [(0, .03), (.10, .045), (.16, .03), (.16, 0)], 1, 8) for u in (-1., -.45, .45, 1.)]
    for a, b in zip(ys, ys[1:]):
        for u in (-1., -.45, .45, 1.): q = np.linspace(0, 1, 18); P = np.c_[np.full(18, X + u), a + (b - a)*q, 9.04 - 4*.55*q*(1 - q)]; M.poe(np.concatenate([P + [0, 0, .011], P + [.011, 0, -.008], P + [-.011, 0, -.008]]), np.concatenate([np.stack([i0 + np.arange(17), i0 + np.arange(1, 18), i1 + np.arange(1, 18), i1 + np.arange(17)], 1) for i0, i1 in ((0, 18), (18, 36), (36, 0))]), 4)
    objeto('miudezas', M.malha('miudezas', mats, True))

# ---------------------------------------------------------------- luz e camera
def _sol(lado, alt): jardim._m.sol_em(lado, alt)
def ceus():
    """nublado e fim de tarde, em panoramica: iluminam a cena e servem de fundo para qualquer rumo da camera"""
    for n, L, A in (('luz', 2048, 16), ('fundo', 8192, 8)):
        for l in ('cinza', 'ouro'):
            g = os.path.join(CACHE, 'ceu_%s_%s.npy' % (n, l))
            if os.path.exists(g): continue
            s = zera(); render.ajusta(s, L, A, 0); s.render.film_transparent = False; s.render.resolution_x, s.render.resolution_y = L, L//2; c = bpy.data.cameras.new('p'); c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR'; s.camera = objeto('p', c, rot=(pi/2, 0, -pi/2)); _sol(mp.SOL_LADO, mp.SOL_ALTO)
            if l == 'cinza': morto.mundo_morto(60, forca=.60, visto=1.)
            else: ceu.mundo_vivo(.24 if n == 'luz' else .30, visto=1. if n == 'luz' else .62)
            render.passadas(s, 'pano_%s_%s' % (n, l), A, A, 99); a = pos.le(os.path.join(CACHE, 'pano_%s_%s_p00.exr' % (n, l))); im = a[next(k for k in a if k.endswith('Combined'))][..., :3]; np.save(g, im.astype(np.float16) if n == 'fundo' else im)
def luz(L):
    w = bpy.data.worlds.new('misto'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); d = no(t, 'ShaderNodeTexCoord', saida=0); q = []
    for l in ('cinza', 'ouro'): n = t.nodes.new('ShaderNodeTexEnvironment'); n.image = render.imagem('pl_' + l, np.load(os.path.join(CACHE, 'ceu_luz_%s.npy' % l))); liga(t, n.inputs[0], d); q.append(V(t, n.outputs[0]))
    bg = no(t, 'ShaderNodeBackground', Color=mist(t, float(L), q[0], q[1])); o = t.nodes.new('ShaderNodeOutputWorld'); t.links.new(bg.q, o.inputs[0]); w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 512; _sol(mp.SOL_LADO, mp.SOL_ALTO)
    if L < .999: ceu.rebate(.75*(1 - L), 40., 190., (.90, .95, 1.), 80.)
    if L > .001: ceu.sol(8.5*L, cor=(1., .92, .54), alt=mp.SOL_ALTO, lado=mp.SOL_LADO); ceu.rebate(.9*L, 50., 120., (.80, .88, 1.), 80.)

def camera(s, f, foco=None, fstop=22.):
    from mathutils import Matrix
    d = bpy.data.cameras.new('cam'); d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.sensor_width = 20.25; d.clip_start = .004; d.clip_end = 5000; o = objeto('cam', d); o.rotation_mode = 'QUATERNION'; ant = None
    for q in (f - 1, f, f + 1):
        q = max(q, 0); c = mp.camera(q); fr, di, ci = mp.base(c); r = Matrix(((di[0], ci[0], -fr[0]), (di[1], ci[1], -fr[1]), (di[2], ci[2], -fr[2]))).to_quaternion()
        if ant is not None and r.dot(ant) < 0: r.negate()
        ant = r; o.location = c[:3]; o.rotation_quaternion = r; d.lens = c[6]; o.keyframe_insert('location', frame=q); o.keyframe_insert('rotation_quaternion', frame=q); d.keyframe_insert('lens', frame=q)
    if foco: d.dof.use_dof = True; d.dof.focus_distance = foco; d.dof.aperture_fstop = fstop
    s.camera = o; return o

def cena(f):
    t = time.time(); s = zera(); s.render.fps = 30; O.quadro(f); c = [mp.camera(f)]; casa_principal(); lascas(f); vizinhas(); ruas(); miudezas(); gramado(c); plantas(c); luz(mp.luz(f)); camera(s, f); O.completa(s); s.frame_set(int(f)); print('MONTADA q%d %.0fs' % (f, time.time() - t), flush=True); return s

def regiao(s):
    reg = os.environ.get('REGIAO')
    if reg: x0, x1, y0, y1 = map(float, reg.split(',')); r = s.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, 1 - y1, 1 - y0
    return 'teste' if reg else 'rua'

def foto(f, larg, am, n=int(os.environ.get('POR', 32))):
    s = cena(f); render.ajusta(s, larg, n, .5 if f > mp.IMPACTO else 0.); vl = s.view_layers[0]; s.render.film_transparent = True; return render.passadas(s, '%s_q%d_%d' % (regiao(s), f, larg), am, n, 8)

if __name__ == '__main__':
    a = sys.argv[1:]; t = time.time()
    if a[0] == 'ceus': ceus()
    elif a[0] == 'foto': [foto(int(f), int(a[1]), int(a[2])) for f in a[3:]]
    print('PRONTO %s %.1fs' % (' '.join(a), time.time() - t), flush=True)
