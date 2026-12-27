# bigicon.py [staff ...]: the bag pictures of the level 50 weapons (art/ui/icons/big-*.png and their sharp copies)
import sys;W_=sys.argv[1:] or ['scythe','crossbow','staff'];sys.path.insert(0,'/home/user/bake/all');sys.path.insert(0,'/home/user/bake');sys.argv=['x']
from icons import *
from smooth import go
U='/home/user/game/art/'
F=[]
for x in W_:
    (im,),_=shoot(flat_(xf({'scythe':scythe,'crossbow':crossbow,'staff':staff}[x](),(0,0,0),R45({'scythe':0,'crossbow':-34,'staff':-24}[x]))),yaw=0,W=150,H=150,scale=1.12,tilt=0,hp=None);im=im.crop(im.getbbox());p=U+f'ui/icons/big-{x}.png';im.save(p);F.append(p)
for p,im in zip(F,go(F)):im.save(p.replace('/ui/','/ui4/'));print(p,im.size)
