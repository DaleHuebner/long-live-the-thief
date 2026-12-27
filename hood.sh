#!/bin/bash
# hood.sh OUT: ranged hoods on the plain shirt (row 1-6) from four sides
W="";for t in 1 2 3 4 5 6;do W="$W;none,$t,ranged,idle,.1";done;W="${W#;}"
for y in 20 75 -60 180;do /home/user/gd.sh -- --strip="$W" $2 --n=1 --cw=230 --ch=170 --scale=7 --pitch=25 --yaw=$y --out=/tmp/w/hd$y.png >/dev/null & done;wait
python3 -I - $1 <<'P'
from PIL import Image;import sys
A=[Image.open('/tmp/w/hd%s.png'%y) for y in(20,75,-60,180)];w,h=A[0].size;h1=h//6
s=Image.new('RGB',(230*8,h1*6))
for i,a in enumerate(A):
    for t in range(6):s.paste(a.crop((0,t*h1,w,t*h1+h1)),(i*230+(0 if 1 else 0),t*h1))
s=s.crop((0,0,230*4,h1*6));o=Image.new('RGB',(230*8,h1*3));o.paste(s.crop((0,0,920,h1*3)),(0,0));o.paste(s.crop((0,h1*3,920,h1*6)),(920,0));o.save(sys.argv[1])
P
