#!/bin/bash
# star.sh "area:lv:cls:extra ..." plays the starless night, four at a time. extra: k = both key halves in hand, d = by day
i=0
for q in $1; do IFS=: read a l c x <<< "$q"; e="";[[ $x == *k* ]] && e="$e --keys";[[ $x == *d* ]] && e="$e --day";[[ $x == *o* ]] && e="$e --one";[[ $x == *r* ]] && e="$e --map=$(echo x thorn_garden widow_village warden_halls east_trap light_wall arena_island|cut -d" " -f$((a+1)))";[[ $x == *b* ]] && e="$e --bw"
( r=$(T=${T:-55} N=80 /home/user/play.sh --test=starless --area=$a --lv=$l --cls=$c $e --max=${M:-240} ${X:-} | grep -v "^ *at:\|WARNING\|resources still\|RID alloc\|leaked"); echo "=== $q"; echo "$r" | tail -${L:-6} | cut -c1-260 ) & i=$((i+1)); [ $((i%4)) = 0 ] && wait; done; wait
