#!/bin/bash
# lado.sh saida.jpg quadros...  poe quadros lado a lado, para olhar
o=$1; shift; /home/user/venv313/bin/python - "$o" "$@" <<'P'
import sys; from PIL import Image
q=[Image.open(a) for a in sys.argv[2:]]; w=sum(i.width for i in q)+6*(len(q)-1); im=Image.new('RGB',(w,q[0].height)); x=0
for i in q: im.paste(i,(x,0)); x+=i.width+6
im.save(sys.argv[1],quality=93)
P
