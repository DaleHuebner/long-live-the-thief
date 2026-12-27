# window frames and slots for each bag, drawn pixel by pixel (they stretch: corners stay, edges repeat)
import numpy as np
from PIL import Image
hx=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
rng=np.random.default_rng(4)
def new(w,h):return np.zeros((h,w,4),np.uint8)
def put(a,mask,c):a[mask]=hx(c)+(255,)
def save(a,n,z=1):Image.fromarray(a).save(f'out/{n}.png')
def frame(kind,N=72,S=24):
    a=new(N,N);y,x=np.mgrid[0:N,0:N];d=np.minimum.reduce([x,y,N-1-x,N-1-y]);r=lambda R:~((np.minimum(x,N-1-x)<R)&(np.minimum(y,N-1-y)<R)&(np.hypot(R-.5-np.minimum(x,N-1-x),R-.5-np.minimum(y,N-1-y))>R))
    lit=(y<=x)&(y<N-1-x)|(x<y)&(x<N-1-y);ns=np.tile(rng.random((24,24)),(3,3))
    if kind=='melee':
        ok=r(5);put(a,ok,'#7a4a28');put(a,ok&(ns<.16),'#6b3f22');put(a,ok&(ns>.90),'#8a5731');put(a,ok&(d<3)&lit,'#a9713f');put(a,ok&(d<3)&~lit,'#4b2915');put(a,ok&(d<1),'#1d0f0a')
        t=np.where(np.minimum(y,N-1-y)<np.minimum(x,N-1-x),x,y);put(a,(d==6)&(t%6<4),'#e6c27c');put(a,(d==7)&(t%6<4),'#4b2915')
        put(a,d>=11,'#2a1710');put(a,d==11,'#170b07');put(a,(d>=12)&(ns<.10),'#321c13')
        cx,cy=np.minimum(x,N-1-x),np.minimum(y,N-1-y);c=(cx<20)&(cy<20)&((cx<11)|(cy<11))&(cx+cy<30)&r(4);put(a,c,'#8e97a8');put(a,c&((cx<2)|(cy<2)),'#c9d2de');e=c&(((cx==10)&(cy>10))|((cy==10)&(cx>10))|(cx+cy==29));put(a,e,'#4b5264');put(a,(cx==0)&(cy<20)&r(4)|(cy==0)&(cx<20)&r(4),'#171a24')
        for px,py in((5,5),(15,5),(5,15)):
            q=(np.abs(cx-px)<=1)&(np.abs(cy-py)<=1);put(a,q,'#dfe6ee');put(a,(cx==px+1)&(cy==py+1),'#4b5264')
    if kind=='ranged':
        ok=r(7);put(a,ok,'#24452f');put(a,ok&(ns<.15),'#1e3a28');put(a,ok&(ns>.9),'#2e5439');put(a,ok&(d<2),'#d9a441');put(a,ok&(d<1),'#1a1408');put(a,(d==2)&ok,'#8a5f1f')
        t=np.where(np.minimum(y,N-1-y)<np.minimum(x,N-1-x),x,y);k=t%12;put(a,(d>=4)&(d<=9)&((np.abs(k-(d-4)*1.1-2)<1.1)|(np.abs(k-(9-d)*1.1-2)<1.1)),'#c89458');put(a,(d>=11),'#1b2016');put(a,(d==11),'#0c0f0a');put(a,(d==10),'#d9a441');put(a,(d>=12)&(ns<.10),'#22281b')
        cx,cy=np.minimum(x,N-1-x),np.minimum(y,N-1-y);c=(cx<17)&(cy<17)&r(7);put(a,c,'#5c3a20');put(a,c&((cx<2)|(cy<2)),'#8a5a32');put(a,c&((cx==16)|(cy==16)),'#d9a441');put(a,~r(7)&False,'#000000')
        g=c&(np.abs(cx-cy)<=np.clip((cx+cy-6)*.35,0,4))&(cx+cy>=6)&(cx+cy<=22);put(a,g,'#aeb9c6');put(a,g&(cx<cy),'#e3e9ef');put(a,c&(np.abs(cx-cy)<=0)&(cx+cy>22)&(cx+cy<31),'#c89458');put(a,((d==0)&r(7)),'#1a1408')
    if kind=='magic':
        ok=r(12);put(a,ok,'#4b2c86');put(a,ok&(ns<.14),'#43277a');put(a,ok&(ns>.96),'#ffe08a');put(a,ok&(d<3),'#e2ac3f');put(a,ok&(d<1),'#1a0f2e');put(a,ok&(d==2),'#9a6a1e');R=~r(12)
        rr=np.hypot(12-.5-np.minimum(x,N-1-x),12-.5-np.minimum(y,N-1-y));cn=(np.minimum(x,N-1-x)<12)&(np.minimum(y,N-1-y)<12);put(a,cn&(rr<=12)&(rr>11),'#1a0f2e');put(a,cn&(rr<=11)&(rr>10),'#e2ac3f');put(a,cn&(rr<=10)&(rr>9),'#9a6a1e')
        put(a,(d==9)&ok,'#8d63d6');put(a,(d>=11),'#1c1338');put(a,(d==10),'#e2ac3f');put(a,(d>=12)&(ns>.992),'#4a3a8c')
        cx,cy=np.minimum(x,N-1-x),np.minimum(y,N-1-y);ax,ay=np.abs(cx-11),np.abs(cy-11);c=(ax+ay<=9);put(a,c,'#1a0f2e');st=(ax*ay<=2.2)&(ax+ay<=8);put(a,st,'#ffd75e');put(a,st&(ax+ay<=2),'#fffbe0')
    save(a,f'frame-{kind}')
def slot(kind,w,h,n):
    a=new(w,h);y,x=np.mgrid[0:h,0:w];d=np.minimum.reduce([x,y,w-1-x,h-1-y]);cx,cy=np.minimum(x,w-1-x),np.minimum(y,h-1-y)
    if kind=='melee':
        ok=cx+cy>=2;put(a,ok,'#1a1013');put(a,ok&(d==1),'#8e97a8');put(a,ok&(d==1)&((y==1)|(x==1)),'#c3ccd8');put(a,ok&(d==2),'#4b5264');put(a,d>=3,'#46322d');put(a,(d>=3)&(y<h*.34),'#392824');put(a,(d==3)&((y==3)|(x==3)),'#1a0f0e');put(a,(d>=3)&(y>h-9),'#543d36')
        for p in((3,3),):
            q=(np.abs(cx-p[0])<=1)&(np.abs(cy-p[1])<=1);put(a,q,'#8e97a8');put(a,(cx==3)&(cy==3),'#e8eef4')
    if kind=='ranged':
        R=6 if h<w*1.4 else w//2;ok=~((cx<R)&(y>h-1-R)&(np.hypot(R-.5-cx,R-.5-(h-1-y))>R))&(cx+y>=1);inner=np.zeros_like(ok);inner[1:-1,1:-1]=ok[2:,1:-1]&ok[:-2,1:-1]&ok[1:-1,2:]&ok[1:-1,:-2];in2=np.zeros_like(ok);in2[1:-1,1:-1]=inner[2:,1:-1]&inner[:-2,1:-1]&inner[1:-1,2:]&inner[1:-1,:-2]
        in3=np.zeros_like(ok);in3[1:-1,1:-1]=in2[2:,1:-1]&in2[:-2,1:-1]&in2[1:-1,2:]&in2[1:-1,:-2]
        put(a,ok,'#140d08');put(a,inner,'#9a6838');put(a,in2,'#5c3a20');put(a,in3,'#3d3a26');put(a,in3&(y<h*.34),'#302d1e');put(a,in3&(y>h*.76),'#4a462f');put(a,ok&(y<4),'#d9a441');put(a,ok&((y==0)|(y==4)),'#140d08');put(a,ok&(y==3),'#8a5f1f')
    if kind=='magic':
        rr=np.hypot(x-(w-1)/2,y-(h-1)/2);R=w/2;put(a,rr<=R,'#1a0f2e');put(a,rr<=R-1,'#e2ac3f');put(a,(rr<=R-1)&(x+y>w),'#a8741f');put(a,rr<=R-2.4,'#1a0f2e');put(a,rr<=R-3.4,'#4a3788');put(a,(rr<=R-3.4)&(np.hypot(x-(w-1)/2,y-(h-1)/2-4)>R-5),'#392a6c')
        put(a,(np.abs(x-w*.30)+np.abs(y-h*.28)<1),'#cdb8ff')
    save(a,n)
for k in('melee','ranged','magic'):frame(k)
slot('melee',44,44,'slot-melee');slot('ranged',44,44,'slot-ranged');slot('ranged',44,40,'slot-pocket');slot('ranged',44,66,'slot-tall');slot('magic',44,44,'slot-magic')
S=Image.new('RGB',(1200,450),(120,120,125));X=10
for n in('frame-melee','frame-ranged','frame-magic'):b=Image.open(f'out/{n}.png').resize((288,288),0);S.paste(b,(X,10),b);X+=300
X=10
for n in('slot-melee','slot-ranged','slot-pocket','slot-tall','slot-magic','badge-melee','badge-ranged','badge-magic'):b=Image.open(f'out/{n}.png');b=b.resize((b.width*2,b.height*2),0);S.paste(b,(X,305),b);X+=b.width+20
S.save('out/chrome.png')
