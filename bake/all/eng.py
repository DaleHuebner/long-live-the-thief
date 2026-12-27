import numpy as np
from PIL import Image
V=lambda *a:np.array(a,float)
def nrm(v):v=np.asarray(v,float);return v/np.linalg.norm(v)
def rot(yaw=0,pitch=0,roll=0):
    y,p,r=np.radians([yaw,pitch,roll]);cy,sy,cp,sp,cr,sr=np.cos(y),np.sin(y),np.cos(p),np.sin(p),np.cos(r),np.sin(r)
    return np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cp,-sp],[0,sp,cp]])@np.array([[cr,-sr,0],[sr,cr,0],[0,0,1]])
def frame(d,n):  # columns: x=side, y=along d, z=facing n
    y=nrm(d);z=np.asarray(n,float);z=nrm(z-y*np.dot(z,y));return np.stack([np.cross(y,z),y,z],1)
class P:
    def __init__(s,c,R,rad,f,mat,k=.8):s.c=np.asarray(c,float);s.R=np.eye(3) if R is None else R;s.rad=rad;s.f=f;s.mat=mat;s.k=k
    def loc(s,p):return (p-s.c)@s.R
    def d(s,p):return s.f(s.loc(p))
def E(c,r,mat,R=None):
    r=np.array(r if np.ndim(r) else [r]*3,float)
    def f(p):
        q=np.linalg.norm(p/r,axis=-1);g=np.linalg.norm(p/(r*r),axis=-1);return np.where(g>1e-9,q*(q-1)/np.maximum(g,1e-9),-r.min())
    f.kind=('E',r)
    return P(c,R,r.max()+.5,f,mat,.8)
def I(c,r,mat,R,at,size,off=.10):
    """iris: a round piece of skin lying a hair above the ball (c,r), so the white can never show through it from any side"""
    r=np.array(r,float);ball=E((0,0,0),r,0).f;at=np.array(at,float);size=np.array(size,float)
    def f(p):
        d=ball(p);q=np.linalg.norm((p[...,:2]-at)/size,axis=-1);return np.maximum(np.maximum(d-off,-d-.05),np.where(p[...,2]>0,(q-1)*size.min(),1.))
    f.kind=('I',r,at,size,off)
    return P(c,R,r.max()+.5,f,mat,.8)
EYE=dict(w=1.02,z=.50,iw=.60,ih=.80,ix=.06,iy=.05)
def eye(c,R,k,eh,white,iris,pup=1.):   # the white of an eye and its iris
    r=(EYE['w'],eh,EYE['z']);w=E(c,r,white,R);w.f.kind=('E',np.array(r,float),.22);return [w,I(c,r,iris,R,(-k*EYE['ix'],eh*EYE['iy']),(EYE['iw']*pup,eh*EYE['ih']*pup))]
def C(a,b,r1,r2,mat):
    a,b=np.asarray(a,float),np.asarray(b,float);m=(a+b)/2;ba=b-a;L=ba@ba
    def f(p):
        q=p+m-a;t=np.clip(q@ba/max(L,1e-9),0,1);return np.linalg.norm(q-t[...,None]*ba,axis=-1)-(r1+(r2-r1)*t)
    f.kind=('C',a-m,b-m,r1,r2)
    return P(m,None,np.sqrt(L)/2+max(r1,r2)+.5,f,mat,.8)
def B(c,h,rd,mat,R=None):
    h=np.array(h,float)
    def f(p):
        q=np.abs(p)-(h-rd);return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-rd
    f.kind=('B',h,rd)
    return P(c,R,np.linalg.norm(h)+.5,f,mat,.95)
def K(top,bot,rt,rb,mat,folds=0,amp=0,sq=1.,ph=0,curve=1.,hint=(0,0,1)):  # cone/skirt, open shape with folds
    top,bot=np.asarray(top,float),np.asarray(bot,float);L=np.linalg.norm(top-bot);R=frame(top-bot,hint);m=(top+bot)/2
    def f(p):
        h=np.clip(.5-p[...,1]/L,0,1);x,z=p[...,0],p[...,2]/sq;rr=np.hypot(x,z);a=np.arctan2(z,x)
        r=rt+(rb-rt)*h**curve+amp*h*np.cos(folds*a+ph);return np.maximum((rr-r)*.75*min(1,sq),np.abs(p[...,1])-L/2)
    f.kind=('K',L,rt,rb,folds,amp,sq,ph,curve)
    return P(m,R,np.hypot(L/2,max(rt,rb)+amp)+.5,f,mat,.7)
def F(c,R,rad,f,mat,k=.6):return P(c,R,rad,f,mat,k)
def render(prims,yaw=35,tilt=14,W=80,H=80,ox=0,oy=0,ss=3,light=(-.3,.72,.72),scale=1.):
    Rc=rot(yaw,0,0);t=np.radians(tilt)
    right=V(1,0,0)@Rc;up=V(0,np.cos(t),-np.sin(t))@Rc;back=V(0,np.sin(t),np.cos(t))@Rc  # char-space camera axes (row@R = R^T v)
    n=W*ss;m=H*ss
    u=((np.arange(n)+.5)/ss-W/2-ox)/scale;v=(H/2-(np.arange(m)+.5)/ss-oy)/scale
    U,Vv=np.meshgrid(u,v)
    Z=np.full((m,n),-1e9);M=np.zeros((m,n),int);N=np.zeros((m,n,3));ID=np.full((m,n),-1);PT=np.zeros((m,n,3))
    for pi,pr in enumerate(prims):
        cu,cv,cz=pr.c@right,pr.c@up,pr.c@back
        ix=np.where(np.abs(u-cu)<pr.rad)[0];iy=np.where(np.abs(v-cv)<pr.rad)[0]
        if not len(ix) or not len(iy):continue
        sl=(slice(iy[0],iy[-1]+1),slice(ix[0],ix[-1]+1))
        o=U[sl][...,None]*right+Vv[sl][...,None]*up+(cz+pr.rad+1)*back
        T=np.zeros(o.shape[:2]);d=None
        for _ in range(42):
            d=pr.d(o-T[...,None]*back);T=T+np.clip(np.nan_to_num(d,nan=1.),-1,8)*pr.k
        hit=(np.abs(d)<.12)&(T<2*pr.rad+2);z=cz+pr.rad+1-T
        T=np.where(np.isfinite(T),T,0);w=hit&(z>Z[sl])
        if not w.any():continue
        p=(o-T[...,None]*back)[w];e=.05
        g=np.stack([pr.d(p+np.eye(3)[i]*e)-pr.d(p-np.eye(3)[i]*e) for i in range(3)],-1);g/=np.maximum(np.linalg.norm(g,axis=-1,keepdims=True),1e-9)
        Z[sl][w]=z[w];N[sl][w]=np.stack([g@right,g@up,g@back],-1);ID[sl][w]=pi;PT[sl][w]=p
        M[sl][w]=pr.mat(pr.loc(p)) if callable(pr.mat) else pr.mat
    hit=ID>=0;l=nrm(light);L=np.clip((N@l),-1,1)
    lc=l[0]*right+l[1]*up+l[2]*back
    pts=PT[hit]+0;nn=N[hit];pts=pts+(nn[:,:1]*right+nn[:,1:2]*up+nn[:,2:]*back)*.7
    sh=np.zeros(len(pts),bool)
    for pr in prims:
        rel=pr.c-pts;tt=rel@lc;perp=np.linalg.norm(rel-tt[:,None]*lc,axis=-1);c=np.where((~sh)&(perp<pr.rad)&(tt>-pr.rad))[0]
        if not len(c):continue
        T=np.maximum(tt[c]-pr.rad,0);T0=T.copy()
        for _ in range(22):
            d=pr.d(pts[c]+T[:,None]*lc);sh[c[d<.05]]=True;T=T+np.maximum(d,.12)*pr.k
    S=np.zeros((m,n),bool);S[hit]=sh
    val=np.where(L>0,.42+.58*L,.42+.3*L);val=np.where(S,np.minimum(val,.44)-.06,val);val+=.05*np.clip(N[...,1],-1,1)
    # downsample
    g=lambda a:a.reshape(H,ss,W,ss,*a.shape[2:]).swapaxes(1,2).reshape(H,W,ss*ss,*a.shape[2:])
    M_,Z_,v_,h_=g(M),g(Z),g(val),g(hit)
    cov=h_.mean(-1);om=np.zeros((H,W),int);oz=np.full((H,W),-1e9);ov=np.zeros((H,W))
    for y,x in zip(*np.where(cov>=.45)):
        hh=h_[y,x];ms=M_[y,x][hh];b=np.bincount(ms).argmax();q=ms==b;om[y,x]=b;oz[y,x]=np.median(Z_[y,x][hh][q]);ov[y,x]=v_[y,x][hh][q].mean()
    return om,oz,ov
def hx(s):return np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
def paint(om,oz,ov,ramps,flat,outline='#1a1424',bold=True,inner=1.6,thr=(.36,.5,.68,.88)):
    H,W=om.shape;im=np.zeros((H,W,4),np.uint8);op=om>0
    band=np.digitize(ov,thr)
    for k,(lo,hi) in CLAMP.items():band=np.where(om==k,np.clip(band,lo,hi),band)
    for y,x in zip(*np.where(op)):
        r=ramps[om[y,x]];im[y,x,:3]=hx(r[min(band[y,x],len(r)-1)] if om[y,x] not in flat else r[0]);im[y,x,3]=255
    # inner lines: farther pixel at a depth step goes to its darkest tone
    for y,x in zip(*np.where(op)):
        if om[y,x] in flat:continue
        for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
            a,b=y+dy,x+dx
            if 0<=a<H and 0<=b<W and op[a,b] and oz[a,b]-oz[y,x]>inner and om[a,b] not in flat:
                c=hx(ramps[om[y,x]][0]);im[y,x,:3]=c*.72+hx(outline)*.28;break
    out=im.copy();ol=hx(outline)
    for y in range(H):
        for x in range(W):
            if op[y,x]:continue
            nb=[(y+dy,x+dx) for dy,dx in((0,1),(1,0),(0,-1),(-1,0)) if 0<=y+dy<H and 0<=x+dx<W and op[y+dy,x+dx]]
            nb=[q for q in nb if om[q] not in NOLINE]
            if nb:
                c=ol if bold else hx(ramps[om[nb[0]]][0])*.45+ol*.55
                out[y,x,:3]=c;out[y,x,3]=255
    return Image.fromarray(out)
NOLINE=set()

CLAMP={}
