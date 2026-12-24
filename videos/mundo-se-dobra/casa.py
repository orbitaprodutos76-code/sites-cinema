"""A casa: a mesma planta e a mesma silhueta nas duas versoes. estado = 'morta' ou 'viva'.
Local: x de -4 (frente, para a rua) a 5 (fundos), y de -8 a 8, z a partir do chao."""
from math import pi, sin, cos
from nucleo import *
X0, X1, Y0, Y1, ZP, XM, ZT, BEI, BEF = -4., 5., -8., 8., 3.2, .5, 7.0, .5, .35          # parede, cumeeira, beiral da frente e de tras
MATS = ['tabua', 'guarnicao', 'telha', 'vidro', 'luz', 'escuro', 'porta', 'concreto', 'metal', 'tijolo', 'veneziana', 'lampada', 'compensado']
I = {k: i for i, k in enumerate(MATS)}

def altura_telhado(x):
    return np.where(x < XM, ZP + (x - (X0 - BEI))*(ZT - ZP)/(XM - X0 + BEI), ZP + (X1 - x)*(ZT - ZP)/(X1 - XM))

def parede(eixo, sinal):
    """leva (u, h, o) da parede para o mundo; o = quanto sai para fora"""
    if eixo == 'x': b = X0 if sinal < 0 else X1; return lambda P: np.stack([b + sinal*P[:, 2], P[:, 0], P[:, 1]], 1)
    b = Y0 if sinal < 0 else Y1; return lambda P: np.stack([P[:, 0], b + sinal*P[:, 2], P[:, 1]], 1)

def tabuas(m, M, u0, u1, h0, h1, vaos, rng, morta, empena=False, passo=.165):
    for k in range(int((h1 - h0)/passo) + 1):
        a = h0 + k*passo; b = min(a + passo + .02, h1); L = [(u0, u1)]
        if a >= h1: break
        if empena:
            xe = X0 - BEI + (b - ZP)*(XM - X0 + BEI)/(ZT - ZP); xd = X1 - (b - ZP)*(X1 - XM)/(ZT - ZP); L = [(max(u0, xe), min(u1, xd))]
            if L[0][1] - L[0][0] < .1: break
        for v0, v1, w0, w1 in vaos:
            if b > w0 + .03 and a < w1 - .03: L = [q for p, r in L for q in ((p, min(r, v0)), (max(p, v1), r)) if q[1] - q[0] > .02]
        for p, r in L:
            c = [p] + [q for q in p + np.cumsum(rng.uniform(2.2, 4.4, 9)) if q < r - .3] + [r]
            for p1, r1 in zip(c, c[1:]):
                e = rng.normal(0, .010, 4) if morta else rng.normal(0, .0012, 4); s = rng.uniform(.012, .05) if morta and rng.random() < .10 else 0.
                if morta and rng.random() < .018: continue
                P = np.array([(p1+.002, a+e[0], -.02), (r1-.002, a+e[1], -.02), (r1-.002, a+e[1], .034+s), (p1+.002, a+e[0], .034), (p1+.002, b+e[2]*.5, -.02), (r1-.002, b+e[3]*.5, -.02), (r1-.002, b+e[3]*.5, .010+s*.5), (p1+.002, b+e[2]*.5, .010)])
                m.poe(M(P), [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], I['tabua'])

def janela(m, M, u0, u1, h0, h1, acesa, rng, morta, venez=True, tampa=False):
    c = lambda a, b, k: m.caixa(a, b, I[k], M); g = .11
    c((u0-g, h0-g*.3, -.02), (u0, h1+g, .055), 'guarnicao'); c((u1, h0-g*.3, -.02), (u1+g, h1+g, .055), 'guarnicao'); c((u0-g-.04, h1, -.02), (u1+g+.04, h1+g+.05, .075), 'guarnicao'); c((u0-g-.06, h0-.10, -.02), (u1+g+.06, h0, .12), 'guarnicao')
    um = (u0 + u1)/2
    for a, b in ((u0, um), (um, u1)):                                                   # duas folhas de correr
        for p, q in (((a, h0), (a+.045, h1)), ((b-.045, h0), (b, h1)), ((a, h0), (b, h0+.06)), ((a, h1-.05), (b, h1)), ((a, (h0+h1)/2-.022), (b, (h0+h1)/2+.022))): c((p[0], p[1], -.05), (q[0], q[1], .0), 'guarnicao')
        for hh in ((h0*.75+h1*.25), (h0*.25+h1*.75)): c((a, hh-.010, -.035), (b, hh+.010, -.012), 'guarnicao')
        c(((a+b)/2-.010, h0, -.035), ((a+b)/2+.010, h1, -.012), 'guarnicao')
    m.poe(M(np.array([(u0, h0, -.03), (u1, h0, -.03), (u1, h1, -.03), (u0, h1, -.03)])), [(0,1,2,3)], I['vidro'])
    k = 'luz' if acesa else 'escuro'; f = -.45; m.poe(M(np.array([(u0-.02, h0-.02, f), (u1+.02, h0-.02, f), (u1+.02, h1+.02, f), (u0-.02, h1+.02, f)])), [(0,1,2,3)], I[k])
    for a, b in (((u0-.03, h0, f), (u0, h1, 0)), ((u1, h0, f), (u1+.03, h1, 0)), ((u0, h1, f), (u1, h1+.03, 0)), ((u0, h0-.03, f), (u1, h0, 0))): c(a, b, 'guarnicao' if acesa else 'escuro')
    if tampa:
        for i in range(4):
            hh = h0 + .1 + i*(h1 - h0 - .2)/4; t = rng.normal(0, .05); P = np.array([(u0-.14, hh, .06), (u1+.16, hh+t, .06), (u1+.16, hh+t+.26, .06), (u0-.14, hh+.26, .06)]); P = np.concatenate([P, P + [0, 0, .025]]); m.poe(M(P), [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], I['compensado'])
    if venez:
        for i, (a, b) in enumerate(((u0-g-.52, u0-g-.05), (u1+g+.05, u1+g+.52))):
            t = 0.
            if morta: t = rng.choice([0, 0, .07, -.16]);
            if morta and rng.random() < .22: continue
            R_ = lambda P, t=t, a=a: M(np.stack([a + (P[:, 0]-a)*cos(t) - (P[:, 1]-h1)*sin(t), h1 + (P[:, 0]-a)*sin(t) + (P[:, 1]-h1)*cos(t), P[:, 2] + abs(t)*.2], 1)); q = lambda A, B: m.caixa(A, B, I['veneziana'], R_)
            q((a, h0, .035), (a+.05, h1, .07)); q((b-.05, h0, .035), (b, h1, .07)); q((a, h0, .035), (b, h0+.06, .07)); q((a, h1-.06, .035), (b, h1, .07)); n = int((h1-h0-.1)/.062)
            for j in range(n):
                z = h0 + .06 + j*.062
                if morta and rng.random() < .10: continue
                P = np.array([(a+.05, z, .040), (b-.05, z, .040), (b-.05, z+.050, .062), (a+.05, z+.050, .062)]); P = np.concatenate([P, P + [0, .006, .006]]); m.poe(R_(P), [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], I['veneziana'])

def telhas(m, rng, morta):
    for lado in (-1, 1):
        E, T = (np.array([X0-BEI, 0, ZP-.02]), np.array([XM, 0, ZT])) if lado < 0 else (np.array([X1+BEF, 0, ZP - BEF*(ZT-ZP)/(X1-XM)]), np.array([XM, 0, ZT]))
        t = T - E; L = np.linalg.norm(t); t /= L; n = np.array([-t[2]*np.sign(t[0])*1., 0, abs(t[0])]); n = n if n[2] > 0 else -n; ya, yb = Y0-.42, Y1+.42; H = .145
        # forro por baixo das telhas
        A = np.array([E, E, T, T]) - n*.03; A[[0, 3], 1] = ya + .03; A[[1, 2], 1] = yb - .03; m.poe(np.concatenate([A, A - n*.12]), [(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)], I['guarnicao'])
        for r in range(int(L/H) + 1):
            w = rng.uniform(.20, .38, 80); y = ya + np.r_[0, np.cumsum(w)] - rng.random()*.3; y = np.clip(y, ya, yb); a, b = y[:-1], y[1:]; k = (b - a) > .02
            if morta: k &= rng.random(80) > .030
            a, b = a[k]+.004, b[k]-.004; q = len(a); s0 = r*H + rng.normal(0, .012 if morta else .003, q); s1 = np.minimum(s0 + H*2.1, L); lev = .016 + np.abs(rng.normal(0, .014 if morta else .002, q)); tor = rng.normal(0, .02 if morta else .003, q)
            def p(y, s, o): return E + t*s[:, None] + n*o[:, None] + np.stack([0*y, y, 0*y], 1)
            z = np.zeros(q); P = np.stack([p(a, s0, lev-.008), p(b, s0+tor, lev-.008), p(b, s1, z-.012), p(a, s1, z-.012), p(a, s0, lev+.006), p(b, s0+tor, lev+.006), p(b, s1, z+.002), p(a, s1, z+.002)], 1).reshape(-1, 3)
            F = (np.arange(q)[:, None, None]*8 + np.array([(4,5,6,7),(0,1,5,4),(1,2,6,5),(3,0,4,7)])[None]).reshape(-1, 4); m.poe(P, F, I['telha'])
    y = Y0 - .42
    while y < Y1 + .42:                                                                 # cumeeira
        d = .34; e = rng.normal(0, .008 if morta else .001); P = np.array([(XM-.17, y, ZT-.12+e), (XM, y, ZT+.035+e), (XM+.17, y, ZT-.13+e), (XM-.17, y+d, ZT-.135), (XM, y+d, ZT+.02), (XM+.17, y+d, ZT-.145)]); m.poe(P, [(0,1,4,3),(1,2,5,4)], I['telha']); y += .20

def calha(m, x, z, ya, yb, cai=0., n=9, r=.07):
    a = np.linspace(pi, 2*pi, n); Y = np.linspace(ya, yb, 14); P = np.array([(x + r*cos(t), y, z + r*sin(t) - cai*((y-ya)/(yb-ya))**2) for y in Y for t in a]); i = (np.arange(13)[:, None]*n + np.arange(n-1)).ravel(); m.poe(P, np.stack([i, i+1, i+n+1, i+n], 1), I['metal'])

def monta(estado='morta', semente=4, luz=None, tinta=None, apagadas=False):
    morta = estado == 'morta'; rng = np.random.default_rng(semente); m = Monte(); vao = lambda L: [(a, b, c, d) for a, b, c, d in L]; base = .42
    fr, tr = parede('x', -1), parede('x', 1); jan = [(-5, -3, .95, 2.45), (-1, 1, .95, 2.45), (3.4, 5.4, .95, 2.45)]; porta = (1.75, 2.75, base, 2.55); fund = [(-5.6, -3.6, .95, 2.45), (-1, 1, .95, 2.45), (4.6, 5.9, 1.25, 2.45)]; porta_f = (2.3, 3.25, base, 2.5)
    tabuas(m, fr, Y0, Y1, base, 3.30, jan + [porta], rng, morta); tabuas(m, tr, Y0, Y1, base, 3.15, fund + [porta_f], rng, morta)
    for i, (a, b, c, d) in enumerate(jan): janela(m, fr, a, b, c, d, ((not morta) and not (apagadas and i == 0)) or i == 1, rng, morta, tampa=morta and i == 2)
    for i, (a, b, c, d) in enumerate(fund): janela(m, tr, a, b, c, d, (not morta) or i == 1, rng, morta, venez=i < 2, tampa=morta and i == 0)
    for sg in (-1, 1):
        M = parede('y', sg); v = [(-1.6, .1, 1.0, 2.4), (1.8, 3.4, 1.0, 2.4)]; tabuas(m, M, X0, X1, base, ZP, v, rng, morta); tabuas(m, M, X0, X1, ZP, ZT, [(.1, .9, 4.6, 5.5)], rng, morta, True)
        for a, b, c, d in v: janela(m, M, a, b, c, d, not morta, rng, morta, venez=False)
        m.caixa((.1, 4.6, -.04), (.9, 5.5, .03), I['escuro'], M); [m.caixa((.1, 4.62 + j*.11, .0), (.9, 4.69 + j*.11, .07), I['guarnicao'], M) for j in range(8)]
        # tabeira inclinada na empena
        for xa, za, xb, zb in ((X0-BEI, ZP-.02, XM, ZT), (X1+BEF, ZP-BEF*(ZT-ZP)/(X1-XM), XM, ZT)):
            P = np.array([(xa, za-.24, .36), (xb, zb-.24, .36), (xb, zb-.02, .36), (xa, za-.02, .36)]); P = np.concatenate([P, P + [0, 0, .045]]); m.poe(M(P), [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], I['guarnicao'])
        for u in (X0, X1): m.caixa((u-.07, base, -.02), (u+.07, 3.2, .05), I['guarnicao'], M)
    for M, w in ((fr, 1), (tr, 1)):
        for u in (Y0, Y1): m.caixa((u-.06, base, -.02), (u+.06, 3.1, .055), I['guarnicao'], M)
    # portas
    for M, (a, b, c, d) in ((fr, porta), (tr, porta_f)):
        q = lambda A, B, k: m.caixa(A, B, I[k], M); q((a, c, -.08), (b, d, -.03), 'porta')
        for u0, u1, h0, h1 in ((.10, .44, .15, .85), (.56, .90, .15, .85), (.10, .44, .98, 1.45), (.56, .90, .98, 1.45)): w = b - a; q((a+u0*w, c+h0, -.04), (a+u1*w, c+h1, -.012), 'porta')
        for j in range(3): w = b - a; q((a+(.12+j*.27)*w, d-.48, -.04), (a+(.12+j*.27+.21)*w, d-.14, -.020), 'luz' if not morta else 'escuro')
        q((a-.12, c, -.02), (a, d+.12, .055), 'guarnicao'); q((b, c, -.02), (b+.12, d+.12, .055), 'guarnicao'); q((a-.16, d, -.02), (b+.16, d+.15, .075), 'guarnicao'); q((b-.13, c+.98, -.03), (b-.07, c+1.12, .05), 'metal')
        q((b+.20, 2.02, .0), (b+.34, 2.30, .14), 'lampada' if not morta else 'escuro'); q((b+.18, 2.30, .0), (b+.36, 2.35, .17), 'metal')
    # varanda na frente: piso, degraus, colunas, cobertura baixa
    y0, y1, xf = 1.15, 5.75, -6.1; m.caixa((xf, y0, .0), (X0, y1, .36), I['concreto']); m.caixa((xf-.35, 1.6, -.02), (xf, 2.9, .18), I['concreto'])
    for y in (y0+.1, 3.35, y1-.1): e = rng.normal(0, .03) if morta else 0; P = np.array([(xf+.12-.07, y-.07, .36), (xf+.12+.07, y-.07, .36), (xf+.12+.07, y+.07, .36), (xf+.12-.07, y+.07, .36)]); m.poe(np.concatenate([P, P + [e*.5, e, 2.25]]), [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], I['guarnicao'])
    for j in range(24):
        y = y0 + .15 + j*.185
        if 1.5 < y < 3.2 or (morta and rng.random() < .18): continue
        e = rng.normal(0, .05) if morta else 0; m.caixa((xf+.10, y-.018+e*0, .44), (xf+.14, y+.018, 1.22), I['guarnicao'])
    m.caixa((xf+.07, 3.35, 1.22), (xf+.17, y1-.1, 1.28), I['guarnicao'])
    cai = .16 if morta else 0.; P = np.array([(xf-.28, y0-.25, 2.60-cai), (X0+.05, y0-.25, 3.06), (X0+.05, y1+.25, 3.06), (xf-.28, y1+.25, 2.60)]); m.poe(np.concatenate([P, P + [0, 0, .13]]), [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], I['guarnicao'])
    A, B = P[0] + [0, 0, .14], P[1] + [0, 0, .14]; C = P[3] + [0, 0, .14]
    for r in range(15):
        for q in range(17):
            if morta and rng.random() < .05: continue
            u0, u1 = r/15, min(1, (r+1.9)/15); v0, v1 = q/17+.001, (q+1)/17-.001; g_ = lambda u, v, o: A*(1-u)*(1-v) + B*u*(1-v) + C*(1-u)*v + P[2]*u*v + np.array([0, 0, .14*u*v + o]); l = .014 + abs(rng.normal(0, .008 if morta else .001)); K = np.array([g_(u0, v0, l), g_(u0, v1, l), g_(u1, v1, 0), g_(u1, v0, 0)]); m.poe(np.concatenate([K, K - [0, 0, .012]]), [(0,1,2,3),(0,4,5,1),(1,5,6,2),(3,7,4,0)], I['telha'])
    # degrau e toldo nos fundos, caixa de luz, cano, exaustor
    m.caixa((X1, 2.0, -.02), (X1+1.1, 3.6, .30), I['concreto']); m.caixa((X1+1.1, 2.1, -.02), (X1+1.5, 3.5, .15), I['concreto']); P = np.array([(X1, 2.0, 2.95), (X1+1.0, 2.0, 2.68), (X1+1.0, 3.55, 2.68 - cai*.6), (X1, 3.55, 2.95)]); m.poe(np.concatenate([P, P + [0, 0, .05]]), [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], I['metal'])
    m.caixa((-7.0, 1.2, .03), (-6.62, 1.85, .16), I['metal'], tr); m.caixa((-6.85, 1.85, .05), (-6.80, 3.1, .10), I['metal'], tr); m.caixa((6.6, .42, .05), (6.70, 3.1, .13), I['metal'], tr); m.caixa((-7.6, -.05, .55), (-6.7, .72, 1.45), I['metal'], tr); m.caixa((-7.5, .72, .65), (-6.8, .76, 1.35), I['escuro'], tr)
    telhas(m, rng, morta)
    calha(m, X0-BEI-.07, ZP-.06, Y0-.4, Y1+.4, .38 if morta else .03); zb = ZP - BEF*(ZT-ZP)/(X1-XM); calha(m, X1+BEF+.07, zb-.04, Y0-.4, Y1+.4, .0 if not morta else .22)
    for x, y in ((X0-.09, Y0+.12), (X1+.09, Y1-.12)): m.caixa((x-.04, y-.05, .1), (x+.04, y+.05, 2.95), I['metal'])
    # chamine de tijolo, tijolo por tijolo
    cx, cy, a, b = 2.1, 4.4, .42, .62; m.caixa((cx-a+.03, cy-b+.03, 4.6), (cx+a-.03, cy+b-.03, 8.0), I['escuro']); z = 4.7; r = 0
    while z < 8.05:
        for (p, q, fixo, ex) in ((cy-b, cy+b, cx-a, 0), (cy-b, cy+b, cx+a-.10, 0), (cx-a, cx+a, cy-b, 1), (cx-a, cx+a, cy+b-.10, 1)):
            u = p - (.105 if r % 2 else 0)
            while u < q - .02:
                e = rng.normal(0, .004 if morta else .0015, 2); u0, u1 = max(u, p)+.004, min(u+.205, q)-.004
                if u1 - u0 > .02 and not (morta and z > 7.7 and rng.random() < .3): A, B = ((fixo+e[0], u0, z), (fixo+.10+e[0], u1, z+.062)) if not ex else ((u0, fixo+e[0], z), (u1, fixo+.10+e[0], z+.062)); m.caixa(A, B, I['tijolo'])
                u += .21
        z += .072; r += 1
    m.caixa((cx-a-.06, cy-b-.06, 8.05), (cx+a+.06, cy+b+.06, 8.14), I['concreto']); m.caixa((cx-.12, cy-.25, 8.14), (cx+.12, cy-.02, 8.34), I['tijolo'])
    m.caixa((X0+.03, Y0+.03, -1.5 if morta else -.3), (X1-.03, Y1-.03, base+.01), I['concreto']); return m.malha('casa_' + estado, materiais(estado, luz, tinta), liso=False)

# ---------------------------------------------------------------- materiais
def materiais(estado, luz=None, tinta=None):
    morta = estado == 'morta'; out = []
    def ilha(t): return no(t, 'ShaderNodeNewGeometry', saida='Random Per Island')
    def pintura(nome, tinta, madeira, gasto, rug=.55):
        m, t = material(nome); p = no(t, 'ShaderNodeTexCoord', saida=3); r = ilha(t); z = separa(t, p)[2]
        n = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(1.4, 1.4, 7.)), 3.2, 8, .68); f = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(2, 2, 30.)), 5., 5, .6); g = ruido(t, p, .7, 3)
        cor = mist(t, r*.35, tinta, tuple(c*.72 for c in tinta)); sujo = z.faixa(.3, 1.7, .55, 0.)*g.faixa(.3, .7) + g.faixa(.5, .8)*.25; cor = mist(t, sujo*(1.0 if morta else .18), cor, (.10, .085, .062))
        desc = (n*.7 + r*.22 + g*.25).faixa(.80 - gasto*.30, .84 - gasto*.30) if gasto > 0 else 0.
        mad = mist(t, f, madeira, tuple(c*.35 for c in madeira))
        c = mist(t, desc, cor, mad) if gasto > 0 else cor; b = relevo(t, (f*.25 - desc*.7) if gasto > 0 else f*.15, .6, .006)
        fecha(t, principled(t, Base_Color=c, Roughness=rug + (.25 if morta else 0), Specular_IOR_Level=.3, Normal=b)); return m
    creme = tinta or (.80, .69, .50)
    out.append(pintura('tabua', (.50, .51, .49) if morta else creme, (.20, .165, .13), .62 if morta else 0.))
    out.append(pintura('guarnicao', (.52, .51, .47) if morta else (.86, .82, .74), (.21, .175, .14), .75 if morta else 0.))
    m, t = material('telha'); r = ilha(t); p = no(t, 'ShaderNodeTexCoord', saida=3); g = ruido(t, p, 120, 3, .7); q = ruido(t, p, .55, 5)
    c = rampa(t, r, [(0, (.030, .029, .030)), (.5, (.060, .056, .054)), (1, (.105, .094, .084))] if morta else [(0, (.040, .034, .031)), (.5, (.075, .062, .054)), (1, (.125, .100, .084))])
    if morta: c = mist(t, q.faixa(.50, .72)*.65, c, (.060, .070, .034))
    c = mist(t, 1., c, no(t, 'ShaderNodeObjectInfo', saida=1), 'MULTIPLY'); fecha(t, principled(t, Base_Color=mist(t, g*.5, c, (.02, .02, .02)), Roughness=.88, Specular_IOR_Level=.3, Normal=relevo(t, g, .6, .003))); out.append(m)
    m, t = material('vidro'); fr = no(t, 'ShaderNodeFresnel', i0=1.5); fecha(t, no(t, 'ShaderNodeMixShader', i0=(fr*1.3 + .02).min(1.), i1=no(t, 'ShaderNodeBsdfTransparent', i0=(.92, .95, .93)), i2=no(t, 'ShaderNodeBsdfAnisotropic', i0=(1, 1, 1), i1=.03))); out.append(m)
    # luz de dentro: cortina nos lados, abajur ao fundo
    m, t = material('luz'); p = no(t, 'ShaderNodeTexCoord', saida=3); x, y, z = separa(t, p); u = y + x*.37; pre = ((u*31.).sen()*.5 + .5)*.45 + .55; g = ruido(t, p, 1.3, 3); alto = z.faixa(.8, 2.5, 1.25, .55)
    c = mist(t, g, (1., .43, .12), (1., .60, .25)); e = no(t, 'ShaderNodeEmission', Color=c, Strength=pre*alto*(g*.9 + .5)*(luz if luz else 5.2 if morta else 4.2)); fecha(t, e); out.append(m)
    m, t = material('escuro'); fecha(t, principled(t, Base_Color=(.012, .013, .016), Roughness=.4)); out.append(m)
    out.append(pintura('porta', (.12, .13, .125) if morta else (.013, .078, .098), (.16, .12, .09), .8 if morta else 0., .35))
    m, t = material('concreto'); p = no(t, 'ShaderNodeTexCoord', saida=3); g = ruido(t, p, 2.2, 8, .65); f = ruido(t, p, 60, 4, .7); fecha(t, principled(t, Base_Color=mist(t, f*.35, rampa(t, g, [(.3, (.10, .095, .085)), (.7, (.27, .255, .23))]), (.07, .065, .055)), Roughness=.92, Normal=relevo(t, g + f*.4, .6, .012))); out.append(m)
    m, t = material('metal'); p = no(t, 'ShaderNodeTexCoord', saida=3); g = ruido(t, p, 4, 7, .7); fecha(t, principled(t, Base_Color=mist(t, g.faixa(.50, .60) if morta else 0., (.40, .40, .39) if morta else (.78, .75, .68), (.13, .055, .025)), Roughness=.5, Specular_IOR_Level=.5)); out.append(m)
    m, t = material('tijolo'); r = ilha(t); p = no(t, 'ShaderNodeTexCoord', saida=3); g = ruido(t, p, 45, 4, .7); fecha(t, principled(t, Base_Color=mist(t, g*.5, rampa(t, r, [(0, (.13, .042, .026)), (.6, (.24, .085, .050)), (1, (.32, .15, .10))]), (.09, .06, .045)), Roughness=.92, Normal=relevo(t, g, .6, .004))); out.append(m)
    out.append(pintura('veneziana', (.055, .070, .066) if morta else (.018, .085, .102), (.17, .13, .10), .7 if morta else 0., .45))
    m, t = material('lampada'); fecha(t, no(t, 'ShaderNodeEmission', Color=(1., .62, .28), Strength=22.)); out.append(m)
    m, t = material('compensado'); p = no(t, 'ShaderNodeTexCoord', saida=3); g = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(1, 1, 14)), 3, 6, .7); fecha(t, principled(t, Base_Color=rampa(t, g, [(.3, (.10, .075, .050)), (.7, (.24, .19, .135))]), Roughness=.9)); out.append(m)
    return out
