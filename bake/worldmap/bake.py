# every tree and rock at the sizes the scenes need: near, middle and far
import sys,json
from trees import *
from rocks import ROCK
SC=[2.72,1.95,1.25]
i=int(sys.argv[1]);info={}
for sc in SC:
    for nm,fn,tl in((f'tree-{i}',lambda:TREE[i-1]('tree'),10),(f'rock-{i}',lambda:ROCK[i-1](True),16),(f'stump-{i}',lambda:TREE[i-1]('stump'),24 if sc>2.5 else 20),(f'empty-{i}',lambda:ROCK[i-1](False),16)):
        if sc<1.5 and nm[0] in 'se':continue
        im,ft=make(fn(),sc,tilt=tl);im.save(f'out/{nm}@{sc}.png');info[f'{nm}@{sc}']=ft
json.dump(info,open(f'out/foot-{i}.json','w'));print(i,info[f'tree-{i}@2.72'],flush=True)
