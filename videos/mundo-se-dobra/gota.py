"""A gota: agua de verdade (indice 1,333) pendurada na ponta de uma folha seca. A casa aparece invertida por refracao."""
from math import pi, sin, cos
from nucleo import *
import movimento as mv, grama as gr
R = mv.GOTA_R

def perfil():
    """raio em funcao da altura: barriga cheia, ombro que afina, pescoco preso na folha"""
    a = np.linspace(-pi/2, .60, 46); r = R*np.cos(a); z = R*.965*np.sin(a); r1, z1 = r[-1], z[-1]; t = np.linspace(0, 1, 26)[1:]
    # da barriga ao pescoco por uma curva em S
    p0, p1, p2, p3 = np.array([r1, z1]), np.array([r1 - .0024, z1 + .0034]), np.array([.0023, z1 + .0040]), np.array([.0015, z1 + .0062]); c = (1-t)[:, None]**3*p0 + 3*t[:, None]*(1-t)[:, None]**2*p1 + 3*t[:, None]**2*(1-t)[:, None]*p2 + t[:, None]**3*p3
    return np.r_[r, c[:, 0]], np.r_[z, c[:, 1]]

def malha_gota(m=96):
    r, z = perfil(); th = np.arange(m)*2*pi/m; n = len(r); V_ = np.stack([r[:, None]*np.cos(th), r[:, None]*np.sin(th), np.repeat(z[:, None], m, 1)], -1).reshape(-1, 3); i = np.arange(n-1)[:, None]*m; j = np.arange(m)[None]; j2 = (j+1) % m; Q = np.stack([i+j, i+j2, i+m+j2, i+m+j], -1).reshape(-1, 4); k = len(V_); V_ = np.r_[V_, [[0, 0, z[-1] + .0004]]]; T = np.stack([np.arange(m) + (n-1)*m, (np.arange(m)+1) % m + (n-1)*m, np.full(m, k)], 1); return malha('gota', V_, [Q, T], gr.mat_agua()), z[-1]

def mat_folha_macro():
    """folha seca vista de perto: nervuras, manchas, poros, luz atravessando"""
    m, t = material('folha_macro'); r, u, w = separa(t, atributo(t, 'dados'), True); q = atributo(t, 'ref', saida=1); d = (w - .5).abs()*2.
    g = ruido(t, q, 90, 7, .65); f = ruido(t, q, 620, 5, .7); fib = ruido(t, no(t, 'ShaderNodeMapping', i0=q, i3=(60, 900, 60)), 1., 4)
    lat = ((u*21. - d*3.6 + g*.35).fr() - .5).abs().faixa(.0, .11, 1., 0.)*d.faixa(.03, .10); eixo = d.faixa(.015, .055, 1., 0.); rede = no(t, 'ShaderNodeTexVoronoi', {'feature': 'DISTANCE_TO_EDGE'}, Vector=q, Scale=900.).faixa(.0, .10, 1., 0.)
    c = rampa(t, g*.75 + f*.25, [(.28, (.075, .036, .016)), (.45, (.205, .105, .042)), (.60, (.36, .205, .085)), (.78, (.50, .33, .155))]); c = mist(t, g.faixa(.60, .70)*.7, c, (.050, .028, .016)); c = mist(t, d.faixa(.72, 1.)*.6, c, (.070, .035, .017)); v = (lat*.8).max(eixo); c = mist(t, v*.65, c, (.50, .36, .19)); c = mist(t, rede*.28, c, (.42, .27, .12))
    b = relevo(t, v*1.2 + rede*.30 + f*.45 + fib*.3, .55, .00020); fecha(t, no(t, 'ShaderNodeMixShader', i0=.42, i1=principled(t, Base_Color=c, Roughness=.58, Specular_IOR_Level=.4, Normal=b), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=mist(t, v*.6, mist(t, 1., c, (1.7, 1.15, .62), 'MULTIPLY'), (.10, .05, .02)), Normal=b))); return m

def folha(ponta, rng):
    """vem do alto, a esquerda, e termina em bico onde a gota se segura"""
    nu, nv = 170, 61; u = np.linspace(0, 1, nu); v = np.linspace(-1, 1, nv); U, W_ = np.meshgrid(u, v, indexing='ij'); comp = .074
    # eixo: curva que desce ate a ponta (u=1), no plano da tela
    P0, P1, P2, P3 = np.array([.004, .052, .050]), np.array([.000, .034, .048]), np.array([-.001, .006, .026]), np.array([0, 0, 0.]); t = U[..., None]; E = (1-t)**3*P0 + 3*t*(1-t)**2*P1 + 3*t*t*(1-t)*P2 + t**3*P3; T = np.gradient(E[:, 0], axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; frente = np.array([-1., 0, 0]); L = np.cross(T, frente); L /= np.linalg.norm(L, axis=1)[:, None]; N = np.cross(L, T)
    larg = .0135*np.clip(1 - u, 0, 1)**.62*(1 + .25*np.sin(u*7)) + .00075; serra = 1 + .045*np.sin(u*2*pi*17)*(u < .95) + .03*np.sin(u*2*pi*41 + 1); la = larg*serra; tor = .55*np.sin(u*3.2 + .4) + .35; en = 1.25*(1 - u*.55)
    x = W_*la[:, None]; ang = W_*en[:, None]; prof = -np.abs(np.sin(ang))**1.3*la[:, None]*.62 + .0011*np.sin(U*31 + W_*4)*(1 - U) + .0007*np.sin(U*67 - W_*7)*(1 - U)
    Lt = L[:, None]*np.cos(tor)[:, None, None] + N[:, None]*np.sin(tor)[:, None, None]; Nt = N[:, None]*np.cos(tor)[:, None, None] - L[:, None]*np.sin(tor)[:, None, None]; P = E + Lt*x[..., None] + Nt*prof[..., None]; ref = np.stack([U*comp, W_*la[:, None], np.zeros_like(U)], -1).reshape(-1, 3); i = (np.arange(nu-1)[:, None]*nv + np.arange(nv-1)).ravel(); D = np.stack([np.full(U.shape, .5), U, W_*.5 + .5, np.ones(U.shape)], -1).reshape(-1, 4)
    return objeto('folha_macro', malha('folha_macro', P.reshape(-1, 3), np.stack([i, i+nv, i+nv+1, i+1], 1), mat_folha_macro(), dict(dados=('POINT', 'FLOAT_COLOR', D), ref=('POINT', 'FLOAT_VECTOR', ref))), loc=ponta)

def monta(f, mg):
    z = .36; g, topo = malha_gota(); objeto('gota', g, loc=(mv.GOTA_X, 0, z)); fo = folha((mv.GOTA_X, 0, z + topo - .0034), np.random.default_rng(2)); fo.visible_transmission = False   # a ponta dentro da agua nao recebe luz e virava uma tampa preta
    # a casa que a gota ve e uma copia 1,8 vez maior; a camera ve a normal
    a = bpy.data.objects['casa']; b = objeto('casa_na_gota', a.data, loc=(mv.CASA_X, 0, 0), esc=(1.8,)*3)
    b.visible_camera = b.visible_diffuse = b.visible_glossy = b.visible_shadow = False; a.visible_transmission = False
    # janela de luz que so aparece como reflexo na agua
    from mathutils import Vector
    l = bpy.data.lights.new('reflexo', 'AREA'); l.shape = 'ELLIPSE'; l.size = .13; l.size_y = .20; l.energy = 2.6; l.color = (.86, .94, 1.); o = objeto('reflexo', l, loc=(4.40, .26, .66)); o.rotation_euler = (Vector((mv.GOTA_X, 0, z)) - o.location).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = o.visible_diffuse = o.visible_transmission = False
    # hastes secas desfocadas nas bordas, para dar profundidade
    rng = np.random.default_rng(12); n = 26; base = np.stack([rng.uniform(4.95, 5.7, n), rng.choice([-1, 1], n)*rng.uniform(.045, .21, n)], 1); L = gr.laminas(rng, base, rng.random(n)*2*pi, np.abs(rng.normal(.10, .08, n)), np.abs(rng.normal(.45, .35, n)), rng.uniform(.26, .46, n), rng.uniform(.003, .0055, n), 8, None, seco=np.full(n, .9)); objeto('hastes', malha('hastes', L[0], L[1], mg, dict(dados=('POINT', 'FLOAT_COLOR', L[2]))))
