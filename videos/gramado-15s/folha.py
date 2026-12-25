"""Folha com as imagens de prova numeradas, a gota aprovada no comeco.  python folha.py"""
import os, sys; from PIL import Image, ImageDraw, ImageFont
A = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(A, 'storyboard', *sys.argv[1:2]); V = os.path.join(A, '..', 'mundo-se-dobra'); F = lambda p, c: ImageFont.truetype(os.path.join(V, 'fontes', 'Montserrat-%d.ttf' % p), c)
Q = [(os.path.join(V, 'storyboard', 'q024.0_1080.jpg'), '0,8 s', 'A gota (já aprovada)'), ('q120', '4 s', 'Quintal seco, SAME HOUSE.'), ('q160', '5,3 s', '1ª passada, no fundo'), ('q200', '6,7 s', '2ª passada: a palha quebra'), ('q244', '8,1 s', '3ª passada, perto da câmera'), ('q310', '10,3 s', 'Quintal novo, NEW LAWN.'), ('q440_curto', '14,7 s', 'Final, nome curto'), ('q440_comprido', '14,7 s', 'Final, nome comprido')]
W, H, M, T = 540, 960, 28, 92; o = Image.new('RGB', (4*W + 5*M, 2*(H + T) + 3*M), (18, 18, 18)); d = ImageDraw.Draw(o)
for i, (n, t, txt) in enumerate(Q):
    p = n if n.endswith('.jpg') else os.path.join(S, n + '.jpg'); x, y = M + (i % 4)*(W + M), M + (i//4)*(H + T + M); o.paste(Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS), (x, y)); d.text((x, y + H + 14), str(i + 1), font=F(800, 44), fill=(255, 250, 240)); d.text((x + 48, y + H + 14), txt, font=F(600, 25), fill=(255, 250, 240)); d.text((x + 48, y + H + 47), t, font=F(500, 21), fill=(170, 170, 165))
o.save(os.path.join(S, 'folha.jpg'), quality=90); print(o.size)
