#!/bin/bash
# h.sh styles out yaws : bake these hair styles and draw them
cd /home/user/bake;timeout 280 python3 headbake.py $([ $1 = all ] || echo $1) > /tmp/w/hb.log 2>&1;tail -16 /tmp/w/hb.log;grep -q Error /tmp/w/hb.log && exit 1;cd ..;F=-215 ./hairs.sh $2 $3
