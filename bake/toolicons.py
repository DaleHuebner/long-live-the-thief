import sys;sys.path.insert(0,'/home/user/bake');sys.path.insert(0,'/home/user/bake/all')
from ui3d import *
from base import *
import kit,tools_
for t in range(6):
    for k,a,oy in(('hatchet',-38,-6),('pickaxe',-24,-7)):
        ps=getattr(tools_,k)(['copper','dam','tung','vsteel','aeth','starm'][t],['wood','mahog','ebony','ghostw','glowb','starb'][t])
        ps=kit.xf(ps,(0,0,0),rot(0,0,a),(0,oy,0));(im,),_=shoot(flat_(ps),yaw=-14 if k=='hatchet' else 0,W=150,H=150,scale=1.55,tilt=6);im=im.crop(im.getbbox());im.save(f'/home/user/game/art/ui/icons/{k}-{t+1}.png');print(k,t+1,im.size)
