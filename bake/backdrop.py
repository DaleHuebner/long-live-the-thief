# the far view above the horizon of each area, taken from the painted area scenes
import sys,os,types;sys.path.insert(0,'/home/user/bake/all');os.environ['NOHERO']='1'
import numpy as np
from PIL import Image
i=int(sys.argv[1]);src=os.environ.get('SRC','/home/user/bake/scn');os.chdir(src)
import land
class Stop(Exception):pass
class L2(land.Land):
    def __init__(s,a,hz,seed):raise Stop((a,hz))
land.Land=L2
import areas
areas.Land=L2
if i==5:pass
try:getattr(areas,f'a{i}')()
except Stop as e:
    a,hz=e.args[0];im=Image.fromarray(a[:hz+26]);im.save(f'/home/user/game/art/sky/sky{i}.png');print(i,im.size,hz)
