#!/bin/bash
# faces.sh OUT.png [args]: every face of the chat boxes in one picture (first row quiet, the others while talking)
I=(remy,carol,claire,polly,wick,phil,nell,odo,bram,finn,marta,tam wat,hettie,greta,hob,stone,joss,silas,thea,moss,lace,ida,pip grim,uncle,dawn,ray,ember,dot,luna,rook,tilda,fa,fd,you)
o=$1;shift;cd /home/user;for k in 0 1 2; do (T=45 W=480 H=270 ./pics.sh /tmp/w/fc$k --test=faces --ids=${I[$k]} "$@" > /tmp/w/fc$k.log 2>&1) & done; wait; grep -h "ERROR" -A3 /tmp/w/fc?.log | grep -v leaked | head
python3 -I - $o <<'P'
from PIL import Image;import sys
P=[Image.open('/tmp/w/fc%d/faces.png'%k).convert('RGBA') for k in range(3)];c=P[0].size[0]//12;n=P[0].size[1]//c
s=Image.new('RGBA',(1920,160*n*3),(58,74,92,255))
for k,p in enumerate(P):s.alpha_composite(p.resize((p.size[0]*160//c,160*n),0 if c<=106 else 1),(0,160*n*k))
s.convert('RGB').save(sys.argv[1]);print(P[0].size,s.size)
P
