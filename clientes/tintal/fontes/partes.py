from casa import *
X=lambda q:int((q-1425)/.735+1358);Y=lambda q:int((q-1262)/.735+1300)
L=casa.mean(2);sat=casa.max(2)-casa.min(2)
branco=np.clip((L-.40)/.14,0,1)*np.clip((.20-sat)/.06,0,1)*(MATE>.5)*(1-par)
z=np.zeros((CH,CW),np.uint8);yy,xx=np.mgrid[0:CH,0:CW]
# porta
porta=np.zeros((CH,CW),np.float32);porta[887:1214,1274:1446]=1;porta=porta*np.clip((L-.13)/.10,0,1)
# varanda: colunas, viga e bases
var=np.zeros((CH,CW),np.uint8)
for a,b,c,d in((1228,1306,1262,1306),(1545,1627,1560,1614)):cv2.fillPoly(var,[np.array([(X(c)-4,Y(908)),(X(d)+4,Y(908)),(X(b)+2,Y(1212)),(X(a)-2,Y(1212))],np.int32)],1)
cv2.fillPoly(var,[np.array([(X(806),Y(905)),(X(868),Y(905)),(X(890),Y(1202)),(X(796),Y(1202))],np.int32)],1)
cv2.fillPoly(var,[np.array([(X(1978),Y(905)),(X(2040),Y(905)),(X(2058),Y(1202)),(X(1956),Y(1202))],np.int32)],1)
var[Y(868):Y(922),X(735):X(2116)]=1
cx=cv2.fillPoly(np.zeros_like(var),[np.array([(X(1200),Y(888)),(X(1425),Y(764)),(X(1652),Y(888)),(X(1652),Y(925)),(X(1200),Y(925))],np.int32)],1);var=np.maximum(var,cx)
baixo=(yy>Y(1200)).astype(np.float32)
porch=branco*var*(1-baixo);trim=branco*(1-var)*(1-baixo)*(yy<Y(1200))
# parede branca de fundo da varanda sem lambri vira acabamento só nas molduras
o=np.dstack([porta,trim,porch]);o=cv2.GaussianBlur(o.astype(np.float32),(0,0),.9)
for n,s in(('abre/partes.webp',(1600,904)),('abre/leve/partes.webp',(1000,565))):Image.fromarray(np.clip(o*255,0,255).astype(np.uint8)).resize(s,Image.LANCZOS).save(n,quality=88,method=6)
Image.fromarray(np.clip((o*.6+casa*.4)*255,0,255).astype(np.uint8)).resize((1400,790)).save('c.png')
