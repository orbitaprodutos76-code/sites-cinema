"""As sete imagens numa folha so, na ordem do filme, com numero, segundo e o que cada uma mostra. python folha.py"""
import os
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(AQUI, 'storyboard'); FON = os.path.join(AQUI, '..', 'mundo-se-dobra', 'fontes', 'Montserrat-%d.ttf')
Q = [('c1_q012', 12, 'A gota cai sobre a casa velha'), ('c2_q134', 134, 'A tinta avança pela fachada'), ('c3_q262', 262, 'A rua inteira ganha cor'), ('c4_q328_curto', 328, 'A fita descola: nome curto'),
     ('c4_q328_comprido', 328, 'A fita descola: nome comprido'), ('c4_q372', 372, 'A fita saiu, nome inteiro'), ('c5_q440', 440, 'Fechamento parado')]
L, A, M, T = 540, 960, 36, 96; I = Image.new('RGB', (4*L + 5*M, 2*(A + T) + 3*M), (22, 23, 26)); d = ImageDraw.Draw(I); f1, f2 = ImageFont.truetype(FON % 800, 27), ImageFont.truetype(FON % 600, 23)
for i, (n, q, t) in enumerate(Q):
    c, l = i % 4, i//4; x = M + c*(L + M) + (0 if l == 0 else (L + M)//2); y = M + l*(A + T + M); I.paste(Image.open(os.path.join(D, n + '.jpg')).convert('RGB').resize((L, A), Image.LANCZOS), (x, y))
    d.text((x, y + A + 14), '%d   %s s' % (i + 1, ('%.1f' % (q/30)).replace('.', ',')), font=f1, fill=(240, 178, 40)); d.text((x, y + A + 50), t, font=f2, fill=(232, 232, 230))
I.save(os.path.join(D, 'folha.jpg'), quality=92); print('folha', I.size)
