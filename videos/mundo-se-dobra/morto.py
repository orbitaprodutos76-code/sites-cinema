"""O quintal morto: a pagina. Tudo em (s, y, altura); a dobra cuida do resto."""
from math import pi, sin, cos, radians
from nucleo import *
import grama as gr, casa, letras, dobra, ceu, movimento as mv
from mathutils import Matrix

def campo(x, y, esc, semente=0, oit=4):
    """ruido de valor em numpy, 0..1"""
    out, amp, tot = 0., 1., 0.
    for o in range(oit):
        f = esc*2**o; X, Y = np.asarray(x)*f + 13.7*o + semente*7.1, np.asarray(y)*f + 5.3*o; i, j = np.floor(X).astype(int), np.floor(Y).astype(int); u, v = X - i, Y - j; u, v = u*u*(3-2*u), v*v*(3-2*v)
        h = lambda a, b: np.modf(np.abs(np.sin(a*127.1 + b*311.7 + semente*74.7 + o*19.3)*43758.5453))[0]
        out = out + amp*((h(i, j)*(1-u) + h(i+1, j)*u)*(1-v) + (h(i, j+1)*(1-u) + h(i+1, j+1)*u)*v); tot += amp; amp *= .5
    return out/tot

def plano(s, y):
    """1 onde o chao e livre, 0 sob a calcada e a casa"""
    s, y = np.asarray(s, float), np.asarray(y, float); c = np.where((s > 15.5) & (s < 61), np.clip((np.abs(y - 2.25) - .8)/.9, 0, 1), 1.); h = np.clip(np.maximum((np.abs(y) - 8.2)/2.5, (np.abs(s - 66.5) - 5.2)/2.5), 0, 1); return np.minimum(c, h)
def relevo_chao(s, y): return (.16*(campo(s, y, .12, 1, 3) - .5) + .05*(campo(s, y, .9, 2, 3) - .5))*plano(s, y) - .055*((np.abs(np.asarray(y) - 2.25) < .74) & (np.asarray(s) > 15.8) & (np.asarray(s) < 60.3))
def vigor(s, y): return np.clip((campo(s, y, .22, 5, 5) - .30)/.34, 0, 1)               # 0 = terra nua

def tufo_morto(rng, n=130, raio=.17, engorda=1.0, seg=4, alto=1.0):
    r = raio*np.sqrt(rng.random(n))*(1 + .3*rng.normal(0, 1, n)); a = rng.random(n)*2*pi; b = np.stack([r*np.cos(a), r*np.sin(a)], 1); deit = rng.random(n) < .38
    tomba = np.where(deit, rng.uniform(1.05, 1.55, n), np.abs(rng.normal(.40, .32, n))); fi = a + rng.normal(0, 1.1, n); L = gr.laminas(rng, b, fi, tomba, np.where(deit, rng.normal(0, .25, n), np.abs(rng.normal(.7, .5, n))), rng.uniform(.05, .14, n)*alto, .0036*engorda*rng.lognormal(0, .25, n), seg, None, seco=np.clip(rng.normal(.80, .22, n), .25, 1), z0=np.where(deit, rng.uniform(.004, .03, n), 0.)); return L[:3]

def mato_alto(rng, n=26, alto=.42):
    """capim alto que ninguem cortou, com espiga"""
    b = rng.normal(0, .035, (n, 2)); fi = rng.random(n)*2*pi; A = gr.laminas(rng, b, fi, np.abs(rng.normal(.16, .12, n)), np.abs(rng.normal(.75, .45, n)), alto*rng.uniform(.5, 1.05, n), .0055*rng.lognormal(0, .25, n), 6, None, seco=np.clip(rng.normal(.85, .15, n), .4, 1)); ps = [A[:3]]; k = 5; hb = rng.normal(0, .03, (k, 2)); hf = rng.random(k)*2*pi; H = gr.laminas(rng, hb, hf, np.full(k, .08), np.full(k, .28), alto*rng.uniform(1.05, 1.5, k), np.full(k, .0028), 6, None, seco=np.full(k, 1.)); ps.append(H[:3])
    for p in H[3]:
        q = 26; t = rng.uniform(-.09, .004, q); ps.append(gr.laminas(rng, np.c_[p[0] + rng.normal(0, .003, q), p[1] + rng.normal(0, .003, q)], rng.random(q)*2*pi, np.full(q, .5), np.full(q, .3), rng.uniform(.008, .018, q), np.full(q, .003), 2, None, seco=np.full(q, 1.), z0=p[2] + t)[:3])
    return gr.junta_partes(ps)

def mat_grama_morta(claro=False):
    m, t = material('grama_morta'); r, u, w = separa(t, atributo(t, 'dados'), True); seco = atributo(t, 'dados', saida=3); viz = atributo(t, 'viz', 'INSTANCER', 2)
    v = ((r*.60 + .30) if claro else (r*.55 + viz*.80 - .22)).faixa(0, 1, suave=False); palha = rampa(t, v, [(0, (.080, .064, .044)), (.28, (.180, .145, .092)), (.60, (.38, .325, .215)), (.85, (.54, .48, .34)), (1, (.23, .205, .155))])
    verde = rampa(t, r, [(0, (.050, .062, .030)), (1, (.115, .125, .062))]); c = mist(t, seco.faixa(.35, .75), verde, palha); c = mist(t, u.faixa(.0, .35, .25 if claro else .55, 0.), c, (.045, .034, .022)); c = mist(t, 1., c, (1.75, 1.72, 1.62), 'MULTIPLY') if claro else c; ner = ((w*30.).sen()*.5 + .5); c = mist(t, ner*.25, c, (.06, .045, .03)); b = relevo(t, ner, .35, .0005)
    fecha(t, no(t, 'ShaderNodeMixShader', i0=.26, i1=principled(t, Base_Color=c, Roughness=.68, Specular_IOR_Level=.3, Normal=b), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=mist(t, 1., c, (1.25, 1.05, .75), 'MULTIPLY')))); return m

def mat_solo():
    """terra seca de quintal; a posicao vem gravada na malha, para nao escorregar quando a pagina anda"""
    m, t = material('solo_morto'); p = atributo(t, 'ref', saida=1); g = ruido(t, p, 1.4, 7, .62); f = ruido(t, p, 26, 6, .72); k = no(t, 'ShaderNodeTexVoronoi', {'feature': 'DISTANCE_TO_EDGE'}, Vector=p, Scale=5.5); rach = k.faixa(.0, .045, 1., 0.)*g.faixa(.45, .65)
    c = rampa(t, g*.55 + f*.5, [(.28, (.026, .018, .012)), (.55, (.062, .045, .031)), (.80, (.120, .092, .066))]); c = mist(t, rach*.8, c, (.012, .008, .006)); fecha(t, principled(t, Base_Color=c, Roughness=.95, Specular_IOR_Level=.2, Normal=relevo(t, g + f*.7 - rach*1.2, .8, .025))); return m

def mat_corte():
    """a fatia da terra: escura e umida em cima, clara embaixo, com pedra"""
    m, t = material('corte'); p = atributo(t, 'ref', saida=1); z = separa(t, p)[2]; g = ruido(t, p, 3., 7, .65); f = ruido(t, p, 34, 6, .72); q = no(t, 'ShaderNodeTexVoronoi', Vector=p, Scale=11.); h = z*-1. + g*.16 - .08
    c = rampa(t, h/.6, [(.0, (.030, .020, .013)), (.32, (.050, .031, .019)), (.52, (.125, .078, .044)), (1, (.205, .140, .085))]); c = mist(t, f*.55, c, mist(t, 1., c, (.35, .32, .30), 'MULTIPLY')); c = mist(t, q.faixa(.10, .13, 1., 0.)*g.faixa(.45, .6), c, (.23, .20, .17)); fecha(t, principled(t, Base_Color=c, Roughness=h.faixa(.05, .35, .72, .95), Specular_IOR_Level=.3, Normal=relevo(t, g + f*.8, .9, .03))); return m

def mat_raiz():
    m, t = material('raiz'); r = no(t, 'ShaderNodeNewGeometry', saida='Random Per Island'); fecha(t, principled(t, Base_Color=rampa(t, r, [(0, (.075, .048, .030)), (.6, (.20, .145, .095)), (1, (.36, .29, .21))]), Roughness=.8)); return m

def mat_madeira_velha():
    m, t = material('madeira_velha'); p = no(t, 'ShaderNodeTexCoord', saida=3); r = no(t, 'ShaderNodeObjectInfo', saida=4); n = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i1=junta(t, r*9., 0., 0.), i3=(4, 4, 1.2)), 4, 7, .7); f = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(30, 30, 2)), 3, 4); c = mist(t, n.faixa(.46, .52), mist(t, r, (.66, .65, .61), (.50, .49, .45)), mist(t, f, (.17, .14, .11), (.07, .055, .04)))
    fecha(t, principled(t, Base_Color=c, Roughness=.85, Normal=relevo(t, f*.4 - n.faixa(.46, .52)*.5, .6, .004))); return m

def arvore_seca(rng, alt=7.0):
    """tronco e galhos sem folha, por bifurcacao"""
    VV, FF, k = [], [], 0; fila = [(np.zeros(3) - [0, 0, .25], np.array([.05, .03, 1.]), alt*.30, alt*.024, 0)]
    while fila:
        p, d, L, r, nivel = fila.pop(); d = d/np.linalg.norm(d); m = 8 if nivel < 2 else 5 if nivel < 5 else 3; S = 5; a = np.cross(d, [.31, .92, .22]); a /= np.linalg.norm(a); b = np.cross(d, a); r1 = r*(.72 if nivel < 7 else .15); q = p.copy(); dd = d.copy()
        for i in range(S + 1):
            rr = (r + (r1 - r)*i/S)*(1 + .10*rng.normal()); th = np.arange(m)*2*pi/m; VV.append(q + rr*(np.cos(th)[:, None]*a + np.sin(th)[:, None]*b)); dd = dd + rng.normal(0, .10 + .02*nivel, 3); dd /= np.linalg.norm(dd); q = q + dd*L/S
        i = np.arange(S)[:, None]*m; j = np.arange(m)[None]; FF.append(np.stack([i+j, i+(j+1) % m, i+m+(j+1) % m, i+m+j], -1).reshape(-1, 4) + k); k += (S + 1)*m
        if nivel < 8:
            for _ in range(2 if rng.random() < .62 else 3):
                e = dd + rng.normal(0, .50, 3) + np.array([0, 0, .10]); fila.append((q - dd*L*rng.uniform(0, .12), e, L*rng.uniform(.62, .90), r1*rng.uniform(.60, .85), nivel + 1))
    return np.concatenate(VV), np.concatenate(FF)

def pagina_morta(f, D, meia=mv.MEIA_LARG, perto=12.):
    """chao + grama + mato + folhas, em volta do que a camera ve no quadro f"""
    cam = np.array(mv.camera(f)[:3]); rng = np.random.default_rng(21); solo = mat_solo()
    s = np.r_[np.arange(mv.PG0, 16, .10), np.arange(16, mv.PG1 + .01, .28)]; s[-1] = mv.PG1; y = np.linspace(-meia + .75, meia - .75, 150); Sg, Yg = np.meshgrid(s, y, indexing='ij'); Z = relevo_chao(Sg, Yg); P = np.stack([Sg, Yg, Z], -1).reshape(-1, 3); a, b = Sg.shape; i = (np.arange(a-1)[:, None]*b + np.arange(b-1)).ravel(); dobra.folha('pagina', malha('pagina', P, np.stack([i, i+b, i+b+1, i+1], 1), solo, dict(ref=('POINT', 'FLOAT_VECTOR', P))), D)
    mg = mat_grama_morta(); T = []; at = lambda q: (q[0], q[1], mg, dict(dados=('POINT', 'FLOAT_COLOR', q[2])))
    # placas de 1 m2 em 4 densidades x 5 variacoes x 2 niveis de detalhe: menos instancias sobrepostas, conta muito mais rapida
    def placa(r, nt, longe):
        ps = []
        for _ in range(nt): c = r.uniform(-.5, .5, 2); e = r.uniform(.75, 1.4); q = tufo_morto(r, *((46, .20, 2.3, 2, 1.1) if longe else (130, .17))); g = r.uniform(.0, .30); D_ = q[2].copy(); D_[:, 0] = D_[:, 0]*.70 + g; ps.append((q[0]*e + [c[0], c[1], 0], q[1], D_))
        return gr.junta_partes(ps)
    for lod in (0, 1):
        for nt in (3, 9, 16, 24):
            for k in range(5): T.append(malha('placa%d_%02d_%d' % (lod, nt, k), *at(placa(np.random.default_rng(400 + k + nt*10 + lod*1000), nt, lod))))
    for k in range(6): T.append(malha('tufo%d' % k, *at(tufo_morto(np.random.default_rng(460 + k)))))
    pc = pecas('tufos', T); sx, yx = np.meshgrid(np.arange(mv.PG0 + .5, mv.PG1, 1.), np.arange(-meia + 1, meia - 1, 1.) + .5, indexing='ij'); q = np.stack([sx.ravel(), yx.ravel()], 1); trilho = (q[:, 0] > 15.3) & (q[:, 0] < 60.8) & (q[:, 1] > .9) & (q[:, 1] < 3.6); q = q[~trilho]; n = len(q); v = np.clip(vigor(q[:, 0], q[:, 1]) + rng.normal(0, .10, n), 0, .999); q = q + rng.uniform(-.12, .12, (n, 2)); q[:, 0] = np.maximum(q[:, 0], mv.PG0 + .46); nivel = np.digitize(v, (.12, .42, .72))
    # rente ao caminho: touceira por touceira, sem nascer em cima do cimento
    m = 3200; t = np.stack([rng.uniform(15.3, 60.8, m), rng.uniform(.95, 3.55, m)], 1); t = t[(np.abs(t[:, 1] - 2.25) > .74) | (np.abs((t[:, 0] - 15.85) % 1.5) < .05)]; m = len(t); t = t[rng.random(m) < .35 + .65*vigor(t[:, 0], t[:, 1])]; m = len(t); junta_ = np.abs(t[:, 1] - 2.25) < .74
    Q = np.concatenate([q, t]); N = len(Q); eixo = np.linspace(mv.PG0, mv.PG1, 900); pos = np.array([mv.pagina(a, f)[:2] for a in eixo]); dist = np.sqrt((np.interp(Q[:, 0], eixo, pos[:, 0]) - cam[0])**2 + (Q[:, 1] - cam[1])**2 + (np.interp(Q[:, 0], eixo, pos[:, 1]) - cam[2])**2); lod = (dist[:n] >= perto).astype(int); idx = np.r_[lod*20 + nivel*5 + rng.integers(0, 5, n), 40 + rng.integers(0, 6, m)]
    espalha('grama_morta', np.c_[Q, relevo_chao(Q[:, 0], Q[:, 1])], np.c_[np.zeros((N, 2)), np.r_[rng.integers(0, 4, n)*pi/2 + rng.normal(0, .15, n), rng.random(m)*2*pi]], np.r_[rng.uniform(.95, 1.12, n), np.where(junta_, rng.uniform(.35, .6, m), rng.uniform(.7, 1.3, m))], idx, pc, dict(viz=np.clip((campo(Q[:, 0], Q[:, 1], .28, 9, 4) - .5)*2.6 + .5, 0, 1)*.8 + .1), dobra=D)
    M = pecas('mato', [malha('mato%d' % k, *(lambda q: (q[0], q[1], mg, dict(dados=('POINT', 'FLOAT_COLOR', q[2]))))(mato_alto(np.random.default_rng(470 + k)))) for k in range(6)]); n = 5400; q = np.stack([rng.uniform(mv.PG0 + .3, mv.PG1, n), rng.uniform(-meia, meia, n)], 1); k = (campo(q[:, 0], q[:, 1], .16, 12, 4) > .56) & ~((np.abs(q[:, 1]) < 6.2) & (np.abs(q[:, 0] - 13) < 2.6)) & ~((np.abs(q[:, 1] - 2.25) < .8) & (q[:, 0] > 15) & (q[:, 0] < 60)); q = q[k]; n = len(q)
    espalha('mato', np.c_[q, relevo_chao(q[:, 0], q[:, 1])], np.c_[rng.normal(0, .10, (n, 2)), rng.random(n)*2*pi], rng.uniform(.6, 1.9, n), rng.integers(0, 6, n), M, dict(viz=rng.random(n)), dobra=D)
    mf = gr.mat_folha_seca(); FS = pecas('folhas_mortas', [malha('fm%d' % k, *(lambda r: (r[0], r[1], mf, dict(dados=('POINT', 'FLOAT_COLOR', r[2]))))(gr.folha_seca(np.random.default_rng(80 + k)))) for k in range(8)]); n = 6500; q = np.stack([rng.uniform(mv.PG0 + .1, mv.PG1, n), rng.uniform(-meia, meia, n)], 1); q = q[rng.random(n) < campo(q[:, 0], q[:, 1], .25, 31, 3)*1.3]; n = len(q)
    espalha('folhas', np.c_[q, relevo_chao(q[:, 0], q[:, 1]) + rng.uniform(.01, .05, n)], np.c_[rng.normal(0, .4, (n, 2)), rng.random(n)*2*pi], rng.uniform(.8, 1.7, n), rng.integers(0, 8, n), FS, dobra=D); return FS, solo, mg, pc, M

def calcada_velha(f, D):
    """caminho de cimento rachado, das letras ate a porta: puxa o olho para a casa"""
    rng = np.random.default_rng(17); m, t = material('cimento_velho'); p = no(t, 'ShaderNodeTexCoord', saida=3); r = no(t, 'ShaderNodeObjectInfo', saida=4); g = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i1=junta(t, r*20., r*7., 0.)), 2.4, 8, .66); q = ruido(t, p, 70, 4, .7)
    c = mist(t, q*.4, rampa(t, g*.8 + r*.25, [(.28, (.15, .145, .13)), (.55, (.30, .29, .265)), (.8, (.42, .405, .375))]), (.10, .09, .075)); fecha(t, principled(t, Base_Color=c, Roughness=.9, Normal=relevo(t, g + q*.4, .6, .01))); ps = []
    for k in range(7):
        M_ = Monte(); a, b = .73, .70; cx, cy = rng.uniform(-.4, .4, 2); cantos = [(-a, -b), (a, -b), (a, b), (-a, b)]
        if k < 3: partes = [cantos]
        elif k < 5: partes = [[(-a, -b), (cx, -b), (cx*.5+.1, b), (-a, b)], [(cx+.03, -b), (a, -b), (a, b), (cx*.5+.13, b)]]
        else: partes = [[(-a, -b), (cx, -b), (cx*.6, cy), (-a, cy*.7)], [(cx+.03, -b), (a, -b), (a, cy*.5), (cx*.6+.03, cy)], [(-a, cy*.7+.03), (cx*.6, cy+.03), (a, cy*.5+.03), (a, b), (-a, b)]]
        for pt in partes:
            n = len(pt); pt = np.array(pt); tx, ty, dz = rng.normal(0, .025, 2).tolist() + [rng.normal(0, .012)]; z = pt[:, 0]*tx + pt[:, 1]*ty + dz + .045; V_ = np.concatenate([np.c_[pt, z], np.c_[pt, z - .12]]); M_.poe(V_, [(0, i, i+1) for i in range(1, n-1)]); M_.poe(V_, [(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)])
        ps.append(M_.malha('laje%d' % k, [m]))
    s = np.arange(16.6, 59.5, 1.5); n = len(s); y = np.full(n, 2.25) + .0*s; espalha('calcada', np.c_[s, y, np.full(n, .035)], np.c_[rng.normal(0, .02, (n, 2)), rng.normal(0, .015, n) + pi*(rng.random(n) < .5)], np.ones(n), rng.integers(0, 7, n), pecas('lajes', ps), dobra=D)

def cerca_velha(f, D):
    rng = np.random.default_rng(8); mm = mat_madeira_velha(); ps = []
    for k in range(5): h = 1.05 + rng.normal(0, .03); P = np.array([(-.012, -.045, 0), (.012, -.045, 0), (.012, .045, 0), (-.012, .045, 0), (-.012, -.045, h), (.012, -.045, h), (.012, .045, h), (-.012, .045, h), (-.012, 0, h+.07), (.012, 0, h+.07)]); m = Monte(); m.poe(P, [(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); m.poe(P, [(4,5,9),(4,9,8),(6,7,8),(6,8,9),(4,8,7),(5,6,9)]); ps.append(m.malha('ripa%d' % k, [mm]))
    m = Monte(); m.caixa((-.045, -.045, 0), (.045, .045, 1.22)); ps.append(m.malha('moirao', [mm])); m = Monte(); m.caixa((-1.02, -.02, -.035), (1.02, .02, .035)); ps.append(m.malha('travessa', [mm])); pc = pecas('cerca', ps); P, R_, I_ = [], [], []
    for lado in (-14.3, 14.3):
        s = np.arange(8, 78, .15); ok = (rng.random(len(s)) > .13) & (campo(s, s*0 + lado, .12, 3, 2) > .33); s = s[ok]; n = len(s); P.append(np.c_[s, np.full(n, lado - np.sign(lado)*.035), relevo_chao(s, np.full(n, lado))]); e = rng.normal(0, .045, n); e[rng.random(n) < .05] *= 6; R_.append(np.c_[rng.normal(0, .03, n), e, np.full(n, pi/2)]); I_.append(rng.integers(0, 5, n))
        s = np.arange(8, 78, 2.); n = len(s); P.append(np.c_[s, np.full(n, lado), relevo_chao(s, np.full(n, lado))]); R_.append(rng.normal(0, .05, (n, 3))); I_.append(np.full(n, 5))
        for h in (.30, .84): k = rng.random(n) > .15; P.append(np.c_[s[k] + 1, np.full(k.sum(), lado), relevo_chao(s[k], np.full(k.sum(), lado)) + h]); R_.append(np.c_[np.zeros(k.sum()), rng.normal(0, .025, k.sum()), np.zeros(k.sum())]); I_.append(np.full(k.sum(), 6))
    P = np.concatenate(P); espalha('cerca', P, np.concatenate(R_), np.ones(len(P)), np.concatenate(I_), pc, dobra=D)

def mundo_morto(f, forca=.55, visto=.75):
    """nublado frio: camadas de nuvem com barriga escura, mais claro perto do horizonte"""
    w = bpy.data.worlds.new('morto'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); x, y, z = separa(t, no(t, 'ShaderNodeTexCoord', saida=0)); zz = z.max(0.) + .13
    p = junta(t, x/zz*.55, y/zz*.55, 5.1); a = ruido(t, p, 1.75, 11, .60, .6); b = ruido(t, junta(t, x/zz*.55 + .07, y/zz*.55 + .05, 5.1), 1.75, 7, .60, .6); c_ = ruido(t, junta(t, x/zz*.30, y/zz*.30, 9.), 1.7, 5); luz = ((a - b)*3.2 + .5).faixa(0, 1); den = (a*.6 + c_*.5).faixa(.42, .68)
    c = mist(t, den, (.80, .87, .96), (.17, .20, .25)); c = mist(t, luz*.62, c, (.90, .95, 1.02)); c = mist(t, z.faixa(.0, .20, .85, 0.), c, (.92, .95, .96)); c = mist(t, z.faixa(-.05, .0, 1., 0.), c, (.10, .10, .10))
    bg = no(t, 'ShaderNodeBackground', Color=c, Strength=no(t, 'ShaderNodeLightPath').max(no(t, 'ShaderNodeLightPath', saida='Is Transmission Ray'))*(forca*visto - forca) + forca); o = t.nodes.new('ShaderNodeOutputWorld'); t.links.new(bg.q, o.inputs[0]); w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 512

def caindo(f, FS, solo, n_t=420, n_f=150, caixa=((1., 26), (-15, 15), (1.2, 19)), vel=(-3.2, -.6), lento=.35, semente=6):
    """torroes e folhas no ar, com velocidade para borrar certo"""
    rng = np.random.default_rng(semente); V0, F0 = gr.esfera(2); ts = []
    for k in range(6): r = np.linalg.norm(V0, axis=1); V_ = V0*(1 + .30*np.sin(V0[:, :1]*3.1 + k) + .22*np.sin(V0[:, 1:2]*4.7 + k*2) + rng.normal(0, .06, (len(V0), 1)))*rng.uniform(.6, 1.2, 3); ts.append(malha('torrao%d' % k, V_, F0, solo, dict(ref=('POINT', 'FLOAT_VECTOR', V_*.05)), liso=False))
    T = pecas('torroes', ts)
    n_p = 16; perto = np.stack([rng.uniform(.9, 3.2, n_p), rng.uniform(-.55, .55, n_p), rng.uniform(1.2, 4.2, n_p)], 1); perto[:, 1] *= perto[:, 0] + .8
    for nome, n, pc, k, e in (('torroes_ar', n_t, T, 6, rng.lognormal(np.log(.016), .70, n_t).clip(.005, .075)), ('folhas_ar', n_f, FS, 8, rng.uniform(.9, 1.7, n_f))):
        P = np.stack([rng.uniform(*c, n) for c in caixa], 1); P[:n_p] = perto if nome[0] == 'f' else P[:n_p]; v = np.c_[rng.normal(0, .5, (n, 2)), rng.uniform(*vel, n)*(1 if nome[0] == 't' else .35)]*lento; o = espalha(nome, P, rng.random((n, 3))*6.28, e, rng.integers(0, k, n), pc, dict(vel=v)); g = o.modifiers[0].node_group
        ip = next(q for q in g.nodes if q.bl_idname == 'GeometryNodeInstanceOnPoints'); a = ip.inputs[0].links[0].from_socket; t = (no(g, 'GeometryNodeInputSceneTime', saida=1) - float(f))/24.; vx, vy, vz = separa(g, nomeado(g, 'vel', 'FLOAT_VECTOR')); g.links.new(no(g, 'GeometryNodeSetPosition', i0=V(g, a), i3=junta(g, vx*t, vy*t, vz*t)).q, ip.inputs[0])

def laterais(f, D, corte, raiz):
    """bordas cortadas dos dois lados e no fundo da faixa. O corte abre para fora: a terra de baixo sobra alem da grama e por isso se ve de frente"""
    rng = np.random.default_rng(91); E = mv.ESPESSURA; ML = mv.MEIA_LARG; c = mv.frente(f); K = 9; t = np.linspace(0, 1, K); s = np.arange(mv.PG0, mv.PG1 + .3, .11)
    sai = lambda a, k: .10*(campo(a, a*0 + k, .5, 51, 4) - .5) + .30*(campo(a, a*0 + k + 5, .22, 52, 3) - .5)
    for lado in (-1, 1):
        S_, T_ = np.meshgrid(s, t, indexing='ij'); y = ML - .95 + 1.6*sai(s, 3 + lado)[:, None] + T_**.75*(1.55 + .9*(campo(S_, T_*2, 1.1, 53 + lado, 4) - .4)) + .10*(campo(S_, T_*3, 4., 55, 3) - .5); z = np.where(T_ == 0, .02, -E*T_) - .16*(campo(S_, T_*0, .9, 56 + lado, 4) - .5)*T_; P = np.stack([np.minimum(S_, mv.PG1 + .2), lado*y, z], -1).reshape(-1, 3); a, b = S_.shape; i = (np.arange(a-1)[:, None]*b + np.arange(b-1)).ravel(); dobra.folha('lateral%d' % lado, malha('lateral%d' % lado, P, np.stack([i, i+1, i+b+1, i+b], 1), corte, dict(ref=('POINT', 'FLOAT_VECTOR', P))), D)
    yy = np.arange(-ML - .3, ML + .31, .11); Y, T_ = np.meshgrid(yy, t, indexing='ij'); x = mv.PG1 - .06 + sai(yy, 9)[:, None] + T_**.8*(.55 + .4*(campo(Y, T_*2, 1.1, 58, 4) - .3)); P = np.stack([x, Y, np.where(T_ == 0, .02, -E*T_)], -1).reshape(-1, 3); a, b = Y.shape; i = (np.arange(a-1)[:, None]*b + np.arange(b-1)).ravel(); dobra.folha('fim', malha('fim', P, np.stack([i, i+1, i+b+1, i+b], 1), corte, dict(ref=('POINT', 'FLOAT_VECTOR', P))), D)
    # raizes: caem para o chao de verdade, em qualquer angulo da faixa
    def raiz_em(n, r0, comp):
        ini = max(c + 1.5, mv.PG0); sr = rng.uniform(ini, mv.PG1, n) if ini < mv.PG1 else rng.uniform(mv.PG1 - 1, mv.PG1, n); fim = rng.random(n) < .16; sr[fim] = mv.PG1 + rng.uniform(.0, .4, fim.sum()); ld = rng.choice([-1, 1], n); d = rng.random(n)**.8; yr = np.where(fim, rng.uniform(-ML, ML, n), ld*(ML - .75 + 1.35*d)); ag = np.array([mv.pagina(a, f)[2] for a in sr]); baixo = np.stack([-.8*np.sin(ag) + .35*fim, ld*.62*(~fim), -.8*np.cos(ag)], 1); P = np.c_[sr, yr, -E*d]; V_, F_ = letras.raizes(rng, P, baixo*1.6, comp, r0); return V_, F_
    for nm, n, r0, a, b in (('fios', 5200, .0055, .30, .55), ('grossas', 900, .017, .85, .45)): V_, F_ = raiz_em(n, r0, rng.lognormal(np.log(a), b, n).clip(.08, 2.2)); dobra.folha('raiz_' + nm, malha('raiz_' + nm, V_, F_, raiz), D)
    V0, F0 = gr.esfera(2); ts = []
    for k in range(6): V_ = V0*(1 + .26*np.sin(V0[:, :1]*3.1 + k) + .20*np.sin(V0[:, 1:2]*4.7 + k*2) + rng.normal(0, .06, (len(V0), 1)))*rng.uniform(.6, 1.2, 3); ts.append(malha('torrl%d' % k, V_, F0, corte, dict(ref=('POINT', 'FLOAT_VECTOR', V_*.12 - [0, 0, rng.uniform(.05, .45)])), liso=False))
    n = 2600; ld = rng.choice([-1, 1], n); d = rng.random(n); espalha('torroes_lat', np.c_[rng.uniform(mv.PG0, mv.PG1, n), ld*(ML - .80 + 1.5*d + rng.normal(0, .06, n)), -E*d], rng.random((n, 3))*6.28, rng.lognormal(np.log(.060), .55, n).clip(.02, .26), rng.integers(0, 6, n), pecas('torl', ts), dobra=D)

def desce(x, y):
    """os lotes vizinhos ficam 60 cm abaixo da rua, na mesma cota do jardim novo: a casa do lado nao pula na troca de mundo"""
    S = lambda t: (lambda t: t*t*(3 - 2*t))(np.clip(t, 0, 1)); x, y = np.asarray(x, float), np.abs(np.asarray(y, float)); return -.6*S((x - 9)/22)*np.maximum(S((y - mv.MEIA_LARG)/7), S((x - mv.PG1)/8))

def arredores(f, solo, mg, placas, mato):
    """o que fica no chao: cova aberta, terrenos vizinhos, casas, postes, rua de tras e arvores peladas"""
    import vizinhos; rng = np.random.default_rng(66); cam = mv.camera(f); ref = lambda P: dict(ref=('POINT', 'FLOAT_VECTOR', P)); ML = mv.MEIA_LARG
    def grade(nome_, xs, ys, z, m):
        X, Y = np.meshgrid(xs, ys, indexing='ij'); Z = z(X, Y); P = np.stack([X, Y, Z], -1).reshape(-1, 3); a, b = X.shape; i = (np.arange(a-1)[:, None]*b + np.arange(b-1)).ravel(); objeto(nome_, malha(nome_, P, np.stack([i, i+b, i+b+1, i+1], 1), m, ref(P)))
    r = lambda X, Y: relevo_chao(X, Y) - .02 + desce(X, Y)
    for l in (-1, 1): ys = np.sort(l*np.r_[np.arange(ML + .02, 60, .5), np.arange(60, 700, 25.)]); grade('lote%d' % l, np.r_[np.arange(mv.PG0, 100, .5), np.arange(100, 700, 20.)], ys, r, solo)
    grade('fundo', np.r_[np.arange(mv.PG1 + .05, 140, .6), np.arange(140, 700, 20.)], np.linspace(-ML - .1, ML + .1, 60), r, solo)
    if f > 78: grade('cova', np.arange(mv.PG0, mv.PG1 + .4, .35), np.linspace(-ML - .1, ML + .1, 100), lambda X, Y: -mv.ESPESSURA - .04 + .10*(campo(X, Y, .8, 61, 4) - .5), bpy.data.materials['corte'])
    import vivo; X, Y = np.meshgrid(np.arange(mv.PG0 + .5, 150), np.arange(-90, 90) + .5, indexing='ij'); q = np.stack([X.ravel(), Y.ravel()], 1); q = q[(np.abs(q[:, 1]) > ML + .45) | (q[:, 0] > mv.PG1 + .6)]; q = q[vivo.visivel(np.c_[q, np.zeros(len(q))], cam, 1.05, 2.)]; perto_casa = (np.abs(np.abs(q[:, 1]) - vizinhos.VY - 2.) < 10.5) & (np.abs(q[:, 0] - vizinhos.VX) < 7.6); q = q[~perto_casa]; n = len(q)
    if n: d = np.hypot(q[:, 0] - cam[0], q[:, 1] - cam[1]); v = np.clip(vigor(q[:, 0], q[:, 1])*.75 + .22 + rng.normal(0, .08, n), 0, .999); espalha('lotes', np.c_[q, relevo_chao(q[:, 0], q[:, 1]) + desce(q[:, 0], q[:, 1])], np.c_[np.zeros((n, 2)), rng.integers(0, 4, n)*pi/2 + rng.normal(0, .1, n)], rng.uniform(.95, 1.12, n), (d >= 12).astype(int)*20 + np.digitize(v, (.12, .42, .72))*5 + rng.integers(0, 5, n), placas, dict(viz=np.clip((campo(q[:, 0], q[:, 1], .2, 19, 4) - .5)*2.2 + .45, 0, 1)*.8 + .1))
    n = 1500; q = np.stack([rng.uniform(6, 130, n), rng.choice([-1, 1], n)*rng.uniform(ML + 1, 70, n)], 1); q = q[campo(q[:, 0], q[:, 1], .16, 12, 4) > .55]; n = len(q); espalha('mato_lotes', np.c_[q, relevo_chao(q[:, 0], q[:, 1]) + desce(q[:, 0], q[:, 1])], np.c_[rng.normal(0, .1, (n, 2)), rng.random(n)*6.28], rng.uniform(.5, 1.3, n), rng.integers(0, 6, n), mato, dict(viz=rng.random(n)))
    vizinhos.par('morto', -.6, luz=2.6); vizinhos.postes(lambda x, y: float(desce(x, y)))
    cas = bpy.data.materials.get('casca') or ceu.mat_casca(); pc = pecas('peladas', [malha('pel%d' % k, *arvore_seca(np.random.default_rng(131 + k), h), cas) for k, h in enumerate((8., 9.5, 7., 11., 8.5, 10.))]); L = [(57., 27.5, 1.), (80., -27., 1.15), (84., 41., 1.2), (60., -48., .95), (90., 20., 1.1), (47., 41., .8), (95., -44., 1.2)]; n = 110; x = rng.uniform(104, 270, n); y = rng.uniform(-150, 150, n); P = np.r_[np.array(L)[:, :2], np.c_[x, y]]; e = np.r_[np.array(L)[:, 2], rng.uniform(.8, 1.4, n)]; n = len(P); espalha('peladas', np.c_[P, np.full(n, -.6)], np.c_[rng.normal(0, .04, (n, 2)), rng.random(n)*6.28], e, rng.integers(0, 6, n), pc)
    base = bpy.data.objects['vizinha1'].data
    for k, (x, y, g) in enumerate([(128., -62., 0.), (131., -34., pi), (127., 6., 0.), (130., 33., pi), (128., 64., 0.), (160., -18., .2), (163., 48., pi)]): o = objeto('longe%d' % k, base, loc=(x, y, -.6), rot=(0, 0, g), esc=(1., rng.uniform(.75, 1.05), rng.uniform(.9, 1.05))); o.color = (*rng.uniform(.6, 1.4, 1).repeat(3), 1)

def no_ar(nome_, P, v, e, idx, pc, f, giro=None):
    """coisas soltas no ar: posicao no quadro f e velocidade em m/s, para o borrao sair certo"""
    n = len(P); o = espalha(nome_, P, np.random.default_rng(1).random((n, 3))*6.28, e, idx, pc, dict(vel=v)); g = o.modifiers[0].node_group; ip = next(q for q in g.nodes if q.bl_idname == 'GeometryNodeInstanceOnPoints'); a = ip.inputs[0].links[0].from_socket; t = (no(g, 'GeometryNodeInputSceneTime', saida=1) - float(f))/24.; vx, vy, vz = separa(g, nomeado(g, 'vel', 'FLOAT_VECTOR')); g.links.new(no(g, 'GeometryNodeSetPosition', i0=V(g, a), i3=junta(g, vx*t, vy*t, vz*t)).q, ip.inputs[0]); return o

def borda(f, D, corte, raiz, solo, FS):
    """a ponta solta da pagina: fatia de terra de 60 cm, avesso, pedras, raizes penduradas e torroes caindo"""
    rng = np.random.default_rng(33); E = mv.ESPESSURA; y = np.linspace(-17.05, 17.05, 680); z = np.linspace(0, -E, 17); Y, Z_ = np.meshgrid(y, z, indexing='ij'); dente = .16*(campo(y, y*0, .55, 41, 4) - .5) + .10*(campo(y, y*0 + 9, 2.6, 42, 3) - .5); fundo = np.clip(-Z_/E, 0, 1)
    s = mv.PG0 + dente[:, None]*(1 + fundo) + .10*(campo(Y, Z_, 3.2, 43, 5) - .5) + .10*fundo**2; Zt = np.where(Z_ == 0, relevo_chao(np.full_like(Y, mv.PG0), Y) + .012, Z_) + .10*(campo(Y, Z_*0 + 3, .8, 44, 4) - .5)*fundo**3; P = np.stack([s, Y, Zt], -1).reshape(-1, 3); a, b = Y.shape; i = (np.arange(a-1)[:, None]*b + np.arange(b-1)).ravel(); dobra.folha('fatia', malha('fatia', P, np.stack([i, i+1, i+b+1, i+b], 1), corte, dict(ref=('POINT', 'FLOAT_VECTOR', P))), D)
    s2 = np.r_[mv.PG0 + .1, np.arange(5.4, mv.PG1, .5)]; y2 = np.linspace(-17.55, 17.55, 45); Sg, Yg = np.meshgrid(s2, y2, indexing='ij'); P = np.stack([Sg, Yg, -E + .10*(campo(Sg, Yg, .7, 45, 3) - .5)], -1).reshape(-1, 3); a, b = Sg.shape; i = (np.arange(a-1)[:, None]*b + np.arange(b-1)).ravel(); dobra.folha('avesso', malha('avesso', P, np.stack([i, i+1, i+b+1, i+b], 1), corte, dict(ref=('POINT', 'FLOAT_VECTOR', P))), D)
    ang = mv.pagina(mv.PG0, f)[2]; baixo = np.array([-sin(ang), 0, -cos(ang)]); n = 7600; yr = rng.uniform(-16.8, 16.8, n); yr = yr[rng.random(n) < .25 + campo(yr, yr*0, .9, 46, 3)]; n = len(yr); pr = np.c_[mv.PG0 + np.interp(yr, y, dente) - .01, yr, -E*rng.random(n)**1.5*.8]; comp = rng.lognormal(np.log(.22), .60, n).clip(.05, 1.0); V_, F_ = letras.raizes(rng, pr, baixo[None]*1.1 + np.array([-.55, 0, 0]), comp, .0034); dobra.folha('raizes', malha('raizes', V_, F_, raiz), D)
    m = 110; ym = rng.uniform(-13, 13, m); pr = np.c_[mv.PG0 + np.interp(ym, y, dente), ym, -E*rng.uniform(.05, .6, m)]; V_, F_ = letras.raizes(rng, pr, baixo[None]*1.2 + np.array([-.5, 0, 0]), rng.uniform(.5, 1.7, m), .0095); dobra.folha('raizes_grossas', malha('raizes_grossas', V_, F_, raiz), D)
    V0, F0 = gr.esfera(2); ts = []
    for k in range(6): V_ = V0*(1 + .28*np.sin(V0[:, :1]*3.1 + k) + .20*np.sin(V0[:, 1:2]*4.7 + k*2) + rng.normal(0, .05, (len(V0), 1)))*rng.uniform(.6, 1.2, 3); ts.append(malha('tor%d' % k, V_, F0, corte, dict(ref=('POINT', 'FLOAT_VECTOR', V_*.12 - [0, 0, rng.uniform(.1, .5)])), liso=False))
    T = pecas('torroes_b', ts); n = 700; yp = rng.uniform(-15, 15, n); espalha('pedras', np.c_[mv.PG0 + np.interp(yp, y, dente) + .02, yp, -E*rng.uniform(.12, 1, n)], rng.random((n, 3))*6.28, rng.lognormal(np.log(.028), .5, n).clip(.01, .10), rng.integers(0, 6, n), T, dobra=D)
    # queda livre: cada torrao sai da borda num instante t0 e cai com gravidade
    for nm, n, e in (('torroes', 420, rng.lognormal(np.log(.030), .75, 420).clip(.008, .10)), ('po', 5200, rng.uniform(.0014, .0055, 5200))):
        t0 = f - 17*rng.random(n)**1.3; t0 = np.maximum(t0, 138.); dt = (f - t0)/24; ed = np.array([mv.pagina(mv.PG0, a, -b)[:2] for a, b in zip(t0, rng.uniform(0, E, n))]); vx = rng.normal(-1.0, .8, n); vz0 = rng.normal(.6, .9, n); P = np.c_[ed[:, 0] + vx*dt + rng.normal(0, .12, n), rng.uniform(-11, 11, n) + rng.normal(0, .2, n), ed[:, 1] + vz0*dt - 4.9*dt**2*(1 if nm == 'torroes' else .25)]; v = np.c_[vx, rng.normal(0, .3, n), vz0 - 9.8*dt*(1 if nm == 'torroes' else .3)]; k = P[:, 2] > .02; no_ar(nm, P[k], v[k], e[k], rng.integers(0, 6, k.sum()), T, f)
    n = 70; no_ar('folhas_b', np.stack([rng.uniform(.6, 7, n), rng.uniform(-4, 4, n), rng.uniform(.2, 6, n)], 1), np.c_[rng.normal(-1.5, 1, n), rng.normal(0, 1, n), rng.uniform(-2, 1, n)], rng.uniform(.8, 1.5, n), rng.integers(0, 8, n), FS, f)

def fresta(forca=2300., pos=(-13., 15., 7.), alvo=(20., -1., 20.), tam=13., cor=(.72, .86, 1.)):
    """claridade que entra pela lateral aberta da onda: raspa a grama pendurada e desenha o volume da casa"""
    from mathutils import Vector
    l = bpy.data.lights.new('fresta', 'AREA'); l.energy = forca; l.size = tam; l.color = cor; o = objeto('fresta', l, loc=pos); o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False

def monta(f, com_casa=True):
    """tudo o que existe no mundo morto no quadro f"""
    dobra.linear(); D = dobra.dobrador(dobra.grupo_frente(f)); FS, solo, mg, placas, mato = pagina_morta(f, D); cerca_velha(f, D); calcada_velha(f, D)
    if com_casa: c = objeto('casa', casa.monta('morta', luz=13. if 100 < f < 144 else 3.4)); dobra.rigido(c, mv.CASA_X, f)
    cas = ceu.mat_casca()
    for i, (s, y, h) in enumerate(((58.5, 10.4, 6.8), (76., -11., 8.5), (47., -14.5, 5.4))): o = objeto('seca%d' % i, malha('seca%d' % i, *arvore_seca(np.random.default_rng(31 + i), h), cas)); dobra.rigido(o, s, f, y=y)
    corte, raiz = mat_corte(), mat_raiz()
    if f < 146: arredores(f, solo, mg, placas, mato)
    if f > 78: laterais(f, D, corte, raiz)
    mats = [solo, corte, mat_grama_morta(True), raiz]
    import json, os; txt = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'props.json')))['texto_velho']
    for i, objs, y, w, cs in letras.letreiro(txt, False, mats):
        for o in objs: dobra.rigido(o, mv.TEXTO_X, f, y=y, alt=.03, local=lambda q, i=i: Matrix.Rotation(-pi/2*mv.texto_velho(q, i), 4, 'Y'))
    if 136 < f < 168: borda(f, D, corte, raiz, solo, FS)
    return FS, solo
