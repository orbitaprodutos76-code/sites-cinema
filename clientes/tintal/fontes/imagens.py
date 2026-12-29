"""Converte as capturas novas em webp."""
import os
import sys

from PIL import Image


def s(a, b, q=80):
    if os.path.exists(a):
        Image.open(a).convert('RGB').save(b, quality=q, method=6)


for i in range(4):
    for t in 'md':
        s(f'g2/{t}{i}.png', f'abre/leve/{t}{i}.webp')
        s(f'g/c{t}{i}.png', f'abre/leve/c{t}{i}.webp')
for n in ('partes', 'dentro', 'antes', 'estimate'):
    for t in 'md':
        s(f'g/e{n}{t}.png', f'abre/leve/e{n}{t}.webp')
s('g2/v/0000.jpg', 'abre/leve/capa.webp', 70)
s('parada.png', 'abre/parada.jpg'.replace('.jpg', '.webp'))
print(sum(os.path.getsize('abre/leve/' + f) for f in os.listdir('abre/leve')) // 1024, 'KB')
