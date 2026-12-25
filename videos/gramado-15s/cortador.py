"""O cortador: profissional, de andar atras, sem marca. Local: x para a frente, y para a esquerda, z para cima; 2,0 x 1,3 x 1,1 m."""
from adapta import *
from math import pi, sin, cos, atan2, hypot
from mathutils import Matrix, Vector
RT, RF = .205, .105                                             # raio da roda de tras e da rodinha da frente

# ---------------------------------------------------------------- materiais
def _gasto(t, larg=.006):
    """1 na quina viva, 0 no plano: onde a tinta sai primeiro"""
    b = no(t, 'ShaderNodeBevel', {'samples': 4}, i0=larg); n = no(t, 'ShaderNodeNewGeometry', saida='Normal'); return (1. - no(t, 'ShaderNodeVectorMath', {'operation': 'DOT_PRODUCT'}, saida=1, i0=b, i1=n)).faixa(.02, .16)
def _poeira(t, p, forca=.5):
    """po de terra que assenta em cima e respinga embaixo"""
    nz = separa(t, no(t, 'ShaderNodeNewGeometry', saida='Normal'))[2]; z = separa(t, p)[2]; g = ruido(t, p, 9, 7, .7); f = ruido(t, p, 60, 4, .7); return ((nz.faixa(.3, .95)*.55 + z.faixa(.08, .42, .85, 0.))*(g*.8 + f*.4)).faixa(.30, .85)*forca
def tinta(nome_, cor, rug=.32, po=.55, arranha=True):
    m, t = material(nome_); p = no(t, 'ShaderNodeTexCoord', saida=3); g = ruido(t, p, 22, 6, .7); q = _gasto(t)*g.faixa(.38, .56); r = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(6, 70, 90)), 2.4, 5, .6).faixa(.70, .74)*ruido(t, p, 2.2, 3).faixa(.52, .62) if arranha else 0.; c = mist(t, g*.35, cor, tuple(v*.62 for v in cor)); u = q.max(r) if arranha else q; metal = u.faixa(.45, .7)
    c = mist(t, u.faixa(.1, .45), c, (.055, .045, .040)); c = mist(t, metal, c, (.42, .40, .38)); d = _poeira(t, p, po); c = mist(t, d, c, (.17, .135, .092)); fecha(t, principled(t, Base_Color=c, Metallic=metal*(1. - d), Roughness=(d*.5 + g*.12 + rug).min(.95), Coat_Weight=(1. - d)*.5, Coat_Roughness=.12, Normal=relevo(t, g*.3 - u*.5, .25, .001))); return m
def borracha():
    m, t = material('borracha'); p = no(t, 'ShaderNodeTexCoord', saida=3); g = ruido(t, p, 30, 6, .7); d = ruido(t, p, 6, 5, .7).faixa(.35, .7); c = mist(t, d*.7, (.016, .016, .017), (.105, .082, .055)); fecha(t, principled(t, Base_Color=c, Roughness=.86, Specular_IOR_Level=.3, Normal=relevo(t, g, .4, .002))); return m
def metal(nome_, cor=(.52, .51, .50), rug=.34, po=.3):
    m, t = material(nome_); p = no(t, 'ShaderNodeTexCoord', saida=3); g = ruido(t, p, 26, 6, .7); d = _poeira(t, p, po); fecha(t, principled(t, Base_Color=mist(t, d, mist(t, g*.6, cor, tuple(v*.45 for v in cor)), (.16, .125, .085)), Metallic=(1. - d), Roughness=(g*.25 + d*.5 + rug).min(.95), Normal=relevo(t, g, .2, .0008))); return m
def plastico(nome_, cor, rug=.45, po=.45, espec=.4):
    m, t = material(nome_); p = no(t, 'ShaderNodeTexCoord', saida=3); g = ruido(t, p, 160, 3, .6); d = _poeira(t, p, po); fecha(t, principled(t, Base_Color=mist(t, d, cor, (.15, .12, .083)), Roughness=(d*.4 + rug).min(.95), Specular_IOR_Level=espec, Normal=relevo(t, g, .12, .0006))); return m

# ---------------------------------------------------------------- formas
class Oficina:
    def __init__(s): s.pai = objeto('cortador', None); s.n = 0; s.rodas = []; s.soltos = []
    def poe(s, me, mat, bisel=.004, liso=False, pai=None, M=None, ang=35):
        s.n += 1; me.materials.clear(); me.materials.append(mat)
        if liso: me.shade_smooth(); me.set_sharp_from_angle(angle=np.radians(ang))
        else: me.shade_flat()
        o = objeto('corta%03d' % s.n, me); o.parent = pai or s.pai
        if M is not None: o.matrix_local = M
        if bisel: b = o.modifiers.new('b', 'BEVEL'); b.width = bisel; b.segments = 2; b.limit_method = 'ANGLE'; b.angle_limit = np.radians(40); b.harden_normals = True; me.shade_smooth(); me.set_sharp_from_angle(angle=np.radians(ang))
        return o
    def caixa(s, a, b, mat, bisel=.004, M=None, pai=None): m = Monte(); m.caixa(a, b); return s.poe(m.malha('cx', []), mat, bisel, M=M, pai=pai)
    def torno(s, perfil, mat, n=40, eixo='y', c=(0, 0, 0), bisel=0, pai=None, liso=True):
        """perfil = [(raio, altura)] girado em volta do eixo"""
        p = np.array(perfil, float); a = np.arange(n)*2*pi/n; V_ = np.concatenate([np.c_[r*np.cos(a), r*np.sin(a), np.full(n, h)] for r, h in p]); V_ = V_[:, [0, 2, 1]]*[1, 1, -1] if eixo == 'y' else V_[:, [2, 0, 1]] if eixo == 'x' else V_; k = len(p); i = np.arange(k-1)[:, None]*n; j = np.arange(n)[None]; F = np.stack([i+j, i+(j+1) % n, i+n+(j+1) % n, i+n+j], -1).reshape(-1, 4); return s.poe(malha('t', V_ + np.array(c), F), mat, bisel, liso, pai)
    def tubo(s, pts, r, mat, curva=.06, pai=None, res=8):
        """tubo dobrado: canto vira arco"""
        P = [np.array(q, float) for q in pts]; Q = [P[0]]
        for a, b, c in zip(P, P[1:], P[2:]):
            u, v = a - b, c - b; k = min(curva, np.linalg.norm(u)*.45, np.linalg.norm(v)*.45); A, B = b + u/np.linalg.norm(u)*k, b + v/np.linalg.norm(v)*k; Q += [A*(1-t)**2 + b*2*t*(1-t) + B*t*t for t in np.linspace(0, 1, 6)]
        Q.append(P[-1]); c = bpy.data.curves.new('tubo', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res//2; c.use_fill_caps = True; sp = c.splines.new('POLY'); sp.points.add(len(Q) - 1)
        for q, w in zip(sp.points, Q): q.co = (*w, 1)
        sp.use_smooth = True; c.materials.append(mat); o = objeto('tubo', c); o.parent = pai or s.pai; return o
    def parafuso(s, c, eixo, mat, r=.011, h=.008): s.torno([(0, h), (r*.9, h), (r, h*.7), (r, 0)], mat, 6, eixo, c, liso=False)

def contorno(x0, x1, y0, y1, r, n=7, r2=None):
    P = []; r2 = r if r2 is None else r2
    for cx, cy, a0, R in ((x1 - r, y1 - r, 0, r), (x0 + r2, y1 - r2, pi/2, r2), (x0 + r2, y0 + r2, pi, r2), (x1 - r, y0 + r, 3*pi/2, r)): a = a0 + np.linspace(0, pi/2, n); P.append(np.c_[cx + R*np.cos(a), cy + R*np.sin(a)])
    return np.concatenate(P)

def casco(o, P, aneis, mat, tampa=True, bisel=0):
    """chapa estampada: aneis = [(quanto entra, z)] de baixo para cima"""
    c = P.mean(0); tg = np.roll(P, -1, 0) - np.roll(P, 1, 0); nn = np.stack([tg[:, 1], -tg[:, 0]], 1); nn /= np.linalg.norm(nn, axis=1)[:, None]; n = len(P); V_ = np.concatenate([np.c_[P - nn*e, np.full(n, z)] for e, z in aneis]); k = len(aneis); i = np.arange(k-1)[:, None]*n; j = np.arange(n)[None]; F = [np.stack([i+j, i+(j+1) % n, i+n+(j+1) % n, i+n+j], -1).reshape(-1, 4)]
    if tampa: V_ = np.r_[V_, [[*c, aneis[-1][1] + .004]]]; q = (k-1)*n; F.append(np.stack([np.arange(n) + q, (np.arange(n) + 1) % n + q, np.full(n, k*n)], 1))
    return o.poe(malha('casco', V_, F), mat, bisel, True)

def pneu(o, c, raio, larg, trator, mb, mr, mm, pai):
    """pneu com garra, aro rebaixado e porcas; gira em volta do proprio eixo"""
    g = objeto('roda', None, loc=c); g.parent = pai; w = larg/2; aro = raio*(.56 if trator else .50)
    o.torno([(aro, -w*.80), (aro + .012, -w*.96), (raio*.80, -w), (raio*.93, -w*.92), (raio*.975, -w*.62), (raio*.985, 0), (raio*.975, w*.62), (raio*.93, w*.92), (raio*.80, w), (aro + .012, w*.96), (aro, w*.80)], mb, 48, pai=g)
    for s in (-1, 1): o.torno([(aro, s*w*.86), (aro*.96, s*w*.84), (aro*.90, s*w*.40), (aro*.42, s*w*.34), (aro*.36, s*w*.72), (.0, s*w*.72)], mr, 40, pai=g); [o.poe(malha('p', *_prisma(6, .010, .012)), mm, 0, False, g, Matrix.Translation((aro*.62*cos(a), s*w*.38, aro*.62*sin(a))) @ Matrix.Rotation(-pi/2*s, 4, 'X')) for a in np.arange(5)*2*pi/5]
    if trator:
        n = 22; m = Monte()
        for i in range(n):
            for s in (-1, 1):
                a0 = 2*pi*(i + (.5 if s > 0 else 0))/n; u = np.linspace(0, 1, 5); y = s*w*(.06 + .92*u); a = a0 + .30*u**1.2; R0 = raio*(.965 - .05*u**4); d = .055*(1 - .15*u); h = .014
                L = np.concatenate([np.stack([(R0 + e)*np.cos(a + q), y, (R0 + e)*np.sin(a + q)], 1) for e, q in ((-.004, -d), (-.004, d), (h, d*.7), (h, -d*.7))]); j = np.arange(4); F = [np.stack([j + p*5, j + 1 + p*5, j + 1 + ((p+1) % 4)*5, j + ((p+1) % 4)*5], 1) for p in range(4)]; m.poe(L, np.concatenate(F)); m.poe(L, [(0, 5, 10, 15), (4, 9, 14, 19)])
        o.poe(m.malha('garra', []), mb, .002, pai=g)
    o.rodas.append((g, raio)); return g

def _prisma(n, r, h): a = np.arange(n)*2*pi/n; V_ = np.r_[np.c_[r*np.cos(a), r*np.sin(a), np.zeros(n)], np.c_[r*np.cos(a), r*np.sin(a), np.full(n, h)], [[0, 0, h]]]; i = np.arange(n); return V_, [np.stack([i, (i+1) % n, n+(i+1) % n, n+i], 1), np.stack([n+i, n+(i+1) % n, np.full(n, 2*n)], 1)]

# ---------------------------------------------------------------- a maquina
def monta():
    o = Oficina(); verm = tinta('verm', (.215, .010, .008), .30, .34); preta = tinta('preta', (.016, .016, .017), .42, .6); motor = tinta('motor', (.022, .022, .024), .38, .5, False); mb = borracha(); aco = metal('aco'); escuro = metal('aco_escuro', (.16, .155, .15), .5, .5); plas = plastico('plas', (.018, .018, .019)); cinza = plastico('cinza', (.16, .16, .165), .5); alu = metal('alu', (.55, .55, .56), .42, .35)
    # prato de corte: chapa com borda dobrada, reforco em volta e tres polias tampadas
    P = contorno(.02, .74, -.63, .63, .20, 9, .07); casco(o, P, [(-.016, .092), (-.016, .100), (-.002, .103), (.0, .112), (.0, .196), (.006, .212), (.020, .221), (.050, .224), (.060, .236), (.075, .239)], verm); casco(o, contorno(.03, .73, -.62, .62, .19, 9, .06), [(.0, .06), (.0, .112)], escuro, False)
    for y in (-.40, .0, .40): o.torno([(.145, .232), (.145, .262), (.138, .272), (.060, .280), (.055, .300), (.0, .302)], preta, 44, 'z', (.40 - .05*(y == 0), y, 0)); [o.parafuso((.40 - .05*(y == 0) + .118*cos(a), y + .118*sin(a), .272), 'z', aco) for a in np.arange(4)*pi/2 + .5]
    o.poe(malha('tampa', *_chapa([(.27, -.52), (.27, .52), (.50, .55), (.53, .30), (.44, .0), (.53, -.30), (.50, -.55)], .262, .268)), preta, .003)       # tampa da correia
    for y in (-.56, .56): o.caixa((.06, y - .012, .235), (.70, y + .012, .262), verm, .004)
    for x, y in ((.10, .585), (.10, -.585), (.66, .50), (.66, -.50), (.30, .60), (.50, .60)): o.parafuso((x, y, .234), 'z', aco)
    # saida lateral: boca de chapa e aba de borracha, do lado direito
    R = Matrix.Translation((.40, -.625, .205)) @ Matrix.Rotation(.42, 4, 'X'); o.caixa((-.19, -.215, -.006), (.19, .0, .006), mb, .004, R); o.caixa((-.20, -.03, .004), (.20, .02, .018), escuro, .003, R); o.tubo([(.19, -.632, .222), (.61, -.632, .222)], .009, aco)
    for x in (.215, .585): o.torno([(.0, .0), (.016, .0), (.016, .03), (.0, .03)], aco, 16, 'x', (x, -.632, .222))
    # chassi e braco das rodinhas
    for y in (-.33, .33): o.caixa((-.56, y - .025, .30), (.18, y + .025, .355), preta, .005); o.tubo([(.10, y, .33), (.60, y*1.10, .335), (.80, y*1.24, .325), (.875, y*1.27, .300)], .024, preta, .10)
    o.caixa((-.58, -.36, .295), (-.52, .36, .360), preta, .005); o.caixa((-.50, -.34, .352), (.06, .34, .362), preta, .003); o.caixa((.10, -.36, .30), (.16, .36, .352), preta, .005)
    for y in (-.419, .419):
        o.torno([(.030, .235), (.030, .325), (.024, .335), (.012, .345), (.0, .345)], preta, 24, 'z', (.888, y, 0)); o.torno([(.014, .20), (.014, .30)], aco, 16, 'z', (.888, y, 0))
        for d in (-.048, .048): o.poe(malha('garfo', *_chapa3([(.855, .222), (.925, .222), (.900, .105), (.872, .085), (.845, .100)], y + d - .004, y + d + .004)), preta, .002)
        o.caixa((.850, y - .052, .212), (.930, y + .052, .222), preta, .003); g = pneu(o, (.872, y, RF), RF, .070, False, mb, cinza, aco, o.pai); o.tubo([(.872, y - .062, RF), (.872, y + .062, RF)], .009, aco)
    for y in (-.44, .44): pneu(o, (-.29, y, RT), RT, .165, True, mb, cinza, aco, o.pai)
    o.tubo([(-.29, -.36, RT), (-.29, .36, RT)], .020, escuro); [o.caixa((-.40, y - .055, .13), (-.18, y + .055, .30), escuro, .012) for y in (-.25, .25)]        # transmissao
    o.poe(malha('para', *_paralama(.36, .53)), verm, .003); o.poe(malha('para2', *_paralama(-.53, -.36)), verm, .003)
    # motor: carcaca, tampa do ventilador com grelha, dois cilindros com aletas, filtro, escapamento, vela
    ex, mz = -.20, .362; o.caixa((ex - .17, -.13, mz), (ex + .17, .13, mz + .15), motor, .018); o.torno([(.175, mz + .15), (.185, mz + .165), (.185, mz + .235), (.172, mz + .262), (.140, mz + .275), (.132, mz + .268), (.0, mz + .268)], motor, 56, 'z', (ex, 0, 0)); o.torno([(.120, mz + .270), (.120, mz + .282), (.0, mz + .286)], escuro, 40, 'z', (ex, 0, 0))
    for i in range(30): a = i*2*pi/30; o.poe(malha('g', *_barra((.040*cos(a), .040*sin(a)), (.116*cos(a), .116*sin(a)), .0045, mz + .284, mz + .291)), plas, 0, M=Matrix.Translation((ex, 0, 0)))
    for s in (-1, 1):
        M = Matrix.Translation((ex + .02, s*.13, mz + .085)) @ Matrix.Rotation(s*-.35, 4, 'X')
        for j in range(9): o.caixa((-.085, min(s*(.010 + j*.013), s*(.016 + j*.013)), -.070), (.085, max(s*(.010 + j*.013), s*(.016 + j*.013)), .070), alu, .001, M)
        o.caixa((-.070, min(0, s*.125), -.055), (.070, max(0, s*.125), .055), motor, .004, M); o.caixa((-.078, min(s*.125, s*.158), -.062), (.078, max(s*.125, s*.158), .062), motor, .010, M); [o.poe(malha('p', *_prisma(6, .008, .008)), aco, 0, M=M @ Matrix.Translation((a, s*.158, b)) @ Matrix.Rotation(-s*pi/2, 4, 'X')) for a in (-.06, .06) for b in (-.045, .045)]
        w = M @ Vector((.082, s*.09, .02)); o.torno([(.0, .0), (.010, .0), (.010, .035), (.007, .06), (.0, .06)], cinza, 12, 'x', tuple(w)); o.tubo([tuple(w + Vector((.058, 0, 0))), tuple(w + Vector((.10, 0, .04))), (ex + .15, s*.10, mz + .20)], .0055, plas, .03)
    o.torno([(.0, .0), (.070, .0), (.074, .010), (.074, .115), (.066, .128), (.030, .134), (.018, .150), (.0, .150)], plas, 40, 'z', (ex + .02, .0, mz + .29)); [o.torno([(.0755, z), (.0775, z + .003), (.0755, z + .006)], plas, 40, 'z', (ex + .02, 0, mz + .29)) for z in np.arange(.02, .11, .016)]
    o.torno([(.0, -.13), (.050, -.13), (.056, -.12), (.056, .12), (.050, .13), (.0, .13)], escuro, 32, 'y', (ex + .215, 0, mz + .075)); o.tubo([(ex + .215, -.10, mz + .075), (ex + .28, -.13, mz + .055), (ex + .33, -.17, mz + .03)], .017, escuro, .03); o.poe(malha('escudo', *_escudo(ex + .215, mz + .075, .066)), alu, .001)
    # tanque atras do motor, com tampa; bateria; faixa refletiva lisa
    casco(o, contorno(-.60, -.40, -.25, .25, .05, 7), [(.02, mz + .02), (.0, mz + .04), (.0, mz + .19), (.012, mz + .215), (.035, mz + .228)], plas); o.torno([(.040, mz + .225), (.040, mz + .252), (.034, mz + .260), (.0, mz + .260)], preta, 20, 'z', (-.50, .12, 0)); [o.caixa((-.606, y - .02, mz + .06), (-.598, y + .02, mz + .15), aco, .002) for y in (-.16, .16)]
    # guidao duplo, manetes, cabos com folga, painel: tudo preto e limpo, para ler como dois tubos com manopla mesmo borrado
    tubo = plastico('tubo', (.010, .010, .011), .80, .04, .10); mano = plastico('manopla', (.005, .005, .005), .85, .0, .10)      # fosco: o brilho do sol na tinta, esticado pelo borrao, virava uma faixa clara
    limpo = plastico('painel', (.012, .012, .013), .5, .08)
    for s in (-1, 1):
        o.tubo([(-.50, s*.30, .33), (-.62, s*.30, .42), (-.86, s*.30, .955), (-1.0, s*.30, 1.035)], .0200, tubo, .07); o.tubo([(-.915, s*.30, .986), (-1.04, s*.30, 1.058)], .0290, mano, .01); o.tubo([(-.86, s*.285, .968), (-.93, s*.285, 1.030), (-1.0, s*.285, 1.068)], .0065, limpo, .03); o.tubo([(-.86, s*.315, .932), (-.94, s*.315, .968), (-1.0, s*.315, 1.000)], .0065, limpo, .03)
        for j, (a, b) in enumerate(((.02, .05), (-.03, .09))): o.soltos.append(o.tubo([(-.86, s*.265, .975), (-.80, s*(.24 + a), .80 - b), (-.70, s*(.27 + a), .60 - b*.6), (-.60, s*.28, .44), (-.46, s*.26, .37)], .0052, plas, .10))
        o.parafuso((-.62, s*.318, .43), 'y', aco, .014, .012*s)
    o.tubo([(-.735, -.30, .675), (-.735, .30, .675)], .016, tubo); o.caixa((-.055, -.20, -.045), (.055, .20, .045), limpo, .010, Matrix.Translation((-.845, 0, .955)) @ Matrix.Rotation(-.62, 4, 'Y')); o.tubo([(-.86, -.30, .955), (-.86, .30, .955)], .016, tubo)
    for y, c in ((-.12, limpo), (-.05, limpo), (.03, verm), (.12, limpo)): o.torno([(.0, .040), (.013, .040), (.015, .030), (.015, .0)], c, 16, 'z', (-.86, y, .975))
    o.torno([(.0, .012), (.030, .012), (.034, .0)], limpo, 24, 'z', (-.85, .075, .985)); return o

def _chapa(P, z0, z1): P = np.array(P, float); n = len(P); i = np.arange(n); V_ = np.r_[np.c_[P, np.full(n, z0)], np.c_[P, np.full(n, z1)], [[*P.mean(0), z1]], [[*P.mean(0), z0]]]; return V_, [np.stack([(i+1) % n, i, n+i, n+(i+1) % n], 1), np.stack([n+(i+1) % n, n+i, np.full(n, 2*n)], 1), np.stack([i, (i+1) % n, np.full(n, 2*n+1)], 1)]
def _chapa3(P, y0, y1): V_, F = _chapa(P, y0, y1); return V_[:, [0, 2, 1]], F
def _barra(a, b, w, z0, z1): a, b = np.array(a), np.array(b); d = (b - a)/np.linalg.norm(b - a); n = np.array([-d[1], d[0]])*w/2; q = np.array([a - n, b - n, b + n, a + n]); V_ = np.r_[np.c_[q, np.full(4, z0)], np.c_[q, np.full(4, z1)]]; return V_, [np.array([(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])]
def _paralama(y0, y1, n=18, r=RT + .045): a = np.linspace(.25, pi*.92, n); V_ = np.concatenate([np.stack([-.29 + e*np.cos(a), np.full(n, y), RT + e*np.sin(a)], 1) for e, y in ((r, y0), (r, y1), (r + .005, y1), (r + .005, y0))]); i = np.arange(n-1); return V_, [np.concatenate([np.stack([p*n+i, p*n+i+1, ((p+1) % 4)*n+i+1, ((p+1) % 4)*n+i], 1) for p in range(4)])]
def _escudo(cx, cz, r, n=12): a = np.linspace(-.2, pi*.95, n); V_ = np.concatenate([np.stack([cx + r*np.cos(a), np.full(n, y), cz + r*np.sin(a)], 1) for y in (-.11, .11)]); i = np.arange(n-1); return V_, [np.stack([i, i+1, n+i+1, n+i], 1)]

def grudada(o, n=900):
    """grama picada presa no prato, na aba, no para-lama e no chassi: so onde ela para de verdade"""
    import quintal; rng = np.random.default_rng(12); ma = gr.mat_grama('grama_presa', (.80, .85, .70)); L = gr.laminas(rng, np.zeros((6, 2)), np.zeros(6), np.full(6, 1.5), rng.normal(0, .3, 6), rng.uniform(.012, .034, 6), np.full(6, .0032), 3, None); at = lambda q: dict(dados=('POINT', 'FLOAT_COLOR', q)); k = len(L[0])//6; ps = [malha('presa%d' % j, L[0][j*k:(j+1)*k], _faces(k), ma, at(L[2][j*k:(j+1)*k])) for j in range(6)]; pc = pecas('presas', ps)
    m = n//2; x = rng.uniform(.03, .72, m); y = rng.uniform(-.60, .60, m); z = np.full(m, .243); b = rng.random(m) < .55; y = np.where(b, np.sign(y)*rng.uniform(.52, .63, m), y); z = np.where(np.abs(y) > .60, .226, z); fora = np.array([min(hypot(a - .40, c - d) for d in (-.4, 0, .4)) for a, c in zip(x, y)]) < .15; P = np.c_[x, y, z][~fora]; q = n - len(P); lado = rng.random(q) < .6; P2 = np.c_[rng.uniform(.0, .75, q), rng.choice([-1, 1], q)*rng.uniform(.632, .642, q), rng.uniform(.10, .20, q)]; P2[~lado] = np.c_[rng.uniform(-.55, .05, (~lado).sum()), rng.uniform(-.33, .33, (~lado).sum()), np.full((~lado).sum(), .366)]; P = np.r_[P, P2]
    e = espalha('presa', P, np.c_[rng.normal(0, .25, (len(P), 2)), rng.random(len(P))*6.28], rng.uniform(.7, 1.5, len(P)), rng.integers(0, 6, len(P)), pc); e.parent = o.pai
def _faces(k): s = k//3 - 1; i0 = np.arange(s)*3; return np.concatenate([np.stack([i0, i0+1, i0+4, i0+3], 1), np.stack([i0+1, i0+2, i0+5, i0+4], 1)])

def no_chao(o, f, z=0.):
    """posicao, salto do terreno, tremor do motor e giro das rodas; chave antes e depois para o borrao sair certo"""
    a, b, xp, s, _, _ = next(p for p in m15.PASSADAS if p[0] <= f <= p[1]); y_ = lambda q: s*(-m15._ponta(xp) + 2*m15._ponta(xp)*(q - a)/(b - a))
    for q in (f - 1, f, f + 1):
        y = y_(q); d = s*y; o.pai.rotation_mode = 'XYZ'; o.pai.location = (xp + .015*sin(d*.9), y, z + .008*sin(d*2.3) + .006*sin(d*5.1 + 1) + .002*sin(q*9.7)); o.pai.rotation_euler = (.010*sin(d*1.7) + .003*sin(q*11.3), .012*sin(d*2.9 + 2), s*pi/2 + .012*sin(d*.6)); [o.pai.keyframe_insert(k, frame=q) for k in ('location', 'rotation_euler')]
        for g, r in o.rodas: g.rotation_euler = (0, d/r, 0); g.keyframe_insert('rotation_euler', frame=q)
        for i, c in enumerate(o.soltos): c.rotation_euler = (.010*sin((q - 2)*3.1 + i), 0, 0); c.keyframe_insert('rotation_euler', frame=q)
