# monta o pacote numa pasta nova, copiando só o que vai ao ar: python3 fontes/monta.py <pasta> (dentro de clientes/tintal)
import base64
import os
import re
import shutil
import sys

d = sys.argv[1]
os.makedirs(d + '/leve')


def b(f, m):
    return f"data:{m};base64," + base64.b64encode(open('abertura/' + f, 'rb').read()).decode()


def at(n, l):
    open(d + '/' + n, 'w').write('window.ATIVOS={\n' + ',\n'.join(f'"{f}":"{b(f, "image/webp")}"' for f in l) + '};\n')


P = ('relevo.webp', 'parede.webp', 'casa.webp', 'masc.webp', 'partes.webp')
at('ativos.js', ('casa.webp', 'masc.webp', 'partes.webp', 'folhas.webp'))
at('ativos-leve.js', ['leve/' + p for p in P[:2]] + ['folhas.webp'])
for f in ('mini.js', 'camadas.js', 'toque.js', 'linha.js', 'palco.js', 'cenas.js', 'leve.js', 'tinta.js', 'lenis.min.js', 'parada.jpg'):
    shutil.copy('abertura/' + f, d + '/' + f)
for f in os.listdir('abertura/leve'):
    if f not in P and not re.match(r'w\d', f):
        shutil.copy('abertura/leve/' + f, d + '/leve/' + f)
h = open('abertura/index.html').read()
h = re.sub(r'<link rel="preload"[^>]*>\n', '', h)
h = h.replace('url(nome.woff2)', 'url(' + b('nome.woff2', 'font/woff2') + ')')
h = h.replace('url(texto.woff2)', 'url(' + b('texto.woff2', 'font/woff2') + ')')
h = h.replace("pe('mini.js','camadas.js','toque.js'", "pe(...(FRACO?[]:['ativos-leve.js']),'mini.js','camadas.js','toque.js'")
h = h.replace("pe('mini.js','tinta.js'", "pe('ativos.js','mini.js','tinta.js'")
assert h.count('ativos') == 2
open(d + '/index.html', 'w').write(h)
