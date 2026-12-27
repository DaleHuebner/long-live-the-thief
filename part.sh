#!/bin/bash
# part.sh "from:cls ...": the story from a quest to the end, one log each in /tmp/full/<from>-<cls>.log
mkdir -p /tmp/full
for q in $1; do IFS=: read f c u <<< "$q"; ( timeout ${T:-3000} /home/user/godot/bin/Godot_v4.8-stable_linux.x86_64 --headless --fixed-fps 60 --path /home/user/game --audio-driver Dummy -- --test=story --from=$f --until=${u:-p7} --cls=$c --max=${M:-900} --total=40000 --kos=90 $X > /tmp/full/$f-$c.log 2>&1 ) & done; wait
