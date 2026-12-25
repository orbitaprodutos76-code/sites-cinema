"""Confere os 450 quadros prontos: python confere_grua.py [360]
1) margem: onde caem, na tela, os pixels das letras de verdade (nao so a conta)   2) tranco: quadro que muda muito mais que os vizinhos"""
import sys; from adapta_grua import *; from PIL import Image
larg = int(sys.argv[1]) if len(sys.argv) > 1 else 360; alt = larg*16//9; pasta = os.path.join(CACHE, 'fotos_%d' % larg); ruim = []
for q, fs in (('A', range(62, 212)), ('B', range(272, 335))):
    menor = (9, None)
    for f in fs:
        a = os.path.join(CACHE, 'g%s_%03d_%d_p00.exr' % (q, f, larg))
        if not os.path.exists(a): print('falta', q, f); continue
        d = pos.le(a); m = next(v for k, v in d.items() if 'Index' in k); m = np.rint(m.reshape(m.shape[:2] + (-1,))[..., 0]) == 7
        if m.sum() < 25: continue
        x = np.nonzero(m.sum(0) > 1)[0]; y = np.nonzero(m.sum(1) > 1)[0]
        if not len(x) or not len(y): continue
        lado = min(x[0], larg - 1 - x[-1])/larg; cima = min(y[0], alt - 1 - y[-1])/alt; menor = min(menor, (lado, f))
        if lado < .08 or cima < .03: ruim.append((q, f, round(lado, 3), round(cima, 3)))
    print(q, 'menor margem lateral %.1f%% no quadro %s' % (menor[0]*100, menor[1]))
print('fora da margem de 8%:', ruim or 'nenhum'); A = None; D = []; B = []
for f in range(450): im = np.asarray(Image.open(os.path.join(pasta, 'q%03d.png' % f)).convert('RGB').resize((90, 160), Image.BOX), np.float32); D.append(0 if A is None else float(np.abs(im - A).mean())); B.append(float(im.mean())); A = im
D, B = np.array(D), np.array(B)
for f in range(3, 447):
    viz = np.r_[D[f-3:f], D[f+1:f+4]]
    if D[f] > 1.8*viz.max() + .35: print('TRANCO no quadro %d: %.2f contra %.2f dos vizinhos' % (f, D[f], viz.max()))
b2 = np.abs(np.diff(B, 2)); print('maior solavanco de brilho: %.2f no quadro %d' % (b2.max(), b2.argmax() + 1)); print('mudanca por quadro:', {f: round(float(D[f]), 2) for f in range(15, 450, 15)})
