# casa recortada em cada cor e as partes soltas, para a versão em camadas: python3 fontes/camadas.py (dentro de clientes/tintal)
import numpy as np
from PIL import Image
A='abertura/'; S='abertura/leve/'
ab=lambda f:np.asarray(Image.open(A+f).convert('RGB'),float)/255
C,K,P=ab('casa.webp'),ab('masc.webp'),ab('partes.webp')
cor=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)])/255
PAL=['#1a3bd0','#1c5a47','#b9563a','#dfa32a']
def lambri(c,q):
    k=np.clip(c.sum(2,keepdims=True)/3/.90,0,1.15)
    return (q*k**1.25+np.clip(k-.93,0,1)*.22)*.94+.06*k*np.array([1,.97,.9])
ys,xs=np.where(K[...,1]>.05); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
print('recorte em',C.shape,':',x0,y0,x1,y1)
def salva(rgb,a,n):
    m=np.dstack([np.clip(rgb,0,1),np.clip((a-.07)/.86,0,1)])[y0:y1,x0:x1]
    w=960;h=round(w*(y1-y0)/(x1-x0))
    pm=m.copy();pm[...,:3]*=pm[...,3:]
    im=[np.asarray(Image.fromarray(pm[...,i].astype('float32')).resize((w,h),Image.LANCZOS)) for i in range(4)]
    al=np.clip(im[3],0,1);al=np.where(al<.012,0,al);r=np.dstack([np.where(al>0,1,0)*np.clip(im[i]/np.maximum(al,1e-3),0,1) for i in range(3)]+[al])
    Image.fromarray((r*255+.5).astype('uint8'),'RGBA').save(S+n+'.webp',quality=80,alpha_quality=80,method=6)
for i,h in enumerate(PAL):
    k=K[...,:1];salva(C*(1-k)+lambri(C,cor(h))*k,K[...,1],f'casa{i}')
    Y=C.mean(2,keepdims=True);salva(np.clip(cor(h)*(.55+.62*np.clip(Y/.42,0,1.3)),0,1),P[...,0]*K[...,1],f'porta{i}')
for n,h in(('areia','#cbbfa8'),('branco','#f4efe2')):
    salva(lambri(C,cor(h)),P[...,1]*K[...,1],'moldura-'+n);salva(lambri(C,cor(h)),P[...,2]*K[...,1],'varanda-'+n)
# rolo: tira o véu de sombra que chegava à borda do quadro e aparecia como caixa
for i in range(4):
    f=S+f'r{i}.webp';m=np.asarray(Image.open(f).convert('RGBA'),float).copy();h,w=m.shape[:2];a=m[...,3]
    if a[:,-1].max()<1: continue # já tratado
    y,x=np.mgrid[:h,:w];b=np.clip(np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y))/26,0,1)
    fraco=a<150;a=np.where(fraco,np.clip((a-14)*150/136,0,255)*b,a);m[...,3]=a
    Image.fromarray(m.round().astype('uint8'),'RGBA').save(f,quality=86,method=6)
