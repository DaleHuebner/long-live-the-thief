#!/bin/bash
# arena.sh "foe:lv:gear:cls ..." runs four fights at a time
i=0
for q in $1; do IFS=: read f l g c <<< "$q"; ( r=$(T=${T:-28} /home/user/play.sh --test=arena --foe=$f --lv=$l --gear=$g --cls=$c --max=${M:-160} ${X:-} | grep -v "^ *at:\|^ *\[" | cut -c1-200 | tr '\n' ' '); echo "$q: $r" ) & i=$((i+1)); [ $((i%4)) = 0 ] && wait; done; wait
