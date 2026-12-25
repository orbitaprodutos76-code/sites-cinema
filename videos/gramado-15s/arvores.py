"""Arvore por galho: o mesmo esqueleto serve pelado (quintal morto) e com folha (quintal novo). A copa sai dos galhos, por isso tem buraco."""
from adapta import *
from math import pi

def esqueleto(rng, alt=9., abre=.52, sobe=.10, niveis=8, tronco=.26, grosso=.022):
    """tronco e galhos por bifurcacao; devolve malha e as pontas (posicao, direcao, galho-mae) onde nasce folha"""
    VV, FF, k, PT = [], [], 0, []; fila = [(np.array([0, 0, -.3]), np.array([rng.normal(0, .06), rng.normal(0, .06), 1.]), alt*tronco, alt*grosso, 0, 0)]; galho = 0
    while fila:
        p, d, L, r, nv, mae = fila.pop(); d = d/np.linalg.norm(d); m = 8 if nv < 2 else 5 if nv < 4 else 3; S = 5 if nv < 4 else 3; a = np.cross(d, [.31, .92, .22]); a /= np.linalg.norm(a); b = np.cross(d, a); r1 = r*(.70 if nv < niveis - 1 else .2); q = p.copy(); dd = d.copy(); th = np.arange(m)*2*pi/m
        for i in range(S + 1):
            rr = (r + (r1 - r)*i/S)*(1 + .08*rng.normal()); VV.append(q + rr*(np.cos(th)[:, None]*a + np.sin(th)[:, None]*b))
            if nv >= niveis - 2 and i: PT.append((*q, *dd, mae))
            dd = dd + rng.normal(0, .09 + .02*nv, 3); dd /= np.linalg.norm(dd); q = q + dd*L/S
        VV.append(q + r1*(np.cos(th)[:, None]*a + np.sin(th)[:, None]*b))                    # anel final: sem ele o galho acabava antes de onde o proximo comeca
        i = np.arange(S + 1)[:, None]*m; j = np.arange(m)[None]; FF.append(np.stack([i+j, i+(j+1) % m, i+m+(j+1) % m, i+m+j], -1).reshape(-1, 4) + k); k += (S + 2)*m
        if nv < niveis:
            for _ in range(2 if rng.random() < .55 else 3):
                if nv == 2: galho += 1
                e = dd + rng.normal(0, abre, 3) + np.array([0, 0, sobe]); e[2] = max(e[2], -.25); fila.append((q - dd*L*rng.uniform(0, .15), e, L*rng.uniform(.60, .90), r1*rng.uniform(.60, .85), nv + 1, galho if nv >= 2 else mae))
    V_, F_, P = np.concatenate(VV), np.concatenate(FF), np.array(PT); e = alt/V_[:, 2].max(); return V_*e, F_, np.c_[P[:, :3]*e, P[:, 3:]]

def folhas(rng, PT, n=34000, tam=.085, solta=.24):
    """folha de duas faces, dobrada no meio, em volta da ponta de cada galho"""
    q = PT[rng.integers(0, len(PT), n)]; c = q[:, :3] + rng.normal(0, solta, (n, 3))*[1, 1, .7] + [0, 0, -.05]; meio = PT[:, :3].mean(0); fora = c - meio; ro = np.linalg.norm(fora, axis=1); fora /= ro[:, None]; nor = fora*.35 + rng.normal(0, .7, (n, 3)) + [0, 0, .45]; nor /= np.linalg.norm(nor, axis=1)[:, None]; u = np.cross(nor, rng.normal(0, 1, (n, 3))); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(nor, u); s = tam*rng.uniform(.6, 1.35, n)[:, None]
    P = np.stack([c - u*s, c + v*s*.42 + nor*s*.14, c + u*s, c - v*s*.42 + nor*s*.14], 1).reshape(-1, 3); den = np.clip(ro/np.percentile(ro, 92), 0, 1); return P, np.arange(n*4).reshape(-1, 4), np.repeat(np.stack([rng.random(n), den, (q[:, 6]*.6180) % 1, np.zeros(n)], 1), 4, 0)

def copa_cheia(rng, PT, n):
    """para ver de cima: pontas novas entre as pontas que ja existem, mais altas no meio. Fecha o miolo e esconde o tronco sem arredondar a beirada"""
    a, b = PT[rng.integers(0, len(PT), n)], PT[rng.integers(0, len(PT), n)]; t = rng.beta(1.3, 1.3, n)[:, None]; p = a*t + b*(1 - t); m = PT[:, :2].mean(0); R = np.percentile(np.hypot(*(PT[:, :2] - m).T), 92); ro = np.hypot(*(p[:, :2] - m).T)/R; H = np.percentile(PT[:, 2], 96); p[:, 2] = np.maximum(p[:, 2], H*(.94 - .34*np.clip(ro, 0, 1.2)**2) + rng.normal(0, .035*H, n)); g = np.floor(p[:, :2]/(.22*R)); p[:, 2] += .09*H*np.sin(g[:, 0]*12.9 + g[:, 1]*78.2)*np.clip(1.1 - ro, 0, 1); p[:, 6] = (g[:, 0]*7 + g[:, 1]*13) % 97; return np.concatenate([PT, p])

def mat_folhagem(nome_='copa2'):
    """verde varia por folha, por galho e por arvore; a folha de dentro da copa e mais escura e fria"""
    m, t = material(nome_); r, u, g = separa(t, atributo(t, 'dados'), True); inst = no(t, 'ShaderNodeObjectInfo', saida=4); c = rampa(t, r*.45 + g*.25 + inst*.30, [(0, (.018, .044, .011)), (.45, (.040, .080, .017)), (.8, (.072, .112, .024)), (1, (.105, .128, .034))]); c = mist(t, u.faixa(.35, .95, .6, 0.), c, (.012, .026, .010))
    fecha(t, no(t, 'ShaderNodeMixShader', i0=.42, i1=principled(t, Base_Color=c, Roughness=(r*.2 + .42), Specular_IOR_Level=.4), i2=no(t, 'ShaderNodeBsdfTranslucent', Color=mist(t, 1., c, (1.9, 1.75, .55), 'MULTIPLY')))); return m

PORTES = ((9., .50, .10, 8), (12., .44, .16, 8), (6.2, .62, .04, 7), (10.5, .60, .02, 8), (7.5, .40, .22, 7), (13.5, .52, .10, 8))   # altura, abertura, subida, niveis
def malhas(folha=True, n=34000, tam=.085, semente=310, solta=.24, cheia=False):
    """as seis arvores do filme. Mesma semente = mesmo galho nos dois mundos"""
    mc = bpy.data.materials.get('casca') or ceu.mat_casca(); mf = mat_folhagem() if folha else None; out = []
    for k, (h, ab, so, nv) in enumerate(PORTES):
        V_, F_, PT = esqueleto(np.random.default_rng(semente + k), h, ab, so, nv)
        if not folha: out.append(malha('pelada%d' % k, V_, F_, mc)); continue
        if cheia: PT = copa_cheia(np.random.default_rng(semente + 90 + k), PT, int(len(PT)*1.3))
        P, F, D = folhas(np.random.default_rng(semente + 50 + k), PT, int(n*(h/9.)**1.6), tam, solta); out.append(malha('copada%d' % k, np.concatenate([V_, P]), [np.concatenate([F_, F + len(V_)])], [mc, mf], dict(dados=('POINT', 'FLOAT_COLOR', np.r_[np.zeros((len(V_), 4)), D])), matidx=np.r_[np.zeros(len(F_)), np.ones(len(F))]))
    return out
