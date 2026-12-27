#!/bin/bash
# side.sh "side:nr:cls ..." plays side quests, four at a time
i=0
for q in $1; do IFS=: read s n c <<< "$q"; ( r=$(T=${T:-50} N=80 /home/user/play.sh --test=story --from=l5 --side=$s --si=$n --cls=$c --max=${M:-200} ${X:-} | grep -v "^ *at:\|WARNING\|resources still\|RID alloc\|leaked"); echo "=== $s $n $c"; echo "$r" | tail -${L:-6} | cut -c1-230 ) & i=$((i+1)); [ $((i%4)) = 0 ] && wait; done; wait
