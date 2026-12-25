"""Desenha as duas sombras (menino de costas para o batente, mae medindo com a mao) e as marcas a lapis.
Metros no plano da parede: x para a direita, y altura a partir do piso. python silhuetas.py -> sombras.json, marcas.png, confere.jpg"""
import numpy as np, cv2, json
PX = 1000; X0, X1, Y0, Y1 = -.45, .75, .45, 2.05; W, H = int((X1-X0)*PX), int((Y1-Y0)*PX)
def curva(P, n=14, fecha=True):
    P = np.asarray(P, float); m = len(P); o = []
    for i in range(m if fecha else m-1):
        g = lambda k: P[k % m] if fecha else P[min(max(k, 0), m-1)]
        a, b, c, d = g(i-1), g(i), g(i+1), g(i+2); t = np.linspace(0, 1, n, endpoint=False)[:, None]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    return np.concatenate(o)
def pinta(M, P, curvo=True): q = curva(P) if curvo else np.asarray(P, float); cv2.fillPoly(M, [np.round(np.c_[(q[:, 0]-X0)*PX, (Y1-q[:, 1])*PX]*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
def membro(M, P, R):
    """braco: circulos de raio que muda, encostados"""
    q = curva(P, 60, False); r = np.interp(np.linspace(0, 1, len(q)), np.linspace(0, 1, len(R)), R)
    for (x, y), k in zip(q, r): cv2.circle(M, (int((x-X0)*PX*16), int((Y1-y)*PX*16)), int(k*PX*16), 255, -1, cv2.LINE_AA, 4)
def junta(M, k): G = cv2.GaussianBlur(M, (0, 0), k); return np.where(G > 127, 255, 0).astype(np.uint8)          # arredonda so os cantos de dentro das unioes
def gira(P, c, g): a = np.radians(g); P = np.asarray(P, float)-c; return np.c_[P[:, 0]*np.cos(a)-P[:, 1]*np.sin(a), P[:, 0]*np.sin(a)+P[:, 1]*np.cos(a)]+c
# ---------- menino, 7 anos, 1,22 m, de perfil olhando para a direita, costas no batente
B0 = -.150
cranio = [(9.0+9.0*np.cos(np.radians(a)), 112.4+9.5*np.sin(np.radians(a))) for a in (212, 196, 180, 164, 148, 132, 116, 100, 84, 68, 52, 37)]
cab = np.array([(3.9, 96), (3.7, 100), (2.9, 103.6)]+cranio+[(17.35, 116.0), (17.95, 114.3), (17.9, 112.9), (17.6, 111.9), (17.5, 111.0), (18.3, 109.7), (19.75, 108.3), (19.6, 107.45), (18.1, 107.05), (18.35, 106.2), (18.6, 105.6), (17.85, 105.05), (18.25, 104.3), (17.5, 103.4), (17.75, 102.4), (17.0, 101.2), (14.6, 100.7), (12.2, 99.9), (11.2, 98.), (11.1, 95)])
cab = gira(cab, np.array([7., 98.]), 2.)*[.01, .01]+[B0, 0]
cor = np.array([(4.6, 99.5), (3.3, 96.6), (.9, 93.2), (-.2, 87), (.0, 80), (1.2, 73), (1.8, 68), (1.0, 62), (.2, 55), (.2, 47), (17.2, 47), (17.0, 55), (16.4, 62), (16.2, 68), (16.9, 74), (17.3, 80), (16.9, 86), (15.0, 91), (12.4, 94.4), (10.9, 97)])*[.01, .01]+[B0, 0]
men = np.zeros((H, W), np.uint8); pinta(men, cab); pinta(men, cor)
pinta(men, np.array([(1.6, 115.2), (.4, 117.0), (-.5, 119.2), (1.2, 118.9), (2.6, 120.2), (4.4, 119.6), (5., 116.5)])*.01+[B0, 0])      # redemoinho
membro(men, [(B0+.080, .905), (B0+.092, .80), (B0+.118, .69), (B0+.150, .60)], [.036, .034, .028, .024]); men = junta(men, 2.2)
# ---------- mae, 1,66 m, de perfil olhando para a esquerda, cabeca inclinada para o menino, coque
M0 = .405
cm = np.array([(4.4, -27), (3.7, -23.5), (2.3, -18.5), (.7, -13.5), (.0, -9), (.8, -5), (3.1, -2), (6.9, -.3), (11, 0), (14.6, -1.5), (17.0, -4.4), (17.8, -7.4), (17.65, -9.5), (18.0, -10.8), (19.95, -13.35), (19.85, -14.15), (18.3, -14.75), (18.65, -15.9), (18.5, -16.6), (17.95, -16.95), (18.35, -17.7), (17.55, -18.7), (17.8, -20.0), (16.7, -21.4), (13.6, -21.9), (11.4, -22.4), (10.3, -25), (10.2, -28.5)])
coq = np.array([(-2.9+4.7*np.cos(a), -4.6+4.3*np.sin(a)) for a in np.linspace(0, 2*np.pi, 12, endpoint=False)]); fios = [[(2., -17.5), (.3, -20.6), (3.4, -20.)], [(-6.4, -2.9), (-8.2, -2.0), (-5.6, -1.2)]]
le = lambda P: (lambda q: np.c_[M0-q[:, 0]*.01, 1.665+q[:, 1]*.01])(gira(np.asarray(P, float), np.array([7.2, -27.]), -17.))
mae = np.zeros((H, W), np.uint8); pinta(mae, le(cm)); pinta(mae, le(coq)); [pinta(mae, le(f), False) for f in fios]
pinta(mae, [(.300, 1.425), (.268, 1.385), (.238, 1.335), (.212, 1.275), (.204, 1.215), (.222, 1.155), (.246, 1.09), (.252, 1.02), (.232, .94), (.205, .85), (.198, .74), (.205, .60), (.205, .46), (.560, .46), (.560, .62), (.565, .76), (.540, .88), (.488, .98), (.470, 1.07), (.482, 1.17), (.492, 1.27), (.470, 1.35), (.425, 1.402), (.372, 1.435)])
membro(mae, [(.375, 1.335), (.330, 1.235), (.272, 1.150)], [.050, .046, .040]); membro(mae, [(.272, 1.150), (.180, 1.190), (.070, 1.240)], [.040, .037, .0235])
pinta(mae, [(.085, 1.263), (.045, 1.268), (.000, 1.263), (-.050, 1.255), (-.098, 1.248), (-.128, 1.243), (-.140, 1.237), (-.136, 1.231), (-.110, 1.230), (-.060, 1.230), (-.010, 1.227), (.030, 1.219), (.052, 1.206), (.070, 1.206), (.086, 1.220)]); mae = junta(mae, 2.6)
# ---------- contornos
def contorno(M):
    C, _ = cv2.findContours(M, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); C = max(C, key=len)[:, 0].astype(float); k = np.exp(-.5*(np.arange(-6, 7)/2.2)**2); k /= k.sum(); C = np.stack([np.convolve(np.r_[C[-6:, i], C[:, i], C[:6, i]], k, 'valid') for i in (0, 1)], 1)[::3]; return [[round(X0+x/PX, 5), round(Y1-y/PX, 5)] for x, y in C]
json.dump(dict(menino=contorno(men), mae=contorno(mae)), open('sombras.json', 'w'))
# ---------- marcas a lapis: 80 x 620 mm, y de 0,80 a 1,42 m, 6 pontos por mm
K = 6; TW, TH = 80*K, 620*K; T = np.zeros((TH, TW), np.float32); rg = np.random.default_rng(5)
DIG = {3: [[(0, 9), (3, 10), (5.4, 8.2), (4, 5.8), (2, 5.3), (4.6, 4.7), (5.8, 2.4), (3.6, 0), (0, 1)]], 4: [[(3.8, 10), (.2, 3.6), (6.4, 3.8)], [(4.8, 6.4), (4.5, -.3)]], 5: [[(5.6, 9.8), (1.2, 9.7), (.8, 5.7), (3.6, 6.1), (5.6, 3.6), (3.6, .1), (.1, .8)]], 6: [[(5., 10), (1.6, 6.8), (.4, 2.6), (2.8, 0), (5.4, 2.2), (3.4, 4.6), (.8, 3.2)]], 7: [[(.2, 9.6), (6.2, 9.9), (3.6, 4.6), (2.4, -.2)]]}
def traco(P, esp, forca):
    q = curva(P, 40, False); n = len(q); q = q+np.stack([np.convolve(rg.normal(0, 1, n+30), np.ones(31)/31, 'valid')*.9 for _ in (0, 1)], 1); f = np.clip(forca+np.convolve(rg.normal(0, 1, n+12), np.ones(13)/13, 'valid')*.5, .25, 1)
    for (a, b, c) in zip(q, q[1:], f): L = np.zeros((1, 1)); cv2.line(T, tuple(int(v*16) for v in a), tuple(int(v*16) for v in b), float(c), esp, cv2.LINE_AA, 4)
for idade, z in {3: .95, 4: 1.02, 5: 1.09, 6: 1.15, 7: 1.22}.items():
    y = (1.42-z)*1000*K; inc = rg.uniform(-5, 5); fo = .62+.09*(idade-3); traco([(9*K, y+inc), (26*K, y+rg.uniform(-2, 2)), (46*K, y-inc)], 10, fo); s = 2.35*K; [traco([((53+rg.uniform(-1, 1))*K+px*s, y+4.5*s-py*s) for px, py in t], 10, fo) for t in DIG[idade]]
g = cv2.resize(rg.random((TH//3, TW//3)).astype(np.float32), (TW, TH)); T = np.clip(T, 0, 1)*np.clip(.55+.9*g, 0, 1); cv2.imwrite('marcas.png', (cv2.GaussianBlur(T, (0, 0), .8)*255).astype(np.uint8))
# ---------- conferencia
V = np.full((H, W, 3), (40, 175, 240), np.float32); c = lambda x: int((x-X0)*PX); l = lambda y: int((Y1-y)*PX); V[:, c(-.28):c(-.16)] = (232, 242, 247); V[:, :c(-.30)] = (87, 78, 31); m = cv2.resize(T, (80, 620), interpolation=cv2.INTER_AREA); f = V[l(1.42):l(1.42)+620, c(-.26):c(-.26)+80]; f[:] = (165, 195, 210); f *= (1-.8*m[..., None])
s = np.maximum(cv2.GaussianBlur(men, (0, 0), 4), cv2.GaussianBlur(mae, (0, 0), 5)).astype(np.float32)/255; V *= (1-s*.62)[..., None]; V = V[l(2.02):l(.60), c(-.37):c(.43)]; cv2.imwrite('confere.jpg', V.clip(0, 255).astype(np.uint8), [1, 90]); print(V.shape, len(contorno(men)), len(contorno(mae)))
