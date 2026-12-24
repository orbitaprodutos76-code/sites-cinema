"""python animatico.py saida.jpg 24,64,100 [colunas]   ou   python animatico.py pasta/ 0-431:2
Formas cinza, sem acabamento: e o gabarito de camera e posicao. Pintor simples com PIL."""
import sys, os, numpy as np
from PIL import Image, ImageDraw
from movimento import *
E = .25; w, h = int(W*E), int(H*E)
def quads(f):
    Q = []; c = frente(f); add = lambda P, cor: Q.append((np.array(P, float), cor))
    novo = f >= 144
    if novo:
        for x in range(-24, 132, 4):
            for y in range(-60, 60, 8): add([(x,y,-.6),(x+4,y,-.6),(x+4,y+8,-.6),(x,y+8,-.6)], (96,150,70) if (x//4) % 2 else (110,168,80))
        for _,_,_,ps in LETRAS:
            for p in ps:
                m = [uv(*q) for q in p]
                for i in range(4):
                    a, b = m[i], m[(i+1)%4]; n = 4
                    for k in range(n):
                        A = [a[j]+(b[j]-a[j])*k/n for j in (0,1)]; B = [a[j]+(b[j]-a[j])*(k+1)/n for j in (0,1)]; s = 40 + 22*((i*7) % 3); za, zb = (-.6 + (CERCA + .6)*cresce(f, v[0]) for v in (A, B)); add([(*A,-.6),(*B,-.6),(*B,zb),(*A,za)], (s,s+38,s-10))
                b_ = floresce(f, LARG/2 - m[0][1]); add([(*q, -.6 + (CERCA + .6)*cresce(f, q[0]) + .02) for q in m], tuple(int(70 + (c_-70)*b_) for c_ in (250,246,238)))
        L = LARG/2 + VAO; xa, xb = PE - VAO, PE + ALT + VAO; g = LARG/2 - (LETRAS[1][2] + LETRAS[2][1])/2
        for a, b in (((xa,L),(xa,g+2.3)),((xa,g-2.3),(xa,-L)),((xb,L),(xb,-L)),((xa,L),(xb,L)),((xa,-L),(xb,-L))):
            for k in range(12):
                A = [a[j]+(b[j]-a[j])*k/12 for j in (0,1)]; B = [a[j]+(b[j]-a[j])*(k+1)/12 for j in (0,1)]; za, zb = (-.6 + (CERCA + .6)*cresce(f, v[0]) for v in (A, B)); add([(*A,-.6),(*B,-.6),(*B,zb),(*A,za)], (58,92,50))
        caixa(add, lambda x,y,z: (x,y,z-.6), (226,214,190))
        letreiro(add, 'NEW WORLD.', lambda i: texto_novo(f, i), lambda x,y,z: (x,y,z-.6), (70,170,60))
    if f < 172:
        S = np.arange(PG0, PG1, 1.5 if f > 70 else 3)
        for i, s in enumerate(S):
            a, b = pagina(s, f), pagina(min(s + (S[1]-S[0]), PG1), f)
            for y in (-17, 0): add([(a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+17,b[1]),(a[0],y+17,a[1])], (92,84,66) if (i//2) % 2 else (108,98,76))
        def T(x, y, z): a = pagina(CASA_X, f); d = x - CASA_X; return a[0]+d*cos(a[2])-z*sin(a[2]), y, a[1]+d*sin(a[2])+z*cos(a[2])
        caixa(add, T, (150,148,144))
        def T2(x, y, z): a = pagina(TEXTO_X, f); d = x - TEXTO_X; return a[0]+d*cos(a[2])-z*sin(a[2]), y, a[1]+d*sin(a[2])+z*cos(a[2])
        letreiro(add, 'SAME HOUSE.', lambda i: texto_velho(f, i), T2, (60,48,34))
    if f < 144:                                           # vizinhos: parados e de pe
        for x in range(5, 125, 8):
            for a, b in ((-65,-41),(-41,-17),(17,41),(41,65)): add([(x,a,0),(x+8,a,0),(x+8,b,0),(x,b,0)], (128,122,104) if (x//8) % 2 else (118,112,95))
    for lado in (-1, 1): caixa(add, lambda x,y,z,l=lado: (x+3, y*.8+36*l, z), (170,160,150) if f < 144 else (214,200,184)); [add([(px,17.6*lado+e,0),(px,17.6*lado+e+.3,0),(px,17.6*lado+e+.3,8),(px,17.6*lado+e,8)], (70,62,54)) for px, e in ((22,2*lado),(44,4*lado))]
    add([(-30,-60,0),(PG0,-60,0),(PG0,60,0),(-30,60,0)], (120,116,108)); return Q
def caixa(add, T, cor):
    x0,x1,y0,y1,z = CASA_X-4, CASA_X+5, -8, 8, 3.2; t = 7.0; xm = CASA_X+.5
    e = tuple(int(v*.72) for v in cor); r = tuple(int(v*.45) for v in cor)
    add([T(x0,y0,0),T(x0,y1,0),T(x0,y1,z),T(x0,y0,z)], cor); add([T(x1,y0,0),T(x1,y1,0),T(x1,y1,z),T(x1,y0,z)], cor)
    for y in (y0,y1): add([T(x0,y,0),T(x1,y,0),T(x1,y,z),T(x0,y,z)], e); add([T(x0,y,z),T(x1,y,z),T(xm,y,t),T(xm,y,t)], e)
    add([T(x0-.5,y0,z),T(x0-.5,y1,z),T(xm,y1,t),T(xm,y0,t)], r); add([T(x1,y0,z),T(x1,y1,z),T(xm,y1,t),T(xm,y0,t)], r)
    for y in (-5,-1,3): add([T(x0-.05,y,.8),T(x0-.05,y+2,.8),T(x0-.05,y+2,2.4),T(x0-.05,y,2.4)], (255,214,120)); add([T(x1+.05,y,.8),T(x1+.05,y+2,.8),T(x1+.05,y+2,2.4),T(x1+.05,y,2.4)], (255,214,120))
def letreiro(add, txt, k, T, cor):
    n = len(txt); p = 10.4/n
    for i, ch in enumerate(txt):
        if ch == ' ': continue
        a = k(i)*pi/2; y = 5.2 - i*p; hh = 1.5 if ch != '.' else .3; x = TEXTO_X; add([T(x,y,.02),T(x,y-p*.82,.02),T(x+hh*cos(a),y-p*.82,.02+hh*sin(a)),T(x+hh*cos(a),y,.02+hh*sin(a))], cor)
def pinta(f):
    cam = camera(f); fr, di, ci = base(cam); k = cam[6]/SENSOR*h; im = Image.new('RGB', (w, h), (150,158,170) if f < 144 else (246,196,128)); d = ImageDraw.Draw(im); L = []
    for P, cor in quads(f):
        q = P - np.array(cam[:3]); z = q @ fr
        if z.max() < .15: continue
        if z.min() < .15:                                  # corta no plano da camera
            R_ = []
            for i in range(len(q)):
                a, b, za, zb = q[i], q[(i+1) % len(q)], z[i], z[(i+1) % len(q)]
                if za >= .15: R_.append(a)
                if (za - .15)*(zb - .15) < 0: R_.append(a + (b-a)*(.15-za)/(zb-za))
            q = np.array(R_); z = q @ fr
        L.append((np.linalg.norm(q.mean(0)) + (900 if abs(P[:,2].max() + .6) < .01 else 0), [(w/2 + k*(p@di)/t, h/2 - k*(p@ci)/t) for p, t in zip(q, z)], cor))
    for _, p, cor in sorted(L, key=lambda v: -v[0]): d.polygon(p, fill=cor)
    d.text((5,5), '%d' % f, fill=(255,40,40)); return im
if __name__ == '__main__':
    s, r = sys.argv[1], sys.argv[2]
    F = [float(v) for v in r.split(',')] if ',' in r else list(range(int(r.split('-')[0]), int(r.split('-')[1].split(':')[0]) + 1, int(r.split(':')[1])))
    I = [pinta(f) for f in F]
    if s.endswith('/'):
        os.makedirs(s, exist_ok=True); [i.save('%s%04d.jpg' % (s, k)) for k, i in enumerate(I)]
    else:
        c = int(sys.argv[3]) if len(sys.argv) > 3 else 6; n = -(-len(I)//c); o = Image.new('RGB', (c*(w+4), n*(h+4)))
        [o.paste(i, ((k % c)*(w+4), (k//c)*(h+4))) for k, i in enumerate(I)]; o.save(s, quality=88)
