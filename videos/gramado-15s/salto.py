"""Mede salto entre quadros vizinhos na previa pronta. Grao fora da conta (media 6x6). python salto.py LARG
Mostra os saltos fora das trocas de cena e quanto o trecho final se mexe."""
import sys; from adapta import *; import cv2
larg = int(sys.argv[1]); D = os.path.join(CACHE, 'filme_%d' % larg); k = max(1, 6*larg//540); ant = None; d, l = [], []
for f in range(m15.N):
    a = cv2.imread(os.path.join(D, 'q%04d.jpg' % f)).astype(np.float32); a = cv2.resize(a, (a.shape[1]//k, a.shape[0]//k), interpolation=cv2.INTER_AREA); l.append(a.mean()); d.append(0 if ant is None else np.abs(a - ant).mean()); ant = a
d, l = np.array(d), np.array(l); med = np.array([np.median(np.r_[d[max(1, i-6):i], d[i+1:i+7]]) for i in range(len(d))]); r = d/(med + .15)
print('trocas', [(i, round(float(d[i]), 1)) for i in range(1, m15.N) if d[i] > 12]); print('suspeitos', [(i, round(float(d[i]), 2), round(float(r[i]), 1)) for i in range(1, m15.N) if r[i] > 1.8 and d[i] <= 12 and d[i] > .3])
dl = np.abs(np.diff(l, 2)); print('pisca de luz (2a diferenca) maior', sorted([(round(float(v), 2), i + 1) for i, v in enumerate(dl)], reverse=True)[:8]); print('parado do 390 ao 449: maior', round(float(d[391:].max()), 2), 'media', round(float(d[391:].mean()), 2))
