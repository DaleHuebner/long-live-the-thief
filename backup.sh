#!/bin/bash
# copy the game's source and the model scripts to the project folder
mkdir -p /mnt/project-files/game/source; cd /home/user/src
tar --exclude='.godot' --exclude='__pycache__' -czf /tmp/game-src.tgz game bake gd.sh txt.py par.sh picsx.sh parts.sh backup.sh export.sh chk.py play.sh pics.sh sheet.py packtest.sh shots.sh faces.sh hairs.sh hats.sh beards.sh arena.sh dedupe.py real.sh xin.py story.sh side.sh star.sh boss.sh part.sh full.sh peek.sh Licenses.txt README.txt 2>/dev/null
cp /tmp/game-src.tgz /mnt/project-files/game/source/game-source.tgz; ls -la /mnt/project-files/game/source/
