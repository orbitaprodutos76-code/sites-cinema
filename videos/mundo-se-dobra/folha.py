"""Folha do storyboard: 8 quadros em 4x2, numerados, uma frase curta em cada."""
import os
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); SB = os.path.join(AQUI, 'storyboard'); F = lambda p, c: ImageFont.truetype(os.path.join(AQUI, 'fontes', 'Montserrat-%d.ttf' % p), c)
QUADROS = [(24, 'A casa de cabeça para baixo dentro da gota.'), (76, 'O letreiro se levanta no quintal morto.'), (104, 'O terreno sobe como onda e leva a casa.'), (122, 'A casa pendurada sobre a nossa cabeça.'),
           (150, 'A terra passa, e o sol entra por baixo.'), (178, 'A mesma casa, num mundo novo.'), (208, 'Voo rasante entre as cercas vivas.'), (420, 'Do alto, as cercas formam o nome.')]
W, H, M, LEG, FPS = 540, 960, 44, 104, 24

def quebra(d, txt, f, larg):
    L = ['']
    for p in txt.split():
        t = (L[-1] + ' ' + p).strip()
        if d.textlength(t, font=f) <= larg: L[-1] = t
        else: L.append(p)
    return L

o = Image.new('RGB', (4*W + 5*M, 2*(H + LEG) + 3*M), (17, 17, 16)); d = ImageDraw.Draw(o)
for i, (q, frase) in enumerate(QUADROS):
    x = M + (i % 4)*(W + M); y = M + (i//4)*(H + LEG + M); o.paste(Image.open(os.path.join(SB, 'q%05.1f_1080.jpg' % q)).resize((W, H), Image.LANCZOS), (x, y))
    d.text((x, y + H + 62), str(i + 1), font=F(800, 58), fill=(236, 230, 218), anchor='ls'); n = d.textlength(str(i + 1), font=F(800, 58)) + 20
    for k, l in enumerate(quebra(d, frase, F(500, 25), W - n)): d.text((x + n, y + H + 37 + 32*k), l, font=F(500, 25), fill=(214, 208, 196), anchor='ls')
    d.text((x + W, y + H + 96), 'quadro %d  ·  %s s' % (q, ('%.1f' % (q/FPS)).replace('.', ',')), font=F(500, 17), fill=(128, 124, 116), anchor='rs')
o.save(os.path.join(SB, 'folha.jpg'), quality=92); print(o.size)
