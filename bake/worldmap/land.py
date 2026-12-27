# the six area scenes: a painted backdrop, a ground with grass and a path, then trees, rocks, bushes and people placed by distance
import numpy as np,sys,json,math
from PIL import Image,ImageDraw
from flora import RL,SH,foliage,hearts,stampall,outline,hexr
W,H=960,540;hx=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5));Y,X=np.mgrid[0:H,0:W]
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.;BY=np.tile(B4,(H//4+1,W//4+1))[:H,:W]
def ramp(cols,v,dz=.9):n=len(cols)-1;i=np.clip(np.floor(v*n+BY*dz+(1-dz)*.5),0,n).astype(int);return np.array([hx(c) for c in cols],np.uint8)[i]
def vn(seed,fx,fy):   # smooth noise at any coordinates
    g=np.random.default_rng(seed).random((97,97));ix,iy=np.floor(fx).astype(int),np.floor(fy).astype(int);tx,ty=fx-ix,fy-iy;tx,ty=tx*tx*(3-2*tx),ty*ty*(3-2*ty);G=lambda a,b:g[a%97,b%97]
    return (G(iy,ix)*(1-tx)+G(iy,ix+1)*tx)*(1-ty)+(G(iy+1,ix)*(1-tx)+G(iy+1,ix+1)*tx)*ty
def noise(seed,sx,sy):return .62*vn(seed,X/sx,Y/sy)+.38*vn(seed+1,X/sx*2.3,Y/sy*2.3)
def ridge(seed,base,amp,s=60):x=np.arange(W);z=np.zeros(W);n=.58*vn(seed,x/s,z)+.27*vn(seed+1,x/s*2.7,z)+.15*vn(seed+2,x/s*8,z);return base-amp*n
def draw(a,fn):im=Image.fromarray(a);fn(ImageDraw.Draw(im));a[:]=np.array(im)
def glow(a,cx,cy,r,c,k=.8,sq=1.,steps=6):
    v=np.clip(1-np.hypot(X-cx,(Y-cy)/sq)/r,0,1)**1.3*k;s=np.clip(np.floor(v*steps+BY*.9)/steps,0,1)[...,None];a[:]=(a*(1-s)+np.array(hx(c))*s).astype(np.uint8)
def fogband(a,cy,h,c,k,seed,sx=110,sy=16):
    f=np.clip(1-np.abs(Y-cy)/h,0,1)*np.clip(noise(seed,sx,sy)*1.7-.25,0,1)*k;s=np.clip(np.floor(f*7+BY*.9)/7,0,1)[...,None];a[:]=(a*(1-s)+np.array(hx(c))*s).astype(np.uint8)
def stars(a,n,seed,top,cols=('#ffffff','#cfd8ff','#ffe9a8'),x0=0,x1=W):
    r=np.random.default_rng(seed)
    for _ in range(n):
        x,y=int(r.integers(max(x0,2),x1-2)),int(r.integers(2,top));c=hx(cols[r.integers(0,len(cols))]);a[y,x]=c
        if r.random()<.10:a[y-1:y+2,x]=c;a[y,x-1:x+2]=c
class Land:
    def __init__(s,a,hz,seed):s.a=a;s.hz=hz;s.seed=seed;s.dep=np.clip((Y-hz)/(H-hz),0,1);s.v=70*np.log(1+s.dep*7);s.mask=Y>=hz;s.items=[];s.keep=np.zeros((H,W),bool)
    def scale(s,y):return .40+.66*np.clip((y-s.hz)/(H-60-s.hz),0,1.15)
    def ground(s,cols,edge=None,contrast=1.):
        if edge is not None:s.mask=Y>=edge[None]
        n=.55*vn(s.seed,X/70,s.v/9)+.30*vn(s.seed+3,X/24,s.v/4)+.15*vn(s.seed+5,X/7,s.v/1.6);v=np.clip((n-.5)*1.9*contrast+.44+s.dep*.10,0,1);s.n=n;s.a[s.mask]=ramp(cols,v,.35)[s.mask]
    def path(s,cx,wd,cols,edgec,pebble=None):   # cx, wd: functions of depth 0..1
        d=s.dep;c=np.vectorize(cx)(d[:,0])[:,None];w=np.vectorize(wd)(d[:,0])[:,None];rag=(vn(s.seed+11,X/13,s.v/3.2)-.5)*(8+34*d)+(vn(s.seed+12,X/4,s.v/1.2)-.5)*(3+10*d);e=np.abs(X-c)+rag;p=s.mask&(e<w);rim=s.mask&(e>=w)&(e<w+1.5+3*d);n=.6*vn(s.seed+13,X/40,s.v/5)+.4*vn(s.seed+14,X/9,s.v/1.8)
        s.a[p]=ramp(cols,np.clip((n-.5)*1.9+.5,0,1),.3)[p];s.a[rim]=hx(edgec);s.p=p;s.keep|=p;return p
    def water(s,cx,wd,cols,bank,glints,seed=5):
        d=s.dep;c=np.vectorize(cx)(d[:,0])[:,None];w=np.vectorize(wd)(d[:,0])[:,None];rag=(vn(seed,X/15,s.v/4)-.5)*(5+20*d);e=np.abs(X-c)+rag;p=s.mask&(e<w);b=s.mask&(e>=w)&(e<w+2+6*d);s.a[b]=hx(bank[0]);b2=s.mask&(e>=w)&(e<w+1+2.5*d);s.a[b2]=hx(bank[1])
        fl=vn(seed+2,X/26+np.sin(s.v*.6),s.v/1.7);v=np.clip(.25+.55*(e/np.maximum(w,1))*0+.55*(fl-.3)+.18*np.sin(s.v*2.6+X*.05),0,1);s.a[p]=ramp(cols,v,.25)[p];s.keep|=p|b;s.w=p
        r=np.random.default_rng(seed);ys,xs=np.where(p)
        for i in r.integers(0,len(ys),glints):
            y,x=ys[i],xs[i];k=1+int(d[y,0]*2);q=hx(('#ffffff','#fff3c0','#cfeaff')[i%3]);
            if 2<x<W-6:s.a[y,x-k:x+k+1]=np.where(p[y,x-k:x+k+1][:,None],q,s.a[y,x-k:x+k+1])
    def tufts(s,n,cols,seed,h=(2,7),where=None,flowers=None,fl_p=.05):   # little blades of grass, larger toward the viewer
        r=np.random.default_rng(seed);P=[]
        for _ in range(n):
            y=int(s.hz+3+(H-s.hz-4)*r.random()**.85);x=int(r.integers(3,W-4))
            if not s.mask[y,x] or s.keep[y,x]:continue
            if where is not None and not where(x,y):continue
            P.append((y,x))
        for y,x in sorted(P):
            d=s.dep[y,0];hh=h[0]+(h[1]-h[0])*d;k=1 if d<.35 else (2 if d<.8 else 2);nb=int(3+3*d);s.a[y,max(0,x-nb//2-1):x+nb//2+2]=hx(cols[0])
            for j in range(nb):
                bx=x+j-nb//2;L=int(hh*r.uniform(.55,1.1));ln=(j-nb/2)*.35
                for t in range(L):
                    q=int(round(bx+ln*t/max(L,1)*1.6));yy=y-t
                    if 0<=yy<H and 0<=q<W:s.a[yy,q]=hx(cols[min(1+int(t/max(L-1,1)*(len(cols)-1.01)),len(cols)-1)])
            if flowers and r.random()<fl_p*2:
                c=flowers[int(r.integers(0,len(flowers)))];yy=y-int(hh)-1;z=1 if d<.45 else 2
                if 2<yy<H-3 and 3<x<W-4:
                    s.a[yy-z+1:yy+z,x-z:x+z+1]=hx(c);s.a[yy-z:yy+z+1,x-z+1:x+z]=hx(c);s.a[yy,x]=hx('#fff6c0')
    def pebbles(s,n,cols,seed,where=None):
        r=np.random.default_rng(seed)
        def f(dr):
            for _ in range(n):
                y=int(s.hz+4+(H-s.hz-6)*r.random()**.8);x=int(r.integers(4,W-5))
                if not s.mask[y,x] or(where is not None and not where(x,y)):continue
                k=(1+3.2*s.dep[y,0])*r.uniform(.6,1.25);dr.ellipse([x-k*1.5,y-k*.8,x+k*1.5,y+k*.8],fill=hx(cols[0]));dr.ellipse([x-k*1.4,y-k*.95,x+k*.9,y+k*.35],fill=hx(cols[1]));
                if k>1.6:dr.line([(x-k*.8,y-k*.65),(x+k*.1,y-k*.75)],fill=hx(cols[2]))
        draw(s.a,f)
    def put(s,im,foot,x,y,haze=0,flip=False,shadow=1.,sw=None,z=0):
        im=im if isinstance(im,Image.Image) else Image.open(im);im=im.convert('RGBA');fx,fy=foot if foot else (im.width//2,im.height)
        if flip:im=im.transpose(0);fx=im.width-fx
        s.items.append((y+z,im,int(x-fx),int(y-fy),haze,x,y,(sw or im.width*.5)*shadow))
    def paste(s,hazec,shc,sk=.42,front=None):
        for zz,im,x,y,hz,cx,cy,sw in sorted(s.items,key=lambda q:q[0]):
            if sw>0:
                e=((X-cx-sw*.10)/(sw*.62))**2+((Y-cy+1)/(sw*.62*.23))**2;q=(e<1)&(Y>=s.hz-2);k=np.where(e<.62,sk,sk*.55)[...,None];s.a[q]=(s.a*(1-k)+np.array(hx(shc))*k).astype(np.uint8)[q]
            A=np.array(im);y0,x0=max(0,y),max(0,x);y1,x1=min(H,y+A.shape[0]),min(W,x+A.shape[1])
            if y1<=y0 or x1<=x0:continue
            S_=A[y0-y:y1-y,x0-x:x1-x];q=S_[...,3]>127;c=S_[...,:3]*(1-hz)+np.array(hx(hazec))*hz;s.a[y0:y1,x0:x1][q]=c.astype(np.uint8)[q]
def bush(cl,w,h,seed=1,ramps=RL,ol=(23,17,31),foot=None):   # leafy clumps without a trunk; units are pixels
    img=np.zeros((h,w,4),np.uint8);oz=np.full((h,w),-1e9);c2=[((c[0][0]-w/2,c[0][1],c[0][2]),c[1],*c[2:]) for c in cl];oy=h/2
    args=(0,0,w,h,0,-0,1.0);S_=foliage(c2,0,0,w,h,0,-h/2,1.0*1,seed);S2=[]
    hearts(img,oz,c2,0,0,w,h,0,-h/2,1.0,ramps);stampall(img,oz,S_,ramps);im=Image.fromarray(outline(img,ol));return im.crop(im.getbbox())
FT={}
for i in range(1,7):FT.update(json.load(open(f'out/foot-{i}.json')))
def near(nm,s):k=min((2.72,1.95,1.25),key=lambda q:abs(q/2.72-s));return f'out/{nm}@{k}.png',tuple(FT[f'{nm}@{k}'])
HW='/mnt/project-files/design/class-ui/holding-weapons-with-capes/';EN='/mnt/project-files/design/enemy-sprites/game-size/'
import os
def hero(L,nm,x,y,flip=False):
    if os.environ.get('NOHERO'):return
    im=Image.open(HW+nm+'.png').convert('RGBA');A=np.array(im)[...,3]>0;b=A[int(A.shape[0]*.93):].any(0);xs=np.where(b)[0];L.put(im,(int(xs.mean()),im.height-3),x,y,0,flip,1.,70)
def thing(L,nm,x,y,flip=False,haze=None,k=None,**kw):
    s=L.scale(y) if k is None else k;f,ft=near(nm,s);w=Image.open(f).width;L.put(f,ft,x,y,max(0,.55*(1-s)-.08) if haze is None else haze,flip,1.,w*(.46 if nm[0]=='t' else .95 if nm[0] in 're' else .9),**kw)
def save(a,i):Image.fromarray(a).save(f"out/area-{i}{'-empty' if os.environ.get('NOHERO') else ''}.png")
