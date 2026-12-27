#!/bin/bash
# story.sh "from:until:cls ..." plays parts of the story, four at a time, and prints the end of each
i=0
for q in $1; do IFS=: read a b c <<< "$q"; ( r=$(T=${T:-55} N=80 /home/user/play.sh --test=story --from=$a --until=$b --cls=${c:-ranged} --max=${M:-420} ${X:-} | grep -v "^ *at:\|WARNING\|resources still\|RID alloc\|leaked"); echo "=== $a-$b $c"; echo "$r" | tail -${L:-7} | cut -c1-260 ) & i=$((i+1)); [ $((i%4)) = 0 ] && wait; done; wait
