"""Rua e calcada: concreto com junta, meio-fio, asfalto molhado com pocas. Serve aos dois mundos."""
from nucleo import *
import movimento as mv
CALC, MEIO, NIVEL = 3.15, 2.98, -.13                             # onde comeca a calcada, onde acaba o meio-fio, altura do asfalto

def mat_asfalto(alto=False):
    """brita de 6 a 9 mm presa em piche: cada pedra com sua cor e altura; agua so nas pocas e nos vaos"""
    m, t = material('asfalto'); p = no(t, 'ShaderNodeNewGeometry'); x, y, z = separa(t, p); vo = lambda e, s=0: no(t, 'ShaderNodeTexVoronoi', saida=s, Vector=p, Scale=e)
    d1, c1 = vo(125.), separa(t, vo(125., 1), True); d2, c2 = vo(310.), separa(t, vo(310., 1), True); pedra = d1.faixa(.18, .46, 1., 0.); fina = d2.faixa(.15, .45, 1., 0.); tem = c1[0].faixa(.30, .40)
    gd = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(1., .38, 1.)), .26, 6, .5); md = ruido(t, p, 2.1, 6, .6); gr_ = ruido(t, p, 24, 5, .7); lim = (.585, .615) if alto else (.488, .512)
    poca = (gd*.72 + md*.28 + (x - 2.98).abs().faixa(0., .9, .085, 0.)).faixa(*lim); umido = (gd*.72 + md*.28).faixa(lim[0] - .12, lim[0])
    cel = rampa(t, c1[1], [(0, (.014, .014, .0135)), (.45, (.028, .027, .0255)), (.8, (.056, .053, .049)), (1, (.11, .10, .09))]); piche = (.007, .007, .0075)
    c = mist(t, pedra*tem, piche, cel); c = mist(t, fina*(1. - pedra*tem)*.55, c, (.026, .025, .024)); c = mist(t, gr_.faixa(.35, .75)*.45, c, (.010, .0097, .0095))
    rem = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(.8, .16, 1.)), .5, 3).faixa(.56, .58); c = mist(t, rem*.5, c, (.014, .014, .015)); rac = no(t, 'ShaderNodeTexVoronoi', {'feature': 'DISTANCE_TO_EDGE'}, Vector=no(t, 'ShaderNodeVectorMath', i0=p, i1=ruido(t, p, 1.3, 5, cor=True)), Scale=.33).faixa(.003, .009, 1., 0.)*ruido(t, p, .2, 3).faixa(.44, .52); c = mist(t, rac, c, (.005, .005, .005))
    gasto = ruido(t, p, 9., 6, .72); am = ((x + 19.35).abs().faixa(.055, .065, 1., 0.) + (x + 19.65).abs().faixa(.055, .065, 1., 0.))*gasto.faixa(.40, .55); c = mist(t, am*.75, c, (.42, .26, .035)); br = (x + 27.4).abs().faixa(.05, .06, 1., 0.)*gasto.faixa(.42, .58); c = mist(t, br*.7, c, (.42, .41, .38))
    c = mist(t, umido*.62, c, mist(t, 1., c, (.30, .30, .31), 'MULTIPLY')); c = mist(t, poca, c, (.006, .0055, .005)); c = mist(t, 1., c, (.55, .53, .52), 'MULTIPLY') if alto else c
    rug = (1. - poca)*((1. - umido*.35)*.78 + c1[2]*.10) + .012; alt = (pedra*tem*(c1[2]*.6 + .5) + fina*.30 + gr_*.35 - rac*1.4)*(1. - poca)
    fecha(t, principled(t, Base_Color=c, Roughness=rug, Specular_IOR_Level=(poca*.42 + .08 + umido*.08), IOR=1.36, Normal=relevo(t, alt, .85, .0032))); return m

def mat_concreto(morto):
    m, t = material('calcada'); p = no(t, 'ShaderNodeNewGeometry'); x, y, z = separa(t, p); r = no(t, 'ShaderNodeNewGeometry', saida='Random Per Island'); g = ruido(t, p, 1.5, 8, .65); f = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(12, 160, 10)), 1., 4); pt = ruido(t, p, 130, 3, .7); um = ruido(t, p, .42, 5).faixa(.44, .56)
    rac = no(t, 'ShaderNodeTexVoronoi', {'feature': 'DISTANCE_TO_EDGE'}, Vector=no(t, 'ShaderNodeVectorMath', i0=p, i1=ruido(t, p, 2.3, 5, cor=True)), Scale=.7).faixa(.002, .008, 1., 0.)*ruido(t, p, .3, 2).faixa(.46 if morto else .56, .52 if morto else .62)
    d, k = no(t, 'ShaderNodeTexVoronoi', Vector=p, Scale=170.), separa(t, no(t, 'ShaderNodeTexVoronoi', saida=1, Vector=p, Scale=170.), True); grao = d.faixa(.1, .42, 1., 0.)*k[0].faixa(.55, .7); manc = ruido(t, p, 5.5, 7, .72)
    c = rampa(t, g*.75 + r*.30, [(.25, (.070, .064, .055)), (.55, (.125, .117, .103)), (.85, (.185, .174, .155))]); c = mist(t, grao*.7, c, mist(t, k[1], (.055, .050, .045), (.34, .32, .29))); c = mist(t, manc.faixa(.46, .66)*.75, c, (.050, .044, .036)); c = mist(t, f*.30, c, (.075, .069, .060)); c = mist(t, rac, c, (.010, .009, .007)); c = mist(t, um*.55, c, mist(t, 1., c, (.34, .33, .32), 'MULTIPLY')); c = mist(t, (z + .02).faixa(-.11, .0, .65, 0.), c, (.030, .027, .022))
    fecha(t, principled(t, Base_Color=c, Roughness=(1. - um*.30)*.90, Specular_IOR_Level=.28, Normal=relevo(t, f*.45 + g*.4 + grao*.5 + manc*.35 + pt*.3 - rac*1.6, .65, .0035))); return m

def detritos(morto):
    """o que o vento junta: folhas na sarjeta e na calcada, pedrisco no pe do meio-fio, mato na junta"""
    import grama as gr; rng = np.random.default_rng(71); mf = bpy.data.materials.get('folha_seca') or gr.mat_folha_seca(); fs = [gr.folha_seca(np.random.default_rng(80 + k)) for k in range(8)]; pc = pecas('folhas_rua', [malha('fr%d' % k, q[0], q[1], mf, dict(dados=('POINT', 'FLOAT_COLOR', q[2]))) for k, q in enumerate(fs)])
    n = 120 if morto else 46; m = n//2; x = np.r_[2.98 - np.abs(rng.normal(0, .10, m)), rng.uniform(.2, 4.75, n - m)]; y = rng.uniform(-4.2, 4.2, n); zz = np.where(x < MEIO, NIVEL, 0.) + .004; espalha('folhas_rua', np.c_[x, y, zz], np.c_[rng.normal(0, .16, (n, 2)), rng.random(n)*6.28], rng.uniform(.55, 1.15, n), rng.integers(0, 8, n), pc)
    V0, F0 = gr.esfera(1); m_, t = material('pedrisco'); r = no(t, 'ShaderNodeObjectInfo', saida=4); fecha(t, principled(t, Base_Color=rampa(t, r, [(0, (.035, .032, .028)), (.6, (.12, .11, .095)), (1, (.30, .28, .25))]), Roughness=.85)); ps = pecas('pedriscos', [malha('pd%d' % k, V0*(1 + np.random.default_rng(k).normal(0, .16, (len(V0), 1)))*np.random.default_rng(k + 9).uniform(.6, 1.2, 3), F0, m_, liso=False) for k in range(6)])
    n = 5200; m = 2600; x = np.r_[MEIO - np.abs(rng.normal(0, .07, m)), rng.uniform(.1, 4.79, n - m)]; y = rng.uniform(-4.5, 4.5, n); espalha('pedrisco', np.c_[x, y, np.where(x < MEIO, NIVEL, .0) + .001], rng.random((n, 3))*6.28, rng.lognormal(np.log(.0022), .5, n).clip(.0008, .009), rng.integers(0, 6, n), ps)

def monta(morto, larga=False):
    ma, mc = mat_asfalto(larga), mat_concreto(morto); rng = np.random.default_rng(3); W = 130 if larga else 70; L0 = -15. if larga else -31.; objeto('asfalto', malha('asfalto', [(L0, -W, NIVEL), (MEIO, -W, NIVEL), (MEIO, W, NIVEL), (L0, W, NIVEL)], [(0, 1, 2, 3)], ma)); m = Monte()
    def laje(x0, x1, y0, y1, h=.0):
        b = .012; e = rng.normal(0, .004, 4) if morto else rng.normal(0, .001, 4); V_ = np.array([(x0, y0, -.2), (x1, y0, -.2), (x1, y1, -.2), (x0, y1, -.2), (x0, y0, h-b), (x1, y0, h-b), (x1, y1, h-b), (x0, y1, h-b), (x0+b, y0+b, h+e[0]), (x1-b, y0+b, h+e[1]), (x1-b, y1-b, h+e[2]), (x0+b, y1-b, h+e[3])]); m.poe(V_, [(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(5,6,10,9),(6,7,11,10),(7,4,8,11),(8,9,10,11)])
    for y in np.arange(-W, W, 1.52): laje(CALC + .008, mv.PG0 - .01, y + .006, y + 1.514)
    for y in np.arange(-W, W, 3.04): laje(MEIO, CALC, y + .004, y + 3.036, .008)
    if larga:
        for y in np.arange(-W, W, 1.52): laje(-17.2, -15.65, y + .006, y + 1.514)
        for y in np.arange(-W, W, 3.04): laje(-15.62, -15.45 + .02, y + .004, y + 3.036, .008)
        objeto('sarjeta', malha('sarjeta', [(-15.5, -W, NIVEL+.001), (-15, -W, NIVEL+.001), (-15, W, NIVEL+.001), (-15.5, W, NIVEL+.001)], [(0, 1, 2, 3)], ma))
    objeto('calcada', m.malha('calcada', [mc]))
    if not larga: detritos(morto)
    return ma, mc
