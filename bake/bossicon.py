# bossicon.py: the pictures of the three star weapons for the bag (art/ui/icons/boss-*.png and their sharp copies)
import sys;sys.path.insert(0,'/home/user/bake/all');sys.argv=['x']
from icons import *
import wp3
from smooth import go
U='/home/user/game/art/'
F=[]
for x,f,a in(('scythe',wp3.scythe3,0),('crossbow',wp3.crossbow3,-34),('staff',wp3.staff3,-24)):
    (im,),_=shoot(flat_(xf(f(),(0,0,0),R45(a))),yaw=0,W=170,H=170,scale=1.12,tilt=0,hp=None);im=im.crop(im.getbbox());p=U+f'ui/icons/boss-{x}.png';im.save(p);F.append(p)
for p,im in zip(F,go(F)):im.save(p.replace('/ui/','/ui4/'));print(p,im.size)
for p in F:
    for q in(p,p.replace('/ui/','/ui4/')):open(q+'.import','w').write('[remap]\n\nimporter="keep"\n')
