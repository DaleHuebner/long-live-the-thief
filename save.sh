#!/bin/bash
# save.sh "what is done" : everything changed since 2.4.2 into the project folder
cd /home/user;D=/mnt/project-files/game/source;[ -n "$1" ] && echo "$1" >> $D/progress-2.5.md
find game bake ed *.sh *.py README.txt -type f -newer Licenses.txt -newermt '2026-12-27 21:12' ! -path '*/.godot/*' ! -name '*.log' ! -path '*/__pycache__/*' > /tmp/w/list
tar czf /tmp/w/wip.tgz -T /tmp/w/list && cp /tmp/w/wip.tgz $D/wip-2.5.tgz && ls -la $D/wip-2.5.tgz && wc -l < /tmp/w/list
