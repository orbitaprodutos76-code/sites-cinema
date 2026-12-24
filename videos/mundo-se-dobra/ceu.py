"""Ceu, sol e arvores do horizonte. Dois mundos: 'morto' (nublado frio) e 'vivo' (fim de tarde)."""
from math import radians, sin, cos, pi
from nucleo import *
SOL_ALT, SOL_LADO = 12.0, 35.0                                  # graus: altura, e quanto para a esquerda da frente (+x)
def dir_sol(alt=SOL_ALT, lado=SOL_LADO): a, l = radians(alt), radians(lado); return np.array([cos(a)*cos(l), cos(a)*sin(l), sin(a)])

def sol(forca=5.0, cor=(1.0, .66, .36), ang=.6, alt=SOL_ALT, lado=SOL_LADO):
    from mathutils import Vector
    l = bpy.data.lights.new('sol', 'SUN'); l.energy = forca; l.color = cor; l.angle = radians(ang); o = objeto('sol', l)
    o.rotation_euler = Vector(dir_sol(alt, lado)).to_track_quat('Z', 'Y').to_euler(); return o

def rebate(forca=1.0, alt=38., lado=186., cor=(1., .90, .76), ang=70.):
    """rebatedor de set: luz larga e macia que vem de tras da camera e abre as sombras, sem marcar sombra propria"""
    from mathutils import Vector
    l = bpy.data.lights.new('rebate', 'SUN'); l.energy = forca; l.color = cor; l.angle = radians(ang); o = objeto('rebate', l); o.rotation_euler = Vector(dir_sol(alt, lado)).to_track_quat('Z', 'Y').to_euler(); return o

def mundo_vivo(forca=1.0, nuvem=1.05, visto=.15):
    """ceu fisico + nuvens altas finas, acesas perto do sol"""
    w = bpy.data.worlds.new('vivo'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear()
    d = no(t, 'ShaderNodeTexCoord', saida=0); S = dir_sol()
    sk = t.nodes.new('ShaderNodeTexSky'); sk.sky_type = 'MULTIPLE_SCATTERING'; sk.sun_disc = False; sk.sun_elevation = radians(SOL_ALT); sk.sun_rotation = radians(90 - SOL_LADO); sk.air_density = 1.0; sk.aerosol_density = 1.6; sk.ozone_density = 1.2
    ceu = V(t, sk.outputs[0]); x, y, z = separa(t, d); zz = z.max(.0) + .10
    cs = x*float(S[0]) + y*float(S[1]) + z*float(S[2]); perto = cs.faixa(.55, 1.0)
    # duas camadas: cirros riscados bem altos e um campo de nuvens baixas, com barriga escura e borda acesa
    est = junta(t, x/zz*.30 + y/zz*.22, y/zz*1.05 - x/zz*.42, 3.7); cir = ruido(t, est, 1.1, 12, .68, 1.6).faixa(.60 - nuvem*.22, .86 - nuvem*.12)*z.faixa(.06, .30)
    pl = junta(t, x/zz*.62, y/zz*.62, 1.3); g1 = ruido(t, pl, .62, 10, .56, .35); g2 = ruido(t, junta(t, x/zz*.62 + float(S[0])*.13, y/zz*.62 + float(S[1])*.13, 1.3), .62, 6, .56, .35)
    cum = g1.faixa(.60 - nuvem*.14, .74 - nuvem*.12)*z.faixa(.02, .10); luz = (g1 - g2).faixa(-.05, .09)                       # g2 = a mesma nuvem um passo na direcao do sol: diz que lado esta aceso
    quente = mist(t, perto, (4.2, 2.3, 1.55), (13., 6.2, 2.3)); sombra = mist(t, perto, (1.0, .92, 1.20), (2.7, 1.55, 1.10))
    baixo = z.faixa(.0, .42); c = mist(t, 1., ceu, mist(t, baixo, mist(t, perto, (1.05, .74, .60), (1.15, .72, .38)), (.80, .92, 1.12)), 'MULTIPLY'); c = mist(t, cir*.62, c, mist(t, .35, quente, (1., .9, .85)))
    c = mist(t, cum*.88, c, mist(t, luz, sombra, quente))
    halo = cs.faixa(.86, 1.0, suave=False)**4.; c = mist(t, 1., c, mist(t, halo, (0, 0, 0), (15., 7.6, 2.6)), 'ADD')
    disco = cs.faixa(.99994, .99998)*no(t, 'ShaderNodeLightPath'); c = mist(t, 1., c, mist(t, disco, (0, 0, 0), (2600., 1700., 800.)), 'ADD')      # o sol que se ve; quem ilumina e a lampada
    # a camera ve o ceu mais escuro que a luz dele: filtro graduado, como em comercial
    bg = no(t, 'ShaderNodeBackground', Color=c, Strength=no(t, 'ShaderNodeLightPath')*(forca*visto - forca) + forca)
    o = t.nodes.new('ShaderNodeOutputWorld'); t.links.new(bg.q, o.inputs[0])
    w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 1024; return w

# ---------------------------------------------------------------- arvore: tronco, galhos e folhas opacas de 2 triangulos
def arvore(rng, alt=9.0, larg=6.5, folhas=26000, tam=.11, copa0=.28):
    nl = rng.integers(16, 26); cs = []
    for i in range(nl):
        h = rng.uniform(copa0 + .12, .92); r = larg/2*np.sin(np.pi*np.clip((h - copa0)/(1.02 - copa0), .05, .95))**.7*rng.uniform(.25, .85); a = rng.random()*2*pi
        cs.append((r*cos(a), r*sin(a), h*alt, larg*rng.uniform(.13, .24)))
    cs = np.array(cs); q = rng.integers(0, nl, folhas); dirs = rng.normal(0, 1, (folhas, 3)); dirs /= np.linalg.norm(dirs, axis=1)[:, None]
    ra = (rng.random(folhas)**.45)*(1 + .35*np.sin(dirs[:, 0]*7 + q)*np.sin(dirs[:, 1]*9 + q*2)*np.sin(dirs[:, 2]*6)); c = cs[q, :3] + dirs*(cs[q, 3]*ra)[:, None]*np.array([1, 1, .78])
    n = dirs*.6 + rng.normal(0, .7, (folhas, 3)); n /= np.linalg.norm(n, axis=1)[:, None]; u = np.cross(n, rng.normal(0, 1, (folhas, 3))); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(n, u); s = tam*rng.uniform(.6, 1.35, folhas)[:, None]
    P = np.stack([c - u*s, c + v*s*.45 + n*s*.12, c + u*s, c - v*s*.45 + n*s*.12], 1).reshape(-1, 3); F = np.arange(folhas*4).reshape(-1, 4)
    D = np.repeat(np.stack([rng.random(folhas), np.clip(ra, 0, 1), np.zeros(folhas), np.zeros(folhas)], 1), 4, 0)
    # tronco e galhos
    TV, TF, k = [], [], 0
    def tubo(p, q, r0, r1, m=7, seg=6):
        nonlocal k
        p, q = np.array(p, float), np.array(q, float); e = q - p; L = np.linalg.norm(e); e /= L; a = np.cross(e, [.3, .9, .1]); a /= np.linalg.norm(a); b = np.cross(e, a); curva = rng.normal(0, .05, 2)*L
        for i in range(seg + 1):
            t = i/seg; c_ = p + e*L*t + (a*curva[0] + b*curva[1])*np.sin(pi*t); r = (r0 + (r1 - r0)*t)*rng.uniform(.93, 1.07); th = np.arange(m)*2*pi/m; TV.append(c_ + r*(np.cos(th)[:, None]*a + np.sin(th)[:, None]*b))
        i = np.arange(seg)[:, None]*m; j = np.arange(m)[None]; j2 = (j + 1) % m; TF.append((np.stack([i+j, i+j2, i+m+j2, i+m+j], -1).reshape(-1, 4)) + k); k += (seg + 1)*m
    R0 = .022*alt; topo = (rng.normal(0, .3), rng.normal(0, .3), alt*(copa0 + .22)); tubo((0, 0, -.3), topo, R0*1.25, R0*.65)
    for c_ in cs: tubo(np.array(topo)*[1, 1, rng.uniform(.6, 1.)], c_[:3], R0*.42, R0*.08)
    TV = np.concatenate(TV); TF = np.concatenate(TF); return P, F, D, TV, TF

def mat_copa(nome='copa', tom=(1, 1, 1)):
    m, t = material(nome); r, u, _ = separa(t, atributo(t, 'dados'), True); inst = no(t, 'ShaderNodeObjectInfo', saida=4)
    c = rampa(t, r*.7 + inst*.3, [(0, (.018, .038, .010)), (.5, (.042, .078, .018)), (1, (.090, .120, .028))]); c = mist(t, 1., c, tom, 'MULTIPLY')
    fecha(t, no(t, 'ShaderNodeMixShader', i0=.40, i1=principled(t, Base_Color=c, Roughness=.5, Specular_IOR_Level=.4), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=mist(t, 1., c, (1.8, 1.7, .6), 'MULTIPLY')))); return m

def mat_casca():
    m, t = material('casca'); p = no(t, 'ShaderNodeTexCoord', saida=3); g = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(6, 6, 1.2)), 2.2, 6, .65)
    fecha(t, principled(t, Base_Color=rampa(t, g, [(.3, (.022, .016, .011)), (.7, (.11, .085, .062))]), Roughness=.9, Normal=relevo(t, g, .9, .03))); return m

def malhas_arvore(n=5, semente=11, baixa=False, **k):
    mc, mt, out = mat_copa(), mat_casca(), []
    for i in range(n):
        rng = np.random.default_rng(semente + i); P, F, D, TV, TF = arvore(rng, alt=rng.uniform(2.2, 4.) if baixa else rng.uniform(8, 13), larg=rng.uniform(3.5, 5.5) if baixa else rng.uniform(7, 11), copa0=.0 if baixa else rng.uniform(.10, .22), **k)
        V_ = np.concatenate([P, TV]); D_ = np.concatenate([D, np.zeros((len(TV), 4))]); out.append(malha('arvore%d' % i, V_, [np.concatenate([F, TF + len(P)])], [mc, mt], dict(dados=('POINT', 'FLOAT_COLOR', D_)), matidx=np.r_[np.zeros(len(F)), np.ones(len(TF))]))
    return out
