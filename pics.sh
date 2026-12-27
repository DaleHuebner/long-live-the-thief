#!/bin/bash
# pics.sh outdir args... : play test with pictures
d=$(realpath -m $1);shift;mkdir -p $d;rm -f $d/*.png;o=$(mktemp)
timeout ${T:-58} xvfb-run -a -s "-screen 0 1920x1080x24" /home/user/godot/bin/Godot_v4.8-stable_linux.x86_64 --fixed-fps 60 --path /home/user/game --audio-driver Dummy -- --w=${W:-960} --h=${H:-540} --pics=$d "$@" > $o 2>&1; python3 /home/user/dedupe.py $o ${N:-30}; rm $o; ls $d | wc -l
