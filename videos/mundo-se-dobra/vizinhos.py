"""O que NAO se mexe: casas dos lados, postes, fios, arvores. E o que diz ao olho onde e 'em pe'."""
from math import pi, sin, cos
from nucleo import *
import casa, movimento as mv
VX, VY, VE = 69., 36., .8                                        # casas vizinhas: x, afastamento, escala na largura (gabarito)

def par(mundo, z=0., luz=5.):
    """as duas casas vizinhas; cada uma com sua cor, seu telhado e uma ala lateral, para nao parecer copia"""
    out = []
    for lado, tinta, telha, sem in ((-1, (.36, .40, .43) if mundo == 'morto' else (.42, .53, .60), (1.0, .95, .9), 11), (1, (.47, .43, .35) if mundo == 'morto' else (.72, .58, .40), (1.5, .95, .72), 23)):
        me = casa.monta('viva', semente=sem, luz=luz, tinta=tinta, apagadas=mundo == 'morto'); o = objeto('vizinha%d' % lado, me, loc=(VX, VY*lado, z), esc=(1, VE*lado, .97)); o.color = (*telha, 1)
        a = objeto('ala%d' % lado, me, loc=(VX - 2.6, (VY + 5.0)*lado, z), rot=(0, 0, -pi/2*lado), esc=(.62, .55, .80)); a.color = (*telha, 1); out.append(o)
    return out

def mat_poste():
    m, t = material('poste'); p = no(t, 'ShaderNodeTexCoord', saida=3); g = ruido(t, no(t, 'ShaderNodeMapping', i0=p, i3=(14, 14, .9)), 2., 6, .7); fecha(t, principled(t, Base_Color=rampa(t, g, [(.3, (.035, .026, .019)), (.7, (.125, .098, .074))]), Roughness=.9, Normal=relevo(t, g, .8, .01))); return m

def tubo(p, q, r0, r1, m=8):
    p, q = np.array(p, float), np.array(q, float); e = (q - p)/np.linalg.norm(q - p); a = np.cross(e, [.3, .9, .15]); a /= np.linalg.norm(a); b = np.cross(e, a); th = np.arange(m)*2*pi/m; C = np.cos(th)[:, None]*a + np.sin(th)[:, None]*b; i = np.arange(m); j = (i+1) % m; return np.r_[p + r0*C, q + r1*C], np.stack([i, j, j+m, i+m], 1)

POSTES = [[(-16.6, 18.2*s), (14.4, 19.4*s), (59.5, 23.*s), (106., 25.*s), (150., 27*s)] for s in (1, -1)]   # fora do letreiro de sebe (x 21 a 57)
def ocupado(x, y): return (np.abs(np.abs(y) - VY) < 5.6) & (np.abs(x - VX - .4) < 3.2)          # so debaixo da casa: a grama encosta na parede

def postes(cota=lambda x, y: 0., desde=-99.):
    """linhas = lista de fileiras [(x, y), ...]: poste de madeira de 8 m, cruzeta, isolador, e tres fios com barriga"""
    mp = mat_poste(); m, t = material('fio'); fecha(t, principled(t, Base_Color=(.012, .012, .013), Roughness=.6)); mf = m; rng = np.random.default_rng(3)
    for k, L in enumerate(POSTES):
        L = [q for q in L if q[0] > desde]                       # no plano alto a linha acaba na casa: nenhum fio passa sobre o nome
        M_ = Monte(); topo = []
        for i, (x, y) in enumerate(L):
            z = cota(x, y); tx, ty = rng.normal(0, .10, 2); M_.poe(*tubo((x, y, z - .3), (x + tx, y + ty, z + 8.), .16, .11, 10)); d = np.array(L[min(i+1, len(L)-1)], float) - np.array(L[max(i-1, 0)], float); d /= np.linalg.norm(d); n = np.array([-d[1], d[0]]); c = np.array([x + tx, y + ty]); P = []
            for h, w in ((7.55, 1.15), (6.85, .8)):
                A, B = np.r_[c - n*w, z + h], np.r_[c + n*w, z + h]; M_.poe(*tubo(A, B, .055, .055, 4))
                for s in (-.92, .0, .92) if h > 7 else (-.85, .85): q = np.r_[c + n*w*s, z + h + .05]; M_.poe(*tubo(q, q + [0, 0, .17], .035, .045, 6)); P.append(q + [0, 0, .17])
            M_.poe(*tubo((*(c + n*.30), z + 5.7), (*(c + n*.30), z + 6.6), .21, .21, 12)); topo.append(P)
        objeto('postes%d' % k, M_.malha('postes%d' % k, [mp], liso=False)); W = Monte()
        for P, Q in zip(topo, topo[1:]):
            for a, b in zip(P, Q):
                u = np.linspace(0, 1, 15)[:, None]; c = a + (b - a)*u; c[:, 2] -= (.55 + .1*rng.random())*4*(u*(1-u))[:, 0]
                for p, q in zip(c, c[1:]): W.poe(*tubo(p, q, .013, .013, 4))
        objeto('fios%d' % k, W.malha('fios%d' % k, [mf]))
