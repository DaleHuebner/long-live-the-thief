# level badges: a shield for Melee, a target with a feather for Ranged, a moon for Magic
from ui3d import *
sh=[(-8,8),(-4,9.2),(0,8.2),(4,9.2),(8,8),(8,0),(5.5,-5.5),(0,-10),(-5.5,-5.5),(-8,0)]
def melee():return [plate((0,0,0),I3,sh,1.3,lambda q,d:WH(d>-1.7,m('steel'),m('inkb')))]+[E((x,y,1.4),.75,m('gold')) for x,y in((-6.6,7),(6.6,7),(0,-8))]
def ranged():return [torus((0,0,0),8.2,1.5,'leaf',Z),K((0,0,.2),(0,0,-.8),7.6,7.6,m('inkb'),hint=(0,1,0)),torus((0,0,.3),7.0,.5,'gold',Z)]+[leaf((k*4.8,7.6,1.4),V(k*.8,.6,0),Z,6.4,2.0,'leaf','moss',0) for k in(-1,1)]+[E((0,8.6,1.7),1.3,m('red'))]
def magic():
    a=np.radians(np.linspace(-215,35,34));o=[K((0,0,.2),(0,0,-.8),8.0,8.0,m('inkb'),hint=(0,1,0)),torus((0,0,0),8.2,.7,'purple',Z)]
    o+=[C(V(np.cos(a[i])*8.4,np.sin(a[i])*8.4,1.0),V(np.cos(a[i+1])*8.4,np.sin(a[i+1])*8.4,1.0),.5+1.7*np.sin(np.pi*i/33),.5+1.7*np.sin(np.pi*(i+1)/33),m('gold')) for i in range(33)]+[plate((4.6,8.4,1.6),rot(0,0,12),star_poly(5,3.6,1.6),.6,'starg')];return o
for n,f in(('melee',melee),('ranged',ranged),('magic',magic)):
    (im,),_=shoot(flat_(f()),yaw=0,W=90,H=90,scale=1.9,tilt=0);im.crop(im.getbbox()).save(f'out/badge-{n}.png')
