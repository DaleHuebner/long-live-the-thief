# shared pieces for the boss models: palettes, smooth bodies, plates, tubes, limbs
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from eng2 import *
from chars import ik
from hd import MATS as HM
MATS=dict(HM);MATS.update({
'hoof':['#0b0810','#1c161e','#362c34','#5a4c50','#8e7d76'],'fur':['#1d1118','#3f2526','#6b4236','#9c6a4d','#d3a273'],'furD':['#150c13','#2b191e','#48292a','#6d4338','#99684e'],'snout':['#4a2027','#7e3c3f','#b5665c','#dc9680','#f6c8ac'],
'moss':['#122019','#26402a','#476a30','#7c963c','#c2cb66'],'leaf':['#0c1f1e','#173c30','#2d633d','#589347','#a5ca69'],'leafD':['#0a1719','#122b28','#214636','#3e6b3f','#739656'],'bark':['#1b1218','#3a2729','#63473a','#917053','#caa87d'],'barkD':['#120c12','#251920','#40302e','#624c40','#8d725a'],
'bloom':['#33103f','#662076','#a43aae','#db76d6','#fac4f2'],'rose':['#3f0c22','#80173a','#c43653','#f07a7c','#ffc9b8'],'bone':['#4b3a3c','#8a7264','#c7b294','#eee1c2','#fffcee'],'sap':['#4a6b1c','#8fb52e','#d3ec5c','#f3fcae','#ffffff'],'plantskin':['#2f4b34','#5c8351','#96b873','#cfe0a0','#f2f8d2'],
'sandD':['#241a18','#46362a','#735c40','#a08660','#cbb285'],'slate':['#171a26','#2f3647','#535d6e','#828d98','#bcc4c6'],'slateD':['#10121c','#20242f','#393f4e','#5b6371','#87909a'],'sand':['#33251f','#665038','#a0835a','#d0b685','#f2e2ba'],'pouch':['#45160f','#8a3018','#cc5b24','#f0964a','#ffd596'],
'fog':['#5f7186','#8da0b2','#b9c9d4','#dde8ec','#ffffff'],'fogD':['#33415a','#506178','#7389a0','#9db1c2','#c9d7df'],'veil':['#141a2c','#26304a','#40506e','#65789a','#9fb1c9'],'veilD':['#0c101e','#171d31','#27304a','#3d4a68','#5f6f8e'],'ghost':['#4e6680','#7d99ae','#adc6d2','#d9e9ec','#ffffff'],
'lion':['#231a1f','#4b3a37','#7c6552','#ac9470','#dccba0'],'lionD':['#181217','#33272a','#57453f','#7e6957','#a8937a'],
'tung':['#14161f','#2c313d','#4f5763','#818a92','#d3d9d8'],'tungD':['#0e1018','#1d2029','#343a45','#555d68','#868f97'],'brass':['#2e1a14','#614021','#a0742f','#d8ad52','#fbeaa6'],
'silk':['#5b6480','#8f9ab2','#c3ccda','#eaf0f3','#ffffff'],'silkD':['#2b2f4a','#454c6e','#68729a','#949fc2','#c4cce0'],'chitin':['#120f22','#241f40','#3f3868','#655d97','#a29bd0'],'thread':['#1177b8','#2fa8e0','#7fdcf8','#d0f7ff','#ffffff'],
'scale':['#0d1c2c','#16374c','#24596e','#439092','#93cfb4'],'scaleB':['#5d4a45','#947d64','#c8b588','#ecdfb4','#fffbe2'],'membrane':['#1c1536','#352758','#574080','#8562a8','#bd98cf'],
'vsteel':['#0d0b1c','#1e1a38','#393361','#635b98','#b3acdf'],'vsteelD':['#090714','#141127','#262143','#423b6b','#6e669c'],'vcape':['#120a22','#26123f','#441f66','#6b3891','#a069c2'],'vglow':['#7a35e0','#a86bf6','#d3aeff','#f3e6ff','#ffffff'],
'pale':['#3e4158','#71758c','#a8acbb','#d9dbdf','#ffffff'],'paleD':['#262838','#464a5e','#6d7186','#9a9fae','#c9ccd3'],'night':['#0a0a1c','#14142f','#232448','#3b3c6c','#62639c'],'hairS':['#34364c','#62667f','#9599ae','#c9ccd8','#f6f6fa'],
'marble':['#5a4a4c','#97887c','#cfc3ac','#f3ebd8','#ffffff'],'marbleD':['#3d3239','#6b5e5b','#9c8f82','#c6bba8','#ebe3d2'],'sun':['#5a2c10','#a8621a','#e8a52e','#ffdc68','#fffbd0'],'aether':['#1a7f96','#3fc0c4','#96f0e0','#dcfff4','#ffffff'],'ember':['#8c1f0c','#d94a14','#ff8c2a','#ffd061','#fffbd8'],'emcloth':['#3a0f1b','#6f1c24','#ab3a2c','#de7340','#fcbd76'],'emclothD':['#240a16','#47121e','#722428','#a04634','#cf7a50'],
'glass':['#07060f','#110f20','#221f3b','#403c66','#8d8ac0'],'starm':['#1b1c30','#383c5e','#646b94','#a3abc9','#f0f2fb'],'starmD':['#121221','#24263f','#414566','#6a7096','#9ea5c4'],'starg':['#a05a18','#eaa534','#ffe27a','#fff8cf','#ffffff'],'maw':['#3a0a2a','#7a1746','#c23a68','#ee7f92','#ffcac8'],
'rose_i':['#8d2a6e'],'g_sap':['#e6f878'],'g_sap2':['#fbffd8'],'g_blue':['#8fe6ff'],'g_blue2':['#e8fcff'],'g_vio':['#b98aff'],'g_vio2':['#f0e2ff'],'g_sun':['#ffd964'],'g_sun2':['#fff8d6'],'g_em':['#ff9a3a'],'g_em2':['#fff0b0'],'g_fog':['#e6f6fb'],'black':['#0a0912'],'g_aeth':['#a4f5e6'],'g_star':['#fff3b8']})
ID={n:i+1 for i,n in enumerate(MATS)};RAMP={ID[n]:r for n,r in MATS.items()};m=lambda n:ID[n] if isinstance(n,str) else n
FLAT={ID[n] for n,r in MATS.items() if len(r)==1};GLOW=[n for n in MATS if n.startswith('g_')]
METAL={m(n) for n in('copper','copperD','gold','steel','steelD','gem','crystal','tung','brass','vsteel','sun','starm','aether')}
CL={m('face'):(3,5),m('fog'):(3,6),m('fogD'):(3,6),m('sap'):(2,6),m('thread'):(2,6),m('vglow'):(2,6),m('ember'):(2,6),m('aether'):(1,6),m('ghost'):(2,6),m('starg'):(2,6)}
NOL={m(n) for n in GLOW}
WH=np.where
def world(c,mat):return m(mat) if not callable(mat) else (lambda q:mat(q+c))
def blob(parts,k,mat,kk=.7):   # several round shapes melted into one smooth surface
    lo=np.min([p.c-p.rad for p in parts],0);hi=np.max([p.c+p.rad for p in parts],0);c=(lo+hi)/2;rad=max(np.linalg.norm(p.c-c)+p.rad for p in parts)+.5
    def f(q):
        q=q+c;d=parts[0].d(q)
        for p in parts[1:]:
            e=p.d(q);h=np.clip(.5+.5*(d-e)/k,0,1);d=d+(e-d)*h-k*h*(1-h)
        return d
    b=P(c,None,rad,f,world(c,mat),kk);b.parts=parts;return b
def shell(p,t,keep,mat,kk=.6):   # a layer of thickness t over shape p, kept where keep(world)<0
    return P(p.c,p.R,p.rad+t,lambda q:np.maximum(p.f(q)-t,keep(q@p.R.T+p.c)),(lambda q:mat(q@p.R.T+p.c)) if callable(mat) else m(mat),kk)
def bez(pts,n):   # smooth curve through the points
    pts=[np.asarray(p,float) for p in pts];a=[2*pts[0]-pts[1]]+pts+[2*pts[-1]-pts[-2]];o=[]
    for t in np.linspace(0,len(pts)-1,n+1):
        i=min(int(t),len(pts)-2);u=t-i;p0,p1,p2,p3=a[i:i+4];o.append(.5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3))
    return o
def tube(pts,rs,mat,n=None):
    n=n or 5*(len(pts)-1);q=bez(pts,n);r=np.interp(np.linspace(0,1,n+1),np.linspace(0,1,len(rs)),rs)
    if isinstance(mat,str) and mat.startswith('hair'):import locks;return [locks.tube(q,r,mat,V(0,np.mean([p[1] for p in q]),0),.85)]
    mt=mat if callable(mat) else (lambda i,_m=m(mat):_m)
    return [C(q[i],q[i+1],r[i],r[i+1],mt(i)) for i in range(n)]
def spike(p,d,l,r,mat,bend=(0,0,0),n=4,tip=.08):
    p=np.asarray(p,float);d=nrm(d);e=p+d*l+V(*bend);md=p+d*l*.55;return tube([p,md,e],[r,r*.62,tip],mat,n)
def plate(c,R,poly,th,mat,bend=None,kk=.7,edge=.0):   # flat shape cut from a polygon (local x,y), optional bend: z offset by (x,y)
    a=np.array(poly,float);b=np.roll(a,-1,0);rad=np.linalg.norm(a,axis=1).max()+th+(0 if bend is None else np.abs(bend(a[:,0],a[:,1])).max())+.8
    def sd(x,y):
        d=np.full(x.shape,1e9);s=np.ones(x.shape)
        for (ax,ay),(bx,by) in zip(a,b):
            ex,ey=bx-ax,by-ay;wx,wy=x-ax,y-ay;t=np.clip((wx*ex+wy*ey)/(ex*ex+ey*ey+1e-9),0,1);d=np.minimum(d,(wx-ex*t)**2+(wy-ey*t)**2)
            c1,c2,c3=y>=ay,y<by,ex*wy>ey*wx;fl=(c1&c2&c3)|(~c1&~c2&~c3);s=np.where(fl,-s,s)
        return s*np.sqrt(d)
    st=max(min(rad/90,.35),.06);lo_=a.min(0)-2;n_=np.ceil((a.max(0)+2-lo_)/st).astype(int)+2;G=None;sd0=sd
    gx_,gy_=np.meshgrid(lo_[0]+np.arange(n_[0])*st,lo_[1]+np.arange(n_[1])*st);G=sd0(gx_,gy_)
    def sd(x,y):   # looked up from a precomputed grid
        x_=np.clip((x-lo_[0])/st,0,n_[0]-1.001);y_=np.clip((y-lo_[1])/st,0,n_[1]-1.001);i=x_.astype(int);j=y_.astype(int);u=x_-i;v=y_-j;g=(G[j,i]*(1-u)+G[j,i+1]*u)*(1-v)+(G[j+1,i]*(1-u)+G[j+1,i+1]*u)*v
        ex=np.hypot(np.maximum(np.maximum(lo_[0]-x,x-gx_[0,-1]),0),np.maximum(np.maximum(lo_[1]-y,y-gy_[-1,0]),0));return g+ex*.7
    def f(q):
        q=np.nan_to_num(np.clip(q,-300,300));d=sd(q[...,0],q[...,1]);z=q[...,2]-(0 if bend is None else bend(q[...,0],q[...,1]));t=th if not edge else th*np.clip(.12-d/edge,.12,1);w=np.stack([d,np.abs(z)-t],-1);return np.linalg.norm(np.maximum(w,0),axis=-1)+np.minimum(w.max(-1),0)-.05
    pr=P(c,R,rad,f,m(mat) if not callable(mat) else (lambda q:mat(q,sd(q[...,0],q[...,1]))),kk);return pr
def star_poly(n,R,r,ph=90):return [(np.cos(np.radians(ph+i*180/n))*(R if i%2==0 else r),np.sin(np.radians(ph+i*180/n))*(R if i%2==0 else r)) for i in range(2*n)]
def leaf_poly(l,w,n=7):
    y=np.linspace(0,1,n);x=np.sin(np.pi*y**.8)*w*(1-y*.25);return [(-a,b*l) for a,b in zip(x,y)][:-1]+[(0,l)]+[(a,b*l) for a,b in zip(x,y)][::-1][1:-1]
def rock(c,r,mat,seed=0,sq=(1,1,1)):   # clean cut stone: a ball with flat faces
    g=np.random.RandomState(seed);nn=[nrm(v) for v in g.normal(size=(11,3))];h=[r*g.uniform(.72,.9) for _ in nn];s=np.array(sq,float)
    def f(q):q=q/s;return np.maximum(np.linalg.norm(q,axis=-1)-r,np.max([q@a-b for a,b in zip(nn,h)],0))*s.min()
    return P(c,None,r*s.max()+.5,f,m(mat) if not callable(mat) else mat,.8)
def shard(p,d,l,w,mat,face=(0,0,1),t=.55):   # long pointed stone, four flat sides
    d=nrm(d);R=frame(d,face)
    def f(q):
        y=q[...,1]/l+.5;x=np.abs(q[...,0])/w;z=np.abs(q[...,2])/(w*t);e=x+z-np.where(y<.3,.62+y*1.26,(1-y)/.7);return np.maximum(e*w*t*.6,np.abs(q[...,1])-l/2)
    return P(np.asarray(p,float)+d*l/2,R,np.hypot(l/2,w)+.5,f,m(mat) if not callable(mat) else mat,.7)
def puff(c,r,seed=0,mat='fog',n=6,sq=.62):   # a small stylised cloud: a few round balls melted together
    g=np.random.RandomState(seed);P_=[E(c,(r,r*sq,r*.8),0)]
    for i in range(n):a=g.uniform(0,6.28);P_.append(E(np.asarray(c)+V(np.cos(a)*r*.75,g.uniform(-.1,.45)*r,np.sin(a)*r*.6),r*g.uniform(.38,.6),0))
    return blob(P_,r*.18,mat)
def ring(c,R,r,mat,axis=(0,1,0),n=40,a0=0,a1=360):
    y=nrm(axis);x=nrm(np.cross(y,V(.13,.2,1)));z=np.cross(x,y);an=np.radians(np.linspace(a0,a1,n+1));q=[np.asarray(c)+x*np.cos(a)*R+z*np.sin(a)*R for a in an];return [C(q[i],q[i+1],r,r,m(mat)) for i in range(n)]
def torus(c,R,r,mat,axis=(0,1,0),sq=1.):
    Rr=frame(axis,(0,0,1) if abs(nrm(axis)[2])<.9 else (0,1,0));return P(c,Rr,R+r+.5,lambda q:np.hypot(np.hypot(q[...,0],q[...,2])-R,q[...,1]/sq)*min(1,sq)-r*min(1,sq),m(mat) if not callable(mat) else mat,.8)
def chain(pts,mat,r=1.25,t=.42):   # chain links along a curve
    q=bez(pts,60);s=np.r_[0,np.cumsum([np.linalg.norm(b-a) for a,b in zip(q,q[1:])])];n=max(int(s[-1]/(r*1.75)),2);o=[]
    pt=lambda u:V(*[np.interp(u,s,[v[i] for v in q]) for i in range(3)])
    for i in range(n+1):
        u=s[-1]*i/n;d=nrm(pt(min(u+.5,s[-1]))-pt(max(u-.5,0)));sd=nrm(np.cross(d,V(.3,1,.2)));up=np.cross(sd,d);ax=sd if i%2 else up;Rr=frame(ax,d)
        o.append(P(pt(u),Rr,r*1.5+t+.5,lambda q:np.hypot(np.hypot(q[...,0],np.maximum(np.abs(q[...,2])-r*.42,0))-r*.72,q[...,1])-t,m(mat),.8))
    return o
def draw(prims,yaw,W,H,scale=2.72,oy=None,ox=0,ss=3,tilt=10,**k):
    r=render2(prims,yaw=yaw,W=W,H=H,oy=-H/2+24 if oy is None else oy,ox=ox,scale=scale,metal=METAL,ss=ss,tilt=tilt);return paint2(*r,RAMP,FLAT,CL,NOL,soft=(m('face'),),**k),r
def cam(yaw):
    Y=rot(yaw);return lambda *v:V(*v)@Y
def hand(h,ax,out,mat,r=1.6):   # closed fist round a handle that runs along ax
    ax=nrm(ax);out=np.asarray(out,float);out=nrm(out-ax*(out@ax));sd=np.cross(ax,out);o=[E(h,r*1.05,m(mat))]
    for i in range(4):c=h+ax*(i-1.5)*r*.56+out*r*.65;o.append(C(c-sd*r*.62,c+sd*r*.52+out*.1,r*.4,r*.36,m(mat)))
    o.append(C(h+sd*r*.7+ax*r*.6,h+sd*r*.8+ax*r*1.3+out*r*.55,r*.41,r*.34,m(mat)));return o
def claw(p,d,up,l,r,mat,spread=.55,n=3,fm=None):   # open paw or hand with claws
    d,up=nrm(d),nrm(up);sd=np.cross(d,up);o=[]
    for i in range(n):
        t=(i-(n-1)/2)/max((n-1)/2,1);b=nrm(d+sd*t*spread);a=np.asarray(p)+sd*t*r*1.6;o+=[C(a,a+b*l*.5,r,r*.85,m(fm or mat))]+tube([a+b*l*.5,a+b*l*.85-up*l*.12,a+b*l-up*l*.42],[r*.7,r*.5,.1],mat,4)
    return o

def cape(top,bot,wt,wb,mat,trim=None,back=(0,0,-1),jag=0,n=7,folds=3,amp=.9,th=.38,seed=1,tw=1.2,curl=2.2,under=None):   # one sheet of cloth with folds and an even or torn hem
    top,bot=np.asarray(top,float),np.asarray(bot,float);L=np.linalg.norm(top-bot);R=frame(top-bot,back);g=np.random.RandomState(seed)
    hem=[(wb*(1-2*i/(2*n)),-L+(jag*g.uniform(.65,1.1) if i%2 else jag*g.uniform(0,.35))*(1 if jag else 0)) for i in range(2*n+1)];poly=[(-wt,0),(wt,0),((wt*.35+wb*.65)*1.02,-L*.5)]+hem+[(-(wt*.35+wb*.65)*1.02,-L*.5)]
    def bend(x,y):h=np.clip(-y/L,0,1);w=wt+(wb-wt)*h;return amp*h*np.cos(folds*np.pi*x/np.maximum(w,.1))-curl*(x/np.maximum(w,.1))**2*(1+.8*h)
    def mt(q,d):
        base=m(mat) if under is None else WH(q[...,2]-bend(q[...,0],q[...,1])<0,m(under),m(mat));return base if trim is None else WH((d>-tw)&(q[...,1]<-L*.12),m(trim),base)
    return plate(top,R,poly,th,mt,bend,.5)
def arm(S,h,bl,pole,r,mat,r2=None):
    el=ik(S,h,bl,pole);r2=r2 or r*.82;return blob([C(S,el,r,r*.92,0),C(el,h,r*.92,r2,0)],r*.4,mat),el,nrm(np.asarray(h)-el)
def eyes(H,rx,rz,y,iris,w=1.15,h=1.0,an=24,lid='lash',white='white'):
    o=[]
    for k in(-1,1):
        t=np.radians(an);c=H+V(np.sin(t)*k*rx,y,np.cos(t)*rz);R=rot(k*an);o+=[E(c,(w,h,.45),m(white),R),E(c+R@V(-k*.08,-.03,.2),(w*.68,h*.9,.42),m(iris),R),C(c+R@V(k*w*1.05,h*.8,.12),c+R@V(-k*w*.85,h*1.0,.32),.32,.32,m(lid))]
    return o
