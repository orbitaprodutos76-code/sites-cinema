import sys
from PIL import Image
o,*ids=sys.argv[1:];ms=[Image.open(f's-{i}.jpg') for i in ids];w=1600;ms=[m.resize((w,m.height*w//m.width)) for m in ms];I=Image.new('RGB',(w,sum(m.height+6 for m in ms)));y=0
for m in ms:I.paste(m,(0,y));y+=m.height+6
I.save(o,quality=85)
