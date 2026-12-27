#!/bin/bash
# real.sh SCRIPT [home]: runs the packed game with real input
export HOME=${2:-/tmp/h1}; mkdir -p $HOME
cat > /tmp/real_in$$.sh <<Q
/home/user/build/thief.x86_64 --audio-driver Dummy > /tmp/real$$.txt 2>&1 &
P=\$!; sleep 6; PYTHONPATH=/tmp/pyx python3 /home/user/xin.py $1; kill \$P
Q
timeout 75 xvfb-run -a -s "-screen 0 1600x900x24" bash /tmp/real_in$$.sh; grep -v "V-Sync\|set_use_vsync\|^Godot" /tmp/real$$.txt | head -12
