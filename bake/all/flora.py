# trees and ore rocks for the six areas. Solid parts use the sprite engine, leaves are small pixel leaves stamped on round clumps.
from mob import *
import blib,sys,os,time
from PIL import Image
import numba as nb
@nb.njit(cache=True,fastmath=True)
def _caps(q,A,BA,L2,R1,DR,k):
    n=q.shape[0];K_=A.shape[0];o=np.empty(n)
    for i in range(n):
        x,y,z=q[i,0],q[i,1],q[i,2];d=1e9
        for j in range(K_):
            ax,ay,az=x-A[j,0],y-A[j,1],z-A[j,2];t=(ax*BA[j,0]+ay*BA[j,1]+az*BA[j,2])/L2[j];t=0. if t<0 else (1. if t>1 else t)
            ax-=t*BA[j,0];ay-=t*BA[j,1];az-=t*BA[j,2];e=np.sqrt(ax*ax+ay*ay+az*az)-(R1[j]+DR[j]*t)
            if d>1e8:d=e
            else:
                h=.5+.5*(d-e)/k;h=0. if h<0 else (1. if h>1 else h);d=d+(e-d)*h-k*h*(1-h)
        o[i]=d
    return o
@nb.njit(cache=True,fastmath=True)
def _one(x0,y0,z0,A,BA,L2,R1,DR,k,ylo,yhi):
    d=1e9
    for j in range(A.shape[0]):
        ax,ay,az=x0-A[j,0],y0-A[j,1],z0-A[j,2];t=(ax*BA[j,0]+ay*BA[j,1]+az*BA[j,2])/L2[j];t=0. if t<0 else (1. if t>1 else t)
        ax-=t*BA[j,0];ay-=t*BA[j,1];az-=t*BA[j,2];e=np.sqrt(ax*ax+ay*ay+az*az)-(R1[j]+DR[j]*t)
        if d>1e8:d=e
        else:
            h=.5+.5*(d-e)/k;h=0. if h<0 else (1. if h>1 else h);d=d+(e-d)*h-k*h*(1-h)
    return max(d,ylo-y0,y0-yhi)
@nb.njit(cache=True,fastmath=True)
def _capd(q,A,BA,L2,R1,DR,k,ylo,yhi):
    o=np.empty(q.shape[0])
    for i in range(q.shape[0]):o[i]=_one(q[i,0],q[i,1],q[i,2],A,BA,L2,R1,DR,k,ylo,yhi)
    return o
@nb.njit(cache=True,fastmath=True)
def _march(o,bk,A,BA,L2,R1,DR,k,ylo,yhi,far,kk):
    n=o.shape[0];T=np.zeros(n);H=np.zeros(n,np.bool_)
    for i in range(n):
        t=0.
        for _ in range(90):
            d=_one(o[i,0]-t*bk[0],o[i,1]-t*bk[1],o[i,2]-t*bk[2],A,BA,L2,R1,DR,k,ylo,yhi)
            if abs(d)<.04:H[i]=True;break
            t+=max(-1.,min(d,200.))*kk
            if t>far:break
        T[i]=t
    return T,H
@nb.njit(cache=True,fastmath=True)
def _shade(p,l,T,A,BA,L2,R1,DR,k,ylo,yhi,far,kk):
    n=p.shape[0];H=np.zeros(n,np.bool_)
    for i in range(n):
        t=T[i]
        for _ in range(30):
            d=_one(p[i,0]+t*l[0],p[i,1]+t*l[1],p[i,2]+t*l[2],A,BA,L2,R1,DR,k,ylo,yhi)
            if d<.04:H[i]=True;break
            t+=max(.1,min(d,200.))*kk
            if t>T[i]+far:break
    return H
_C=C
def C(a,b,r1,r2,mat):
    p=_C(a,b,r1,r2,mat);p.cap=(np.asarray(a,float),np.asarray(b,float),r1,r2);return p
_blob=blob
def capfn(b,c,rad):
    b.f=lambda q:_capd((q+c).reshape(-1,3),*b.args).reshape(q.shape[:-1]);b.march=lambda o,bk:_march(o,bk,*b.args,2*rad+2,.95);b.shade=lambda p,l,T:_shade(p,l,T,*b.args,2*rad+4,.95)
def blob(parts,k,mat,kk=.7,ylo=-1e6,yhi=1e6):   # same smooth joining, compiled when every part is a rod
    b=_blob(parts,k,mat,kk)
    if all(hasattr(p,'cap') for p in parts):
        A=np.array([p.cap[0] for p in parts]);BA=np.array([p.cap[1] for p in parts])-A;L2=np.maximum((BA*BA).sum(1),1e-9);R1=np.array([p.cap[2] for p in parts],float);DR=np.array([p.cap[3] for p in parts],float)-R1;b.args=[A,BA,L2,R1,DR,float(k),float(ylo),float(yhi)];capfn(b,b.c,b.rad)
    return b
def tube(pts,rs,mat,n=None):   # one shape for the whole tube
    n=n or 5*(len(pts)-1);q=bez(pts,n);r=np.interp(np.linspace(0,1,n+1),np.linspace(0,1,len(rs)),rs);return [blob([C(q[i],q[i+1],r[i],r[i+1],0) for i in range(n)],.05,m(mat))]
LT=nrm((-.38,.72,.68))
def addm(d):
    for n,r in d.items():
        if n not in blib.ID:blib.MATS[n]=r;blib.ID[n]=len(blib.ID)+1;blib.RAMP[blib.ID[n]]=r
        if len(r)==1:blib.FLAT.add(blib.ID[n])
addm({
'pbark':['#24130f','#4a2a1c','#7a4a2c','#a86f42','#d6a468'],'pbarkD':['#170c0b','#331c15','#573320','#7c4f30','#a5743f'],'pwood':['#8a5a2c','#c08a48','#e6b86c','#f7dc9c','#fff4cc'],'pwoodD':['#6e421f','#a06a34','#c8924e','#e2b572','#f2d598'],
'mbark':['#1e0b10','#46181c','#74302a','#a04e3c','#cc805c'],'mbarkD':['#13070b','#2f1016','#51201f','#75362c','#9c5842'],'mwood':['#5c1c1a','#8e3428','#bd5638','#e08656','#f8bd86'],'mwoodD':['#451313','#6f261f','#99402c','#bd6440','#dc9364'],
'ebark':['#07070d','#12131f','#222537','#3a4058','#7480a0'],'ebarkD':['#040408','#0b0c14','#161825','#262a3c','#434a64'],'ewood':['#0d0a10','#201822','#3a2b34','#5a444a','#8c6f6c'],'ewoodD':['#080609','#150f17','#271c25','#3e2e36','#60494e'],
'gbark':['#4a4668','#807c9e','#b9b6cc','#e4e2ec','#ffffff'],'gbarkD':['#2f2b4c','#56517a','#8783a8','#b5b1ca','#dcd9e8'],'gwood':['#7a72a4','#aaa3cc','#d3ceea','#f1eefb','#ffffff'],'gwoodD':['#5e558c','#8a82b4','#b4adda','#d7d1ee','#efecfa'],
'lbark':['#1c1012','#3e2722','#6a4634','#946a4a','#c49a6c'],'lbarkD':['#120a0d','#2a1a19','#493026','#6a4934','#8f6a4a'],'lwood':['#a8621a','#e09a30','#fbc954','#ffe99a','#fffbdc'],'lwoodD':['#7e4514','#b87322','#e0a23a','#f5cb66','#ffe9a6'],
'sbark':['#0c0c26','#1c1d49','#323474','#5254a2','#8a8fd6'],'sbarkD':['#07071a','#121233','#212252','#363878','#5a5ea6'],'swood':['#24246a','#4343a0','#6f6fd0','#a7a8ee','#e2e4ff'],'swoodD':['#181850','#30307e','#5252ac','#7f80d0','#b4b6ee'],
'cstone':['#231e20','#443c3a','#6e6459','#9a8f7c','#c9bfa4'],'cstoneD':['#171315','#2f2928','#4e4640','#70675a','#988d79'],'copore':['#4e1a10','#93381a','#d2662c','#f6a05a','#ffe0ac'],'patina':['#1d4a46','#2f7a6c','#55ab92','#93d3b6','#d2f2dc'],'mossr':['#1a2c1c','#2f4c28','#517434','#82a044','#bccb68'],
'dstone':['#181c28','#2f3848','#525f70','#808d9b','#b9c4ca'],'dstoneD':['#10131c','#20272f','#394350','#5a6673','#828e99'],'dam1':['#465363','#74818f','#9fadb8','#cbd6dc','#f6fafb'],'dam2':['#242d3c','#3b4759','#5b697c','#8090a0','#b0bfca'],
'tstone':['#0e1326','#1c2744','#30416a','#4d6494','#7e98c4'],'tstoneD':['#090d1b','#131b31','#22304e','#364a70','#56709a'],'tcube':['#15171f','#31363f','#5b626a','#929a9c','#e6ebe6'],
'vstone':['#0d0a1c','#1f1938','#372c5e','#574789','#8a77bc'],'vstoneD':['#080613','#151027','#271e44','#3e3166','#5f4e90'],'vshard':['#1a1238','#3a2878','#6a45c0','#a47cf0','#e6d2ff'],
'wstone':['#8a7a74','#bfb1a2','#e4dac6','#f8f2e2','#ffffff'],'wstoneD':['#6a5b58','#988a7e','#c0b3a0','#ddd2bc','#f2ead6'],
'nstone':['#07071a','#14143a','#28295e','#444888','#7f86c8'],'nstoneD':['#05050f','#0d0d28','#1b1c44','#303264','#4e5290'],'nedge':['#5c3a9a','#8f5cc8','#c98ae6','#f2c0f4','#ffffff'],
'hole':['#0a070c','#120d14','#1b141e','#261c29','#332634'],'g_red':['#ff8a7a'],'g_pink':['#ffb7f2'],'cap':['#6a1420','#a8262c','#dd4a3c','#f78c64','#ffd0a4'],'stem':['#8a7864','#bfae92','#e6dabd','#faf4de','#ffffff']})
for n in('copore','dam1','dam2','tcube','vshard'):blib.METAL.add(m(n))
for n in('g_red','g_pink'):blib.NOL.add(m(n))
def nz(q,s,seed=0):   # smooth 3d noise from waves
    r=np.random.RandomState(seed);v=0
    for i in range(5):
        k=nrm(r.normal(size=3))*(1+.55*i)/s;v=v+np.sin(q@k+r.uniform(0,6.28))/(1+.4*i)
    return v/2.6
def barkmat(a,b,s=1.,seed=0,twist=0.,extra=None):   # vertical grooves that wander
    def f(q):
        an=np.arctan2(q[...,2],q[...,0])+twist*q[...,1];w=np.sin(an*6+1.4*np.sin(q[...,1]*.16/s+seed)+.9*nz(q,5*s,seed))+.55*np.sin(an*11+q[...,1]*.10/s);r=WH(w>.55,m(b),m(a));return r if extra is None else extra(q,r)
    return f
def trunkblob(parts,k,mat,kk=.6):return blob(parts,k,mat,kk)
def limb(pts,rs,n=8):
    q=bez([V(*p) for p in pts],n);r=np.interp(np.linspace(0,1,n+1),np.linspace(0,1,len(rs)),rs);return [C(q[i],q[i+1],r[i],r[i+1],0) for i in range(n)]
# ---- pixel leaves
SH={'round':['.##.','####','####','.##.'],'oval':['.###.','#####','.###.'],'point':['..#..','.###.','.###.','..#..'],'big':['..#..','.###.','#####','.###.','..#..'],'long':['.#.','###','###','###','.#.'],'mini':['.#','##'],'tiny':['##'],'dot':['#'],
 'needle':['#...#','##.##','.###.'],'needles':['#.#','.#.'],'drip':['#','#','#','#'],'dripS':['#','#'],'star5':['..#..','#####','.###.','#...#']}
def bigger(k):   # the same leaves with k times as many points and round edges, for the smooth look
    from PIL import ImageFilter
    for n,sh in list(SH.items()):
        if n[0]=='@':continue
        h,w=len(sh),len(sh[0]);im=Image.new('L',((w+2)*8,(h+2)*8),0);a=np.zeros((h+2,w+2),np.uint8)
        for y in range(h):
            for x in range(w):a[y+1,x+1]=255*(sh[y][x]=='#')
        im=Image.fromarray(a).resize(((w+2)*8,(h+2)*8),0).filter(ImageFilter.GaussianBlur(4.2 if min(w,h)>2 else 2.4)).resize(((w+2)*k,(h+2)*k),Image.BOX);b=np.asarray(im)>118;ys,xs=np.where(b);b=b[ys.min():ys.max()+1,xs.min():xs.max()+1]
        SH['@'+n]=[''.join('#' if q else '.' for q in r_) for r_ in b]
LEAF=[1]
def project(P_,yaw,tilt,W,H,ox,oy,sc):
    Rc=rot(yaw,0,0);t=np.radians(tilt);right=V(1,0,0)@Rc;up=V(0,np.cos(t),-np.sin(t))@Rc;back=V(0,np.sin(t),np.cos(t))@Rc
    P_=np.asarray(P_);return P_@right*sc+W/2+ox,H/2-oy-(P_@up)*sc,P_@back
def foliage(clumps,yaw,tilt,W,H,ox,oy,sc,seed,crown=None):
    r=np.random.RandomState(seed);S_=[];Rc=rot(yaw,0,0);t=np.radians(tilt);right=V(1,0,0)@Rc;up=V(0,np.cos(t),-np.sin(t))@Rc;back=V(0,np.sin(t),np.cos(t))@Rc
    cs=np.array([c[0] for c in clumps],float);C0=cs.mean(0) if crown is None else np.asarray(crown,float);ext=np.abs(cs-C0).max(0)+6
    for c in clumps:
        c0,rad,ramp,shape,dens=c[:5];op=c[5] if len(c)>5 else {};c0=np.asarray(c0,float);rad=np.array(rad if np.ndim(rad) else [rad]*3,float)
        n=int(dens*(rad[0]*rad[1]+rad[0]*rad[2])*sc*sc/9*(1. if LEAF[0]<2 else 1.7/LEAF[0]**2));v=r.normal(size=(n*2,3));v/=np.linalg.norm(v,axis=1)[:,None];v=v[(v@back)>-.25][:n]
        rr=r.uniform(.72,1.04,len(v))**.6;p=c0+v*rad*rr[:,None];u,y,z=project(p,yaw,tilt,W,H,ox,oy,sc)
        g=(p-C0)/ext;val=.50+.34*np.clip((v@right)*LT[0]+(v@up)*LT[1]+(v@back)*LT[2],-1,1)+.17*(g@up)-.08*(g@right)-.10*(1-rr)*4+r.uniform(-.09,.09,len(v))+op.get('lift',0)
        S_+=[(z[i],u[i],y[i],val[i],ramp,shape) for i in range(len(v))]
    return sorted(S_,key=lambda q:q[0])
def hearts(img,oz,clumps,yaw,tilt,W,H,ox,oy,sc,ramps,k=.86):
    Y_,X_=np.mgrid[0:H,0:W]
    for c in clumps:
        rad=np.array(c[1] if np.ndim(c[1]) else [c[1]]*3,float)
        if rad.min()*sc<5 or c[3] in('drip','dripS'):continue
        u,y,z=project(np.array([c[0]]),yaw,tilt,W,H,ox,oy,sc);rx,ry=(rad[0]+rad[2])/2*sc*k,rad[1]*sc*k;e=((X_-u[0])/rx)**2+((Y_-y[0])/ry)**2;q=(e<1)&(oz<z[0]);R=ramps[c[2]]
        img[q,:3]=R[1];img[q,3]=255;q2=q&((Y_-y[0])/ry+.35*(X_-u[0])/rx>.15);img[q2,:3]=R[0]
def stampall(img,oz,S_,ramps,small=False,alpha=None):
    H,W=oz.shape;px=img;MASK=np.zeros((H,W),bool)
    for z,u,y,v,ramp,shape in S_:
        R=ramps[ramp];k=int(np.clip(v,0,.999)*len(R));sh=SH['@'+shape if LEAF[0]>1 else shape];h=len(sh);w=len(sh[0]);L_=LEAF[0];x0=int(round(u-w/2));y0=int(round(y-h/2))
        for dy in range(h):
            for dx in range(w):
                if sh[dy][dx]!='#':continue
                a,b=y0+dy,x0+dx
                if not(1<=a<H-1 and 1<=b<W-1) or oz[a,b]>z+.6:continue
                e=k
                if dy>=h-L_ and h>L_:e=max(k-1,0)
                elif L_>1 and dy<h*.42 and h>2*L_ and v>.45:e=min(k+1,len(R)-1)
                elif L_==1 and dy==0 and h>2 and v>.45:e=min(k+(1 if (dx+dy)%2==0 else 0),len(R)-1)
                px[a,b,:3]=R[e];px[a,b,3]=255;MASK[a,b]=True
        if L_>1:
            for dx in range(w//4,w-w//4):
                for a in range(y0+h,y0+h+max(1,L_//2)):
                    b=x0+dx
                    if 1<=a<H-1 and 1<=b<W-1 and MASK[a,b] and oz[a,b]<=z+.6:px[a,b,:3]=R[max(k-2,0)]
            continue
        a,b=y0+h,x0+w//2   # one dark pixel under each leaf keeps them apart
        if 1<=a<H-1 and 1<=b<W-1 and MASK[a,b] and h>1 and oz[a,b]<=z+.6:px[a,b,:3]=R[max(k-2,0)]
    return MASK
def hexr(l):return [tuple(int(c[i:i+2],16) for i in(1,3,5)) for c in l]
RL={'pine':hexr(['#0a2320','#123b2c','#1d5836','#33793d','#5f9f48','#9cc75e']),'pineT':hexr(['#1d5836','#33793d','#5f9f48','#8dbf58','#bcdc7a','#e2f2a4']),
'mah':hexr(['#2a0f18','#4f1a22','#7e2c2a','#ab4932','#d17543','#efab68']),'mahG':hexr(['#1d2424','#334038','#526247','#7a8454','#a8a566','#d6cf8e']),
'eb':hexr(['#0b0d20','#131a38','#1d2b57','#294680','#3a6eac','#66b0dc']),'gh':hexr(['#4a3a88','#6b55b4','#927ad6','#b9a4f0','#ddcffc','#ffffff']),
'gl':hexr(['#7e3510','#b65a18','#df8a26','#f6b83c','#ffdf70','#fff7c4']),'glE':hexr(['#6a2210','#98380f','#cc5a1c','#ee8430','#fdb352','#ffe094']),
'neb':hexr(['#1b1650','#36247c','#5e35a8','#9150c8','#c97ee0','#f7bdf0']),'nebB':hexr(['#10174c','#1d2c7c','#304bb0','#4d78d8','#82b2f0','#d2ecff']),'nebP':hexr(['#4a1a6a','#7a2a92','#b045b2','#df6cc4','#f8a0d4','#ffd8ee']),
'moss':hexr(['#16301f','#28502a','#467434','#729a40','#a8c25a','#d8e48c']),'lich':hexr(['#4a5a5e','#6a7c7c','#8f9f98','#b5c0b0','#d6dcc8','#f0f2e2'])}
def outline(img,col=(23,17,31),k=.68):
    A=img[...,3]>0;H,W=A.shape;out=img.copy()
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
        sh=np.zeros_like(A);sh[max(0,dy):H+min(0,dy),max(0,dx):W+min(0,dx)]=A[max(0,-dy):H+min(0,-dy),max(0,-dx):W+min(0,-dx)]
        src=np.zeros_like(img);src[max(0,dy):H+min(0,dy),max(0,dx):W+min(0,dx)]=img[max(0,-dy):H+min(0,-dy),max(0,-dx):W+min(0,-dx)]
        e=sh&~A&(out[...,3]==0);out[e,:3]=(src[e,:3]*(1-k)+np.array(col)*k).astype(np.uint8);out[e,3]=255
    return out
BOT=[0]
def make(spec,scale=2.72,flip=False,seed=1,trim=True,yaw=None,tilt=10):
    # wood and stone at this scale; with bigger leaves (LEAF) those are stamped at twice the scale and shrunk, which rounds them
    prims,cl,opt=spec;yw=opt.get('yaw',30) if yaw is None else yaw;s=scale/2.72;W=int(opt.get('W',320)*s)+8;H=int((opt.get('H',360)+BOT[0])*s)+8;H+=H%2;W+=W%2;oy=-H/2+(18+BOT[0])*s+4;ox=opt.get('ox',0)*s
    r=render2(prims,yaw=yw,W=W,H=H,oy=oy,ox=ox,scale=scale,metal=blib.METAL,ss=3,tilt=tilt)
    img=np.array(paint2(*r,blib.RAMP,blib.FLAT,blib.CL,blib.NOL)).copy();oz=np.where(r[0]>0,r[1],-1e9);foot=(int(W/2+ox) if not flip else int(W-(W/2+ox)));fy=int(H/2-oy)
    if cl:
        z_=2 if LEAF[0]>1 else 1;up=lambda q:q.repeat(z_,0).repeat(z_,1);hard=r[0]>0;base=img.copy();base[~hard]=0;img=up(base);oz=up(oz);W*=z_;H*=z_;ox*=z_;oy*=z_;scale=scale*z_;s*=z_
        st=foliage(cl,yw,tilt,W,H,ox,oy,scale,seed,opt.get('crown'))
        if s/LEAF[0]<.8:st=[(z,u,y,v,rm,{'big':'round','point':'long','oval':'round','round':'mini','long':'mini','needle':'needles','needles':'mini','drip':'dripS'}.get(sh,sh) if s/LEAF[0]>.5 else 'mini') for z,u,y,v,rm,sh in st]
        hearts(img,oz,cl,yw,tilt,W,H,ox,oy,scale,RL);stampall(img,oz,st,RL)
        for _ in range(max(1,LEAF[0]//2)):img=outline(img)
        if z_>1:img=np.array(Image.fromarray(img).convert('RGBa').resize((W//2,H//2),Image.BOX).convert('RGBA'))
    im=Image.fromarray(img)
    if flip:im=im.transpose(0)
    b=im.getbbox();return (im.crop(b),(foot-b[0],fy-b[1])) if trim else (im,(foot,fy))
