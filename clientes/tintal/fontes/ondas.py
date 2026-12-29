"""Faixa de tinta molhada que passa entre as cenas, uma por cor."""
import os

from lib import *

W, H, E = 2600, 560, 1
x = np.arange(W, dtype=np.float32)
cima = 120 + 34 * np.sin(x / W * 2 * np.pi * 1.5 + .6) + 20 * np.sin(x / W * 2 * np.pi * 3.2 + 2) + 9 * np.sin(x / W * 2 * np.pi * 7 + 1)
baixo = 318 + 12 * np.sin(x / W * 2 * np.pi * 2.2 + 1) + 7 * np.sin(x / W * 2 * np.pi * 5)
Y = np.arange(H)[:, None]
m = ((Y > cima[None]) & (Y < baixo[None])).astype(np.uint8) * 255
r = np.random.default_rng(21)
u = []
for _ in range(700):
    a, w = int(r.integers(30, W - 30)), int(r.integers(15, 30))
    if any(abs(a - b) < w + c + 30 for b, c in u):
        continue
    u.append((a, w))
    l = int(r.random() ** 1.5 * 150 + 22)
    y = int(baixo[a]) - 16
    cv2.fillPoly(m, [np.array([(a - w * 1.4, y), (a + w * 1.4, y), (a + w * .74, y + 22 + l * .3), (a + w * .56, y + l), (a - w * .56, y + l), (a - w * .74, y + 22 + l * .3)], np.int32)], 255)
    cv2.ellipse(m, (a, y + l), (int(w * .74), int(w * 1.02)), 0, 0, 360, 255, -1)
    if len(u) > 21:
        break
a = junta(m / 255., 10, .47)
ap = np.pad(a, ((60, 60), (120, 120)), mode='edge')
for i, c in enumerate(('#1a3bd0', '#1c5a47', '#b9563a', '#dfa32a')):
    g, al = tinta(ap, c, 58, 1.1, 5, .16)
    g, al = np.clip(g[60:-60, 120:-120] * 1.05, 0, 1), al[60:-60, 120:-120]
    s = np.maximum(sombra(al, 12, 20, 16, .30), sombra(al, 4, 6, 5, .22)) * (1 - al)
    s[:int(cima.min())] = 0
    s = s * np.clip((Y - 250) / 60, 0, 1)
    A = al + s
    rgb = (g * al[..., None] + np.array([.10, .09, .07]) * s[..., None]) / np.maximum(A, 1e-4)[..., None]
    n = f'abre/leve/w{i}.webp'
    Image.fromarray((np.clip(np.dstack([rgb, A]), 0, 1) * 255).astype(np.uint8)).save(n, quality=80, method=6)
    print(n, os.path.getsize(n) // 1024, 'KB')
b = Image.new('RGB', (W, H), '#f7f4ea')
o = Image.open('abre/leve/w0.webp')
b.paste(o, (0, 0), o)
b.resize((1600, 345)).save('c.png')
