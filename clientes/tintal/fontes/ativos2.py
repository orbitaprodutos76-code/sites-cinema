"""Texturas da casa em alta, a partir da foto ampliada."""
import os

from casa import *

G = cv2.cvtColor(cv2.imread('casa_x2.png'), cv2.COLOR_BGR2RGB)
DESK, CEL = (2720, 1536), (1700, 960)
hd = cv2.resize(G, DESK, interpolation=cv2.INTER_AREA).astype(np.float32) / 255
# cor e luz da foto original, detalhe da ampliada
b = lambda q: cv2.GaussianBlur(q, (0, 0), 9)
hd = np.clip(hd - b(hd) + b(casa), 0, 1)
hd = np.clip(hd + .35 * (hd - cv2.GaussianBlur(hd, (0, 0), 1.1)), 0, 1)
u = (hd * 255).astype(np.uint8)
q = np.zeros((CH, CW), np.uint8)
for a, c, d, e in ((938, 1105, 999, 1134), (816, 1030, 865, 1082), (822, 1112, 856, 1134)):
    q[c:e, a:d] = 255
u = cv2.inpaint(u, q, 5, cv2.INPAINT_TELEA)
hd = u.astype(np.float32) / 255
Image.fromarray(u).save('casa_hd.png')


def sal(n, a, s, **k):
    Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).resize(s, Image.LANCZOS).save(n, method=6, **k)
    print(n, os.path.getsize(n) // 1024, 'KB')


L = hd.mean(2)
v = np.zeros((CH, CW), np.float32)
X = lambda q: int((q - 1425) / .735 + 1358)
Y = lambda q: int((q - 1262) / .735 + 1300)
for a, c, d, e in ((1015, 676, 1088, 788), (1330, 602, 1510, 762), (1760, 676, 1833, 788), (997, 980, 1181, 1140), (1670, 980, 1855, 1140)):
    v[Y(c):Y(e), X(a):X(d)] = 1
v = cv2.GaussianBlur(v * np.clip((.62 - L) / .12, 0, 1), (0, 0), 1)
A = np.maximum(MATE, SEBE)
A[1300:, 2412:] = 0
m = np.dstack([par, A, v])
P = np.array(Image.open('abre/partes.webp').convert('RGB').resize(DESK, Image.LANCZOS)).astype(np.float32) / 255
for d, s, q in (('abre/', DESK, 80), ('abre/leve/', CEL, 80)):
    sal(d + 'casa.webp', hd, s, quality=q)
    sal(d + 'masc.webp', m, s, quality=90)
    sal(d + 'partes.webp', P, s, quality=80)
o = Image.new('RGB', (1840, 620))
o.paste(Image.open('casa.jpg').convert('RGB').crop((1100, 560, 2010, 1170)), (0, 0))
o.paste(Image.open('casa_hd.png').crop((1100, 560, 2010, 1170)), (925, 0))
o.save('c.png')
