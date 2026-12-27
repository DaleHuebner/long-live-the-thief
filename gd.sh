#!/bin/bash
# run the game or a test without a screen
exec timeout ${T:-110} xvfb-run -a -s "-screen 0 1920x1080x24" /home/user/godot/bin/Godot_v4.8-stable_linux.x86_64 --path /home/user/game --audio-driver Dummy "$@" 2>&1
