"""Gramado: laminas de verdade, em placas de 1 m2. Nada de textura, nada de transparencia."""
import numpy as np
from nucleo import *
TAU = 2*np.pi

# ---------------------------------------------------------------- laminas
def laminas(rng, base, fi, tomba, curva, comp, larg, seg=5, corte=None, dobra=.45, torce=.6, seco=None, sorte=None, z0=0.0):
    """fitas curvas dobradas no meio. tomba = angulo da base com a vertical; curva = quanto ainda cai ate a ponta.
    corte = altura do cortador: quem passa disso perde a ponta (ponta reta e ressecada)."""
    n = len(base); T = np.linspace(0, 1, seg + 1); ang = tomba[:, None] + curva[:, None]*T[None]**1.4
    am = (ang[:, 1:] + ang[:, :-1])/2; d = 1/seg
    h = np.c_[np.zeros(n), np.cumsum(np.sin(am)*d, 1)]; v = np.c_[np.zeros(n), np.cumsum(np.cos(am)*d, 1)]
    comp = comp.copy(); full = comp.copy(); cortada = np.zeros(n, bool)
    if corte is not None:
        lim = corte*rng.normal(1, .07, n); topo = v.max(1)*comp; cortada = topo > lim; comp = np.where(cortada, comp*lim/np.maximum(topo, 1e-6), comp)
    # largura: fina no pe, cheia no meio, ponta afilada; a cortada perde so o fim
    fim = np.where(cortada, np.clip(comp/np.maximum(full, 1e-6), .45, .93), 1.)
    tt = T[None]*fim[:, None]; w = larg[:, None]*(.55 + .45*np.minimum(1, tt/.3))*np.maximum(1 - tt**3.2, .03)
    dx, dy = np.cos(fi)[:, None], np.sin(fi)[:, None]
    tor = (rng.normal(0, torce, n)[:, None])*T[None]; ca, sa = np.cos(tor), np.sin(tor)
    lado = np.stack([-dy*ca + dx*np.cos(ang)*sa, dx*ca + dy*np.cos(ang)*sa, -np.sin(ang)*sa], -1)
    nor = np.cross(np.stack([dx*np.sin(ang), dy*np.sin(ang), np.cos(ang)], -1), lado)
    z0 = np.broadcast_to(z0, (n,)); eixo = np.stack([base[:, :1] + dx*h*comp[:, None], base[:, 1:2] + dy*h*comp[:, None], z0[:, None] + v*comp[:, None]], -1)
    ond = rng.normal(0, .035, (n, seg + 1))*T[None]*comp[:, None]; eixo = eixo + lado*ond[..., None]
    a = eixo - lado*(w/2)[..., None]; b = eixo + nor*(w*dobra/2)[..., None]; c = eixo + lado*(w/2)[..., None]
    P = np.stack([a, b, c], 2).reshape(-1, 3)
    i0 = (np.arange(n)[:, None]*(seg + 1)*3 + np.arange(seg)[None]*3).reshape(-1); F = np.concatenate([np.stack([i0, i0+1, i0+4, i0+3], 1), np.stack([i0+1, i0+2, i0+5, i0+4], 1)])
    seco = np.zeros(n) if seco is None else seco; sorte = rng.random(n) if sorte is None else sorte
    D = np.zeros((n, seg + 1, 3, 4), np.float32); D[..., 0] = sorte[:, None, None]; D[..., 1] = tt[..., None]; D[..., 2] = np.array([0, .5, 1]); D[..., 3] = seco[:, None, None]
    # ponta cortada resseca no ultimo pedaco
    D[:, -1, :, 3] = np.maximum(D[:, -1, :, 3], (cortada*rng.uniform(.25, .95, n))[:, None])
    return P, F, D.reshape(-1, 4), eixo[:, -1]

def junta_partes(ps):
    n, V_, F_, D_ = 0, [], [], []
    for p in ps: V_.append(p[0]); F_.append(p[1] + n); D_.append(p[2]); n += len(p[0])
    return np.concatenate(V_), np.concatenate(F_), np.concatenate(D_)

def placa_viva(rng, perfilhos=3400, corte=.042, seg=5, incl=0.0, larg=.0027, palha=900, engorda=1.0):
    """1 m2 de gramado saudavel, cortado. incl = para onde o cortador deitou (faixas claras e escuras)."""
    moitas = rng.random((perfilhos//5, 2)); pe = moitas[rng.integers(0, len(moitas), perfilhos)] + rng.normal(0, .013, (perfilhos, 2)); pe = pe % 1.0
    k = rng.integers(3, 6, perfilhos); dono = np.repeat(np.arange(perfilhos), k); n = len(dono); ordem = np.concatenate([np.arange(q) for q in k])
    az = rng.random(perfilhos)*TAU; fi = az[dono] + ordem*np.pi + rng.normal(0, .5, n)
    sadio = rng.normal(0, 1, perfilhos)[dono]*.6 + rng.normal(0, 1, n)*.5
    tomba = np.abs(rng.normal(.18, .20, n)) + .16*ordem; curva = np.abs(rng.normal(.45, .45, n)); comp = rng.lognormal(np.log(.060), .28, n)*(1.0 - .10*ordem)
    L = larg*engorda*rng.lognormal(0, .22, n)
    base = pe[dono] + rng.normal(0, .0015, (n, 2))
    # o cortador empurra tudo um pouco para o mesmo lado
    vx, vy = np.sin(tomba)*np.cos(fi) + incl, np.sin(tomba)*np.sin(fi); fi = np.arctan2(vy, vx); tomba = np.arcsin(np.clip(np.hypot(vx, vy), 0, .98))
    seco = np.where(rng.random(n) < .035, rng.uniform(.5, 1, n), 0) + np.where((ordem >= 3) & (rng.random(n) < .25), rng.uniform(.3, .8, n), 0)
    A = laminas(rng, base, fi, tomba, curva, comp, L, seg, corte, seco=np.clip(seco, 0, 1), sorte=1/(1 + np.exp(-sadio)))
    # palha no fundo: o que o cortador deixou, deitado
    m = palha; B = laminas(rng, rng.random((m, 2)), rng.random(m)*TAU, rng.uniform(1.25, 1.62, m), rng.normal(.05, .15, m), rng.uniform(.015, .05, m), larg*engorda*rng.uniform(.5, 1.0, m), 3, None, torce=1.2, seco=np.full(m, 1.) , z0=rng.uniform(.002, .012, m))
    return junta_partes([A, B]), A[3]

def trevo(rng, n):
    """trevos de tres folhas; dados: g = distancia do centro, b = lado, a = 0"""
    P, F, D, k = [], [], [], 0
    for _ in range(n):
        c = rng.random(2); h = rng.uniform(.022, .046); r = rng.uniform(.006, .0105); az = rng.random()*TAU; incl = rng.normal(0, .22, 2); s = rng.random()
        for j in range(3):
            a = az + j*TAU/3 + rng.normal(0, .08); u = np.linspace(0, 1, 5); w = np.array([.10, .62, .95, .92, .42]); cx = np.array([0, .3, .6, .9, 1.0])*r*1.25
            cai = rng.uniform(.05, .35)
            for lado in (-1, 0, 1):
                y = lado*w*r*.62; x = cx - (np.array([0, 0, 0, 0, .16])*r if lado == 0 else 0); z = h - cai*x**1 + abs(lado)*r*.16
                P.append(np.stack([c[0] + x*np.cos(a) - y*np.sin(a), c[1] + x*np.sin(a) + y*np.cos(a), z + incl[0]*x*np.cos(a) + incl[1]*x*np.sin(a)], 1)); D.append(np.stack([np.full(5, s), u, np.full(5, (lado + 1)/2), np.zeros(5)], 1))
            i = np.arange(4); F += [np.stack([k+i, k+5+i, k+6+i, k+1+i], 1), np.stack([k+5+i, k+10+i, k+11+i, k+6+i], 1)]; k += 15
    return np.concatenate(P), np.concatenate(F), np.concatenate(D)

# ---------------------------------------------------------------- folha caida
def folha_seca(rng, comp=.075):
    """folha de arvore ressecada, enrolada, com nervura no atributo"""
    nu, nv = 22, 13; u = np.linspace(0, 1, nu); v = np.linspace(-1, 1, nv); U, W_ = np.meshgrid(u, v, indexing='ij')
    lob = 1 + rng.uniform(.10, .28)*np.sin(U*TAU*rng.uniform(2.6, 3.6) + .8); perfil = np.sin(np.pi*np.clip(U, 0, 1)**.8)**.75*lob*rng.uniform(.26, .40)
    x = U*comp; y = W_*perfil*comp; enr = rng.uniform(.8, 2.4); lat = rng.uniform(.8, 2.6)
    z = comp*(.10*np.sin(U*np.pi*enr + rng.random()*3) + .22*lat*np.abs(W_*perfil)**1.35 + .02*np.sin(9*U + 6*W_)) + rng.normal(0, .0006, U.shape)
    P = np.stack([x - comp/2, y, z - z.min()], -1).reshape(-1, 3); i = (np.arange(nu-1)[:, None]*nv + np.arange(nv-1)[None]).reshape(-1); F = np.stack([i, i+nv, i+nv+1, i+1], 1)
    D = np.stack([np.full(U.shape, rng.random()), U, W_*.5 + .5, np.ones(U.shape)], -1).reshape(-1, 4); return P, F, D

# ---------------------------------------------------------------- materiais
def mat_grama(nome='grama_viva', tom=(1., 1., 1.), posicao=None):
    m, t = material(nome); r, u, w = separa(t, atributo(t, 'dados'), True); seco = atributo(t, 'dados', saida=3)
    p = posicao(t) if posicao else no(t, 'ShaderNodeNewGeometry')
    man = ruido(t, p, .55, 4)*.6 + ruido(t, p, .07, 4)*.4; mic = ruido(t, p, 5.0, 3)                                                   # manchas grandes e pequenas do terreno
    v = (r*.62 + man*.55 + mic*.35 - .26).faixa(0, 1, suave=False)
    meio = rampa(t, v, [(0, (.022, .060, .011)), (.30, (.040, .098, .015)), (.62, (.068, .140, .020)), (1, (.130, .180, .032))])
    pe = mist(t, v, (.075, .078, .026), (.135, .125, .050)); ponta = mist(t, .35, meio, (.105, .165, .040))
    c = mist(t, u.faixa(.02, .42), pe, meio); c = mist(t, u.faixa(.45, 1.0), c, ponta)
    ner = ((w*34.).sen()*.5 + .5); eixo = (w - .5).abs().faixa(.0, .12, 1., 0.)
    c = mist(t, ner*.22, c, (.02, .045, .01)); c = mist(t, eixo*.30, c, (.13, .18, .06))
    palha = rampa(t, r, [(0, (.16, .105, .050)), (.45, (.30, .215, .105)), (.8, (.42, .33, .18)), (1, (.20, .15, .09))]); c = mist(t, seco, c, palha)
    if tom != (1., 1., 1.): c = mist(t, 1., c, tom, 'MULTIPLY')
    tr = mist(t, seco, mist(t, 1., c, (1.72, 1.85, .55), 'MULTIPLY'), mist(t, 1., c, (1.1, .95, .65), 'MULTIPLY'))
    bmp = relevo(t, ner*.6 + eixo, .35, .0004)
    ref = principled(t, Base_Color=c, Roughness=(r*.16 + .36), Specular_IOR_Level=(1. - seco*.7)*.42, Normal=bmp, IOR=1.42)
    luz = no(t, 'ShaderNodeBsdfTranslucent', Color=tr, Normal=bmp)
    fecha(t, no(t, 'ShaderNodeMixShader', i0=(1. - seco*.5)*.46, i1=ref, i2=luz)); return m

def mat_trevo():
    m, t = material('trevo'); r, u, w = separa(t, atributo(t, 'dados'), True)
    c = mist(t, r, (.028, .085, .022), (.055, .130, .034)); anel = ((u - .5 - (w - .5).abs()*.3).abs()).faixa(.05, .14, 1., 0.); c = mist(t, anel*.30, c, (.20, .27, .15))
    ner = (((w - .5).abs()*22. + u*9.).sen()*.5 + .5); c = mist(t, ner*.18, c, (.02, .05, .015))
    fecha(t, no(t, 'ShaderNodeMixShader', i0=.38, i1=principled(t, Base_Color=c, Roughness=.55, Specular_IOR_Level=.35, Normal=relevo(t, ner, .3, .0004)), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=mist(t, 1., c, (1.7, 1.7, .7), 'MULTIPLY')))); return m

def mat_folha_seca():
    m, t = material('folha_seca'); r, u, w = separa(t, atributo(t, 'dados'), True); n_ = no(t, 'ShaderNodeTexCoord', saida=3)
    c = rampa(t, (r*.7 + ruido(t, n_, 60, 5)*.6 - .15).faixa(0, 1), [(0, (.050, .026, .013)), (.4, (.150, .074, .030)), (.75, (.26, .135, .052)), (1, (.34, .21, .09))])
    d = (w - .5).abs(); ner = ((u*16. - d*13.).fr() - .5).abs().faixa(.0, .10, 1., 0.); eixo = d.faixa(0, .05, 1., 0.); vv = ner.max(eixo)
    c = mist(t, vv*.5, c, (.36, .24, .12)); b = relevo(t, vv*.8 + ruido(t, n_, 180, 3)*.7, .5, .0009)
    fecha(t, no(t, 'ShaderNodeMixShader', i0=.30, i1=principled(t, Base_Color=c, Roughness=.62, Specular_IOR_Level=.3, Normal=b), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=mist(t, 1., c, (1.4, .95, .5), 'MULTIPLY'), Normal=b))); return m

def mat_terra(nome='terra', escuro=1.0, posicao=None):
    m, t = material(nome); p = posicao(t) if posicao else no(t, 'ShaderNodeNewGeometry'); g = ruido(t, p, 7, 6, .62); f = ruido(t, p, 90, 5, .7); k = no(t, 'ShaderNodeTexVoronoi', Vector=p, Scale=55.)
    c = rampa(t, g*.6 + f*.45, [(.25, (.016*escuro, .010*escuro, .0065*escuro)), (.55, (.050*escuro, .032*escuro, .020*escuro)), (.85, (.115*escuro, .080*escuro, .052*escuro))])
    fecha(t, principled(t, Base_Color=c, Roughness=.95, Specular_IOR_Level=.2, Normal=relevo(t, g*1.2 + f*.6 + k*.5, .9, .02))); return m

def mat_agua():
    m, t = material('agua'); fecha(t, no(t, 'ShaderNodeBsdfGlass', Color=(1, 1, 1), Roughness=0., IOR=1.333)); return m

def esfera(n=2):
    import bmesh; b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=n, radius=1.); V_ = np.array([v.co[:] for v in b.verts]); F_ = np.array([[v.index for v in f.verts] for f in b.faces]); b.free(); return V_, F_
