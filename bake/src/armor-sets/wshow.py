import sys;from wp import *
from multiprocessing import Pool
def job(n):
    ps={'scythe':scythe,'crossbow':crossbow,'staff':staff}[n]();R=rot(0,0,{'scythe':-0,'crossbow':0,'staff':0}[n]);yaw,ox={'scythe':(-14,-26),'crossbow':(-16,0),'staff':(0,0)}[n]
    if n=='crossbow':ps=xf(ps,(0,0,0),rot(0,-24,-34))
    im=paint(ps,yaw=yaw,W=280,H=280,ss=3,ox=ox,oy=112,H0=(0,40,0));im=im.crop(im.getbbox());im.save(f'/tmp/arm/out/w-{n}.png');return n,im.size
if __name__=='__main__':
    with Pool(3) as p:print(p.map(job,['scythe','crossbow','staff']))
    ims=[Image.open(f'/tmp/arm/out/w-{n}.png') for n in('scythe','crossbow','staff')];z=4;S=Image.new('RGB',(sum(i.width for i in ims)*z+60,max(i.height for i in ims)*z+20),(132,134,142));x=10
    for i in ims:S.paste(i.resize((i.width*z,i.height*z),0),(x,10),i.resize((i.width*z,i.height*z),0));x+=i.width*z+20
    S.save('/tmp/arm/out/weapons.png');print(S.size)
