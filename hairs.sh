#!/bin/bash
# hairs.sh OUT.png [yaw,yaw..] [color rows]: every hair style large, next to Dale's picture (first row Dale's, then the game's)
o=$1;Y=${2:-35};cd /home/user
C=black,blond,green,brown,silver,blue,red,pink,black,blond,green,black,brown,brown;K=fair,tan,brown,fair,tan,brown,fair,tan,brown,fair,tan,brown,tan,fair
timeout 58 xvfb-run -a -s "-screen 0 1920x1080x24" godot/bin/Godot_v4.8-stable_linux.x86_64 --fixed-fps 60 --path game --audio-driver Dummy -- --hair=all --yaw=$Y --colors=$C --skins=$K --cw=260 --ch=250 --scale=9 --foot=${F:--350} --out=/tmp/w/hx.png 2>&1 | grep -v leaked | grep -A3 "ERROR" | head
python3 -I - $o <<'P'
from PIL import Image;import sys
q=Image.open('/tmp/w/hx.png').convert('RGB');n=q.size[1]//250;im=Image.open('/tmp/w/hair4.png').convert('RGB')
s=Image.new('RGB',(7*260,2*(n+1)*250),(136,140,152))
for c in range(14):
    x=95+c*106;s.paste(im.crop((x,77,x+65,77+58)).resize((260,232),0),((c%7)*260,(c//7)*(n+1)*250))
    s.paste(q.crop((c*260,0,c*260+260,n*250)),((c%7)*260,(c//7)*(n+1)*250+250))
s.save(sys.argv[1])
P
