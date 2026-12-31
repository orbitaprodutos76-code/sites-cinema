# acabamento: preto vira café, luz concentra no nome: python grau.py entrada saida cx cy rx ry forca
import sys
import numpy as np
from PIL import Image
e,o=sys.argv[1:3];cx,cy,rx,ry,f=[float(q) for q in sys.argv[3:8]];ex=float(sys.argv[8]) if len(sys.argv)>8 else 1.04
a=np.asarray(Image.open(e).convert('RGB'),float)/255;h,w=a.shape[:2];Y,X=np.mgrid[0:h,0:w];d=np.sqrt(((X/w-cx)/rx)**2+((Y/h-cy)/ry)**2)
v=1-f*np.clip((d-.45)/.9,0,1)**1.4;v=np.clip(v,0,1)[...,None];a=a*ex;a=a/(1+np.maximum(a-.72,0)*.55);a=np.clip(a,0,1)**1.18
lum=a.mean(2,keepdims=True);a=lum+(a-lum)*1.12
c=np.array([30,23,20])/255;a=c+(1-c)*np.clip(a-.035,0,1)*v*1.03
rng=np.random.default_rng(1);a+=rng.normal(0,.006,(h,w,1));Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(o)
