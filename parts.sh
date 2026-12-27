#!/bin/bash
# parts.sh "from:until:cls ..." two at a time, one log each in /tmp/full
export L=/tmp/full; for q in $1; do echo $q; done | xargs -P ${J:-2} -I{} bash -c 'IFS=: read f u c <<< "{}"; timeout 700 /home/user/godot/bin/Godot_v4.8-stable_linux.x86_64 --headless --fixed-fps 60 --path /home/user/game --audio-driver Dummy -- --test=story --from=$f --until=$u --cls=$c --max=900 --kos=90 > $L/$f-$c.log 2>&1; echo "exit $?" >> $L/$f-$c.log'
