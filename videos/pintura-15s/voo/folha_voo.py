"""python folha_voo.py saida.jpg colunas 0,24,44 (ou 0-435/15) [pasta]"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
V = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, V); import movimento_voo as mv; fs = []
for p in sys.argv[3].split(','): p, k = (p.split('/') + ['1'])[:2]; a, b = (p.split('-') + [p])[:2]; fs += list(range(int(a), int(b) + 1, int(k)))
D = sys.argv[4] if len(sys.argv) > 4 else os.path.join(V, 'cache/fotos_360'); n = int(sys.argv[2]); w, h, m, t = 270, 480, 10, 30; l = -(-len(fs)//n); o = Image.new('RGB', (n*(w + m) + m, l*(h + t + m) + m), '#111'); d = ImageDraw.Draw(o); ft = ImageFont.truetype(os.path.join(V, '../../mundo-se-dobra/fontes/Montserrat-600.ttf'), 15)
for i, f in enumerate(fs): x, y = m + (i % n)*(w + m), m + (i//n)*(h + t + m); o.paste(Image.open(os.path.join(D, 'q%03d.png' % f)).resize((w, h), Image.LANCZOS), (x, y)); c = next((k for k, v in mv.CENAS.items() if v[0] <= f < v[1]), 'final'); d.text((x + 2, y + h + 6), '%.1f s   q%03d   %s' % (f/30, f, c), font=ft, fill='#ddd')
o.save(sys.argv[1], quality=90)
