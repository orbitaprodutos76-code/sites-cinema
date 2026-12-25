"""Acha camada cortada pela propria janela: coisa visivel encostada na beira que nao e a beira do quadro.
python bordas.py LARG [limite]"""
import sys, glob, re; from adapta import *
larg = int(sys.argv[1]); lim = float(sys.argv[2]) if len(sys.argv) > 2 else .10; ruim = {}
for j in sorted(glob.glob(os.path.join(CACHE, '*_q*_%d.json' % larg))):
    n = os.path.basename(j)[:-5]; tipo, f = re.match(r'(.+)_q(\d+)_', n).groups(); x0, x1, y0, y1 = json.load(open(j)); p = os.path.join(CACHE, n + '_p00.exr')
    if x1 - x0 < 16 or not os.path.exists(p): continue
    a = pos.le(p); k = next(k for k in a if k.endswith('Combined')); A = a[k][..., 3]; H_ = A.shape[0]
    for lado, faixa, fora in (('esq', A[:, :3], x0 <= 0), ('dir', A[:, -3:], x1 >= m15.W), ('cima', A[:3], y0 <= 0), ('baixo', A[-3:], y1 >= m15.H)):
        v = float((faixa > .25).mean())
        if not fora and v > lim: ruim.setdefault((tipo, lado), []).append((int(f), round(v, 2)))
for k, v in ruim.items(): print(k, len(v), 'quadros', v[0][0], 'a', v[-1][0], 'pior', max(v, key=lambda q: q[1]))
print('BORDAS', 'tudo inteiro' if not ruim else 'ha camada cortada')
