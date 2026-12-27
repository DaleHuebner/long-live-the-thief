# soft-edged grass blades and pebbles for the ground (tiling): red blade, green blade shade, blue pebble, alpha pebble shade. Two points here are one drawn point of the old look
import numpy as np
from PIL import Image,ImageDraw
N=1024;K=8;M=N*K;r=np.random.RandomState(11)
L=[Image.new('L',(M,M),0) for _ in range(4)];D=[ImageDraw.Draw(i) for i in L]
def poly(p,cov,sh,v):
    p=np.asarray(p)
    for ox in(-N,0,N):
        for oy in(-N,0,N):
            q=p+(ox,oy)
            if q[:,0].max()<-4 or q[:,0].min()>N+4 or q[:,1].max()<-4 or q[:,1].min()>N+4:continue
            z=[tuple(a*K) for a in q];D[cov].polygon(z,fill=255);D[sh].polygon(z,fill=int(v*255))
def blade(x,y,L_,lean,w):
    t=np.linspace(0,1,12);cx=x+lean*L_*t**1.7;cy=y-L_*t*(1-.12*abs(lean)*t);hw=w*(1-t)**.8*.5+.12
    for i in range(11):poly([(cx[i]-hw[i],cy[i]),(cx[i+1]-hw[i+1],cy[i+1]),(cx[i+1]+hw[i+1],cy[i+1]),(cx[i]+hw[i],cy[i])],0,1,.28+.72*(t[i]+t[i+1])/2)
def ell(x,y,a,b,v,cov=2,sh=3):
    t=np.linspace(0,2*np.pi,40,endpoint=False);poly(np.stack([x+np.cos(t)*a,y+np.sin(t)*b],1),cov,sh,v)
for _ in range(330):
    x,y=r.rand(2)*N;n=r.randint(3,6);s=r.uniform(.75,1.25)
    for j in np.argsort(-np.abs(np.arange(n)-(n-1)/2)):
        c=j-(n-1)/2;blade(x+c*2.1,y+abs(c)*.4,r.uniform(7,12)*s*(1-.10*abs(c)),c*.24+r.uniform(-.08,.08),2.3*s)
for _ in range(120):
    x,y=r.rand(2)*N;a=r.uniform(2.2,4.8);b=a*r.uniform(.5,.62);ell(x,y+.9,a+.5,b+.5,.05);ell(x,y,a,b,.55);ell(x-a*.15,y-b*.3,a*.62,b*.5,.95)
Image.merge('RGBA',[i.resize((2*N,2*N),Image.BOX) for i in L]).save('/home/user/game/art/deco.png')
