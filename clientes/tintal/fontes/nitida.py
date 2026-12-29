"""Aumenta a foto da casa 4x (Real-ESRGAN na CPU, em blocos) e guarda em 5440x3072."""
import sys
import time

import cv2
import ncnn
import numpy as np

M = '../up/rw/realesrgan_ncnn_py/models/realesrgan-x4plus'
src = cv2.cvtColor(cv2.imread('casa.jpg'), cv2.COLOR_BGR2RGB)
H, W = src.shape[:2]
esc = 0.5
im = cv2.resize(src, None, fx=esc, fy=esc, interpolation=cv2.INTER_AREA)
h, w = im.shape[:2]
fundo = cv2.resize(src, (w * 4, h * 4), interpolation=cv2.INTER_CUBIC).astype(np.float32)
x0, x1, y0, y1 = [int(v * esc) for v in (270, 2450, 20, 1420)]
net = ncnn.Net()
net.opt.num_threads = 4
net.load_param(M + '.param')
net.load_model(M + '.bin')
T, P = 176, 16
t0 = time.time()
blocos = [(x, y) for y in range(y0, y1, T) for x in range(x0, x1, T)]
if len(sys.argv) > 1:
    blocos = blocos[:int(sys.argv[1])]
for i, (x, y) in enumerate(blocos):
    a, b, c, d = max(0, x - P), min(w, x + T + P), max(0, y - P), min(h, y + T + P)
    t = im[c:d, a:b].astype(np.float32) / 255
    ex = net.create_extractor()
    arr = np.ascontiguousarray(t.transpose(2, 0, 1))
    mat = ncnn.Mat(arr).clone()
    ex.input('data', mat)
    _, o = ex.extract('output')
    o = np.array(o).transpose(1, 2, 0) * 255
    ex_, ey_ = min(w, x + T, x1), min(h, y + T, y1)
    fundo[y * 4:ey_ * 4, x * 4:ex_ * 4] = o[(y - c) * 4:(ey_ - c) * 4, (x - a) * 4:(ex_ - a) * 4]
    print(i + 1, len(blocos), round(time.time() - t0, 1), flush=True)
cv2.imwrite('casa_x2.png', cv2.cvtColor(np.clip(fundo, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
