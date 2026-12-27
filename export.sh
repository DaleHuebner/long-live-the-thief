#!/bin/bash
# export.sh : builds the Windows game and zips it with its instructions
# every picture but the icon is read as a plain file, so the editor must not convert it (or it is missing in the packed game)
cd /home/user/game; find art data \( -name '*.png' -o -name '*.webp' \) ! -path art/icon.png | while read f; do grep -q 'importer="keep"' "$f.import" 2>/dev/null || { printf '[remap]\n\nimporter="keep"\n' > "$f.import"; echo "kept $f"; }; done
V=$(grep config/version /home/user/game/project.godot | cut -d'"' -f2); G=/home/user/godot/bin/Godot_v4.8-stable_linux.x86_64; O=/home/user/build; rm -rf $O; mkdir -p "$O/Long Live the Thief"
$G --headless --path /home/user/game --export-release "Windows" "$O/Long Live the Thief/Long Live the Thief.exe" 2>&1 | grep -iE "error|warn"
$G --headless --path /home/user/game --export-release "Linux" "$O/thief.x86_64" 2>&1 | grep -iE "error" | head -5
cp /home/user/README.txt "$O/Long Live the Thief/How to install and play.txt"; cp /home/user/Licenses.txt "$O/Long Live the Thief/Licenses.txt"; sed -i 's/\r*$/\r/' "$O/Long Live the Thief/"*.txt; cd $O; mkdir -p /mnt/project-files/game; zip -q -r "/tmp/Long-Live-the-Thief-$V-Windows.zip" "Long Live the Thief"; cp "/tmp/Long-Live-the-Thief-$V-Windows.zip" /mnt/project-files/game/; ls -la "$O" "$O/Long Live the Thief" /mnt/project-files/game
