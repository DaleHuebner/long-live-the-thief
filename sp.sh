#!/bin/bash
# sp.sh OUT.png cols width "from:until:cls:every[:map]" : pictures while the test player plays the story
o=$1;c=$2;w=$3;shift 3;IFS=: read f u k e m <<< "$1";shift;d=/tmp/w/sp-$f$m;rm -rf $d
T=${T:-55} N=40 ./pics.sh $d --test=story --from=$f --until=$u --cls=$k --every=$e --max=${M:-300} --kos=60 "$@" | cut -c1-200 | grep -v "RID\|leaked\|resources" | tail -${L:-14}; python3 sheet.py $o $c $w ${S:-1} $d
