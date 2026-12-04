#!/bin/bash
# QA: um quadro a cada 0,5 s -> folhas de contato + brilho médio de cada quadro
V=$1; O=$2; mkdir -p $O; rm -f $O/*.png
ffmpeg -v error -i $V -vf "fps=2,scale=216:384" -start_number 0 $O/q%03d.png
python3 - $O <<'P'
import sys,glob
from PIL import Image,ImageDraw,ImageStat
O=sys.argv[1]; fs=sorted(glob.glob(O+'/q*.png'))
for k in range(0,len(fs),14):
  part=fs[k:k+14]; c=Image.new('RGB',(216*7,384*((len(part)+6)//7)))
  for i,f in enumerate(part):
    im=Image.open(f).convert('RGB'); n=int(f[-7:-4]); L=ImageStat.Stat(im.convert('L')).mean[0]
    d=ImageDraw.Draw(im); d.rectangle((0,0,120,16),fill='black'); d.text((3,2),f'{n/2:.1f}s L{L:.0f}',fill='yellow'); c.paste(im,((i%7)*216,(i//7)*384))
    if L<35: print('ESCURO',n/2,round(L))
  c.save(f'{O}/folha{k//14}.png')
print(len(fs),'quadros')
P
