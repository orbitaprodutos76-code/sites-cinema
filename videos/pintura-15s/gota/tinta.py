"""A tinta escorrendo. Um mapa so diz a hora em que ela chega em cada ponto da casa: desce pesada, anda pouco para os lados, nao sobe, desvia de janela e porta, trava na beira de cada tabua.
Nada de circulo: o mapa e o caminho mais rapido com a gravidade puxando.   python tinta.py saida.jpg"""
import os, sys, numpy as np, cv2, movimento_gota as g
P = .01; Y0, Y1, S0, S1 = -8.44, 8.44, -2.0, 7.0; NY, NS = int(round((Y1-Y0)/P))+1, int(round((S1-S0)/P))+1
YS, SS = Y0+np.arange(NY)*P, S0+np.arange(NS)*P                          # linhas = s (para baixo), colunas = y
def campo(sem, sy, ss):
    """ruido liso, media 0 e desvio 1, com escala sy (de lado) e ss (na descida), em metros"""
    r = np.random.default_rng(sem).normal(size=(NS, NY)).astype(np.float32); r = cv2.GaussianBlur(r, (0, 0), sigmaX=sy/P, sigmaY=ss/P, borderType=cv2.BORDER_REFLECT); return (r-r.mean())/r.std()
def _obst():
    """onde a tinta nao passa: janelas e porta, com a guarnicao. O batente direito e livre (a fita esta nele)"""
    z = g.z_da_parede(SS)[:, None]; y = YS[None]; o = np.zeros((NS, NY), bool); par = (SS > g.S2)[:, None]
    for a, b in g.JAN: o |= par & (y > a-.17) & (y < b+.17) & (z > .82) & (z < 2.63)
    o |= par & (y > g.BATENTE[1]-.024-.007*np.sin(z*9+1)-.005*np.sin(z*31)) & (y < 2.87) & (z < 2.70); return o                  # sobra um dedo de fita azul a vista
def mapa(cache=None, relevo=None):
    """hora de chegada em cada ponto, em segundos"""
    if cache and os.path.exists(cache): return np.load(cache)
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra
    z = g.z_da_parede(SS)[:, None]; y = YS[None]; tel = (SS < g.S1)[:, None]; par = (SS > g.S2)[:, None]
    v = np.exp(.55*campo(1, .016, .30)+.48*campo(2, .045, .50)+.30*campo(3, .15, .9)); cx = 1.2+.10*np.clip((SS-1.5)/4, 0, 1); v = v*(1+1.3*np.exp(-((y-cx[:, None])/.42)**4)); v = np.where(par, np.exp(.34*campo(4, .014, .35)+.46*campo(5, .040, .6)+.28*campo(6, .13, .8))*(1+1.1*np.exp(-((y-1.32)/.22)**2)), v)
    # telha: cada carreira e um degrau, cada emenda e uma canaleta. Tabua: a tinta para um instante no labio e pula
    if relevo is not None: h = relevo - cv2.GaussianBlur(relevo, (0, 0), 6); v = v*np.where(tel, np.exp(-np.clip(h, -.012, .012)*55), 1)
    fase = ((z-.42) % .165)/.165; v = v*np.where(par & (z > .42) & (z < 2.86), 1-.72*np.exp(-((fase-.02)/.07)**2), 1); s_ = SS[:, None]; v = v*np.where((s_ > g.SB-.03) & (s_ < g.S2+.10), .55, 1)
    lat = v*np.where(tel, .43+.45*np.exp(-np.clip(SS, 0, 9)/.55)[:, None], .13); jamb = par & (y > g.BATENTE[0]) & (y < g.BATENTE[1]+.01) & (z < 2.72); lat = np.where(jamb, v*.42, lat); v = np.where(jamb, v*.72*np.exp(-np.clip(y-1.69, 0, 1)*16), v); up = v*.030; livre = ~_obst()
    idx = np.arange(NS*NY).reshape(NS, NY); L, C, D = [], [], []
    for ds, dy in ((1, 0), (1, 1), (1, -1), (0, 1), (0, -1), (-1, 0), (-1, 1), (-1, -1), (2, 1), (2, -1)):
        a = (slice(max(0, -ds), NS-max(0, ds)), slice(max(0, -dy), NY-max(0, dy))); b = (slice(max(0, ds), NS-max(0, -ds)), slice(max(0, dy), NY-max(0, -dy))); vd = v if ds >= 0 else up; c = .5*(np.hypot(ds/vd[a], dy/lat[a])+np.hypot(ds/vd[b], dy/lat[b]))*P; k = livre[a] & livre[b]; L.append(idx[a][k]); C.append(idx[b][k]); D.append(c[k])
    M = coo_matrix((np.concatenate(D).astype(np.float32), (np.concatenate(L), np.concatenate(C))), shape=(NS*NY,)*2).tocsr(); src = idx[int(round(-S0/P)), int(round((g.P0[1]-Y0)/P))]; T = dijkstra(M, indices=src).reshape(NS, NY)
    # o relogio: a ponta mais adiantada chega em cada altura na hora marcada em movimento_gota.ponta
    perto = np.abs(y-1.2) < .6; lid = np.where(perto, T, np.inf).min(1); k = (SS >= 0) & (SS <= 6.8) & np.isfinite(lid); lid = np.maximum.accumulate(lid[k])+np.arange(k.sum())*1e-6; tt = np.arange(g.TOQUE, 10.9, .005); hora = np.interp(SS[k], np.maximum.accumulate(g.ponta(tt))+np.arange(len(tt))*1e-7, tt); mx = np.nanmax(np.where(np.isfinite(T), T, np.nan)[SS > .3]); O = np.interp(T, np.r_[lid, max(mx, lid[-1]*1.6)], np.r_[hora, 13.6]); O[~np.isfinite(T)] = 99
    # perto da porta termina antes da sombra. O resto da casa espera a camera abrir: a tinta corre pela cumeeira para os dois lados e desce em cortina
    s_ = SS[:, None]; lad = np.maximum(np.abs(y-.9)-1.1, 0); lon = 14.95+.20*lad+np.minimum(s_+1.95, 1.95+g.S1)/6.2+np.maximum(s_-g.S1, 0)/2.7 + .10*campo(21, .05, .5)+.13*campo(22, .16, .9)+.05*campo(23, .02, .3); lon = lon+np.where(par, .05*np.exp(-((fase-.02)/.07)**2), 0); porta = (y > -.50) & (y < 2.9); O = np.where(porta & par, np.minimum(O, 11.95), np.minimum(np.where(O < 10.9, O, 99), lon))
    # porta, janelas e guarnicoes ganham cor quando o sol abre; o alto do telhado, idem
    o = _obst(); po = o & (y > 1.6) & (y < 3); O[po] = 12.; jn = o & ~po; A = np.where(jn, 0, np.minimum(O, 20)).astype(np.float32); w = cv2.blur((~o).astype(np.float32), (1, 181))+1e-6; O[jn] = np.maximum((cv2.blur(A*(~o), (1, 181))/w)[jn], np.where(np.broadcast_to(y, O.shape)[jn] > -.47, 12., 15.)); O = np.minimum(O, 40.).astype(np.float32); O = cv2.GaussianBlur(O, (0, 0), .8)*(~o)+O*o
    if cache: np.save(cache, O)
    return O
def distancia(T, t, passo=P, redondo=None, fora=None):
    """metros para dentro da tinta (positivo) ou ate ela (negativo). redondo: engorda a beira, para o pingo terminar em gota e nao em bico. fora: onde a tinta nao entra"""
    m = (T <= t).astype(np.uint8)
    if not m.any(): return np.full(T.shape, -9., np.float32)
    d = (cv2.distanceTransform(cv2.copyMakeBorder(m, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0 if m.all() else 1), cv2.DIST_L2, 5)[1:-1, 1:-1] if not m.all() else np.full(T.shape, 9/passo, np.float32)) - (cv2.distanceTransform(1-m, cv2.DIST_L2, 5) if not m.all() else 0); d = np.clip((d-.5*np.sign(d))*passo, -9, 9); d = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 1.1)
    if redondo is not None: d = d + redondo
    if fora is not None: d = np.where(fora, np.minimum(d, -.02), d)
    return d.astype(np.float32)
def redondo(ss, t): return (np.where(ss < SB_, .034, .017)*float(np.clip((t-g.TOQUE)/.5, .3, 1)))[:, None].astype(np.float32)
SB_ = g.SB
if __name__ == '__main__':
    import time; t0 = time.time(); T = mapa(); print('mapa %.1fs' % (time.time()-t0)); F = []
    for t in (3.2, 3.8, 4.5, 5.2, 5.8, 6.6, 7.4, 8.2, 9., 10., 10.9, 15.6, 16.3, 17.2):
        c = np.where((distancia(T, t, P, redondo(SS, t), _obst()) > 0)[..., None], np.array([32, 170, 235], np.uint8), np.uint8(120)); c[_obst()] = (90, 80, 70); c[int((g.S2-S0)/P)] = 0; c = c.astype(np.uint8); F.append(cv2.resize(c[:, ::-1][:, 420:1080] if t < 11 else c[:, ::-1], (330, 450) if t < 11 else (660, 352), interpolation=cv2.INTER_AREA))
    a = np.hstack(F[:6]); b = np.hstack(F[6:11]); c = np.hstack(F[11:]); w = max(a.shape[1], b.shape[1], c.shape[1]); pad = lambda i: cv2.copyMakeBorder(i, 0, 6, 0, w-i.shape[1], cv2.BORDER_CONSTANT); cv2.imwrite(sys.argv[1], np.vstack([pad(a), pad(b), pad(c)]))
