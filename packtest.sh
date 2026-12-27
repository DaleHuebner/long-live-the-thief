#!/bin/bash
# packtest.sh DIR ARGS: packs a copy of the game with its test tools and runs a test in it (finds files that are missing in the finished game)
cd /home/user/game; find art data \( -name '*.png' -o -name '*.webp' \) ! -path art/icon.png | while read f; do grep -q 'importer="keep"' "$f.import" 2>/dev/null || printf '[remap]\n\nimporter="keep"\n' > "$f.import"; done   # the same as in export.sh
d=$1;shift;G=/home/user/godot/bin/Godot_v4.8-stable_linux.x86_64
if [ -z "$KEEP" ]; then rm -rf /tmp/gt; cp -r /home/user/game /tmp/gt; sed -i 's/exclude_filter="tools\/\*"/exclude_filter=""/' /tmp/gt/export_presets.cfg; timeout 100 $G --headless --path /tmp/gt --export-pack Linux /tmp/gt.pck > /tmp/gt.log 2>&1; fi
mkdir -p $d; cd /tmp; timeout ${T:-55} xvfb-run -a -s "-screen 0 1920x1080x24" $G --main-pack /tmp/gt.pck --fixed-fps 60 --audio-driver Dummy -- --w=960 --h=540 --pics=$d "$@" 2>&1 | grep "ERROR\|WARNING\|no picture" | sort | uniq -c
