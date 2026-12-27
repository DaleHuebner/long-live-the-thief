#!/bin/bash
# ph.sh OUT.png cols width map:x:z ... : pictures of places side by side (4 runs at a time)
o=$1;c=$2;w=$3;shift 3;L=("$@");d=/tmp/w/ph;rm -rf $d;mkdir -p $d
for k in 0 1 2 3;do A="";for i in ${!L[@]};do [ $((i%4)) = $k ] && A="$A,${L[$i]}";done
 [ -n "$A" ] && (T=110 W=1280 H=720 ./pics.sh $d/x$k --test=place --part=at --noui --far=${FAR:-1.15} --at=${A#,} > $d/$k.log 2>&1; for f in $d/x$k/*.png;do b=$(basename $f);n=$((10#${b:0:2}*4+k));cp $f $d/$(printf %02d $n)-${b:3};done)& done;wait
grep -h "ERROR" -A3 $d/*.log | grep -v "buffer_size\|_load_from_buffer" | head -${E:-8};python3 sheet.py $o $c $w 1 $d
