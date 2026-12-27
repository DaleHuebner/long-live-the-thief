import sys,json;sys.path.insert(0,'/home/user/bake/all')
import numpy as np
from trees import *
from rocks import ROCK
from flora import foliage,hearts,stampall,outline,RL
from PIL import Image
import flora;flora.BOT[0]=52;flora.bigger(3);flora.LEAF[0]=3
# everything is drawn at two points for one point of the old look. `python3 bake_flora.py AREA [small]`: small draws only bushes and tufts
i=int(sys.argv[1]);O='/home/user/game/art/flora/';info=json.load(open(O+f'info{i}.json'))
def sv(n,r):im,ft=r;im.save(O+n+'.png');info[n]=[im.size[0],im.size[1],int(ft[0]),int(ft[1])]
W_=sys.argv[2:] or ['tree','rock','small']   # which kinds to draw
if 'tree' in W_:
    sp=TREE[i-1]('tree')
    for k,y in enumerate((30,150,262)):sv(f'tree{i}_{k}',make(sp,3.0,tilt=36,yaw=y,seed=1+k,flip=False))
if 'rock' in W_:
    sv(f'stump{i}',make(TREE[i-1]('stump'),3.0,tilt=36))
    sv(f'rock{i}_0',make(ROCK[i-1](True),3.0,tilt=36));sv(f'rock{i}_1',make(ROCK[i-1](True),3.0,tilt=36,flip=True));sv(f'empty{i}',make(ROCK[i-1](False),3.0,tilt=36))
if 'small' not in W_:json.dump(info,open(O+f'info{i}.json','w'));sys.exit()
# bushes 10,11 and tufts 20-25, drawn straight from the front
def bush(cl,w,h,seed):
    cl=[(tuple(2*a for a in c[0]),tuple(2*a for a in c[1]),*c[2:]) for c in cl];w*=2;h*=2
    w*=2;h*=2;cl=[(tuple(2*a for a in c[0]),tuple(2*a for a in c[1]),*c[2:]) for c in cl]   # leaves are drawn twice as large and shrunk
    img=np.zeros((h,w,4),np.uint8);oz=np.full((h,w),-1e9);c2=[((c[0][0]-w/2,c[0][1],c[0][2]),c[1],*c[2:]) for c in cl];S_=foliage(c2,0,0,w,h,0,-h/2,1.0,seed);hearts(img,oz,c2,0,0,w,h,0,-h/2,1.0,RL);stampall(img,oz,S_,RL);im=Image.fromarray(outline(outline(img))).convert('RGBa').resize((w//2,h//2),Image.BOX).convert('RGBA');b=im.getbbox();im=im.crop(b);return im,(im.width//2,im.height-6)
RA={1:('pine','moss'),2:('lich','moss'),3:('eb','eb'),4:('gh','gh'),5:('gl','glE'),6:('nebP','nebB')}[i]
sv(f's{i}_10',bush([((26,16,0),(17,13,10),RA[0],'oval',2.3),((48,14,2),(19,12,10),RA[0],'oval',2.3),((36,20,6),(12,8,8),RA[1],'oval',1.8)],74,44,3+i))
sv(f's{i}_11',bush([((18,11,0),(13,9,8),RA[1],'oval',2.3),((32,10,2),(12,8,8),RA[0],'oval',2.2)],50,32,7+i))
TC={1:['#1b4a32','#2f743c','#58a04a','#9ccc62'],2:['#4a5a58','#6c7f74','#93a48c','#c6d0ae'],3:['#1a2a50','#2f5590','#4c9ccc','#a4ecff'],4:['#271d50','#4a3b88','#7a68bc','#b7a6ee'],5:['#7d8036','#a8a03e','#d4c454','#f8f09a'],6:['#1a1a4c','#34388a','#5e66c4','#a9b0f6']}[i]
FC={1:['#f3f0e0','#f6c94e','#e98aa6'],2:['#e8edf0','#b9c8f0','#d8dcff'],3:['#a4ecff','#c9f6ff','#7ad8ff'],4:['#e6daff','#c9a6ff','#ffffff'],5:['#ffffff','#ff9a5a','#ffd23e'],6:['#fff6c0','#e080ff','#ffffff']}[i]
hx=lambda c:tuple(int(c[a:a+2],16) for a in(1,3,5))+(255,)
from PIL import ImageDraw
for k in range(6):   # tufts: tapered blades with soft edges, some with flowers
    r=np.random.default_rng(100*i+k);w,h=(40,32) if k<4 else (54,42);K=8;im=Image.new('RGBA',(w*K,h*K),hx(TC[0])[:3]+(0,));d=ImageDraw.Draw(im);nb=5+k%3+(2 if k>3 else 0);tops=[]
    d.ellipse([(w/2-nb*1.25)*K,(h-6)*K,(w/2+nb*1.25)*K,(h-2)*K],fill=hx(TC[0]))
    for j in sorted(range(nb),key=lambda j:-abs(j-(nb-1)/2)):
        c=j-(nb-1)/2;L=r.uniform(11,18) if k<4 else r.uniform(15,26);L*=1-.06*abs(c);ln=c*.15+r.uniform(-.08,.08);x0=w/2+c*2.1;y0=h-3.5;t=np.linspace(0,1,9);cx=x0+ln*L*t**1.7;cy=y0-L*t;hw=1.5*(1-t)**.8+.15
        for q in range(8):
            z=(t[q]+t[q+1])/2;a_,b_=TC[1+min(int(z*2),1)],TC[2+min(int(z*2),1)];f=z*2-int(z*2);co=tuple(int(m*(1-f)+n*f) for m,n in zip(hx(a_),hx(b_)))
            d.polygon([((cx[q]-hw[q])*K,cy[q]*K),((cx[q+1]-hw[q+1])*K,cy[q+1]*K),((cx[q+1]+hw[q+1])*K,cy[q+1]*K),((cx[q]+hw[q])*K,cy[q]*K)],fill=co)
        tops.append((cy[-1],cx[-1]))
    if k in(2,3,5):
        for n,(y,x) in enumerate(tops[1:None if k==5 else 4:2]):
            y=max(y,6);x=min(max(x,6),w-6);c=hx(FC[(n+k)%3]);e=tuple(int(v*.72) for v in c[:3])+(255,);R=2.0
            for co,g in((e,.55),(c,0)):
                for p in range(5):an=p*1.2566+n;px,py=x+np.sin(an)*2.1,y-np.cos(an)*1.9;d.ellipse([(px-R-g)*K,(py-R-g)*K,(px+R+g)*K,(py+R+g)*K],fill=co)
            q=hx('#fff6c0') if c!=hx('#fff6c0') else hx('#f0b040');d.ellipse([(x-1.3)*K,(y-1.3)*K,(x+1.3)*K,(y+1.3)*K],fill=q)
    im=im.convert('RGBa').resize((w,h),Image.BOX).convert('RGBA');sv(f's{i}_{20+k}',(im,(w//2,h-4)))
json.dump(info,open(O+f'info{i}.json','w'));print(i,info)
