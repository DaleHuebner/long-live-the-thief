#!/bin/bash
# hats.sh OUT.png cls styles [yaws]: helmets and hats of the six tiers on different hair styles
cd /home/user;timeout 58 xvfb-run -a -s "-screen 0 1920x1080x24" godot/bin/Godot_v4.8-stable_linux.x86_64 --fixed-fps 60 --path game --audio-driver Dummy -- --hair=$3 --cls=$2 --helm=1,2,3,4,5,6 --yaw=${4:-35} --colors=blond,black,red,silver,green,pink --skins=tan,fair,fair,fair,brown,tan --cw=300 --ch=320 --scale=9 --foot=-155 --out=$1 2>&1 | grep -v leaked | grep -A3 "ERROR" | head
