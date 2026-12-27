#!/bin/bash
# boss.sh "foe:lv:gear:cls ..." : who wins, how often each kind of attack landed
i=0
for q in $1; do IFS=: read f l g c <<< "$q"; ( r=$(T=${T:-40} N=200 /home/user/play.sh --test=arena --foe=$f --lv=$l --gear=$g --cls=$c --max=${M:-240} --hits ${X:-}); echo "$q: $(echo "$r" | grep ' KO\| won' | head -1) | $(echo "$r" | grep HIT | sed 's/.* by [a-z?-]* *//;s/ *boss.*//' | sort | uniq -c | tr '\n' ';' | tr -s ' ') | $(echo "$r" | grep HIT | tail -1 | grep -o 'boss.*')" ) & i=$((i+1)); [ $((i%4)) = 0 ] && wait; done; wait
