#!/bin/bash
# mapshots.sh [ids]: photographs every place from the game itself, for the map page and the small map. Needs a screen (xvfb)
rm -rf /tmp/w/mapshots;cd /home/user;M=${@:-$(ls game/data/maps/*.json | xargs -n1 basename | sed 's/.json//' | tr '\n' ' ')};o=/tmp/w/mapshots;mkdir -p $o;L=($M);N=${NP:-4}
for k in 0 1 2 3;do A="";for i in ${!L[@]};do [ $((i%N)) = $k ] && A="$A,${L[$i]}";done;[ -n "$A" ] && (T=${T:-170} N=200 W=1920 H=1080 ./pics.sh $o/x$k --test=mapshots --at=${A#,} > $o/$k.log 2>&1)&done;wait
python3 -I - $o <<'P'
import sys,re,glob,os
from PIL import Image
o=sys.argv[1]
for k in range(4):
    if not os.path.exists(f'{o}/{k}.log'):continue
    for l in open(f'{o}/{k}.log'):
        m=re.search(r'map (\S+) (\S+) (\S+) (\S+) (\S+) (\S+)',l)
        if not m or not os.path.exists(f'{o}/x{k}/m-{m[1]}.png'):continue
        s,ox,oy,gw,gh=map(float,m.groups()[1:]);w,h=gw*s,gh*s*.58779;im=Image.open(f'{o}/x{k}/m-{m[1]}.png').convert('RGB').crop((round(ox-w/2),round(oy-h/2),round(ox+w/2),round(oy+h/2)))
        im.save(f'/home/user/game/art/maps/{m[1]}.webp',quality=86,method=4);print(m[1],im.size,os.path.getsize(f'/home/user/game/art/maps/{m[1]}.webp')//1024)
P
