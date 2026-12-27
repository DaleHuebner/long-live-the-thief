#!/bin/bash
# beards.sh OUT.png [yaws]: the kinds of facial hair, large
cd /home/user;timeout 58 xvfb-run -a -s "-screen 0 1920x1080x24" godot/bin/Godot_v4.8-stable_linux.x86_64 --fixed-fps 60 --path game --audio-driver Dummy -- --hair=short,messy,viking,bald,swept,mohawk,buzz --beards=tache,goatee,viking,long,full,full,stubble --yaw=${2:-35} --colors=blond,black,red,silver,green,silver,brown --skins=tan,fair,fair,fair,brown,tan,fair --cw=260 --ch=300 --scale=9 --foot=-155 --out=$1 2>&1 | grep -v leaked | grep -A3 "ERROR" | head
