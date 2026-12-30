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
R0=(x0,x1,y0,y1)
print('recorte em',C.shape,':',x0,y0,x1,y1)
# varanda de perto: tudo acima do telhado dela sai
H,W=C.shape[:2];yy,xx=np.mgrid[:H,:W]
telha=np.where(np.abs(xx-1362)<150,np.where(xx<1362,624+(1362-xx)*.545,624+(xx-1362)*.49),708)
porche=np.clip((yy-telha)/2,0,1)
def salva(rgb,a,n,rec=0):
    x0,x1,y0,y1=(800,1920,610,1370) if rec else R0
    if rec: a=a*porche
    m=np.dstack([np.clip(rgb,0,1),np.clip((a-.07)/.86,0,1)])[y0:y1,x0:x1]
    w=960;h=round(w*(y1-y0)/(x1-x0))
    pm=m.copy();pm[...,:3]*=pm[...,3:]
    im=[np.asarray(Image.fromarray(pm[...,i].astype('float32')).resize((w,h),Image.LANCZOS)) for i in range(4)]
    al=np.clip(im[3],0,1);al=np.where(al<.012,0,al);r=np.dstack([np.where(al>0,1,0)*np.clip(im[i]/np.maximum(al,1e-3),0,1) for i in range(3)]+[al])
    Image.fromarray((r*255+.5).astype('uint8'),'RGBA').save(S+n+'.webp',quality=80,alpha_quality=80,method=6)
for i,h in enumerate(PAL):
    k=K[...,:1];salva(C*(1-k)+lambri(C,cor(h))*k,K[...,1],f'casa{i}');salva(C*(1-k)+lambri(C,cor(h))*k,K[...,1],f'perto{i}',1)
    Y=C.mean(2,keepdims=True);salva(np.clip(cor(h)*(.55+.62*np.clip(Y/.42,0,1.3)),0,1),P[...,0]*K[...,1],f'porta{i}',1)
for n,h in(('areia','#cbbfa8'),('branco','#f4efe2')):
    salva(lambri(C,cor(h)),P[...,1]*K[...,1],'moldura-'+n,1);salva(lambri(C,cor(h)),P[...,2]*K[...,1],'varanda-'+n,1)
# rolo: tira o véu de sombra que chegava à borda do quadro e aparecia como caixa
for i in range(4):
    f=S+f'r{i}.webp';m=np.asarray(Image.open(f).convert('RGBA'),float).copy();h,w=m.shape[:2];a=m[...,3]
    if a[:,-1].max()<1: continue # já tratado
    y,x=np.mgrid[:h,:w];b=np.clip(np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y))/26,0,1)
    fraco=a<150;a=np.where(fraco,np.clip((a-14)*150/136,0,255)*b,a);m[...,3]=a
    Image.fromarray(m.round().astype('uint8'),'RGBA').save(f,quality=86,method=6)

# sala: a mesma parede com uma faixa larga, pintada de uma passada (rolo em rolo_largo.py)
B=np.asarray(Image.open(S+'sala-base.webp').convert('RGB'),float)/255;h,w=B.shape[:2];rg=np.random.default_rng(3)
def ruido(a,b):
    fy=np.fft.fftfreq(h)[:,None];fx=np.fft.fftfreq(w)[None];z=np.fft.ifft2(np.fft.fft2(rg.standard_normal((h,w)))*np.exp(-(fx/a)**2-(fy/b)**2)).real
    return z/z.std()
e=w/412;y,x=np.mgrid[:h,:w]/e;fio=ruido(.32,.006);lado=ruido(.5,.03);fim=ruido(.05,.5);gr=ruido(.3,.3)
d=np.minimum(np.minimum(x-31-lado*.5,381-x-lado*.5),np.minimum(y-(268-6)-fim*1.6,626+fim*2.2-y))
falha=(gr*.5+fio*.6)*np.clip(1-d/5,0,1);m=np.clip(d-np.clip(falha,0,3)*1.6+.5,0,1)[...,None]
for i,q in enumerate(PAL):
    L=(B/np.array([.925,.910,.872])).mean(2,keepdims=True);t=cor(q)*(1+.018*fio[...,None])*L*1.06+np.clip(L-1,0,1)*.10
    t+=np.exp(-((d-1.6)/1.1)**2)[...,None]*.045
    Image.fromarray((np.clip(B*(1-m)+t*m,0,1)*255+.5).astype('uint8')).save(S+f'sala{i}.webp',quality=82,method=6)
