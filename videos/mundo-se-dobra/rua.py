"""Rua e calcada: concreto com junta, meio-fio, asfalto molhado com pocas. Serve aos dois mundos."""
from nucleo import *
import movimento as mv
CALC, MEIO, NIVEL = 3.15, 2.98, -.13                             # onde comeca a calcada, onde acaba o meio-fio, altura do asfalto

def mat_asfalto(alto=False):
    m, t = material('asfalto'); p = no(t, 'ShaderNodeNewGeometry'); x, y, z = separa(t, p); gr_ = ruido(t, p, 160, 4, .75); ag = no(t, 'ShaderNodeTexVoronoi', Vector=p, Scale=95.); gd = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(1., .38, 1.)), .26, 6, .5); md = ruido(t, p, 2.1, 6, .6); rem = (ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(.8, .16, 1.)), .5, 3).faixa(.56, .58))
    poca = (gd*.72 + md*.28 + (x - 2.98).abs().faixa(0., 1.1, .075, 0.)).faixa(.585 if alto else .500, .615 if alto else .535); umido = (gd*.65 + md*.35).faixa(.36, .52)
    rac = no(t, 'ShaderNodeTexVoronoi', {'feature': 'DISTANCE_TO_EDGE'}, Vector=no(t, 'ShaderNodeVectorMath', i0=p, i1=ruido(t, p, 1.3, 5, cor=True)), Scale=.33); piche = rac.faixa(.004, .010, 1., 0.)*ruido(t, p, .2, 3).faixa(.48, .56)
    c = mist(t, ag.faixa(.0, .55), (.052, .050, .048), (.022, .022, .022)); c = mist(t, gr_*.6, c, (.014, .014, .015)); c = mist(t, rem*.6, c, (.013, .013, .014)); c = mist(t, piche, c, (.010, .010, .011)); c = mist(t, umido*.45, c, (.016, .016, .017)); c = mist(t, poca, c, (.010, .009, .008)); c = mist(t, 1., c, (.62, .60, .58), 'MULTIPLY') if alto else c
    # faixa amarela gasta no meio da avenida e linha branca de borda
    gasto = ruido(t, p, 9., 6, .72); am = ((x + 19.35).abs().faixa(.055, .065, 1., 0.) + (x + 19.65).abs().faixa(.055, .065, 1., 0.))*gasto.faixa(.40, .55); c = mist(t, am*.75*(1. - poca), c, (.42, .26, .035)); br = ((x + 27.4).abs().faixa(.05, .06, 1., 0.) + (x - .3 + 1.).abs().faixa(.05, .06, 0., 0.))*gasto.faixa(.42, .58); c = mist(t, br*.7*(1. - poca), c, (.42, .41, .38))
    rug = (1. - poca)*(.58 - umido*.22) + .015; alt = (ag*-.6 + gr_*.5)*(1. - poca)*(1. - umido*.45); fecha(t, principled(t, Base_Color=c, Roughness=rug, Specular_IOR_Level=.5, IOR=1.36, Normal=relevo(t, alt, .55, .006))); return m

def mat_concreto(morto):
    m, t = material('calcada'); p = no(t, 'ShaderNodeNewGeometry'); x, y, z = separa(t, p); r = no(t, 'ShaderNodeNewGeometry', saida='Random Per Island'); g = ruido(t, p, 1.5, 8, .65); f = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(12, 160, 10)), 1., 4); pt = ruido(t, p, 130, 3, .7); um = ruido(t, p, .42, 5).faixa(.44, .56)
    rac = no(t, 'ShaderNodeTexVoronoi', {'feature': 'DISTANCE_TO_EDGE'}, Vector=no(t, 'ShaderNodeVectorMath', i0=p, i1=ruido(t, p, 2.3, 5, cor=True)), Scale=.7).faixa(.002, .007, 1., 0.)*ruido(t, p, .3, 2).faixa(.52 if morto else .60, .58 if morto else .66)
    c = rampa(t, g*.75 + r*.30, [(.25, (.085, .080, .072)), (.55, (.150, .143, .130)), (.85, (.215, .205, .188))]); c = mist(t, pt*.45, c, (.09, .085, .075)); c = mist(t, rac, c, (.012, .010, .008)); c = mist(t, um*.62, c, (.050, .047, .042)); fecha(t, principled(t, Base_Color=c, Roughness=(1. - um*.55)*.85, Specular_IOR_Level=.45, Normal=relevo(t, f*.5 + g*.4 + pt*.4 - rac*1.5, .45, .004))); return m

def monta(morto, larga=False):
    ma, mc = mat_asfalto(larga), mat_concreto(morto); rng = np.random.default_rng(3); W = 130 if larga else 70; objeto('asfalto', malha('asfalto', [(-31, -W, NIVEL), (MEIO, -W, NIVEL), (MEIO, W, NIVEL), (-31, W, NIVEL)], [(0, 1, 2, 3)], ma)); m = Monte()
    def laje(x0, x1, y0, y1, h=.0):
        b = .012; e = rng.normal(0, .004, 4) if morto else rng.normal(0, .001, 4); V_ = np.array([(x0, y0, -.2), (x1, y0, -.2), (x1, y1, -.2), (x0, y1, -.2), (x0, y0, h-b), (x1, y0, h-b), (x1, y1, h-b), (x0, y1, h-b), (x0+b, y0+b, h+e[0]), (x1-b, y0+b, h+e[1]), (x1-b, y1-b, h+e[2]), (x0+b, y1-b, h+e[3])]); m.poe(V_, [(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(5,6,10,9),(6,7,11,10),(7,4,8,11),(8,9,10,11)])
    for y in np.arange(-W, W, 1.52): laje(CALC + .008, mv.PG0 - .01, y + .006, y + 1.514)
    for y in np.arange(-W, W, 3.04): laje(MEIO, CALC, y + .004, y + 3.036, .008)
    if larga:
        for y in np.arange(-W, W, 1.52): laje(-33.2, -31.65, y + .006, y + 1.514)
        for y in np.arange(-W, W, 3.04): laje(-31.62, -31.45 + .02, y + .004, y + 3.036, .008)
        objeto('sarjeta', malha('sarjeta', [(-31.5, -W, NIVEL+.001), (-31, -W, NIVEL+.001), (-31, W, NIVEL+.001), (-31.5, W, NIVEL+.001)], [(0, 1, 2, 3)], ma))
    objeto('calcada', m.malha('calcada', [mc])); return ma, mc
