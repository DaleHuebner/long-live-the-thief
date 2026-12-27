"""what the big map needs to come alive: game/art/maps/land_mask.webp, three pictures under each other
(1: areas 1 2 3, 2: areas 4 5 6, 3: water, lights, clouds). Run it again when world.webp changes."""
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
B='/home/user/game/art/maps/';W,H=800,520;K=W/1600
im=np.asarray(Image.open(B+'world.webp').convert('RGB').resize((W,H),Image.LANCZOS)).astype(float);r,g,b=im[...,0],im[...,1],im[...,2]
PO={2:[(-60,-60),(588,-60),(580,60),(610,180),(640,290),(605,370),(592,430),(588,505),(525,528),(430,500),(290,492),(120,512),(40,490),(-60,490)],
1:[(-60,490),(40,490),(120,512),(290,492),(430,500),(525,528),(522,640),(582,690),(588,850),(530,900),(466,960),(466,1100),(-60,1100)],
4:[(588,-60),(1092,-60),(1100,100),(1105,300),(1108,372),(1015,405),(1012,522),(960,522),(840,512),(700,492),(588,470),(592,430),(605,370),(640,290),(610,180),(580,60)],
3:[(588,470),(700,492),(840,512),(960,522),(1046,520),(1062,590),(1046,680),(1046,830),(1040,900),(1034,960),(1030,1100),(466,1100),(466,960),(530,900),(588,850),(582,690),(522,640),(525,528),(588,505)],
5:[(1092,-60),(1660,-60),(1660,420),(1570,480),(1500,496),(1440,478),(1405,428),(1240,432),(1215,500),(1046,520),(1012,522),(1015,405),(1108,372),(1105,300),(1100,100)],
6:[(1660,420),(1570,480),(1500,496),(1440,478),(1405,428),(1240,432),(1215,500),(1046,520),(1062,590),(1046,680),(1046,830),(1040,900),(1034,960),(1030,1100),(1660,1100)]}
rng=np.random.default_rng(4)
def noise(h,w,f,s=1):   # smooth, and it goes on without a seam
    a=np.zeros((h,w));k=1.
    for o in range(4):
        n=f*2**o;q=np.random.default_rng(s*10+o).random((n,n));a+=k*nd.map_coordinates(q,np.meshgrid(np.arange(h)/h*n,np.arange(w)/w*n,indexing='ij'),order=3,mode='grid-wrap');k*=.5
    a-=a.min();return a/a.max()
wx=(noise(H,W,14,1)-.5)*22;wy=(noise(H,W,14,2)-.5)*22;Y,X=np.meshgrid(np.arange(H),np.arange(W),indexing='ij');A={}
for a,p in PO.items():
    q=Image.new('L',(W+80,H+80));ImageDraw.Draw(q).polygon([(x*K+40,y*K+40) for x,y in p],fill=255);A[a]=nd.gaussian_filter(nd.map_coordinates(np.asarray(q).astype(float)/255,[Y+40+wy,X+40+wx],order=1),3.)
S=sum(A.values())+1e-6;A={a:v/S for a,v in A.items()}
# the sea: blue, and joined to the edge of the picture. The river: blue in the green
blue=nd.binary_opening((b>r*1.45)&(b>g*1.0)&(b>55),iterations=1);land=np.zeros((H,W),bool)
lum=nd.gaussian_filter(.3*r+.6*g+.1*b,1.2);foam=nd.binary_dilation(lum>120,iterations=1)
lab,n=nd.label((b>r*1.6)&(g>r*1.2)&(g>30)&~foam);e=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0};sea=np.isin(lab,list(e))
sea=nd.binary_opening(sea,iterations=2);sea=nd.binary_dilation(sea,iterations=3)
riv=(b>g*1.05)&(b>r*1.7)&(b>95)&((A[1]>.5)|((A[2]>.4)&(Y>200*1.0)&(X>125)&(X<180)));riv=nd.binary_closing(nd.binary_opening(riv),iterations=2)
wat=nd.gaussian_filter((sea|riv).astype(float),1.2)
warm=np.clip((r-215)/30,0,1)*np.clip((g-140)/40,0,1)*np.clip((175-b)/50,0,1);cyan=np.clip((b-200)/40,0,1)*np.clip((g-170)/40,0,1)*np.clip((190-r)/50,0,1)*(A[3]>.4)
cry=np.clip((r-150)/40,0,1)*np.clip((b-215)/30,0,1)*np.clip((190-g)/60,0,1)*(A[6]>.4)
li=warm*(1-.75*A[5]-.6*A[1])*(1-sea)+cyan*.8+cry*.7;li=np.clip(nd.gaussian_filter(li,2.2)*2.4+li*.3,0,1)
f=lambda *q:np.dstack([np.clip(v*255,0,255).astype(np.uint8) for v in q])
o=np.vstack([f(A[1],A[2],A[3]),f(A[4],A[5],A[6]),f(wat,li,np.zeros((H,W)))])
Image.fromarray(o).save(B+'land_mask.webp',lossless=True)
n=noise(256,256,4,3);m=noise(256,256,8,5);Image.fromarray(f(n,m,n*0)).save(B+'land_cloud.webp',lossless=True)
v=im/255;c=[(1,.3,.3),(.3,1,.3),(.3,.3,1),(1,1,.2),(.2,1,1),(1,.2,1)]
t=v*.5+sum(A[i+1][...,None]*np.array(c[i])*.35 for i in range(6));t=np.where(wat[...,None]>.5,t*.4+np.array([0,.3,.6]),t);t=t+li[...,None];Image.fromarray((np.clip(t,0,1)*255).astype(np.uint8)).resize((1600,1040)).save('/tmp/mask.png')
