"""Os dois quintais das cenas 2 a 4: mesma camera, mesma casa, mesmo chao. So o que esta plantado muda."""
from adapta import *
import arvores
from math import pi
X0, XF = m15.GRAMA_X0, 58.                                       # o gramado vai da calcada ate atras da casa
CASA = lambda x, y, f=0.: (np.abs(np.asarray(y)) < 7.95 + f) & (np.asarray(x) > m15.FRENTE_X - f) & (np.asarray(x) < m15.FRENTE_X + 9. + f)
VARANDA = lambda x, y: (np.asarray(x) > 27.5) & (np.asarray(x) <= 30.) & (np.asarray(y) > 1.1) & (np.asarray(y) < 5.8)
CANTEIRO = lambda x, y: (np.asarray(x) > 27.9) & (np.asarray(x) < 30.2) & (((np.asarray(y) > -8.8) & (np.asarray(y) < 1.15)) | ((np.asarray(y) > 5.8) & (np.asarray(y) < 9.3)))
def relevo(x, y): return (.07*(morto.campo(x, y, .16, 1, 3) - .5) + .035*(morto.campo(x, y, .9, 2, 3) - .5))*np.clip((np.asarray(x, float) - X0)/.6, 0, 1)
def vigor(x, y): return np.clip((morto.campo(x, y, .24, 5, 5) - .30)/.34, 0, 1)            # 0 = terra nua
cor_ = lambda D: dict(dados=('POINT', 'FLOAT_COLOR', D))
def ve(P, folga=1.06, m=1.2): return vivo.visivel(P, m15.CAM, folga, m)

def grade(nome_, xs, ys, z, mat, ref=False):
    X, Y = np.meshgrid(xs, ys, indexing='ij'); P = np.stack([X, Y, z(X, Y)], -1).reshape(-1, 3); a, b = X.shape; i = (np.arange(a-1)[:, None]*b + np.arange(b-1)).ravel(); return objeto(nome_, malha(nome_, P, np.stack([i, i+b, i+b+1, i+1], 1), mat, dict(ref=('POINT', 'FLOAT_VECTOR', P)) if ref else None))

# ---------------------------------------------------------------- mundo seco
def pecas_secas():
    """placas de 1 m2 em 4 densidades e 3 niveis de detalhe, tufos, mato alto e folhas caidas"""
    mg = morto.mat_grama_morta(); T = []
    def placa(r, nt, lod):
        ps = []
        for _ in range(nt): c = r.uniform(-.5, .5, 2); e = r.uniform(.75, 1.4); q = morto.tufo_morto(r, *((150, .17), (90, .18, 1.5, 3, 1.05), (40, .20, 2.6, 2, 1.15))[lod]); g = r.uniform(.0, .30); D = q[2].copy(); D[:, 0] = D[:, 0]*.70 + g; ps.append((q[0]*e + [c[0], c[1], 0], q[1], D))
        return gr.junta_partes(ps)
    for lod in range(3):
        for nt in (4, 10, 17, 25):
            for k in range(4): q = placa(np.random.default_rng(400 + k + nt*10 + lod*1000), nt, lod); T.append(malha('seca%d_%02d_%d' % (lod, nt, k), q[0], q[1], mg, cor_(q[2])))
    M = [malha('mato%d' % k, *(lambda q: (q[0], q[1], mg, cor_(q[2])))(morto.mato_alto(np.random.default_rng(470 + k)))) for k in range(8)]; mf = gr.mat_folha_seca(); FS = [malha('fm%d' % k, *(lambda r: (r[0], r[1], mf, cor_(r[2])))(gr.folha_seca(np.random.default_rng(80 + k)))) for k in range(8)]
    return pecas('secas', T), pecas('mato', M), pecas('caidas', FS)

def pontos_secos():
    """onde nasce cada coisa do quintal seco. O recorte das camadas usa os mesmos pontos, para a lamina da frente ser a mesma da placa"""
    rng = np.random.default_rng(21); X, Y = np.meshgrid(np.arange(X0 + .46, XF), np.arange(-26, 26) + .5, indexing='ij'); q = np.stack([X.ravel(), Y.ravel()], 1); n = len(q); v = np.clip(vigor(q[:, 0], q[:, 1]) + rng.normal(0, .10, n), 0, .999); q = q + rng.uniform(-.12, .12, (n, 2)); q[:, 0] = np.maximum(q[:, 0], X0 + .46); nivel = np.digitize(v, (.12, .42, .72)); d = np.hypot(q[:, 0] - m15.CAM[0], q[:, 1]); lod = np.digitize(d, (8.5, 18.)); idx = lod*16 + nivel*4 + rng.integers(0, 4, n); G = dict(P=np.c_[q, relevo(q[:, 0], q[:, 1])], R=np.c_[np.zeros((n, 2)), rng.integers(0, 4, n)*pi/2 + rng.normal(0, .15, n)], E=rng.uniform(.95, 1.12, n), I=idx, V=np.clip((morto.campo(q[:, 0], q[:, 1], .28, 9, 4) - .5)*2.6 + .5, 0, 1)*.8 + .1); k = ~CASA(q[:, 0], q[:, 1], -.35) & ~VARANDA(q[:, 0], q[:, 1]); G = {a: b[k] for a, b in G.items()}
    n = 5200; q = np.stack([rng.uniform(X0 + .25, XF, n), rng.uniform(-26, 26, n)], 1); k = (morto.campo(q[:, 0], q[:, 1], .20, 12, 4) > .54) & ~((np.abs(q[:, 1]) < 4.6) & (np.abs(q[:, 0] - m15.TEXTO_X) < .75)) & ~CASA(q[:, 0], q[:, 1], .1) & ~VARANDA(q[:, 0], q[:, 1]); q = q[k]; n = len(q); M = dict(P=np.c_[q, relevo(q[:, 0], q[:, 1])], R=np.c_[rng.normal(0, .10, (n, 2)), rng.random(n)*2*pi], E=rng.uniform(.55, 1.55, n), I=rng.integers(0, 8, n), V=rng.random(n))
    n = 5200; q = np.stack([rng.uniform(X0 + .1, 40, n), rng.uniform(-20, 20, n)], 1); q = q[(rng.random(n) < morto.campo(q[:, 0], q[:, 1], .25, 31, 3)*1.3) & ~CASA(q[:, 0], q[:, 1], .1)]; n = len(q); F = dict(P=np.c_[q, relevo(q[:, 0], q[:, 1]) + rng.uniform(.02, .06, n)], R=np.c_[rng.normal(0, .4, (n, 2)), rng.random(n)*2*pi], E=rng.uniform(.8, 1.6, n), I=rng.integers(0, 8, n), V=rng.random(n))
    return dict(grama=G, mato=M, folhas=F)

def planta(nome_, D, pc, k=None):
    k = ve(D['P'], 1.06, 1.4) if k is None else k; return espalha(nome_, D['P'][k], D['R'][k], D['E'][k], D['I'][k], pc, dict(viz=D['V'][k]))

def seco():
    with classe(1):
        solo = morto.mat_solo(); grade('solo', np.r_[np.arange(X0, 14, .07), np.arange(14, XF, .25), np.arange(XF, 420, 12.)], np.r_[np.arange(-400, -30, 12.), np.linspace(-30, 30, 380), np.arange(31, 401, 12.)], relevo, solo, True); G, M, F = pecas_secas(); pt = pontos_secos(); planta('grama_seca', pt['grama'], G); planta('mato_alto', pt['mato'], M); planta('folhas_chao', pt['folhas'], F)
    with classe(5): longe(False)
    with classe(4): perto(False)

# ---------------------------------------------------------------- mundo novo
LADO = 1.3                                                      # largura da passada do cortador = lado do quadrado do xadrez
def placa_nova(rng, dens, seg, incl, engorda=1., palha=300, lado=LADO, corte=.046):
    """um quadrado do xadrez. A listra e so a inclinacao: cada passada deita a lamina no sentido em que andou"""
    n = int(dens*lado*lado); mo = rng.random((n//5, 2))*lado; pe = (mo[rng.integers(0, len(mo), n)] + rng.normal(0, .014, (n, 2))) % lado; k = rng.integers(3, 6, n); dono = np.repeat(np.arange(n), k); m = len(dono); ordem = np.concatenate([np.arange(q) for q in k]); fi = (rng.random(n)*2*pi)[dono] + ordem*pi + rng.normal(0, .5, m); sadio = rng.normal(0, 1, n)[dono]*.6 + rng.normal(0, 1, m)*.5
    tomba = np.abs(rng.normal(.18, .20, m)) + .16*ordem; curva = np.abs(rng.normal(.45, .45, m)); comp = rng.lognormal(np.log(.060), .28, m)*(1. - .10*ordem); L = .0027*engorda*rng.lognormal(0, .22, m); vx, vy = np.sin(tomba)*np.cos(fi) + incl[0], np.sin(tomba)*np.sin(fi) + incl[1]; fi = np.arctan2(vy, vx); tomba = np.arcsin(np.clip(np.hypot(vx, vy), 0, .95))
    seco_ = np.where(rng.random(m) < .03, rng.uniform(.5, 1, m), 0) + np.where((ordem >= 3) & (rng.random(m) < .22), rng.uniform(.3, .8, m), 0); A = gr.laminas(rng, pe[dono] + rng.normal(0, .0015, (m, 2)), fi, tomba, curva, comp, L, seg, corte, seco=np.clip(seco_, 0, 1), sorte=1/(1 + np.exp(-sadio))); p = int(palha*lado*lado); B = gr.laminas(rng, rng.random((p, 2))*lado, rng.random(p)*2*pi, rng.uniform(1.25, 1.62, p), rng.normal(.05, .15, p), rng.uniform(.015, .05, p), .0027*engorda*rng.uniform(.5, 1., p), 2, None, torce=1.2, seco=np.full(p, 1.), z0=rng.uniform(.002, .012, p)); return gr.junta_partes([A, B])

SENT = ((1, 1), (1, -1), (-1, 1), (-1, -1)); FORCA = (.34, .44)     # quanto deita para a frente e para o lado
NIVEIS = ((7000, 5, 1., 700, 2), (3300, 3, 1.45, 300, 2), (1200, 2, 2.5, 60, 3), (420, 2, 4.2, 20, 3))
TOM = (.72, .86, .84)
def pecas_novas(niveis=(0, 1, 2, 3)):
    ma = gr.mat_grama(tom=TOM); ps = []
    for k, (n, seg, eng, pal, var) in enumerate(NIVEIS):
        for s, (a, b) in enumerate(SENT):
            for j in range(3): P, F, D = placa_nova(np.random.default_rng(100*k + 10*s + j), n if k in niveis else 4, seg, (a*FORCA[0], b*FORCA[1]), eng, pal if k in niveis else 4) if j < var else (P, F, D); ps.append(malha('nova%d_%d_%d' % (k, s, j), P, F, ma, cor_(D)))
    return pecas('novas', ps)

def pontos_novos():
    rng = np.random.default_rng(5); i, j = np.meshgrid(np.arange(0, int((XF + 60 - X0)/LADO)), np.arange(-40, 40), indexing='ij'); i, j = i.ravel(), j.ravel(); x, y = X0 + .02 + i*LADO, j*LADO; n = len(x); c = np.c_[x + LADO/2, y + LADO/2]; d = np.hypot(c[:, 0] - m15.CAM[0], c[:, 1]); nv = np.digitize(d, (7.2, 15., 34.)); var = np.array([q[4] for q in NIVEIS])[nv]; sx, sy = np.where(j % 2 == 0, 1, -1), np.where(i % 2 == 0, 1, -1); esp = rng.random(n) < .5                         # espelhar em y dobra a variedade: troca tambem o lado para onde deita
    sent = np.where(sx > 0, 0, 2) + np.where(sy*np.where(esp, -1, 1) > 0, 0, 1); D = dict(P=np.c_[x + rng.uniform(-.02, .02, n)*(i > 0), y + np.where(esp, LADO, 0), relevo(c[:, 0], c[:, 1])*.55 + CHAO_NOVO], R=np.zeros((n, 3)), E=np.c_[np.full(n, 1.03), np.where(esp, -1.03, 1.03), rng.uniform(.94, 1.08, n)], I=nv*12 + sent*3 + (rng.random(n)*var).astype(int), V=np.zeros(n)); k = ~CASA(c[:, 0], c[:, 1], -.8) & ~VARANDA(c[:, 0], c[:, 1]) & ~(CANTEIRO(c[:, 0] - .3, c[:, 1])); return {a: b[k] for a, b in D.items()}

def novo():
    with classe(1):
        ma = pecas_novas(); planta('grama_nova', pontos_novos(), ma); terra = gr.mat_terra(); grade('terra', np.r_[np.arange(X0, 14, .2), np.arange(14, 120, 1.), np.arange(120, 420, 12.)], np.r_[np.arange(-400, -30, 12.), np.linspace(-30, 30, 120), np.arange(31, 401, 12.)], lambda X, Y: relevo(X, Y)*.55 + CHAO_NOVO - .004, vivo.mat_longe())
        mf = gr.mat_folha_seca(); fs = pecas('caidas', [malha('fs%d' % k, *(lambda r: (r[0], r[1], mf, cor_(r[2])))(gr.folha_seca(np.random.default_rng(60 + k)))) for k in range(6)]); rng = np.random.default_rng(9); n = 26; d = rng.uniform(4.2, 17, n); y = rng.uniform(-.40, .40, n)*d; espalha('folhas_novas', np.c_[d + 1.2, y, np.full(n, CHAO_NOVO + .042)], np.c_[rng.normal(0, .25, (n, 2)), rng.random(n)*6.28], rng.uniform(.7, 1.1, n), rng.integers(0, 6, n), fs)
    with classe(3):
        flor = nome.mat_flor; nome.mat_flor = lambda c=None: flor((.88, .85, .79)); vivo.canteiros(300, m15.CAM); nome.mat_flor = flor
    with classe(5): longe(True)
    with classe(4): perto(True)

# ---------------------------------------------------------------- o que esta nos dois
PERTO = [(37., -12.6, 1.0, 0, .4), (43., 12.2, .92, 3, 2.1)]            # x, y, escala, qual arvore, giro: ao lado da casa, mesmos galhos nos dois mundos
FORA = [(13.5, 21.5, 1.05, 1, 1.)]                                      # fora do quadro, a esquerda: sombra comprida no gramado, perto da casa
def perto(folha):
    pc = pecas('arv_perto%d' % folha, arvores.malhas(folha, 90000, .085)); L = np.array(PERTO + FORA); espalha('perto', np.c_[L[:, :2], np.full(len(L), -.05)], np.c_[np.zeros((len(L), 2)), L[:, 4]], L[:, 2], L[:, 3].astype(int), pc)

def longe(folha):
    """fileira de arvores do fundo e arbustos; os mesmos pontos nos dois mundos"""
    rng = np.random.default_rng(66); pc = pecas('arv_longe%d' % folha, arvores.malhas(folha, 60000, .13)); n = 260; x = rng.uniform(56, 210, n); y = rng.uniform(-.55, .55, n)*x; k = ~((np.abs(np.abs(y) - 25) < 11) & (x < 92)); x, y = x[k], y[k]; n = len(x); espalha('longe', np.c_[x, y, np.full(n, -.1)], np.c_[rng.normal(0, .03, (n, 2)), rng.random(n)*6.28], rng.uniform(.75, 1.35, n), rng.integers(0, 6, n), pc)
    n = 90; x = rng.uniform(48, 100, n); y = rng.uniform(-.5, .5, n)*x; k = (np.abs(y) > 9) & ~((np.abs(np.abs(y) - 25) < 10) & (x > 70)); x, y = x[k], y[k]; n = len(x); espalha('arbustos', np.c_[x, y, np.full(n, -.6)], np.c_[np.zeros((n, 2)), rng.random(n)*6.28], rng.uniform(.18, .34, n), rng.choice([2, 4], n), pc)

VIZ = ((82., 27., (.42, .53, .60), (1., .95, .9), 11), (84., -25.5, (.72, .58, .40), (1.5, .95, .72), 23))
def fixo(luz_janela):
    """casa, calcada e as duas casas do fundo: identicas nos dois mundos, so a luz muda"""
    with classe(2):
        objeto('casa', casa.monta('viva', luz=luz_janela), loc=(m15.CASA_X, 0, 0))
        for i, (x, y, t, te, sem) in enumerate(VIZ): o = objeto('viz%d' % i, casa.monta('viva', semente=sem, luz=luz_janela, tinta=t), loc=(x, y, -.1), rot=(0, 0, .12*(1 - 2*i))); o.color = (*te, 1)
    with classe(6): rua.monta(False); m, t = material('sob'); fecha(t, principled(t, Base_Color=(.012, .011, .010), Roughness=1.)); objeto('sob', malha('sob', [(2.9, -40, -.05), (5.2, -40, -.05), (5.2, 40, -.05), (2.9, 40, -.05)], [(0, 1, 2, 3)], m))      # sem isto o ceu vaza pela junta

# ---------------------------------------------------------------- luz
def luz_cinza():
    morto.mundo_morto(60, forca=.60, visto=1.); ceu.rebate(.75, 24., 168., (.86, .93, 1.), 70.); janelas(.7)
def luz_ouro():
    ceu.mundo_vivo(.24, visto=1.); ceu.sol(17., cor=(1., .61, .30)); ceu.rebate(.9, cor=(1., .90, .78)); janelas(2.6)
def apaga():
    for o in [o for o in bpy.data.objects if o.type == 'LIGHT']: bpy.data.objects.remove(o)
def janelas(v):
    """forca da luz de dentro, relativa a que foi montada"""
    for m in bpy.data.materials:
        if m.name.split('.')[0] == 'luz':
            for n in m.node_tree.nodes:
                if n.type == 'EMISSION':
                    l = n.inputs[1].links[0].from_node                   # ultima conta: ... * luz
                    if 'orig' not in m: m['orig'] = 1.
                    k = v/4.2/m['orig']; l.inputs[1].default_value *= k; m['orig'] = v/4.2

def monta(mundo):
    s = zera(); s.render.fps = 30; quintal(); (seco if mundo == 'A' else novo)(); fixo(4.2); camera_parada(s); return s

def ceu_cinza(): morto.mundo_morto(60, forca=.55, visto=.60)
def ceu_ouro():
    """o ceu que se ve: claridade do sol entrando pela esquerda, fora do quadro"""
    sol_em(57., 9.); ceu.mundo_vivo(.32, nuvem=1.22, visto=.50); sol_em(m15.SOL_LADO, m15.SOL_ALTO)
