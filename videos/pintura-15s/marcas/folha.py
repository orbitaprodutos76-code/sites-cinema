"""python folha.py pasta saida.jpg colunas largura quadros"""
import sys, os
from PIL import Image, ImageDraw
p, o, c, w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); Q = []
for x in sys.argv[5].split(','):
    a, _, b = x.partition('-'); b, _, s = b.partition('/'); Q += range(int(a), int(b or a)+1, int(s or 1))
Q = [q for q in Q if os.path.exists('%s/q%03d.png' % (p, q))]; h = w*16//9; S = Image.new('RGB', (c*(w+4), -(-len(Q)//c)*(h+4))); d = ImageDraw.Draw(S)
for i, q in enumerate(Q): im = Image.open('%s/q%03d.png' % (p, q)).convert('RGB').resize((w, h), 3); x, y = i % c*(w+4), i//c*(h+4); S.paste(im, (x, y)); d.rectangle((x, y, x+34, y+13), fill=(0, 0, 0)); d.text((x+3, y+1), '%d' % q, fill=(255, 255, 0))
S.save(o, quality=90)
