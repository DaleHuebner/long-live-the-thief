#!/bin/bash
# par.sh "from:until:cls ..." from the copy in /tmp/run
export L=/tmp/full; for q in $1; do echo $q; done | xargs -P ${J:-4} -I{} bash -c 'IFS=: read f u c <<< "{}"; HOME=/tmp/hp-$f-$c; mkdir -p $HOME; timeout 900 /home/user/godot/bin/Godot_v4.8-stable_linux.x86_64 --headless --fixed-fps 60 --path /tmp/run --audio-driver Dummy -- --test=story --from=$f --until=$u --cls=$c --max=600 --kos=60 $X > $L/$f-$c.log 2>&1; echo "exit $?" >> $L/$f-$c.log'
