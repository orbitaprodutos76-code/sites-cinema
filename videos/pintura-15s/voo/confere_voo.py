"""python confere_voo.py [LARG]: tranco entre quadros vizinhos, salto de brilho e margem dos textos do fim"""
import sys, os, numpy as np; from PIL import Image
V = os.path.dirname(os.path.abspath(__file__)); L = int(sys.argv[1]) if len(sys.argv) > 1 else 360; D, B, A = [], [], None; T = None
for f in range(450):
    im = np.asarray(Image.open('%s/cache/fotos_%d/q%03d.png' % (V, L, f)).convert('RGB').resize((90, 160), Image.BOX), np.float32); D.append(0 if A is None else float(np.abs(im - A).mean())); B.append(float(im.mean())); A = im
D, B = np.array(D), np.array(B); n = 0
for f in range(3, 447):
    viz = np.r_[D[f-3:f], D[f+1:f+4]]
    if D[f] > 1.6*viz.max() + .4: n += 1; print('TRANCO q%d: %.1f contra %.1f' % (f, D[f], viz.max()))
b2 = np.abs(np.diff(B, 2)); print('trancos:', n, '| maior solavanco de brilho %.2f no q%d' % (b2.max(), b2.argmax() + 1)); print('mudanca:', [round(float(x), 1) for x in D[::15]])
