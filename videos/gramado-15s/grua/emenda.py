"""Procura emenda: compara a mudanca entre quadros vizinhos em cada junta de bloco com a dos quadros em volta. python emenda.py video.mp4 pasta_dos_blocos primeiro"""
import sys, os, cv2, numpy as np
v = cv2.VideoCapture(sys.argv[1]); k0 = int(sys.argv[3]); ini = sorted(int(f.split('_')[1]) for f in os.listdir(sys.argv[2]) if f.endswith('.mp4')); D, B, R, A = [], [], [], None
while True:
    ok, im = v.read()
    if not ok: break
    im = im.astype(np.float32); p = cv2.resize(im, (108, 192), interpolation=cv2.INTER_AREA); D.append(0 if A is None else float(np.abs(p - A).mean())); B.append(im.mean((0, 1))); R.append(float((im - cv2.GaussianBlur(im, (0, 0), 1.2)).std())); A = p
D, B, R = np.array(D), np.array(B), np.array(R); mau = 0
for a in ini:
    i = a - k0
    if i < 3 or i > len(D) - 4: continue
    viz = np.r_[D[i-3:i], D[i+1:i+4]]; cor = np.abs(B[i] - B[i-1]).max(); cv_ = max(np.abs(np.diff(B[i-4:i], axis=0)).max(), np.abs(np.diff(B[i:i+4], axis=0)).max()); gr = abs(R[i]/R[i-1] - 1); gv = max(np.abs(R[i-3:i]/R[i-4:i-1] - 1).max() if i > 3 else 0, np.abs(R[i+1:i+4]/R[i:i+3] - 1).max())
    if D[i] > 1.6*viz.max() + .3 or cor > 2*cv_ + .4 or gr > 2*gv + .04: mau += 1; print('EMENDA VISIVEL no quadro %d: mudanca %.2f (vizinhos %.2f), cor %.2f (%.2f), grao %.3f (%.3f)' % (a, D[i], viz.max(), cor, cv_, gr, gv))
print('%d quadros, %d juntas conferidas, %s' % (len(D), len(ini) - 1, 'NENHUMA EMENDA VISIVEL' if not mau else '%d para olhar' % mau))
