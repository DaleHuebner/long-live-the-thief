#!/bin/bash
# reach.sh [maps]: can every named place and way out be walked to? 4 at a time
cd /home/user;L=(${@:-$(ls game/data/maps/*.json|xargs -n1 basename|sed 's/.json//')})
for k in 0 1 2 3;do A="";for i in ${!L[@]};do [ $((i%4)) = $k ] && A="$A,${L[$i]}";done;[ -n "$A" ] && (timeout ${T:-110} godot/bin/Godot_v4.8-stable_linux.x86_64 --headless --path game --audio-driver Dummy -- --reach=${A#,} 2>&1 | grep -E "^[a-z0-9_]+ : |checked|SCRIPT|res://" )& done;wait
