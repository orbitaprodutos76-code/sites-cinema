from casa import *
W,H=2400,1350;cor='#1a3bd0'
f=fonte(700);m=Image.new('L',(W,H));d=ImageDraw.Draw(m);x0,y0,x1,y1=d.textbbox((0,0),'TINTAL',font=f);px=int(700*(W*.93)/(x1-x0));f=fonte(px);x0,y0,x1,y1=d.textbbox((0,0),'TINTAL',font=f);X=(W-(x1-x0))/2-x0;Y=165-y0;d.text((X,Y),'TINTAL',font=f,fill=255);t=np.array(m).astype(np.float32)/255;base=int(Y+y1)
p=np.zeros((H,W),np.uint8);r=np.random.default_rng(44);col=t[base-14];xs=[x for x in range(40,W-40) if min(col[x],col[max(0,x-20)],col[min(W-1,x+20)])>.5];us=[]
for _ in range(600):
  x=int(r.choice(xs));w=int(r.integers(19,34))
  if any(abs(x-u)<w+30 for u in us):continue
  us.append(x);L=int((r.random()**1.6)*470+40);y=base-30
  pts=[(x-w*.95,y),(x+w*.95,y),(x+w*.42,y+30+L*.35),(x+w*.43,y+L),(x-w*.43,y+L),(x-w*.42,y+30+L*.35)];cv2.fillPoly(p,[np.array(pts,np.int32)],255);cv2.ellipse(p,(x,y+L),(int(w*.62),int(w*1.0)),0,0,360,255,-1)
  if len(us)>24:break
bord=(ruido(H,W,60,3,8)-.5)*.5
a=junta(np.maximum(t,p/255.)+bord*.35,10,.47);rgb,al=tinta(a,cor,64,1.1)
bg=parede_lisa(H,W);s=np.maximum(sombra(al,22,30,22,.30),sombra(al,6,8,6,.26))[...,None];out=bg*(1-s*np.array([.86,.90,1.]));out=out*(1-al[...,None])+rgb*al[...,None]
out=poe(out,pintada(cor,frente(505,46,150,11,17)),.735,W/2+225,H-88,W,H);salva('f1.png',out)
