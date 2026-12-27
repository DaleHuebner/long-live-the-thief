from blib import *
from a1 import tufts,leg
def cragjaw():
    yaw=40;cm=cam(yaw);P_=[];a=P_.extend
    P_.append(blob([E((0,24,-2),(13,14,12),0),E((0,34,-3),(12,10,11),0),E((0,15,0),(10.5,9,9.5),0)],5,'slate'))
    P_.append(shell(P_[0],.8,lambda p:np.maximum(np.abs(p[...,0])-7.2+.18*np.maximum(p[...,1]-20,0),(3-p[...,2]))*.8,'sand'))
    for j in range(4):P_.append(blob([C((k*6.0,27-j*4.4,10.6-j*.5),(0,25.6-j*4.4,12.2-j*.6),.55,.7,0) for k in(-1,1)],.4,'sandD' if 0 else 'slateD'))
    # huge jaw: a pouch full of rocks under a short stone beak
    H=V(0,45,9)
    P_.append(blob([E(H,(11.5,8.0,10.5),0),E(H+V(0,-1.5,9),(9.6,4.6,8),0)],3,'slate'))
    lower=blob([E(H+V(0,-9.5,5),(12.5,5.6,12.5),0),E(H+V(0,-8.0,15),(10.0,3.8,6),0),E(H+V(0,-9,-3),(9,6,6),0)],3,'slateD');P_.append(lower)
    P_.append(blob([E(H+V(0,-14.6,8.5),(9.6,7.6,9.0),0),E(H+V(0,-12.5,2),(8,6,7),0)],3,'pouch'))
    P_.append(blob([E(H+V(0,-5.4,8),(10.6,3.0,11.6),0)],1,'maw'))
    for k in(-1,1):
        for t,l in((12,5.2),(36,6.4),(60,5.6),(84,4.6)):
            r=np.radians(t*k);P_.append(shard(H+V(np.sin(r)*11.6,-7.6,np.cos(r)*13.2+5.0),V(np.sin(r)*.18,1,np.cos(r)*.1),l+1.5,1.9,'bone',(np.sin(r),0,np.cos(r)),.7))
        P_+=[E(H+V(k*7.4,1.7,10.6),(2.0,1.7,1.7),m('g_sun')),E(H+V(k*7.9,1.6,11.7),(.65,1.15,.85),m('black'))]
        P_.append(plate(H+V(k*3.0,3.4,15.4),frame(nrm(V(k*.95,.42,-.45)),V(k*.5,.25,1)),[(-1.6,0),(1.6,0),(1.7,5.6),(0,7.4),(-1.4,5.4)],1.2,'slateD',edge=1.2))
        P_.append(E(H+V(k*2.4,1.4,16.0),(.8,.55,.6),m('black')))
    P_.append(rock(H+V(-2.2,-3.6,11.2),4.8,'sand',5));P_.append(rock(H+V(5.6,-4.0,6.6),4.0,'slate',9))
    # stone plates down the head and back
    for i,(y,z,l,w,t) in enumerate(((52,12,9,4.2,.25),(53,5,13,5.0,-.05),(52,-3,15,5.4,-.35),(47,-10,14,5.2,-.7),(40,-14,12,4.8,-1.0),(32,-14.5,10,4.2,-1.4),(24,-13.5,8,3.6,-1.9))):
        P_.append(shard(V(0,y-3,z),V(0,1,t),l+3,w,'slate',(1,0,.2),.8))
        if i<5:
            for k in(-1,1):P_.append(shard(V(k*6.0,y-4.6,z-.6),V(k*.55,1,t),l*.66+3,w*.78,'slateD',(1,0,.3),.8))
    # arms: long, heavy, one raising a boulder
    for k in(-1,1):
        S=V(k*13.2,34,1)
        if k<0:el,h=S+cm(-9,4,3),S+cm(-7.5,22.5,6)
        else:el,h=S+V(8,-9,3),V(17.5,7.5,14)
        P_.append(E(S,(6.6,6.6,6.2),m('slate')));P_.append(blob([C(S,el,5.0,4.0,0),C(el,h,4.4,3.5,0)],1.6,'slate'))
        P_+=[shard(S+V(k*2,2.5,-1),V(k*.8,1,-.2),9,4.0,'slateD',(0,0,1),.8)] if k>0 else [];P_.append(shard(el+nrm(el-S)*1.0-V(0,1,0),nrm(el-S)+V(0,.1,-.5),7.5,2.8,'slateD',(0,0,1),.8))
        if k<0:
            b=h+cm(0,10.2,1.0);P_.append(rock(b,10.5,lambda q:WH(np.abs(q@nrm(V(.3,1,.1))+1.0)<.5,m('sandD'),m('sand')) if 'sandD' in MATS else m('sand'),3,(1.1,.95,1)))
            P_.append(E(h,(4.2,3.6,4.2),m('slate')))
            for t in(-1.05,-.35,.35,1.05):
                o=cm(np.sin(t),0,np.cos(t));P_+=tube([h+o*3.0,h+o*8.0+V(0,2.6,0),h+o*10.2+V(0,8.0,0)],[1.9,1.6,.9],'slate',6)+[C(h+o*10.2+V(0,7.6,0),h+o*9.8+V(0,11.6,0),1.15,.12,m('hoof'))]
        else:
            P_.append(E(h+V(0,-1.6,.6),(4.4,4.0,4.8),m('slate')));P_+=claw(h+V(0,-4.0,2.5),V(.1,-.12,1),V(0,1,0),7.5,1.9,'hoof',.4,3,'slate')
    for k in(-1,1):
        hip,kn,an=V(k*7.6,14,-1),V(k*11.5,11.5,8.5),V(k*9.8,3.2,4.5);P_.append(blob([C(hip,kn,6.2,4.4,0),C(kn,an,4.0,3.2,0)],1.5,'slate'))
        P_+=claw(V(k*9.8,2.0,6.0),V(k*.14,-.03,1),V(0,1,0),8.5,2.0,'hoof',.5,3,'slate')+[C(V(k*9.8,2,4.5),V(k*9.8,1.6,-2),1.9,.9,m('slate'))]
    P_+=tube([(0,13,-10),(0,8,-18),(-4,5.5,-26),(-10,6.5,-31)],[5.0,3.9,2.6,1.6],'slate',14)
    for p,l in(((0,14.0,-14),7.5),((-.8,10.2,-19.5),6.5),((-4,7.6,-25.5),5.5)):P_.append(shard(V(*p),V(0,1,-.6),l,2.5,'slateD',(1,0,.2),.8))
    P_.append(rock(V(-11.5,6.4,-32),4.6,'slateD',8))
    fx=[]
    for i,(x,y,r) in enumerate(((46,66,8.5),(68,46,7.0),(90,74,9.5))):
        c=cm(x,0,(8,20,4)[i])+V(0,y,0);fx.append(rock(c,r,'sand',20+i,(1.05,1,1)))
        for dx in(-r*.55,0,r*.55):q=c+cm(dx,r*1.15,0);fx.append(C(q,q+V(0,r*(1.5 if dx==0 else 1.0),0),.42,.1,m('g_fog')))
        g=c*V(1,0,1)+V(0,.4,0);fx.append(torus(g+V(0,.4,0),r*1.35,.55,'g_fog',(0,1,0)))
    return P_,fx,dict(yaw=yaw,W=260,H=264,ox=8,fW=390,fox=-58)
def widow():
    yaw=36;cm=cam(yaw);P_=[];a=P_.extend
    # mourning gown that turns into fog
    gb=5.0;P_.append(K((0,40,0),(0,gb,0),4.4,15.5,lambda q:WH(q[...,1]<-(35/2)+2.2,m('silkD'),m('veil')),11,1.0,.92,.3,1.25))
    P_.append(K((0,41,-1),(0,gb+7,-4),5.2,14.8,lambda q:WH(q[...,1]<-(27)/2+1.4,m('silkD'),m('veilD')),9,1.2,.75,1.4,1.2))
    for i in range(13):
        t=2*np.pi*(i+.3)/13;r=(17.5,14.0)[i%2];P_.append(puff(V(np.sin(t)*r,3.4+(i%3)*.7,np.cos(t)*r*.95),(6.6,5.6,6.0)[i%3],i,'fog',5))
    P_+=tube([V(-14,6,-10),V(-24,8,-13),V(-31,12,-10),V(-31,18,-9),V(-26,18.5,-9)],[4.2,3.2,2.2,1.4,.4],'fog',18)
    P_.append(blob([E((0,46,0),(5.0,6.4,3.9),0),C((0,42,0),(0,38,0),3.6,4.3,0),E((0,51.6,0),(6.4,2.8,3.6),0)],2,'veil'))
    P_.append(K((0,42.3,0),(0,39.6,0),4.4,4.9,m('silkD'),0,0,.85));P_+=[E((0,51.2,3.4),(1.5,1.9,.8),m('silk')),E((0,51.2,4.0),(.8,1.1,.6),m('fogD'))]
    H=V(0,60.5,1.0);P_.append(C((0,52,0),H,2.0,2.0,m('ghost')))
    P_.append(blob([E(H,(5.4,6.2,5.3),0),E(H+V(0,-3.8,1.8),(3.0,2.8,3.0),0)],2,'ghost'))
    for k in(-1,1):
        an=np.radians(24);c=H+V(np.sin(an)*k*4.8,-.8,np.cos(an)*4.95);R=rot(k*24);P_+=[E(c,(1.35,.95,.5),m('g_blue2'),R),C(c+R@V(k*1.45,.7,.15),c+R@V(-k*1.1,1.1,.4),.4,.34,m('veilD'))]
    P_.append(C(H+V(-.75,-4.2,4.6),H+V(.75,-4.2,4.6),.26,.26,m('fogD')))
    # pale hair under a wide mourning hat, veil hanging from the brim behind
    P_.append(blob([E(H+V(0,1.8,-1.4),(6.0,5.8,5.8),0)],1,'silk'))
    for k in(-1,1):
        P_+=tube([H+V(k*3.2,4.4,3.6),H+V(k*5.5,.4,3.2),H+V(k*5.7,-7,2.6),H+V(k*5.0,-15,4.4)],[1.0,1.5,1.35,.2],'silk',10)+tube([H+V(k*4.6,2,-2),H+V(k*6.8,-7,-3.4),H+V(k*7.6,-18,-5)],[2.2,2.4,.2],'silk',10)
    R=rot(0,-9,-5);hb=H+V(0,4.6,-.6);rr=16.0
    def brim(q):r=np.hypot(q[...,0],q[...,2]);z=np.clip(r,0,25);return np.maximum((r-rr)*.9,np.abs(q[...,1]+.012*z*z-.5)-.5)
    P_.append(P(hb,R,rr+3,brim,lambda q:WH(np.hypot(q[...,0],q[...,2])>rr-1.1,m('silkD'),m('veilD')),.7))
    P_.append(K(hb+R@V(0,7.6,-.6),hb+R@V(0,.2,0),4.6,6.1,m('veilD')));P_.append(K(hb+R@V(0,2.9,0),hb+R@V(0,.5,0),5.75,6.35,m('silkD')))
    P_.append(E(hb+R@V(0,7.6,-.6),(4.6,1.0,4.6),m('veilD'),R))
    for d,l in(((-.75,.8,-.1),9.5),((-1,.35,-.3),8.5),((-.4,1,-.3),8)):P_.append(plate(hb+R@V(-5.4,2.0,3.0),frame(nrm(V(*d)),V(-.4,.1,1)),leaf_poly(l,1.7),.4,'silk',lambda x,y:-.02*y*y))
    P_.append(rose_(hb+R@V(-5.4,2.0,3.8)))
    # arms: a dim lantern in the near hand, a finger to her lips
    for k in(-1,1):
        S=V(k*6.4,51,0);h=(S+cm(-11.5,-1.5,7)) if k<0 else (H+V(.6,-8.6,8.2));el=ik(S,h,8.4 if k<0 else 7.4,(k*.9,-.9,-.1));u=nrm(h-el);e=h-u*2.2
        P_.append(C(S,el,2.0,2.2,m('veil')));P_.append(K(el-u*.6,e,2.2,4.6 if k<0 else 3.4,lambda q:WH(q[...,1]<-2.1,m('silkD'),m('veil')),6,.4));P_.append(C(e-u*1,h,1.25,1.15,m('ghost' if k<0 else 'silkD')))
        if k<0:
            P_+=hand(h,cm(1,0,0),cm(0,-.4,1),'ghost',1.25);c=h-V(0,9.2,0);P_+=[torus(h-V(0,2.0,0),2.2,.42,'brass',cm(0,0,1)),K(c+V(0,5.4,0),c+V(0,3.4,0),1.3,4.4,m('brass')),K(c+V(0,-3.6,0),c+V(0,-5.0,0),4.2,3.6,m('brass')),E(c,(3.1,3.7,3.1),m('fog')),E(c,(1.4,2.0,3.25),m('g_fog'),rot(yaw*-1))]
            for i in range(6):t=np.radians(60*i+12);o=V(np.sin(t),0,np.cos(t))*3.6;P_.append(C(c+o+V(0,3.8,0),c+o-V(0,3.8,0),.36,.36,m('brass')))
        else:P_+=[E(h,(1.5,1.4,1.4),m('silkD')),C(h+V(0,.4,0),h+V(-.3,4.0,-.9),.6,.45,m('silkD'))]+[C(h+cm(.4,.2-j*.8,1.1),h+cm(-1.0,.2-j*.8,1.3),.5,.45,m('silkD')) for j in(0,1,2)]
    fx=[]
    for i,(x,y,z,r) in enumerate(((30,5,6,8),(42,7,0,10),(56,6,8,9),(70,8,0,11),(84,5,6,8.5),(48,15,-4,8),(64,17,-6,9.5),(78,15,-4,7.5))):fx.append(puff(cm(x,0,z)*V(1,0,1)+V(0,y,0),r,30+i,'fog' if y<10 else 'fogD',6,.6))
    c=cm(58,0,24)*V(1,0,1);fx+=[C(c,c+V(0,20,0),.8,.7,m('bark')),C(c+V(0,19.5,0),c+cm(6,0,0)+V(0,20.5,0),.6,.5,m('bark'))];c=c+cm(6,0,0)+V(0,13.6,0);fx+=[C(c+V(0,3.8,0),c+V(0,7,0),.25,.25,m('brass')),K(c+V(0,4.6,0),c+V(0,2.8,0),1.0,3.4,m('brass')),E(c,(2.6,3.1,2.6),m('ember')),K(c+V(0,-2.8,0),c+V(0,-4,0),3.2,2.8,m('brass'))]
    return P_,fx,dict(yaw=yaw,W=230,H=250,ox=10,fW=390,fox=-66)
def rose_(c):return E(c,(2.0,2.0,1.6),m('fogD'))
def gravelmane():
    yaw=50;cm=cam(yaw);P_=[];a=P_.extend
    P_.append(blob([E((0,40,13),(13,15,12),0),E((0,43,2),(11.5,12,13),0),E((0,37,-12),(11,11.5,12),0),E((0,37,-23),(11,12.5,10),0)],5,'lion'))
    for i in range(6):   # stone plates over the back
        z=2-i*5.6;y=53.5-i*1.7
        for k in(-1,0,1):P_.append(shard(V(k*6.4,y-3.4-abs(k)*2.2,z-abs(k)*1.2),V(k*.55,1,-.75),10-abs(k)*2.2,4.4-abs(k)*.6,'slate' if (i+k)%2 else 'slateD',(1 if k==0 else 0,0,1 if k else .2),.8))
    H=V(0,52,31)
    P_.append(blob([E(H,(9.6,9.6,9),0),E(H+V(0,-3.2,8.5),(6.0,5.0,6.4),0),C(H+V(0,2.4,6),H+V(0,.8,12.5),3.2,2.7,0),E(H+V(0,-8.2,5.4),(4.8,3.4,5.6),0)],2.0,'lion'))
    P_.append(blob([E(H+V(0,-4.2,9.4),(5.6,3.6,5.6),0),E(H+V(0,-8.4,6.2),(4.4,3.2,5.0),0)],1.5,'sand'))
    P_+=[E(H+V(0,-.3,14.4),(2.7,1.8,1.5),m('furD')),C(H+V(0,-2,15.0),H+V(0,-4.4,14.6),.34,.34,m('black'))]
    P_.append(blob([C(H+V(-4.2,-6.2,10.6),H+V(0,-5.2,14.2),.55,.5,0),C(H+V(4.2,-6.2,10.6),H+V(0,-5.2,14.2),.55,.5,0)],.3,'black'))
    for k in(-1,1):
        P_+=[E(H+V(k*5.0,1.6,8.3),(1.8,1.25,1.3),m('g_blue')),E(H+V(k*5.0,1.6,9.2),(.7,.9,.7),m('g_blue2')),C(H+V(k*7.6,3.8,6.8),H+V(k*2.6,2.8,10.2),1.25,1.0,m('lionD')),C(H+V(k*2.6,-5.2,13.2),H+V(k*2.9,-9.2,13.6),1.0,.12,m('bone'))]
        P_.append(plate(H+V(k*7.0,6.5,1.5),frame(nrm(V(k*.8,1,-.1)),V(0,.1,1)),leaf_poly(7,3.2),.9,'lion',lambda x,y:-.07*x*x))
    # mane of cut stone: three rings of slabs fanned round the face, tallest on top like a crown
    g=np.random.RandomState(7)
    for z,n,r,l0,w,mt,ph,tl in((2.5,13,8.8,11,4.2,'slate',0,.30),(-3.5,15,9.6,16,5.0,'slateD',.5,-.05),(-9.5,15,10.4,20,5.6,'slate',0,-.42)):
        for i in range(n):
            t=2*np.pi*(i+ph)/n;o=V(np.sin(t),np.cos(t),0)
            if z>0 and o[1]>.6:continue
            up=max(o[1],0);dn=max(-o[1],0);l=l0*(.82+.55*up**2-.05*dn)*g.uniform(.92,1.1);P_.append(shard(H+V(0,-1,z)+o*r,o+V(0,0,tl),l,w,mt,(0,0,1),.62))
    for t,l in((0,25),(-27,19),(27,19)):r=np.radians(t);P_.append(shard(H+V(np.sin(r)*9.5,np.cos(r)*9.0,5.0),V(np.sin(r)*.9,1,.02),l,4.4,'sun',(0,0,1),.6))
    # legs, near front paw lifted onto a rock
    for k,kn,an,hp in((1,V(9.4,22,20),V(9.0,5,18),V(8,34,13)),(-1,V(-10.4,27,28),V(-10.0,12.5,31),V(-8.6,36,14))):
        P_.append(blob([C(hp,kn,7.4,4.9,0),C(kn,an,4.7,4.1,0)],2,'lion'));P_.append(E(an+V(0,-1.4,2.2),(5.0,3.6,5.8),m('lion')));P_+=claw(an+V(0,-2.2,5.0),V(0,-.05,1),V(0,1,0),5.2,1.9,'hoof',.25,3,'lion')
    P_.append(rock(V(-10.5,3.4,33),8.2,'sand',11,(1.1,.75,1.1)))
    for k,z0 in((1,-26),(-1,-22)):
        hip,st,hk,an=V(k*8.0,35,z0),V(k*9.6,24,z0+8),V(k*9.4,14.5,z0-3.5),V(k*9.2,4.2,z0+.5);P_.append(blob([C(hip,st,8.8,5.6,0),C(st,hk,5.0,3.5,0),C(hk,an,3.5,3.6,0)],2,'lion'));P_.append(E(an+V(0,-1.0,2.4),(4.8,3.4,5.8),m('lion')));P_+=claw(an+V(0,-1.8,5.0),V(0,-.05,1),V(0,1,0),5.0,1.8,'hoof',.25,3,'lion')
    tl=[(0,40,-32),(0,36,-42),(0,40,-51),(0,51,-56)];P_+=tube(tl,[3.0,2.4,2.0,1.9],'lion',18);P_.append(rock(V(0,54,-57),5.4,'slateD',13));P_+=[shard(V(0,55,-57)+V(np.sin(t)*3.5,np.cos(t)*3.5,0),V(np.sin(t),np.cos(t),-.3),7.5,2.8,'slate',(0,0,1),.7) for t in np.linspace(-1.9,1.9,6)]
    for i,(x,z,r) in () and enumerate(((-15,-20,7.5),(-6,-30,8),(4,-34,8),(15,-24,7.5),(-17,-10,6),(17,-8,7),(0,-14,7))):P_.append(puff(V(x,3.2,z),r,i+3,'fog',5,.6))
    fx=[]
    for i,(x,y,r) in enumerate(((60,80,9.5),(82,50,8),(104,84,8.5))):
        c=cm(x,0,(10,22,8)[i])*V(1,0,1)+V(0,y,0);fx.append(rock(c,r,'sand',40+i,(1.05,1,1)))
        for dx in(-r*.55,0,r*.55):q=c+cm(dx,r*1.15,0);fx.append(C(q,q+V(0,r*(1.5 if dx==0 else 1.0),0),.42,.1,m('g_fog')))
        g_=c*V(1,0,1);fx.append(torus(g_+V(0,.6,0),r*1.35,.6,'g_fog'))
    for i,(x,y,z,r) in enumerate(((52,5,-6,9),(68,8,-10,11),(86,7,-8,10),(104,9,-10,11),(76,19,-16,9),(96,20,-16,9))):fx.append(puff(cm(x,0,z)*V(1,0,1)+V(0,y,0),r,60+i,'fogD' if y>10 else 'fog',6,.6))
    return P_,fx,dict(yaw=yaw,W=330,H=270,ox=-8,fW=450,fox=-66)
B_={'cragjaw':cragjaw,'mist-widow':widow,'gravelmane':gravelmane}
