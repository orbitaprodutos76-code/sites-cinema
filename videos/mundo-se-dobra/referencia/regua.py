"""python regua.py -> acusa salto, batida na cerca, pagina atravessando a camera e nome cortado."""
import numpy as np
from movimento import *
erros = []
def ok(c, t): print(('ok   ' if c else 'ERRO ') + t); (c or erros.append(t))
F = np.arange(0, N, 1.); C = np.array([camera(f) for f in F]); C[:,3] = np.degrees(np.unwrap(np.radians(C[:,3])))
v = np.linalg.norm(np.diff(C[:, :3], axis=0), axis=1); print('voo: %.1f m, %.1f a %.1f km/h' % (v[DECOLA:SOBE].sum(), v[DECOLA+12:SOBE-1].min()*FPS*3.6, v[DECOLA:SOBE-1].max()*FPS*3.6))
for a in (DECOLA, SOBE, TOPO): ok(abs(v[a] - v[a-1]) < .35, 'emenda %d: velocidade %.2f -> %.2f m/quadro' % (a, v[a-1], v[a]))
g = np.abs(np.diff(C[:, 3:6], axis=0)).max(1); ok(g.max() < 8.5, 'giro maximo %.1f graus por quadro, no %d' % (g.max(), g.argmax()))
def dseg(p, a, b): t = np.clip(((p-a)@(b-a))/((b-a)@(b-a)), 0, 1); return np.linalg.norm(p-a-t*(b-a))
def dent(p, q):
    c = [(q[(i+1)%len(q)]-q[i])[0]*(p-q[i])[1] - (q[(i+1)%len(q)]-q[i])[1]*(p-q[i])[0] for i in range(len(q))]; return all(x >= 0 for x in c) or all(x <= 0 for x in c)
fol = []
for f in np.arange(DECOLA, SOBE + 8, .5):
    x, y, z = camera(f)[:3]; p = np.array([LARG/2 - y, x - PE])
    if z < CERCA + .5: fol.append((min(0 if dent(p, q) else min(dseg(p, q[i], q[(i+1)%len(q)]) for i in range(len(q))) for _,_,_,ps in LETRAS for q in ps), f))
ok(min(fol)[0] > 1.0, 'folga minima ate a cerca %.2f m, no quadro %.0f' % min(fol))
ch = min((cresce(f, camera(f)[0] + 6), f) for f in range(186, 260)); ok(ch[0] > .93, 'parede ja de pe 6 m a frente da camera: %.2f no quadro %d' % ch)
pas = next(f for f in range(DECOLA, SOBE) if camera(f)[0] > TEXTO_X - 2.5); ok(max(texto_novo(pas, i) for i in range(10)) < .15, 'NEW WORLD. ja deitou quando a camera chega, quadro %d; em pe e legivel por %d quadros' % (pas, sum(min(texto_novo(f, i) for i in range(10)) > .85 for f in range(160, 210))))
print('SAME HOUSE. em pe por %d quadros' % sum(min(texto_velho(f, i) for i in range(11)) > .85 for f in range(50, 150)))
rua = projeta((PG0, 0, 0), camera(420)); print('rua comeca em y=%d no quadro 420' % rua[1])
d = min((hypot(pagina(s, f)[0]-camera(f)[0], pagina(s, f)[1]-camera(f)[2]), f) for f in range(80, 180) for s in np.arange(PG0, PG1, .5)); ok(d[0] > 2.5, 'pagina passa a %.1f m da camera, no quadro %d' % d)
vis = [f for f in range(80, 170) if (lambda q: q[2] > 0 and 0 < q[0] < W and 0 < q[1] < H)(projeta((pagina(CASA_X, f, 4)[0], 0, pagina(CASA_X, f, 4)[1]), camera(f))) and pagina(CASA_X, f)[2] > 2.9]
ok(len(vis) >= 22, 'casa de cabeca para baixo na tela por %d quadros (%s a %s)' % (len(vis), vis[0] if vis else '-', vis[-1] if vis else '-'))
for nome, f, x in (('SAME HOUSE.', 76, TEXTO_X), ('NEW WORLD.', 178, TEXTO_X)):
    a, b = projeta((x, 5.2, 0), camera(f)), projeta((x, -5.2, 1.5), camera(f)); ok(60 < a[0] and b[0] < W-60, '%s de x=%d a %d, letra com %d px de altura' % (nome, a[0], b[0], a[1]-b[1]))
c0 = projeta((CASA_X-4, 0, 0), camera(400)); c1 = projeta((CASA_X+5, 0, 7), camera(400)); print('casa no quadro 400: y %d a %d' % (c1[1], c0[1])); cam = camera(400); P = np.array([projeta((*uv(*c), CERCA), cam)[:2] for _,_,_,ps in LETRAS for q in ps for c in q]); print('nome no quadro 400: x %d a %d, y %d a %d' % (P[:,0].min(), P[:,0].max(), P[:,1].min(), P[:,1].max()))
ok(P[:,0].min() > 50 and P[:,0].max() < W-50 and P[:,1].min() > 260, 'nome inteiro dentro da area segura'); print('camera final a %.0f m de altura' % camera(400)[2])
print('TUDO OK' if not erros else '%d ERRO(S)' % len(erros))
