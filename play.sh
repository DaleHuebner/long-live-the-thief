#!/bin/bash
# quick play test without pictures
o=$(mktemp); timeout ${T:-110} /home/user/godot/bin/Godot_v4.8-stable_linux.x86_64 --headless --fixed-fps 60 --path /home/user/game --audio-driver Dummy -- "$@" > $o 2>&1; python3 /home/user/dedupe.py $o ${N:-60}; rm $o
