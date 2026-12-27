#!/bin/bash
for f in $(ls -t /tmp/full/*-*.log | head -${1:-4}); do echo "== $(basename $f)"; grep "KO num\|STUCK\|KOs\|SCRIPT ERR" $f | tail -${2:-6}; grep " s  \[" $f | tail -1 | cut -c1-190; done
