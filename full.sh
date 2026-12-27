#!/bin/bash
# full.sh "cls cls": whole story from the first scene, one log per class in /tmp/full
mkdir -p /tmp/full
for c in $1; do ( timeout ${T:-3000} /home/user/godot/bin/Godot_v4.8-stable_linux.x86_64 --headless --fixed-fps 60 --path /home/user/game --audio-driver Dummy -- --test=story --from=${F:-s1} --until=p7 --cls=$c --max=700 --total=40000 --kos=90 $X > /tmp/full/$c.log 2>&1 ) & done; wait
