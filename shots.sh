#!/bin/bash
# shots.sh NAME GROUP [args]: places at full screen size, for looking at the textures (/tmp/w/NAME/*.png). GROUP 1 or 2
n=$1;g=$2;shift;shift
if [ $g = 1 ]; then A=(starbrook:plaza,south_woods d1,in_heal bellridge,wolf_slope d2,threadwell); else A=(widow_village,d3 dimwick,witch_circle d4,afterglow garden,longshot); fi
mkdir -p /tmp/w/$n
for k in 0 1 2 3; do (T=56 W=1920 H=1080 ./pics.sh /tmp/w/$n-$g$k --test=tour --at=${A[$k]} --wait=6 "$@" > /tmp/w/$n-$g$k.log 2>&1;for f in /tmp/w/$n-$g$k/*.png; do cp $f /tmp/w/$n/$g$k-$(basename $f); done)& done; wait
ls /tmp/w/$n | wc -l;grep -h "ERROR" -A2 /tmp/w/$n-$g?.log | grep -v "leaked\|still in use\|clear (core" | head -5
