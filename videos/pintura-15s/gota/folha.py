"""python folha.py pasta saida.jpg colunas largura   0-20/2  ou  3.1,4.2      junta quadros numa folha, com o segundo escrito"""
import sys, os
from PIL import Image, ImageDraw
p, o, c, w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); T = []
for x in sys.argv[5].split(','):
    if '-' in x: a, r = x.split('-'); b, k = r.split('/'); T += [float(a)+i/float(k) for i in range(int(round((float(b)-float(a))*float(k)))+1)]
    else: T.append(float(x))
Q = [int(round(t*60)) for t in T]; Q = [q for q in Q if os.path.exists('%s/q%04d.png' % (p, q))]; h = w*16//9; S = Image.new('RGB', (c*(w+4), -(-len(Q)//c)*(h+4))); d = ImageDraw.Draw(S)
for i, q in enumerate(Q): im = Image.open('%s/q%04d.png' % (p, q)).convert('RGB').resize((w, h), 3); x, y = i % c*(w+4), i//c*(h+4); S.paste(im, (x, y)); d.rectangle((x, y, x+34, y+13), fill=(0, 0, 0)); d.text((x+3, y+1), '%.1f' % (q/60), fill=(255, 255, 0))
S.save(o, quality=90)
