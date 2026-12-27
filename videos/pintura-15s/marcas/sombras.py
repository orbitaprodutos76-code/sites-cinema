"""Sombra do menino e da mae com pose. Desenho de base: ../sombra/silhuetas.py (ramo dos videos). Devolve contorno em metros no plano da parede."""
import numpy as np, cv2
PX = 420; X0, X1, Y0, Y1 = -.75, 2.4, -.10, 2.10; W, H = int((X1-X0)*PX), int((Y1-Y0)*PX)
def curva(P, n=10, fecha=True):
    P = np.asarray(P, float); m = len(P); o = []
    for i in range(m if fecha else m-1):
        g = lambda k: P[k % m] if fecha else P[min(max(k, 0), m-1)]
        a, b, c, d = g(i-1), g(i), g(i+1), g(i+2); t = np.linspace(0, 1, n, endpoint=False)[:, None]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    return np.concatenate(o)
def tela(q): return np.round(np.c_[(q[:, 0]-X0)*PX, (Y1-q[:, 1])*PX]*16).astype(np.int32)
def pinta(M, P, F, curvo=True): cv2.fillPoly(M, [tela(F(curva(P) if curvo else np.asarray(P, float)))], 255, cv2.LINE_AA, 4)
def membro(M, P, R, F):
    q = curva(P, 40, False); r = np.interp(np.linspace(0, 1, len(q)), np.linspace(0, 1, len(R)), R)
    for (x, y), k in zip(tela(F(q)), r): cv2.circle(M, (int(x), int(y)), int(k*PX*16), 255, -1, cv2.LINE_AA, 4)
def gira(P, c, g): a = np.radians(g); P = np.asarray(P, float)-c; return np.c_[P[:, 0]*np.cos(a)-P[:, 1]*np.sin(a), P[:, 0]*np.sin(a)+P[:, 1]*np.cos(a)]+c
mix = lambda a, b, k: tuple(np.array(a)*(1-k)+np.array(b)*k)
B0 = -.150
_cr = [(9.0+9.0*np.cos(np.radians(a)), 112.4+9.5*np.sin(np.radians(a))) for a in (212, 196, 180, 164, 148, 132, 116, 100, 84, 68, 52, 37)]
CAB = np.array([(3.9, 96), (3.7, 100), (2.9, 103.6)]+_cr+[(17.35, 116.0), (17.95, 114.3), (17.9, 112.9), (17.6, 111.9), (17.5, 111.0), (18.3, 109.7), (19.75, 108.3), (19.6, 107.45), (18.1, 107.05), (18.35, 106.2), (18.6, 105.6), (17.85, 105.05), (18.25, 104.3), (17.5, 103.4), (17.75, 102.4), (17.0, 101.2), (14.6, 100.7), (12.2, 99.9), (11.2, 98.), (11.1, 95)])
CORPO = np.array([(4.6, 99.5), (3.3, 96.6), (.9, 93.2), (-.2, 87), (.0, 80), (1.2, 73), (1.8, 68), (1.0, 62), (.2, 55), (.2, 30), (1.2, 4), (.6, 0), (19.5, 0), (18.6, 3.5), (13.5, 6), (15.5, 30), (17.0, 55), (16.4, 62), (16.2, 68), (16.9, 74), (17.3, 80), (16.9, 86), (15.0, 91), (12.4, 94.4), (10.9, 97)])
MECHA = np.array([(1.6, 115.2), (.4, 117.0), (-.5, 119.2), (1.2, 118.9), (2.6, 120.2), (4.4, 119.6), (5., 116.5)])
def menino(dx=0, vira=1., s=1., cab=0., ponta=0., braco=0., pulo=0.):
    M = np.zeros((H, W), np.uint8); cx = B0+.088; k = np.sign(vira)*max(abs(vira), .45) if vira else .45
    F = lambda q: np.c_[(cx+(q[:, 0]-cx)*k-B0)*s+B0+dx, q[:, 1]*s+ponta+pulo]; ce = lambda P: gira(gira(P, np.array([7., 98.]), 2.), np.array([7., 98.]), cab)*.01+[B0, 0]
    pinta(M, ce(CAB), F); pinta(M, ce(MECHA), F); pinta(M, CORPO*.01+[B0, 0], F)
    b = np.clip(braco, 0, 1.15); om = (B0+.085, .905)
    for j, (cb, mb, ca, ma) in enumerate([((.118, .74), (.155, .60), (.215, 1.03), (.262, 1.235)), ((.10, .75), (.12, .61), (.150, 1.06), (.185, 1.30))]):
        c = mix(cb, ca, b); m = mix(mb, ma, b); membro(M, [om, (B0+c[0], c[1]), (B0+m[0], m[1])], [.036, .030, .024], F); q = F(np.array([[B0+m[0], m[1]]]))[0]; cv2.circle(M, (int((q[0]-X0)*PX), int((Y1-q[1])*PX)), int(.028*s*PX), 255, -1, cv2.LINE_AA)
    return M
M0 = .405
CM = np.array([(4.4, -27), (3.7, -23.5), (2.3, -18.5), (.7, -13.5), (.0, -9), (.8, -5), (3.1, -2), (6.9, -.3), (11, 0), (14.6, -1.5), (17.0, -4.4), (17.8, -7.4), (17.65, -9.5), (18.0, -10.8), (19.95, -13.35), (19.85, -14.15), (18.3, -14.75), (18.65, -15.9), (18.5, -16.6), (17.95, -16.95), (18.35, -17.7), (17.55, -18.7), (17.8, -20.0), (16.7, -21.4), (13.6, -21.9), (11.4, -22.4), (10.3, -25), (10.2, -28.5)])
COQ = np.array([(-2.9+4.7*np.cos(a), -4.6+4.3*np.sin(a)) for a in np.linspace(0, 2*np.pi, 12, endpoint=False)])
CORPOM = [(.300, 1.425), (.268, 1.385), (.238, 1.335), (.212, 1.275), (.204, 1.215), (.222, 1.155), (.246, 1.09), (.252, 1.02), (.232, .94), (.205, .85), (.198, .74), (.200, .45), (.21, -.4), (.56, -.4), (.560, .62), (.565, .76), (.540, .88), (.488, .98), (.470, 1.07), (.482, 1.17), (.492, 1.27), (.470, 1.35), (.425, 1.402), (.372, 1.435)]
MAO = [(.085, 1.263), (.045, 1.268), (.000, 1.263), (-.050, 1.255), (-.098, 1.248), (-.128, 1.243), (-.140, 1.237), (-.136, 1.231), (-.110, 1.230), (-.060, 1.230), (-.010, 1.227), (.030, 1.219), (.052, 1.206), (.070, 1.206), (.086, 1.220)]
def mae(dx=0, dy=0, solta=0, afaga=0):
    M = np.zeros((H, W), np.uint8); F = lambda q: np.c_[q[:, 0]+dx, q[:, 1]+dy]; a = float(np.clip(afaga, 0, 1.1))
    le = lambda P: (lambda q: np.c_[M0-q[:, 0]*.01, 1.665+q[:, 1]*.01])(gira(np.asarray(P, float), np.array([7.2, -27.]), -17.-7*a)); pinta(M, le(CM), F); pinta(M, le(COQ), F); pinta(M, CORPOM, F)
    b = float(np.clip(solta, 0, 1)); cot = np.array([.272, 1.150+.03*a])*(1-b)+np.array([.300, 1.09])*b; ma = (np.array([.070, 1.240])+np.array([.07, .045])*a)*(1-b)+np.array([.215, .905])*b; meio = (cot+ma)/2+np.array([-.005, 0.])*(1-b)
    membro(M, [(.375, 1.335), (.330, 1.235), tuple(cot)], [.050, .046, .040], F); membro(M, [tuple(cot), tuple(meio), tuple(ma)], [.040, .037, .0235], F)
    pinta(M, gira(np.array(MAO), np.array([.075, 1.235]), 24*a+66*b)+ma-np.array([.070, 1.240]), F)
    if a < .05 and b < .05: pinta(M, [(-.118, 1.236), (-.120, 1.245), (-.196, 1.224), (-.200, 1.219), (-.194, 1.216)], F, False)          # lapis
    return M
def contorno(M, passo=2):
    M = np.where(cv2.GaussianBlur(M, (0, 0), 1.3) > 127, 255, 0).astype(np.uint8); C, _ = cv2.findContours(M, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not C: return None
    C = max(C, key=len)[:, 0].astype(float)
    if len(C) < 30: return None
    k = np.exp(-.5*(np.arange(-5, 6)/1.7)**2); k /= k.sum(); C = np.stack([np.convolve(np.r_[C[-5:, i], C[:, i], C[:5, i]], k, 'valid') for i in (0, 1)], 1)[::passo]; return np.c_[X0+C[:, 0]/PX, Y1-C[:, 1]/PX]
if __name__ == '__main__':
    import movimento_marcas as m; F = []
    for t in (.3, 1.13, 1.83, 2.3, 9.2, 9.65, 10.1, 10.6, 11.1, 11.4):
        g = m.gente(t); A = menino(**g['men']); B = mae(**g['mae']); F.append(cv2.copyMakeBorder(cv2.resize(255-np.maximum(A, (B*.7).astype(np.uint8)), None, fx=.42, fy=.42), 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=0)[:, :380])
    import sys; cv2.imwrite(sys.argv[1], np.vstack([np.hstack(F[:5]), np.hstack(F[5:])]))
