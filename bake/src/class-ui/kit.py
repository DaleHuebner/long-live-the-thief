# People of the story: same body, face and hands as the three classes, with a wardrobe of clothes, hair and props
import mob
from mob import *
import blib,hd
from hd import Fig,skull,taper,on_face,rh,ry,L,T,sw,lb,ch,ws
NEW={'faceT':['#7a4030','#9c5a40','#c07c54','#dba174','#f0c49a'],'skinT':['#5a2f2a','#86503a','#b8764f','#d79c6e','#eec198'],'faceD':['#40221f','#5c322a','#7d4a38','#9d654a','#bf8763'],'skinD':['#331a1c','#52302a','#774637','#9b644a','#c08a66'],
'hairB':['#0b0a14','#181827','#2a2c42','#454a68','#727a9a'],'hairC':['#1c0e12','#3c1d1a','#6a3524','#9a5834','#cf8e58'],'hairY':['#4a2f18','#8a5d28','#c8963f','#ecc96f','#fff0b4'],'hairO':['#3a130f','#702a16','#ad4c20','#dc7f3a','#f8bd78'],
'wine':['#1e0a18','#42122a','#6c1f3a','#98394e','#cc7276'],'wineD':['#15070f','#2e0d1f','#4c162c','#6e283c','#9c4a56'],'sky':['#14203a','#23406a','#3f6c9c','#74a2c6','#b9dbe8'],'must':['#3a2010','#704214','#ad7423','#dba73f','#f6da82'],'robe':['#3c3f55','#686c84','#9a9fb2','#cacddA','#f3f4f8'],
'clay':['#331510','#662a1a','#a04a2a','#cf7a48','#f2b684'],'glassb':['#2c5c74','#4d93a8','#86c8d2','#c6ecee','#ffffff'],'lipD':['#6a2f2c'],'lipR':['#8e2438'],'irisB':['#4a3424'],'irisY':['#8a6420'],'irisK':['#33303f'],'ink':['#2a2030'],'smile':['#fff3e4'],'blush':['#e2876e'],'g_mag':['#8fe6ff']}
MATS.update(NEW)
for n in NEW:ID[n]=len(ID)+1;RAMP[ID[n]]=MATS[n]
FLAT|={ID[n] for n,r in NEW.items() if len(r)==1};FACES=('face','faceT','faceD')
for n in FACES:CL[m(n)]=(3,5)
METAL|={m('glassb')};NOL|={m('g_mag')}
hd.m=m
FT=('beardM','tacheM','stub')
def xf(ps,o,R=None,t=(0,0,0)):   # turn or move finished pieces around point o
    R=np.eye(3) if R is None else R;o=np.asarray(o,float);r=[]
    for p in ps:q=P(o+R@(p.c-o)+V(*t),R@p.R,p.rad,p.f,p.mat,p.k);q.nocast=getattr(p,'nocast',False);r.append(q)
    return r
def stand(f,bend=.5):   # straight legs for people who are just standing
    for k in(-1,1):hip,_,an=f.foot[k];f.foot[k]=(hip,(hip+an)/2+V(k*.2,.6,bend),an)
def ang(q):return np.abs(np.arctan2(q[...,0],q[...,2]))
def legs(f,tr,bo,cuff='strap',tall=.55,strap=None,wide=1.,sole='dark'):
    for k in(-1,1):hip,kn,an=f.foot[k];f.a(C(hip,kn,lb*1.4*wide,lb*1.12*wide,m(tr)),C(kn,an,lb*1.1*wide,lb*.98*wide,m(tr)));f.boot(k,bo,sole,cuff,strap,tall)
def shoes(f,mat,cuff=None):
    for k in(-1,1):f.boot(k,mat,'dark',cuff or mat,None,.12)
def torso(f,mat,w=1.):
    M=mat if callable(mat) else m(mat);f.a(K(f.top+V(0,-T*.2,0),f.wa,ch*.9*w,ws*w,M,0,0,.74),E(f.top+V(0,-T*.3,0),(ch*.97*w,T*.42,ch*.73*w),M))
def neck(f,skin):f.a(C(f.top+V(0,-1,0),f.H,lb*.94,lb*.9,m(skin)))
def belt(f,mat='strap',buckle='gold',w=1.,y=.25):
    f.a(K(f.wa+V(0,y+.95,0),f.wa+V(0,y-.95,0),ws*1.13*w,ws*1.17*w,m(mat),0,0,.82))
    if buckle:f.a(B(f.wa+V(.2,y,ws*.98*w),(1.25,1.1,.45),.3,m(buckle)),B(f.wa+V(.2,y,ws*1.04*w),(.6,.5,.45),.15,m(mat)))
def skirt(f,mat,y=2.,br=8.6,folds=9,amp=.7,curve=.85,sq=.88,top=1.0,rt=1.,ph=.6):
    f.a(K(f.wa+V(0,top,0),V(0,y,0),ws*rt,br,mat if callable(mat) else m(mat),folds,amp,sq,ph,curve))
def lay(f,mat,trim=None,th=1.1,tw=.9,L2=None):   # colors for a skirt: cloth, hem band
    LR=np.linalg.norm(f.wa+V(0,1,0)-V(0,2.,0))
    return lambda q:WH(q[...,1]<-LR/2+th,m(trim or mat),m(mat))
def coat(f,mat,trim,y=9.,br=7.6,op=1.6,rt=1.1,folds=7,amp=.5,inside='wineD',grow=2.6,top=1.4,shift=0):   # open coat tails, hollow, with a trimmed edge
    k=K(f.wa+V(0,top,0),V(0,y,-.6),ws*rt,br,0,folds,amp,.88,.4,.9);Lk=np.linalg.norm(f.wa+V(0,top,0)-V(0,y,-.6))
    lg=[p for p in f.P if p.c[1]<f.wa[1]+2]
    def out(q):   # the cloth drapes over the legs instead of cutting through them
        d=k.f(q);w=q@k.R.T+k.c
        for p in lg:
            e=np.maximum(np.nan_to_num(p.d(w),nan=9.)-1.15,np.abs(q[...,1])-Lk/2);h=np.clip(.5+.5*(d-e)/1.6,0,1);d=d+(e-d)*h-1.6*h*(1-h)*(np.abs(q[...,1])<Lk/2-1)
        return d
    def gap(q):h=np.clip(.5-q[...,1]/Lk,0,1);return np.minimum((op*.35+grow*op*h**1.2)-np.abs(q[...,0]-shift*h),q[...,2]+1.)
    fn=lambda q:(lambda o:np.maximum(np.maximum(o,-(o+.75)),gap(q)*.7))(out(q))
    mt=lambda q:WH((gap(q)>-.85)|(q[...,1]<-Lk/2+1.0),m(trim),WH(out(q)<-.4,m(inside),m(mat)))
    f.a(P(k.c,k.R,k.rad+3,fn,mt,.6))
AL=(T*.62+4.2)/2
def arm_(f,k,pose,mat,skin='skin',cuff=None,w=1.,short=False,glove=None,flare=0,pole=None,ct='gold',puffy=0,inn='inside'):   # returns the hand's place and the direction of the forearm
    S=V(k*sw*.94,f.shY-1.8,f.lean*.8);h=S+f.cam(pose)*AL*2;el=ik(S,h,AL*1.02,pole or (k*.6,-.4,-.7));u=nrm(h-el)
    if short:
        f.a(C(S,el,lb*.98,lb*.86,m(skin)),C(el,h,lb*.86,lb*.66,m(skin)),blob([E(S+(el-S)*.12,(lb*1.5,lb*1.4,lb*1.5),0),E(S+(el-S)*.5,(lb*1.42,lb*1.3,lb*1.42),0)],1.2,mat));d=nrm(el-S);f.a(K(S+(el-S)*.72,S+(el-S)*.9,lb*1.22,lb*1.2,m(cuff or mat)))
    else:
        f.a(blob([C(S,el,lb*1.18*w,lb*1.05*w,0),C(el,h-u*1.4,lb*1.02*w,lb*.86*w,0)],1.,mat))
        if flare:e=h-u*1.2;f.a(K(el+u*.4,e,lb*1.0*w,lb*flare,lambda q:WH(q[...,1]<-np.linalg.norm(e-el)/2+1.2,m(cuff or mat),m(mat)),7,.2),K(e-u*.25,e+u*.1,lb*flare*.8,lb*flare*.8,m(inn)),C(e-u,h,lb*.62,lb*.6,m(skin)))
        elif cuff:f.a(K(h-u*2.7,h-u*.9,lb*1.12*w,lb*1.2*w,m(cuff)),K(h-u*1.15,h-u*.75,lb*1.24*w,lb*1.24*w,m(ct)) if ct else E(h-u,.5,m(cuff)))
        if puffy:f.a(E(S+V(k*.3,.2,0),(lb*1.75,lb*1.6,lb*1.75),m(mat)))
    return h,u,el
def face(f,iris='irisB',brow='hairB',skin='face',closed=False,smile=.35,lip='lip',nose=1.,nar=.74,brows=(0,0),opened=0,ears=True,old=False):
    H=f.H;s=m(skin);f.a(F(H,None,ry*1.2,skull,s,.7),C(H+V(0,-ry*.2,rh*.9),H+V(0,-ry*.36,rh*(1.0+.08*(nose-1))),.42*nose,.62*nose,s))
    ps=[on_face(-1.25,-ry*.605+smile*.55),on_face(-.45,-ry*.63-smile*.18),on_face(.45,-ry*.63-smile*.18),on_face(1.25,-ry*.605+smile*.55)]
    if opened:wm=1.0+.7*max(opened-.6,0);f.a(E(H+on_face(.05,-ry*.64),(wm,.55+opened*.5,.5),m(lip)),E(H+on_face(.05,-ry*.64+.36*opened)+V(0,.1,.16),(wm*.84,.26,.45),m('smile')))
    else:f.a(*[C(H+a,H+b,.24,.24,m(lip)) for a,b in zip(ps,ps[1:])])
    for k in(-1,1):
        an=np.radians(23);d=V(np.sin(an)*k,0,np.cos(an));c=H+V(np.sin(an)*k*rh*.86,-ry*.15,np.cos(an)*rh*.88);R=rot(k*23);X=R[:,0];eh=1.2*nar
        if closed:
            q=[c+X*k*t*1.05+V(0,(-.35+.5*t*t)*(1 if closed!='up' else -1.7),.35-.12*abs(t)) for t in(-1,-.4,.3,1)];f.a(*[C(a,b,.33,.33,m('lash')) for a,b in zip(q,q[1:])])
        else:
            f.a(E(c,(.98,eh,.45),m('white'),R),E(c+d*.2-X*k*.08,(.7,eh*.94,.42),m(iris),R),C(c+X*k*.95+V(0,eh*.78,.15),c-X*k*.75+V(0,eh*1.02,.3),.3,.32,m('lash')))
        f.a(C(c+X*k*1.2+V(0,eh+1.75+brows[0],-.1),c-X*k*.95+V(0,eh+1.45*(1.6-.6*nar)+brows[1],.25),.22,.32,m(brow)))
        if ears:f.a(E(H+V(k*rh*.95,-ry*.16,-.5),(.8,1.4,1.0),s))
def strand(f,mat,p0,p1,p2,w,tip=.3):
    H=f.H;p0,p1,p2=(H+V(*p)*V(rh,ry,rh) for p in(p0,p1,p2));n=6;U=np.linspace(0,1,n+1);bz=[(1-u)**2*p0+2*u*(1-u)*p1+u*u*p2 for u in U];wd=[rh*w*(1-u**3)+tip*u for u in U]
    for i in range(n):f.a(C(bz[i],bz[i+1],wd[i],wd[i+1],m(mat)))
def bangs(f,mat,L_,y0=.62,z0=.7):
    for q in L_:f.lock(*q,mat,y0,z0)
def hsheet(f,mat,low=-.86,cut=62):   # smooth curtain of hair around the back and sides of the head
    def fn(q):
        an=np.arctan2(np.abs(q[...,0]),q[...,2]);y=q[...,1]/ry;R_=rh*np.interp(y,[-1.4,-.6,-.2,.3],[.96,1.05,1.08,1.02])+.16*np.abs(np.sin(an*7));edge=low+.09*np.abs(((an*4.2)%1)*2-1)
        return np.maximum.reduce([(np.hypot(q[...,0],q[...,2])-R_)*.8,R_-1.7-np.hypot(q[...,0],q[...,2]),(np.radians(cut)-an)*rh*.8,(edge-y)*ry*.7,(y-.3)*ry])
    f.a(F(f.H,None,rh*1.75,fn,m(mat),.6))
def longhair(f,mat,back=-2.2,side=-1.4,top=1.08,part=True):
    f.cap(top,rh*.34,ry*.36,mat);hsheet(f,mat)
    for k in(-1,1):
        strand(f,mat,(.8*k,.35,.44),(1.02*k,-.5,.66),(.66*k,side,.98),.16);strand(f,mat,(.74*k,.05,-.6),(.98*k,-.7,-.98),(.78*k,back*.86,-1.4),.26);strand(f,mat,(.48*k,.05,-.76),(.62*k,-.8,-1.16),(.5*k,back,-1.6),.28)
    for x in(-.28,.02,.3):strand(f,mat,(x,.0,-.82),(x*1.1,-.8,-1.2),(x*1.2,back*1.06,-1.7),.28)
def updo(f,mat,bun=(0,.95,-.75),r=.5,top=1.09):
    f.cap(top,rh*.3,ry*.34,mat);b=f.H+V(*bun)*V(rh,ry,rh);f.a(blob([E(b,(rh*r,rh*r*.86,rh*r),0),E(b+V(0,rh*r*.35,0),(rh*r*.7,rh*r*.7,rh*r*.7),0)],1.2,mat),torus(b-V(*bun)*V(1,1,1)*1.6,rh*r*.72,.62,mat,V(*bun)));return b
def braid(f,mat,pts,r=1.6,n=8,tie='gold'):
    q=bez([f.H+V(*p)*V(rh,ry,rh) for p in pts],n)
    for i in range(n):c=q[i];s=r*(1-.35*i/n);f.a(E(c+V((-1)**i*s*.28,0,0),(s*1.0,s*.95,s*.95),m(mat)))
    d=nrm(q[-1]-q[-2]);f.a(K(q[-1]-d*1.0,q[-1]+d*.2,r*.62,r*.62,m(tie)),C(q[-1],q[-1]+d*2.2,r*.62,.15,m(mat)))
def brimhat(f,mat,band,R=1.7,h=1.0,top=.62,tilt=(-8,4),wave=.18,edge=None,y=.55,crown=None):
    Rm=rot(0,*tilt);hb=f.H+V(0,ry*y,-.2);rr=rh*R;up=Rm@V(0,1,0)
    def br(q):
        q=np.clip(q,-60,60);r=np.hypot(q[...,0],q[...,2]);w=wave*np.cos(2*np.arctan2(q[...,2],q[...,0]))*(r/rr)**2*4;return np.maximum((r-rr)*.9,np.abs(q[...,1]+.006*r*r-w-.3)-.45)
    f.a(F(hb,Rm,rr+1.5,br,lambda q:WH(np.hypot(q[...,0],q[...,2])>rr-.9,m(edge or mat),m(mat)),.7),K(hb+up*ry*h,hb+up*.2,rh*top,rh*1.02,m(crown or mat),0,0,1,0,.7,(0,0,1)) ,E(hb+up*ry*h,(rh*top,rh*.2,rh*top),m(crown or mat),Rm),K(hb+up*2.4,hb+up*.7,rh*.985,rh*1.05,m(band),0,0,1));return hb,up,Rm
def lantern(p,s=1.,glow='g_sun',metal='brass',lit=True):   # small glass lamp hanging from point p
    p=np.asarray(p,float);o=[torus(p-V(0,.9*s,0),1.1*s,.26*s,metal,(.3,0,1)),K(p-V(0,1.9*s,0),p-V(0,3.3*s,0),.5*s,2.5*s,m(metal)),K(p-V(0,3.2*s,0),p-V(0,3.8*s,0),2.6*s,2.6*s,m(metal)),K(p-V(0,8.0*s,0),p-V(0,9.0*s,0),2.3*s,2.7*s,m(metal))]
    if lit:o+=[E(p-V(0,5.9*s,0),(2.1*s,2.4*s,2.1*s),m(glow)),E(p-V(0,6.1*s,0)+V(.2,0,.9)*s,(1.1*s,1.4*s,1.4*s),m('g_sun2'))]
    else:o+=[E(p-V(0,5.9*s,0),(2.1*s,2.4*s,2.1*s),m('glassb'))]
    for a in range(4):t=np.pi/2*a+.5;x=V(np.cos(t),0,np.sin(t))*2.35*s;o.append(C(p-V(0,3.6*s,0)+x,p-V(0,8.4*s,0)+x,.26*s,.26*s,m(metal)))
    return o
def candle(p,h=3.,r=.9,s=1.):p=np.asarray(p,float);return [C(p,p+V(0,h,0),r,r*.92,m('page')),E(p+V(0,h+.9,0),(r*.9,.6,r*.9),m('page')),E(p+V(0,h+2.5,0),(.75*s,1.5*s,.75*s),m('g_em')),E(p+V(0,h+2.2,.35),(.42*s,.9*s,.6*s),m('g_em2'))]
def bottle(p,c,s=1.):p=np.asarray(p,float);return [E(p,(1.15*s,1.35*s,1.15*s),m(c)),C(p+V(0,1.1*s,0),p+V(0,2.2*s,0),.5*s,.5*s,m('glassb')),C(p+V(0,2.2*s,0),p+V(0,2.7*s,0),.6*s,.6*s,m('wood'))]
def sash(f,a,b,w,mat,bow=2.0):
    s0,s1=f.top+V(*a),f.wa+V(*b);pt=lambda t:s0+(s1-s0)*t+V(0,0,np.sin(t*np.pi)*bow);f.a(*[C(pt(i/7),pt((i+1)/7),w,w,m(mat)) for i in range(7)]);return pt
def shawl(f,mat,trim,dy=.4,wide=1.12,low=.4,amp=.3):   # cloth around the shoulders
    f.a(K(f.top+V(0,1.4,.1),f.top+V(0,-T*low,.25),lb*1.45,sw*wide,(lambda q:WH(q[...,1]<-T*low/2+.35,m(trim),m(mat))),8,amp,.86,.8,.75))
FR_=None
def paint(P_,yaw=38,W=208,H=200,ss=3,scale=2.72,ox=0,oy=17,post=None,H0=None):
    global FR_
    if FR_ is None:
        k=dict(hd.LAST);hd.ranged(38);FR_=[v%1 for v in hd.head_px(38,scale)];hd.LAST.clear();hd.LAST.update(k)
    if H0 is not None:hd.LAST['H']=np.asarray(H0,float)
    hd.LAST.setdefault('H',V(0,40,1))
    u,v=hd.head_px(yaw,scale);dx,dy=((f-x%1+.5)%1-.5 for f,x in zip(FR_,(u,v)))
    for p in P_:
        if not callable(p.mat) and p.mat in FLAT and MATSN[p.mat].startswith('g_'):p.nocast=True
    r=render2(P_,yaw=yaw,W=W,H=H,oy=-H/2+oy+dy,ox=ox+dx,scale=scale,metal=METAL,ss=ss);im=paint2(*r,RAMP,FLAT,CL,NOL,soft=tuple(m(n) for n in FACES+FT));return post(im) if post else im
MATSN={v:k for k,v in ID.items()}
