# akicon.py: the bag picture of the dev weapon (art/ui/icons/ak.png and its sharp copy)
import sys;sys.path.insert(0,'/home/user/bake/all');sys.path.insert(0,'/home/user/bake');sys.argv=['x']
from icons import *
import tools_
from smooth import go
U='/home/user/game/art/';p=U+'ui/icons/ak.png'
R=np.stack([V(0,0,-1),V(1,0,0),V(0,1,0)],1)   # seen from its side: forward is right, up is up
for kind,n in enumerate(('ak','ak-ghost','ak-pac')):
    p=U+'ui/icons/%s.png'%n
    (im,),_=shoot(flat_(xf(tools_.ak(kind),(0,0,0),rot(0,0,24)@R,(-9,-6,0))),yaw=0,W=170,H=170,scale=1.5,tilt=0,hp=None);im=im.crop(im.getbbox());im.save(p);print(im.size)
    go([p])[0].save(p.replace('/ui/','/ui4/'))
    for q in(p,p.replace('/ui/','/ui4/')):open(q+'.import','w').write('[remap]\n\nimporter="keep"\n')
