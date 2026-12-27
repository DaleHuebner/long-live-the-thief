# The Starfall: enemies for level 50
from mob import *
from e5 import fwing
def on(b,cm,x,yy):   # nearest skin point of shape b at screen x and height yy
    z=np.linspace(60,-40,2000);q=V(0,yy,0)+cm(x,0,0)+z[:,None]*cm(0,0,1);h=b.d(q)<0;p=q[np.argmax(h)];g=np.array([b.d((p+np.eye(3)[j]*.05)[None])[0]-b.d((p-np.eye(3)[j]*.05)[None])[0] for j in range(3)]);return p,nrm(g)
def colossus():
    yaw=36;cm=cam(yaw);P_=[]
    # a walking anvil of starmetal; everything loose falls towards its chest
    for k in(-1,1):
        x=k*10.0;z=3.0*k;P_+=[B(V(x,2.8,z+2.2),(6.6,2.9,8.4),1.3,m('starmD')),K(V(x,20,z),V(x,5.2,z),5.4,6.8,m('starm')),torus(V(x,7.4,z),6.5,.95,'brass'),blob([E(V(x,20.5,z+2.0),(6.2,5.4,5.8),0)],1,'starm'),C(V(x,21,z),V(k*7.5,30,0),5.6,6.2,m('starmD'))]
    P_.append(blob([E((0,33,0),(14,7.5,11),0)],1,'starmD'));P_+=[K((0,37.0,0),(0,32.6,0),13.4,14.2,m('strap'),0,0,.8),plate(V(0,34.6,11.8),frame((0,1,0),(0,0,1)),star_poly(5,5.2,2.4),1.0,'brass')]
    P_.append(blob([E((0,51,-.5),(20.0,15.0,13.5),0),E((0,61,-1.5),(18.5,9.0,11.5),0),E((0,42,-.5),(14,6,10.5),0)],4,'starm'))
    # a hollow in the chest with a small dark star pulling inward
    c=V(0,52.5,12.0);P_+=[torus(c,8.0,2.2,'brass',(0,-.05,1)),P(c+V(0,0,-.4),frame((0,0,1),(0,1,0)),9,lambda q:np.maximum(np.hypot(q[...,0],q[...,2])-7.4,np.abs(q[...,1])-1.2)*.8,m('night'),.8),E(c+V(0,0,1.2),(3.4,3.4,2.4),m('black')),torus(c+V(0,0,1.4),5.0,.75,'g_vio2',(.12,.25,1))]
    for a in range(0,360,60):t=np.radians(a+30);P_.append(shard(c+V(np.cos(t)*9.4,np.sin(t)*9.4,-.6),V(np.cos(t),np.sin(t),-.15),6.0,2.1,'brass',(0,0,1),.55))
    # small head sunk between the shoulders, one star for a brow
    H=V(0,72.5,4.0);P_+=[blob([E(H,(6.8,6.6,6.6),0),E(H+V(0,-3.6,2.0),(5.6,3.8,5.4),0)],2,'starm'),K(H+V(0,-3,0),V(0,63,.5),6.4,9.0,m('starmD'))]
    P_.append(plate(H+V(0,-.2,6.3),frame((0,1,0),(0,0,1)),[(-4.8,-1.2),(4.8,-1.2),(4.4,1.3),(-4.4,1.3)],.6,'black',lambda x,y:-.08*x*x));P_+=[E(H+V(k*2.3,-.1,6.6),(1.3,.8,.7),m('g_star'),rot(k*20)) for k in(-1,1)]
    P_.append(plate(H+V(0,4.6,5.2),frame((0,1,-.35),(0,.35,1)),star_poly(4,4.6,1.6),.7,'starg'))
    for k in(-1,1):P_+=tube([H+V(k*5.6,2.6,0),H+V(k*10.5,4.0,-.5),H+V(k*12.0,10.0,-.5)],[2.2,1.8,.2],'brass',9)
    for k in(-1,1):
        S=V(k*23.0,60.5,-1);P_+=[blob([E(S,(9.8,8.6,9.4),0)],1,'starm'),torus(S+V(k*1.2,-3.0,0),8.8,1.2,'brass',(k*.4,1,0))]
        P_+=[shard(S+V(k*2.0,5.5,dz),V(k*.55,1,dz*.06),9.5-abs(dz)*.6,2.7,'starmD',(0,0,1),.7) for dz in(-4,0.5,5)]
        h=S+(cm(-7,-30,11) if k<0 else cm(8,-29,9));el=ik(S,h,17.0,(k*1.0,-.1,-.5));u=nrm(h-el);P_+=[C(S,el,5.4,4.8,m('starmD')),E(el,(5.9,5.9,5.9),m('starm')),K(el+u*2.0,h-u*1.0,5.8,9.0,m('starm')),torus(h-u*1.6,8.8,1.2,'brass',u),torus(el+u*3.6,6.2,.9,'brass',u),blob([E(h+u*5.0,(8.6,8.4,8.0),0,frame(u,cm(0,0,1)))],1,'starmD')]
        for i in range(4):q=h+u*5.4+cm((i-1.5)*3.7,0,6.0);P_.append(C(q,q+u*5.2-cm(0,0,2.0),2.1,1.9,m('starm')))
        P_.append(C(h+u*3.0+cm(k*6.6,0,3.6),h+u*8.4+cm(k*3.8,0,7.8),2.1,1.8,m('starm')))
    fx=[];c=flat(cm(92,0,24));fx+=[gring(c,26,1.0,'g_vio'),gring(c,9,.9,'g_vio2')]
    for i in range(12):   # arrows pulling in
        a=2*np.pi*i/12+.26;o=V(np.cos(a),0,np.sin(a));p=c+o*14+V(0,.7,0);fx+=[C(p+o*8.5,p+o*2,.2,1.0,m('g_vio2'))]
    for x,y,z,rr in((-15,16,4,3.2),(3,25,-4,4.0),(17,14,6,3.0),(-4,11,10,2.2)):fx+=[rock(c+cm(x,y,z),rr,'slate',int(x+40),(1.1,1,1)),dash(c+cm(x,y-rr-1.5,z),cm(-x,-14,0),-6,.6,'g_vio2') if 0 else C(c+cm(x,y+rr+7,z),c+cm(x,y+rr+1.5,z),.12,.7,m('g_vio2'))]
    return P_,fx,dict(yaw=yaw,W=290,H=270,ox=2,fox=-60)
def archer():
    yaw=36;cm=cam(yaw);P_=[];hy=29.0
    # hair like a comet's tail, bow like a crescent moon
    for k in(-1,1):
        a_=(k*5.2,3.6,5.0*k-.6);o,kn,u=pleg(k,(k*2.7,hy,0),a_,13.4,2.4,'night');P_+=o+[K(kn+u*2.0,V(*a_)-u*.2,2.8,2.4,m('navy')),torus(kn+u*2.6,2.75,.5,'starg',u)]+boot(V(*a_),k,'navy','dark',.92)
    P_.append(cape(V(0,43.5,-3.4),V(-4,9,-14),5.6,12.0,'navy','starg',(0,.2,-1),2.4,6,3,1.1,seed=71,tw=.95,curl=2.6,under='night'))
    P_.append(blob([E((0,40.5,0),(6.0,7.4,4.6),0),E((0,34,0),(4.8,4.2,3.9),0)],2,'navy'));P_+=[K((0,34.4,0),(0,31.8,0),5.1,5.5,m('strap'),0,0,.85),plate(V(0,33.1,4.9),frame((0,1,0),(0,0,1)),star_poly(5,2.6,1.2),.5,'starg')]
    for i,x in enumerate((-5.0,-1.8,1.8,5.0)):P_.append(plate(V(x,32.4,3.9-abs(x)*.42),frame(nrm(V(-x*.06,1,-.14)),V(x*.2,.1,1)),[(-1.9,0),(1.9,0),(1.8,-6.0),(0,-8.4),(-1.8,-6.0)],.45,lambda q,d:WH(d>-.55,m('starg'),m('navy')),lambda x,y:-.05*x*x))
    for x,y in((-2.6,43.5),(1.8,39.0),(-1.6,37.0)):P_.append(plate(V(x,y,4.4),frame((0,1,0),(x*.08,0,1)),star_poly(4,1.5,.5),.5,'g_star'))
    P_.append(K((0,47.6,.4),(0,42.0,.2),3.6,8.0,lambda q:WH(q[...,1]<-1.7,m('starg'),m('starmD')),8,.45,.82,.3,.75))
    H=V(0,53.0,1.5);P_+=[C((0,46,0),H,1.9,1.8,m('ghost')),blob([E(H,(5.0,5.7,4.9),0),E(H+V(0,-3.7,2.0),(2.8,2.6,2.8),0)],2,'ghost')]
    for k in(-1,1):P_+=[E(H+V(k*2.1,.2,4.5),(1.3,.85,.6),m('starmD'),rot(k*22,0,-k*8)),E(H+V(k*2.1,.2,4.85),(.7,.6,.5),m('g_star'),rot(k*22)),C(H+V(k*3.3,1.9,3.8),H+V(k*1.2,1.5,4.9),.36,.3,m('starg')),leaf(H+V(k*4.4,.2,-.4),V(k*.85,.55,-.5),V(0,.2,1),6.6,1.6,'ghost',None,.02,.4)]
    P_.append(C(H+V(-.8,-3.5,4.6),H+V(.8,-3.5,4.65),.24,.24,m('starmD')))
    P_.append(blob([E(H+V(0,2.2,-1.2),(5.8,5.2,5.4),0)],1,'starg'));P_.append(torus(H+V(0,3.4,-.2),5.4,.65,'starm',(0,1,-.16)));P_.append(plate(H+V(0,4.6,5.3),frame((0,1,-.1),(0,0,1)),star_poly(4,2.7,.9),.5,'g_vio2'))
    for k in(-1,1):P_+=tube([H+V(k*1.4,5.6,3.0),H+V(k*4.5,2.6,3.6),H+V(k*5.0,-3.6,3.2),H+V(k*4.4,-7.0,4.0)],[1.1,1.3,1.0,.12],'starg',9)
    for y,l,w,z in((3.5,38,3.0,-5),(0,31,2.6,-6),(-3.2,24,2.2,-6),(6.0,27,2.2,-5)):P_+=tube([H+V(0,y*.6,-3.2),H+cm(-10,y+3.0,z),H+cm(-l*.62,y+7.5,z),H+cm(-l,y+7.0+y*1.2,z)],[w*.95,w,w*.7,.12],'starg',16)
    # bow drawn upward, with a star at the arrow's tip
    d=nrm(cm(.95,.28,.10));up=nrm(np.cross(cm(0,0,1),d));gp=V(0,45.0,0)+cm(23.5,6.0,8.5);tp=lambda s,b:gp+up*s-d*b
    lim=[(0,0,1.5),(7,-.6,1.55),(14,1.4,1.3),(20,5.0,.9),(24,9.5,.2)]
    for sg in(-1,1):P_+=tube([tp(sg*a,b) for a,b,_ in lim],[w for *_,w in lim],'starm',18)+[E(tp(sg*7,-.6),(2.0,2.0,2.0),m('starg'))]
    ns=gp-d*16.5;P_+=[C(tp(23.2,8.8),ns,.24,.24,m('g_star')),C(tp(-23.2,8.8),ns,.24,.24,m('g_star')),C(ns,gp+d*8,.5,.5,m('starm')),plate(gp+d*10.5,frame(d,cm(0,0,1)),star_poly(4,6.4,1.9),.9,'starg')]
    for k,h,ax,bl,po in((1,gp-d*.6,up,11.6,(.4,-1,-.2)),(-1,ns-d*.6,up,8.6,(-.5,-.5,1.0))):
        S=V(k*6.4,44.6,0);A,el,u=arm(S,h,bl,po,1.9,'night');P_+=[A,K(el+u*1.8,h-u*1.6,2.2,2.5,m('navy')),torus(h-u*1.9,2.4,.4,'starg',u)]+hand(h,ax,d if k<0 else -d,'ghost',1.2)
    fx=[]
    for i,(x,y) in enumerate(((50,62),(68,44),(86,66),(104,40),(122,58))):
        p=V(0,y,0)+cm(x,0,8);dd=nrm(cm(.42,-1,0));fx+=[E(p,(3.3,3.3,3.3),m('starg')),C(p-dd*2,p-dd*17,2.5,.15,m('vglow')),C(p-dd*1.5+cm(0,0,1.6),p-dd*9,1.5,.1,m('g_vio2'))];g_=flat(cm(x+(y)*.30,0,8+(-1)**i*5));fx.append(gring(g_,5.2,.65,'g_vio'))
    return P_,fx,dict(yaw=yaw,W=250,H=230,ox=6,fox=-90,fW=600,fH=320)
def seer():
    yaw=36;cm=cam(yaw);P_=[]
    # an empty robe full of night sky, turning three small moons
    P_.append(K((0,46,0),(0,3.5,0),4.8,14.5,lambda q:WH(q[...,1]<-19.7,m('g_vio'),WH(q[...,1]<-17.0,m('vcape'),m('night'))),10,1.1,.9,.3,1.1))
    P_.append(cape(V(0,51,-4.0),V(-3,5,-17),7.2,16.0,'vcape','vglow',(0,.22,-1),2.0,7,3,1.3,seed=81,tw=1.0,curl=3.2,under='night'))
    P_.append(blob([E((0,48,0),(7.2,7.8,5.2),0)],1,'night'));P_+=[K((0,43.6,0),(0,40.6,0),6.0,6.6,m('starm'),0,0,.86)]
    P_.append(plate(V(0,31,6.8),frame((0,1,-.13),(0,0,1)),[(-3.0,11.0),(3.0,11.0),(3.7,-20.5),(0,-24.0),(-3.7,-20.5)],.5,lambda q,d:WH(d>-.8,m('starg'),m('vcape')),lambda x,y:-.04*x*x))
    for y,r in((38.0,1.9),(31.5,2.5),(24.0,1.9),(17.0,2.6)):P_.append(plate(V(0,y,7.75+(31-y)*.13),frame((0,1,-.13),(0,0,1)),star_poly(4,r,r*.32),.45,'g_vio2'))
    P_.append(K((0,56.0,.4),(0,47.5,.2),4.4,11.2,lambda q:WH(q[...,1]<-3.0,m('starg'),m('vcape')),9,.5,.82,.3,.75))
    # a deep hood with a spiral of stars where the face should be
    H=V(0,62.0,1.8);P_.append(E(H+V(0,-.4,1.0),(6.0,7.0,5.4),m('night')))
    fr_=frame((0,1,0),V(0,0,1))
    for arm_ in(0,1):
        q=[H+V(np.cos(t+arm_*np.pi)*(.7+t*.95),np.sin(t+arm_*np.pi)*(.7+t*1.05)-.4,6.5-.045*(.7+t*.95)**2) for t in np.linspace(.1,3.6,15)];P_+=[C(q[i],q[i+1],.95-.055*i,.95-.055*(i+1),m('g_vio' if i>6 else 'g_vio2')) for i in range(14)]
    P_.append(E(H+V(0,-.4,6.4),(1.5,1.5,.9),m('g_vio2')))
    def hood(q):
        e=np.linalg.norm(q/V(8.0,9.0,8.0),axis=-1);d=(e-1)*7.8;t=np.clip((q[...,1]-3)/13,0,1);ax=np.stack([0*t,3+13*t,-2.0-6.0*t*t],-1);d2=(np.linalg.norm(q-ax,axis=-1)-(6.4*(1-t)**.8+.4))*.7;h=np.clip(.5+.5*(d-d2)/3,0,1);d=d+(d2-d)*h-3*h*(1-h);op=np.linalg.norm((q-V(0,-1.6,7.4))/V(6.0,7.2,7.0),axis=-1);return np.maximum(d,-(op-1)*5.6)
    P_.append(F(H,None,21,hood,lambda q:WH(np.linalg.norm((q-V(0,-1.6,7.4))/V(6.0,7.2,7.0),axis=-1)<1.13,m('starg'),m('vcape')),.55));P_[-1].nocast=True
    for k,p in((-1,(-14.5,1.5,9)),(1,(15.5,4.5,7))):
        S=V(k*8.2,52,0);h=S+cm(*p);A,el,u=arm(S,h,9.6,(k*.7,-1,-.3),2.5,'night');P_+=[A,K(el-u*.6,h-u*2.0,2.8,5.4,lambda q:WH(q[...,1]<-3.0,m('starg'),m('vcape')),6,.5),E(h,(1.7,1.7,1.7),m('ghost'))]+[C(h+cm(np.sin(t)*.9,.7,.3),h+cm(np.sin(t)*5.0,np.cos(t)*5.2,1.0),.65,.14,m('ghost')) for t in(-1.0,-.4,.2,.8)]
    # three moons on a thin orbit
    oc=V(0,45,0);ax=nrm(cm(-.20,1,.28));X=nrm(np.cross(ax,cm(0,0,1)));Z=np.cross(X,ax);R0=30
    q=[oc+(X*np.cos(t)+Z*np.sin(t))*R0 for t in np.linspace(0,2*np.pi,65)];fr=[C(q[i],q[i+1],.42,.42,m('g_vio')) for i in range(64)];P_+=fr
    mo=[(oc+(X*np.cos(np.radians(a))+Z*np.sin(np.radians(a)))*R0,r,mt) for a,r,mt in((200,4.6,'starg'),(325,5.6,'vglow'),(60,3.8,'ghost'))]
    for p,r,mt in mo:P_.append(E(p,(r,r,r),m(mt)))
    gone=[f for f in fr if any(np.linalg.norm(f.c-p)<r+.8 for p,r,_ in mo)];P_=[p for p in P_ if not any(p is f for f in gone)]
    for p in fr:p.nocast=True
    fx=[];c=V(0,33,0)+cm(94,0,12)
    fx+=[E(c,(9.0,9.0,9.0),m('black')),torus(c,24.5,.95,'g_vio',cm(0,0,1)),torus(c,15.5,.6,'g_vio2',cm(.25,1,.40))]
    for a in(90,210,330):   # three marks to hit in time
        o=c+cm(np.cos(np.radians(a))*24.5,np.sin(np.radians(a))*24.5,2);fx+=[E(o,(5.2,5.2,5.2),m('vglow')),plate(o+cm(0,0,5.2),frame(cm(0,1,0),cm(0,0,1)),star_poly(4,4.2,1.4),.5,'g_vio2')]
    fx+=[C(c+cm(np.cos(a)*20.5,np.sin(a)*20.5,0),c+cm(np.cos(a)*12.5,np.sin(a)*12.5,0),.15,1.0,m('g_vio2')) for a in np.radians((30,150,270))]
    return P_,fx,dict(yaw=yaw,W=260,H=260,ox=2,fox=-95,fW=520)
def hawk():
    yaw=40;cm=cam(yaw);P_=[];y=50
    # a hawk with a dying star burning through its chest
    b=body([(0,y+9,6,6.6),(0,y+1,2.5,9.2),(0,y-8,-3.5,7.8),(0,y-15,-9,4.4)],'night',2,12);P_.append(b)
    H=V(0,y+19.5,13);P_+=[body([(0,y+8,6,6.2),(0,y+14,9,5.4),(0,y+18.5,11.5,5.2)],'night',1.5,6),blob([E(H,(6.0,5.6,6.4),0)],1,'navy'),blob([E(H+V(0,-2.0,2.6),(4.7,3.4,4.4),0)],1,'starg')]
    P_+=tube([H+V(0,-.2,5.6),H+V(0,-.6,10.4),H+V(0,-5.0,12.4)],[2.9,2.0,.15],'brass',8)+[blob([C(H+V(0,-3.0,4.6),H+V(0,-3.7,8.4),1.7,.6,0)],.5,'brass')]
    for k in(-1,1):P_+=[E(H+V(k*4.2,.9,4.0),(1.7,1.5,1.5),m('g_star')),E(H+V(k*4.8,.8,4.9),(.6,1.0,.7),m('black')),C(H+V(k*5.2,3.2,2.0),H+V(k*2.0,1.5,7.4),1.3,.9,m('night'))]
    for i,(a,l) in enumerate(((-24,11),(-46,10),(-4,9.5))):t=np.radians(a);P_.append(shard(H+V(0,3.6,-2.0+i*.4),V(0,np.cos(t),np.sin(t)-.45),l,2.1,'starg' if i%2 else 'navy',(1,0,0),.5))
    # star core with cracks of light
    p,n=on(b,cm,1.5,y+1.5);P_+=[E(p-n*1.0,(4.4,4.4,2.4),m('g_star'),frame((0,1,0),n)),plate(p+n*.9,frame((0,1,0),n),star_poly(8,8.4,3.4),.7,lambda q,d:WH(np.hypot(q[...,0],q[...,1])<3.0,m('g_sun2'),m('starg')))]
    for k in(-1,1):
        X=nrm(cm(k*.97,.02,-.24 if k<0 else -.20));Y=nrm(V(0,1,0)-X*X[1]);P_+=fwing(V(k*5.8,y+6,1.0),X,Y,42,(('navy','starg'),('night','vglow'),'navy','night'),k)
        hip=V(k*4.0,y-10,-1);kn=V(k*5.0,y-15.5,4);an=V(k*5.0,y-22,4.5);P_+=[blob([C(hip,kn,4.2,2.5,0)],1,'navy'),C(kn,an,1.3,1.15,m('brass'))]+claw(an,V(k*.15,-.55,.85),V(0,.8,.5),7.6,1.1,'hoof',.7,3,'brass')+[C(an,an+V(0,-2.6,-3.4),1.0,.1,m('hoof'))]
    for i,a in enumerate((-30,-15,0,15,30)):
        t=np.radians(a);d=nrm(cm(-.55+np.sin(t)*.9,-.85*np.cos(t),-.25));P_.append(plate(V(0,y-14.5,-9.5)+V(0,0,-.5*abs(i-2)),frame(d,cm(0,.1,1)),leaf_poly(29-abs(i-2)*2.5,4.2),.5,lambda q,e:WH(q[...,1]>20.5,m('starg'),WH(np.abs(q[...,1]-16.5)<1.0,m('vglow'),m('navy'))),lambda x,y:-.02*x*x))
    fx=[];c=flat(cm(112,0,12));g=np.random.RandomState(3)
    sf=c+flat(cm(-4,0,17))
    for i in range(70):   # everything burns except one round spot
        r_=np.sqrt((i+.5)/70);t=i*2.39996;p=c+flat(cm(np.cos(t)*r_*46,0,np.sin(t)*r_*40))
        u=(p-sf)@cm(1,0,0);v=(p-sf)@nrm(flat(cm(0,0,1)))
        if abs(u)<19 and v>-19:continue
        h=g.uniform(8,13);fx.append(K(p+V(0,h,0),p+V(0,.1,0),.12,2.6,(lambda h:lambda q:WH(q[...,1]>h*.12,m('g_em'),WH(q[...,1]>-h*.22,m('g_sun'),m('g_em2'))))(h)))
    fx+=[gring(sf,14.5,1.2,'g_blue'),gring(sf,8.5,.8,'g_blue2')]
    return P_,fx,dict(yaw=yaw,W=360,H=310,ox=0,fox=-105,fW=720,fH=360)
def wyrm():
    yaw=40;cm=cam(yaw);P_=[]
    # a long sky serpent, scales like a night full of stars
    pts=[(-30,10,-20,.6),(-22,8,-14,3.0),(-6,11,-4,5.0),(10,19,4,6.6),(12,32,2,7.4),(-2,41,-5,7.8),(-14,51,-8,7.6),(-11,65,-1,7.0),(2,74,8,6.4)]
    P0=[V(0,0,0)+cm(x,0,z)*V(1,0,1)+V(0,yy,0) for x,yy,z,_ in pts];a=[(*p,r[3]) for p,r in zip(P0,pts)];n=48;q=bez(P0,n);rr=np.interp(np.linspace(0,1,n+1),np.linspace(0,1,len(a)),[t[3] for t in a])
    P_+=[C(q[i],q[i+1],rr[i],rr[i+1],m('navy')) for i in range(n)];near=cm(0,0,1)
    nT=lambda i:nrm(q[min(i+1,n)]-q[max(i-1,0)])
    # pale belly plates along the lower side, mane along the top
    for i in range(5,n-1):
        T=nT(i);s=nrm(np.cross(near,T))
        if i%2==0:e=nrm(-s*.92+near*.62);P_.append(E(q[i]+e*rr[i]*.50,(rr[i]*.62,2.1,rr[i]*.62),m('ghost'),frame(T,e)))
        if i%2==1 and i<n-3:o=nrm(s-T*.55);P_.append(shard(q[i]+s*(rr[i]-1.4),o,6.0+rr[i]*.55,2.4,'vglow' if i%4==1 else 'vcape',near,.5))
    for i,r in((9,1.8),(14,2.3),(19,2.7),(24,2.2),(29,2.9),(38,2.6)):   # stars on the near side
        T=nT(i);s=nrm(np.cross(near,T));o=nrm(near-T*(near@T)+s*.25);P_.append(plate(q[i]+o*(rr[i]+.1),frame(V(0,1,0)-o*o[1],o),star_poly(4,r,r*.34),.5,'g_star'))
    L=nrm(cm(.95,-.10,.45));H=q[-1]+L*5.0+V(0,1.5,0);F_=frame(V(0,1,0)-L*L[1],L);w=lambda x,y,z:H+F_@V(x,y,z)
    P_+=[blob([E(H,(7.0,6.2,7.4),0,F_),C(w(0,-.4,4),w(0,-1.6,15.5),5.0,3.6,0)],1.8,'navy'),blob([C(w(0,-5.0,2),w(0,-8.2,13.0),3.8,2.4,0)],1,'silk'),blob([C(w(0,-3.9,5),w(0,-6.2,14.0),3.2,2.4,0)],1,'vglow')]
    for k in(-1,1):
        P_+=[E(w(k*5.2,1.8,5.6),(1.8,1.6,1.8),m('g_star')),E(w(k*5.9,1.7,6.4),(.55,1.25,.8),m('black')),C(w(k*6.0,4.2,3.0),w(k*3.0,2.6,9.4),1.4,1.0,m('starg')),E(w(k*1.8,-.4,18.6),(1.5,1.2,1.2),m('navy'))]
        for z,l in((16.0,3.6),(12.4,2.6)):P_.append(C(w(k*(3.4-z*.03),-3.2,z),w(k*(3.3-z*.03),-3.2-l,z+.3),.8,.1,m('bone')))
        P_+=tube([w(k*3.6,4.2,-1),w(k*6.0,10,-6),w(k*5.0,14.5,-13),w(k*8.0,20,-17)],[2.1,1.8,1.2,.15],'starg',14)+tube([w(k*5.4,8.6,-5),w(k*9.0,12.0,-3.5),w(k*10.5,16.0,-5)],[1.4,1.1,.15],'starg',7)
        P_+=tube([w(k*3.4,-1.0,16.5),w(k*8.5,-2.5,20),w(k*11.5,-8.0,17),w(k*13.5,-11.0,20)],[.85,.7,.55,.12],'vglow',14)
        for y_,l,z in((1.5,14,-3),(-1.8,12,-3),(-4.6,10,-2)):P_+=spike(w(k*5.4,y_,z),F_@V(k*.75,.05,-1),l,2.2,'vglow',(0,-1.0,0),5)
    P_+=spike(w(0,-8.4,12),F_@V(0,-1,-.35),7.5,1.5,'vglow',(0,0,0),4)
    te=q[0];d=-nT(0);P_.append(plate(te-d*2.0,frame(d,near),[(-.8,0),(-4.5,4.0),(-3.0,9.0),(0,15.0),(3.0,9.0),(4.5,4.0),(.8,0)],.7,'vglow'))
    fx=[]
    for i,(x,y,s) in enumerate(((66,58,5.0),(84,36,6.0),(104,62,5.0),(122,34,6.6))):
        p=V(0,y,0)+cm(x,0,8);t=nrm(cm(.62,-.80,0));fx+=[plate(p,frame(cm(.1*(-1)**i,1,0),cm(0,0,1)),star_poly(5,s*1.45,s*.66),1.2,'starg',edge=2.0)]
        qq=bez([p-t*4,p-t*13+cm(-3*(-1)**i,1,0),p-t*24+cm(4*(-1)**i,3,0)],12);fx+=[C(qq[j],qq[j+1],1.7*(1-j/12)+.1,1.7*(1-(j+1)/12)+.1,m('g_vio' if i%2 else 'g_vio2')) for j in range(12)]
    return P_,fx,dict(yaw=yaw,W=300,H=330,ox=-4,fox=-80,fW=560,fH=340)
B_={'starmetal-colossus':colossus,'comet-archer':archer,'nebula-seer':seer,'supernova-hawk':hawk,'starscale-wyrm':wyrm}
