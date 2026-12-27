from blib import *
from a1 import tufts
def loom():
    yaw=36;cm=cam(yaw);P_=[]
    # abdomen: a ball of wound silk with one woven star
    A=V(0,40,-19);R=rot(0,-24)
    def silkmat(q):
        x,y,z=q[...,0],q[...,1],q[...,2];lat=np.degrees(np.arcsin(np.clip(y/np.maximum(np.linalg.norm(q,axis=-1),1e-6),-1,1)));return WH((np.abs(lat-8)<5)|(np.abs(lat+22)<3)|(np.abs(lat-36)<3),m('thread'),WH((np.abs(lat-8)<8)|(lat>62),m('silk'),m('silkD')))
    P_.append(E(A,(17.5,16.5,18.5),silkmat,R));P_+=[E(A+V(0,-3,-17.5),(4,3.6,4.5),m('chitin')),C(A+V(0,-4,-20),A+V(0,-6,-24.5),2,.5,m('chitin'))]
    # the loom frame she carries, strung with blue thread
    F0=A+V(0,14.0,-1);w=15.5;h=29
    for k in(-1,1):P_+=[C(F0+V(k*w*.72,-4,0),F0+V(k*w,h,0),1.9,1.5,m('wood')),E(F0+V(k*w,h+1.2,0),(2.3,2.3,2.3),m('brass')),C(F0+V(k*w*.72,-4,0),F0+V(k*w*.4,-12,3),1.9,1.6,m('wood'))]
    P_+=[C(F0+V(-w-3.2,h-3.2,.6),F0+V(w+3.2,h-3.2,.6),1.7,1.7,m('wood')),C(F0+V(-w*.86,5.0,.6),F0+V(w*.86,5.0,.6),1.6,1.6,m('wood'))]
    for i in range(9):x=(i-4)/4*.82;P_.append(C(F0+V(x*w*.92,5.6,1.0),F0+V(x*w,h-3.6,1.0),.42,.42,m('thread')))
    P_.append(plate(F0+V(0,5.6,1.0),frame(V(0,1,0),V(0,0,1)),[(-w*.76,0),(w*.76,0),(w*.80,7.6),(-w*.80,7.6)],.5,lambda q,d:WH(np.abs((q[...,1]-3.8))<1.0,m('vglow'),WH(np.abs(q[...,1]-3.8)<2.3,m('silk'),m('silkD')))))
    # body and head: a porcelain mask with eight calm eyes
    P_.append(blob([E((0,36,-1),(9.4,8.0,9.5),0),E((0,43,3),(6.4,7.0,6.2),0),E((0,34,-8),(6,5,6),0)],3,'chitin'))
    H=V(0,54,8.5);P_.append(blob([E(H+V(0,1.5,-3),(7.8,7.8,7.2),0),C(H+V(0,-3,-3),(0,44,3),4,4.4,0)],2,'chitin'))
    P_.append(blob([E(H+V(0,.4,1.0),(7.0,7.8,5.4),0),E(H+V(0,-5.2,2.2),(3.9,3.4,3.7),0)],2.4,'bone'))
    for k in(-1,1):
        for x,y,z,r in((2.7,-.9,6.0,1.6),(5.2,.7,4.0,1.15),(2.1,3.3,5.6,.95)):P_+=[E(H+V(k*x,y,z),(r*1.05,r,.7),m('black'),rot(k*x*9)),E(H+V(k*(x-r*.15),y+r*.1,z+.5),(r*.6,r*.6,.4),m('g_blue'),rot(k*x*9))]
    P_.append(C(H+V(-.7,-4.4,5.7),H+V(.7,-4.4,5.7),.26,.26,m('rose')))
    # hair bun held by two needles
    P_.append(blob([E(H+V(0,3.4,-3.2),(8.2,7.4,7.4),0)],1,'silkD'));P_.append(E(H+V(0,12.2,-4.4),(5.6,4.6,5.4),m('silkD')));P_.append(torus(H+V(0,9.0,-3.8),4.6,1.0,'thread',(0,1,.1)))
    for k in(-1,1):d=nrm(V(k*1,.62,.15));P_+=[C(H+V(0,12.4,-4.4)-d*9.5,H+V(0,12.4,-4.4)+d*10.5,.62,.5,m('tung')),E(H+V(0,12.4,-4.4)+d*11,(1.35,1.35,1.35),m('brass'))]
    # shawl
    P_.append(K((0,46.8,3.6),(0,36.5,4.4),4.8,11.0,lambda q:WH(q[...,1]<-4.0,m('thread'),WH(q[...,1]<-2.6,m('silkD'),m('silk'))),10,.5,.9,.4,.8));P_.append(E((0,44.6,10.6),(1.7,1.7,1),m('brass')));P_.append(E((0,44.6,11.4),(.95,.95,.7),m('thread')))
    # eight legs that end in tungsten needles; the front pair holds the thread
    for k in(-1,1):
        for j,(bz,kx,ky,kz,fx_,fz) in enumerate(((3,20,55,14,29,28),(-1,26,58,-2,40,2),(-5,24,56,-19,36,-24)) if k>0 else ((3,25,52,7,37,14),(-1,28,57,-7,43,-5),(-5,24,56,-20,35,-27))):
            b=V(k*8.0,36,bz);kn=V(k*kx,ky,kz);md=V(k*(kx+(fx_-kx)*.42),ky*.52,kz+(fz-kz)*.45);ft=V(k*fx_,.4,fz)
            P_+=[C(b,kn,2.6,2.0,m('chitin')),E(kn,(2.7,2.7,2.7),m('brass')),C(kn,md,1.9,1.5,m('chitin')),K(md+nrm(kn-md)*1.4,md-nrm(kn-md)*1.4,2.0,2.0,m('brass')),C(md,ft,1.45,.12,m('tung'))]
    hs=[]
    for k,p in((-1,(-15,-1.5,15)),(1,(9,-7.5,18))):
        S=V(k*7.6,41,5);h=V(0,44,8)+cm(*p);el=ik(S,h,11.5,(k*.9,.7,-.2));P_+=[C(S,el,2.3,1.9,m('chitin')),E(el,(2.3,2.3,2.3),m('brass')),C(el,h,1.8,1.2,m('chitin'))]+claw(h,nrm(h-el),cm(0,1,0),4.2,.85,'tung',.5,3,'chitin');hs.append(h+nrm(h-el)*3.4)
    mid=(hs[0]+hs[1])/2-V(0,5,0);P_+=tube([hs[0],mid,hs[1]],[.55,.55],'thread',16);P_.append(E(mid,(2.6,2.6,2.6),m('thread')));P_.append(torus(mid,2.7,.5,'silk',(1,.6,.2)))
    fx=[];tg=cm(78,0,30)*V(1,0,1);p0=mid
    q=bez([p0,(p0+tg)/2+V(0,2,0),tg+V(0,9,0)],30);fx+=[C(q[i],q[i+1],.8,.8,m('thread')) for i in range(30)]
    for r,y in((11,.7),(7.5,.7)):fx.append(torus(tg+V(0,y,0),r,.75,'thread'))
    for i in range(8):t=i*np.pi/4;fx.append(C(tg+V(0,.6,0),tg+V(np.cos(t)*13,.6,np.sin(t)*13),.45,.45,m('silk')))
    fx+=tube([tg+V(0,.6,0),tg+V(1.5,5,0),tg+V(0,9,0)],[1.6,1.0,.8],'thread',8)
    return P_,fx,dict(yaw=yaw,W=300,H=310,ox=4,fox=-60)
def warden():
    yaw=36;cm=cam(yaw);P_=[]
    # legs like stone columns
    for k in(-1,1):
        x=k*9.0;z=(3 if k>0 else -1);P_+=[B(V(x,2.6,z+2.0),(6.2,2.8,8.0),1.2,m('tungD')),B(V(x,5.4,z+3.4),(5.2,2.2,5.2),1.2,m('tung')),K(V(x,21,z),V(x,5.5,z),5.2,6.2,m('tung')),torus(V(x,8.4,z),6.0,.95,'brass'),torus(V(x,19.4,z),5.4,.9,'brass'),E(V(x,20.8,z+4.2),(4.4,4.4,3.0),m('tung')),E(V(x,20.8,z+6.7),(1.6,1.6,1.0),m('brass')),C(V(x,22,z),V(k*7,31,0),5.6,6.0,m('tungD'))]
    P_.append(blob([E((0,33,0),(13,6.4,10),0)],1,'tungD'));P_.append(K((0,36.5,0),(0,32,0),12.6,13.6,m('strap'),0,0,.78));P_.append(B((0,34.2,11.0),(3.0,2.7,1.0),.6,m('brass')))
    # chest is a locked door with light behind the keyhole
    P_.append(blob([E((0,49,-1),(17,14.5,11.5),0),E((0,58,-1.5),(15,7,10),0)],4,'tung'))
    D=V(0,49.5,9.8);dr=[(-7.2,-10.5),(7.2,-10.5),(7.2,3)]+[(7.2*np.cos(t),3+7.2*np.sin(t)) for t in np.linspace(.3,np.pi-.3,8)]+[(-7.2,3)]
    def door(q,d):
        x,y=q[...,0],q[...,1];kh=(np.hypot(x,y-.6)<1.75)|((np.abs(x)<.55+.16*np.clip(.6-y,0,9))&(y<.6)&(y>-3.6));esc=(np.hypot(x,y-.2)<3.9)
        return WH(kh,m('g_blue'),WH(esc,m('brass'),WH(d>-1.1,m('brass'),WH((np.abs(y-6)<.75)|(np.abs(y+6.8)<.75),m('tungD'),WH(np.abs(np.mod(x+1.4,2.8)-1.4)<.22,m('hideD'),m('wood'))))))
    P_.append(plate(D,frame((0,1,0),(0,0,1)),dr,2.6,door))
    for k in(-1,1):P_+=[C(D+V(k*9.4,-10.5,-1.6),D+V(k*9.4,6.5,-1.6),1.5,1.5,m('tungD')),E(D+V(k*9.4,7.4,-1.6),(2.0,1.7,2.0),m('brass'))]
    for y in(-7,6):P_+=[E(D+V(-7.4,y,1.9),(1.5,1.3,1.2),m('brass')),E(D+V(7.4,y,1.9),(1.5,1.3,1.2),m('brass'))]
    # shoulders: rounded tower caps
    for k in(-1,1):
        S=V(k*19.5,58.5,-1);P_+=[E(S,(8.6,7.8,8.6),m('tung')),torus(S+V(0,-2.6,0),8.0,1.15,'brass',(k*.25,1,0)),E(S+V(0,7.6,0),(2.4,1.8,2.4),m('brass'))]
        for t in range(5):a_=np.radians(t*72+20);P_.append(E(S+V(np.sin(a_)*7.0,3.6,np.cos(a_)*7.0),(1.0,1.0,1.0),m('brass')))
    # head: a watch lantern with a slit
    H=V(0,71.5,2.0);P_+=[K(V(0,66,1),V(0,62.5,.5),6.0,8.0,m('tungD')),K(H+V(0,6.0,0),H+V(0,-5.8,0),6.4,7.0,m('tung')),torus(H+V(0,-5.4,0),7.0,1.0,'brass'),torus(H+V(0,5.6,0),6.7,1.0,'brass'),K(H+V(0,11.5,0),H+V(0,6.0,0),1.6,7.2,m('tung'),0,0,1,0,.8),E(H+V(0,12.4,0),(1.7,1.7,1.7),m('brass'))]
    P_.append(plate(H+V(0,.4,6.7),frame((0,1,0),(0,0,1)),[(-4.6,-1.0),(-.9,-1.4),(-.9,-4.6),(.9,-4.6),(.9,-1.4),(4.6,-1.0),(4.6,1.2),(-4.6,1.2)],.5,'g_blue',lambda x,y:-.075*x*x));P_.append(plate(H+V(0,.4,6.4),frame((0,1,0),(0,0,1)),[(-5.6,-2.2),(-2.0,-2.6),(-2.0,-5.2),(2.0,-5.2),(2.0,-2.6),(5.6,-2.2),(5.6,2.4),(-5.6,2.4)],.5,'black',lambda x,y:-.075*x*x))
    # ring of keys on the belt, one patch of quilt
    kr=V(-11.4,31.5,7.5);P_.append(torus(kr,3.2,.5,'brass',cm(.2,0,1)))
    for x,l in((-1.9,6.6),(0,8.0),(2.0,6.2)):
        p=kr+cm(x,-3.0,.7);P_+=[C(p,p-V(0,l,0),.5,.45,m('brass')),B(p-V(0,l-.7,0)+cm(1.0,0,0),(.9,.75,.4),.15,m('brass'),frame((0,1,0),cm(0,0,1)))]
    # arms and the great hammer resting on the ground
    gx=cm(-23,0,15);top=V(gx[0],44,gx[2]);bot=V(gx[0],12,gx[2])
    for k in(-1,1):
        S=V(k*20.5,55,0);h=V(gx[0],39.5,gx[2]) if k<0 else S+cm(8.5,-26,10);el=ik(S,h,15.2,(k*.9,-.2,-.6) if k<0 else(k*1,0,-.6));u=nrm(h-el)
        P_+=[C(S,el,4.8,4.4,m('tungD')),E(el,(5.4,5.4,5.4),m('tung')),K(el+u*2.4,h-u*2.2,5.0,6.2,m('tung')),torus(h-u*2.8,6.0,.95,'brass',u),torus(el+u*3.4,5.3,.85,'brass',u)]
        if k<0:P_+=hand(h,(0,1,0),cm(.35,0,1),'tungD',3.4)
        else:P_+=[E(h+u*1.2,(3.9,4.0,3.9),m('tungD'))]+[C(h+u*3.2+cm((i-1.5)*1.8,0,2.0),h+u*6.0+cm((i-1.5)*1.5,0,.6),1.05,.9,m('tungD')) for i in range(4)]
    P_+=[C(top+V(0,9,0),bot,1.7,1.7,m('wood')),E(top+V(0,10.6,0),(2.7,2.4,2.7),m('brass')),K(bot+V(0,5.6,0),bot+V(0,2.6,0),2.4,3.2,m('brass'))]
    HR=rot(yaw-22);P_.append(B(V(gx[0],7.2,gx[2]),(13.0,6.9,7.0),1.3,m('tung'),HR))
    for k in(-1,1):P_+=[B(V(gx[0],7.2,gx[2])+HR@V(k*11.6,0,0),(1.7,7.5,7.6),.8,m('brass'),HR)]
    P_.append(plate(V(gx[0],7.2,gx[2])+HR@V(0,0,7.0),frame((0,1,0),HR@V(0,0,1)),star_poly(4,4.8,1.8),.5,'brass'))
    qy=V(gx[0],29.5,gx[2]);P_.append(K(qy+V(0,3,0),qy-V(0,3,0),2.6,2.7,lambda q:WH((np.floor(q[...,1]/2+.5)+np.floor(np.degrees(np.arctan2(q[...,2],q[...,0]))/45))%2==0,m('red'),m('linen'))));P_.append(plate(qy+cm(.8,-1.5,2.4),frame(nrm(cm(.25,-1,0)),cm(0,0,1)),[(-1.6,0),(1.6,0),(1.9,8),(0,6.6),(-1.9,8)],.35,'red'))
    fx=[];c=cm(20,0,22)*V(1,0,1)
    for r,h,mt in((34,5.0,'tungD'),(50,7.0,'tung')):
        n=int(r*.95)
        for i in range(n):
            t=2*np.pi*i/n;o=V(np.cos(t),0,np.sin(t))
            if (o@cm(1,0,.25))>-.12:fx.append(shard(c+o*r-V(0,1,0),o*.55+V(0,1,0),h+1.8*(i%2),2.6,mt,(0,1,0),.8))
        fx.append(P(c+V(0,.6,0),None,r+7,(lambda rr:lambda q:np.maximum(np.hypot(np.hypot(q[...,0],q[...,2])-rr-4.0,q[...,1])-.75,-(q@cm(1,0,.25))/1.03-.12*rr)*.9)(r),m('g_blue'),.8))
    return P_,fx,dict(yaw=yaw,W=300,H=260,ox=10,fox=-60)
def skyrend():
    yaw=40;cm=cam(yaw);P_=[]
    P_.append(blob([E((0,46,2),(10.5,13,10),0),E((0,37,-4),(9.2,10,9.5),0),E((0,56,5),(8,7.5,7.5),0),E((0,30,-10),(7,7,8),0)],4,'scale'))
    nk=[V(0,57,5),V(0,69,7.5),V(0,79,5),V(0,87,9)];P_+=[blob([C(a_,b_,r1,r2,0) for a_,b_,r1,r2 in zip(bez(nk,8),bez(nk,8)[1:],np.linspace(6.6,3.9,8),np.linspace(6.2,3.8,8))],1.2,'scale')]
    # belly plates down the neck and chest
    bl=[V(0,85,12.4),V(0,78,9.4),V(0,69,13.0),V(0,60,13.6),V(0,50,13.6),V(0,41,9.6),V(0,33,5)];q=bez(bl,16);wd=np.interp(np.arange(17),[0,5,9,12,16],[2.2,3.6,5.6,6.0,3.6])
    for i in range(16):d=nrm(q[i+1]-q[i]);P_.append(E((q[i]+q[i+1])/2-V(0,0,wd[i]*.42),(wd[i],2.6,wd[i]*.62),m('scaleB'),frame(d,(0,.2,1))))
    H=V(0,89,13);P_.append(blob([E(H,(5.6,5.0,6),0),C(H+V(0,-.6,3),H+V(0,-2.4,15),4.0,2.5,0)],1.6,'scale'));P_.append(blob([C(H+V(0,-4.2,1),H+V(0,-6.4,13),3.1,1.7,0)],1,'scaleB'));P_.append(blob([C(H+V(0,-3.0,4),H+V(0,-4.4,13.2),2.6,1.5,0)],1,'g_blue'))
    for k in(-1,1):
        P_+=[E(H+V(k*4.0,1.0,4.6),(1.5,1.2,1.5),m('g_sun')),E(H+V(k*4.6,1.0,5.2),(.45,1.0,.6),m('black')),C(H+V(k*4.6,3.0,2.8),H+V(k*2.6,2.0,7.8),1.05,.8,m('scale')),E(H+V(k*1.3,-.8,16.6),(.6,.55,.6),m('black'))]
        P_+=tube([H+V(k*3.2,3.4,-1.5),H+V(k*5.6,8,-8),H+V(k*5.0,10.5,-16),H+V(k*7.0,15.5,-21)],[2.0,1.7,1.1,.15],'bone',14)+tube([H+V(k*4.6,.4,-2.0),H+V(k*8.0,1.5,-7),H+V(k*8.6,4.5,-11.5)],[1.4,1.0,.12],'bone',8)
        for z in(7.0,9.8,12.4):P_.append(C(H+V(k*(3.4-z*.1),-2.0,z),H+V(k*(3.3-z*.1),-4.5,z+.3),.6,.1,m('bone')))
    for i,(p,l) in enumerate(((V(0,86,3.4),6),(V(0,79.5,.6),7),(V(0,71,1.0),8),(V(0,62.5,-1.6),9),(V(0,53,-6.4),9),(V(0,44,-11),8.5))):P_.append(shard(p,V(0,.75,-1),l,2.6,'vsteel' if 0 else 'membrane',(1,0,0),.6))
    tl=[V(0,31,-13),V(-2,20,-24),V(-8,9,-32),V(-19,5.0,-35),V(-31,6.0,-37),V(-43,13,-38)];P_.append(blob([C(a_,b_,r1,r2,0) for a_,b_,r1,r2 in zip(bez(tl,16),bez(tl,16)[1:],np.linspace(6.6,1.0,16),np.linspace(6.3,.8,16))],1.2,'scale'))
    tq=bez(tl,16);tr_=np.linspace(6.6,1.0,17);P_+=[C(tq[i],tq[i+1],max(tr_[i]*.96,1.7),max(tr_[i+1]*.96,1.6),m('scale')) for i in range(9,16)]
    te=tl[-1];td=nrm(te-tl[-2]);P_.append(plate(te-td*1.5,frame(td,cm(.1,.2,1)),[(-.9,0),(-2.2,2.0),(-5.4,3.0),(-3.4,8.5),(0,18),(3.4,8.5),(5.4,3.0),(2.2,2.0),(.9,0)],.8,'membrane'))
    # wings: arm, three fingers and one clean sheet of skin per wing
    for k in(-1,1):
        S=V(k*8.0,57,-3);X=nrm(cm(k*.97,0,-.30 if k<0 else -.22));Rw=np.stack([X,V(0,1,0),nrm(np.cross(X,V(0,1,0)))],1);w=lambda x,y,z=0:S+Rw@V(x,y,z)
        el,wr=(15,15),(26,36);tips=[(62,40),(56,12),(41,-8),(20,-15)]
        def scal(p,q_,d):
            mx,my=(p[0]+q_[0])/2,(p[1]+q_[1])/2;c_=np.array(wr);v=c_-np.array([mx,my]);v=v/np.linalg.norm(v);return [tuple((1-t)**2*np.array(p)+2*t*(1-t)*(np.array([mx,my])+v*d*2)+t*t*np.array(q_)) for t in(.2,.4,.6,.8)]
        poly=[(0,3),el,wr,(35.5,39.6),(44.2,41.0),(53.5,41.2),tips[0]]+scal(tips[0],tips[1],7)+[tips[1]]+scal(tips[1],tips[2],6)+[tips[2]]+scal(tips[2],tips[3],5)+[tips[3]]+scal(tips[3],(2,-16),3.5)+[(2,-16)]
        P_.append(plate(S,Rw,poly,.4,'membrane',None,.8))
        zf=.0;P_+=[C(w(0,2),w(*el),4.0,2.9,m('scale')),E(w(*el),(3.2,3.2,3.2),m('scale')),C(w(*el),w(*wr),2.8,2.1,m('scale')),E(w(*wr),(2.7,2.7,2.7),m('scale'))]
        for t in tips:
            md=((wr[0]+t[0])/2+(t[1]-wr[1])*-.05,(wr[1]+t[1])/2+(t[0]-wr[0])*.07);P_+=tube([w(*wr),w(*md),w(*t)],[1.6,1.2,.45],'scale',8)
        P_+=[C(w(*wr),w(wr[0]-1.5,wr[1]+8.0),1.4,.12,m('bone'))]
    # legs and talons
    for k in(-1,1):
        z0=(2 if k>0 else -3);hip,kn,hk,an=V(k*7.6,34,-6),V(k*11,23,z0+4),V(k*10.6,12.5,z0-5),V(k*10.4,3.4,z0);P_.append(blob([C(hip,kn,7.4,4.6,0),C(kn,hk,4.2,2.7,0),C(hk,an,2.6,2.3,0)],1.6,'scale'));P_+=claw(an+V(0,-.8,.6),V(k*.1,-.08,1),V(0,1,0),8.6,1.6,'hoof',.6,3,'scale')+[C(an+V(0,-1,0),an+V(0,-2.4,-5.5),1.3,.15,m('hoof'))]
    # the broken chain that held the seal
    P_+=[K(V(0,66.6,6.4),V(0,62.6,6.6),7.6,8.0,m('tung')),torus(V(0,66.6,6.4),7.6,.8,'brass'),torus(V(0,62.6,6.6),8.0,.8,'brass')]+chain([V(-3,62.6,14.8),V(-5.5,55,18.5),V(-6.2,45,18.2),V(-5.2,36,16.8)],'tung',2.3,.8)
    an=V(-10.4,5.8,-3);P_+=[torus(an,3.3,1.15,'tung')]+chain([an+V(-3.8,-1.5,0),an+V(-9,-4.0,3),an+V(-16,-4.4,2),an+V(-20,-4.4,8)],'tung',2.1,.75)
    fx=[];tg=cm(88,0,26)*V(1,0,1);p0=H+V(0,-4,15.5)
    for i,(t,r) in enumerate(((.16,3.0),(.34,3.6),(.54,4.2))):
        c=p0+(tg+V(0,8,0)-p0)*t;d=nrm(tg-p0);fx+=[E(c,(r,r*1.7,r),m('thread'),frame(d,cm(0,0,1)))]
    fx+=[torus(tg+V(0,.6,0),12,.8,'thread'),torus(tg+V(0,.6,0),8,.7,'thread')]+[C(tg+V(0,.6,0),tg+V(np.cos(t)*14,.6,np.sin(t)*14),.45,.45,m('silk')) for t in np.arange(8)*np.pi/4]
    fx.append(C(p0,tg+V(0,.6,0),.75,.75,m('thread')))
    c=V(0,0,0)
    r=42;n=int(r*.95)
    for i in range(n):
        t=2*np.pi*i/n;o=V(np.cos(t),0,np.sin(t))
        if (o@cm(.9,0,.6))>.35:fx.append(shard(c+o*r-V(0,1,0),o*.55+V(0,1,0),6+1.8*(i%2),2.6,'tung',(0,1,0),.8))
    A_=[t for t in np.linspace(0,4*np.pi,241) if V(np.cos(t),0,np.sin(t))@cm(.9,0,.6)>.35];A_=[t for t in A_ if A_[0]+2*np.pi>t] if A_[0]>.1 else [t for t in A_ if t>np.pi and t<np.pi*3];fx+=[C(V(np.cos(a)*46,.6,np.sin(a)*46),V(np.cos(b)*46,.6,np.sin(b)*46),.75,.75,m('g_blue')) for a,b in zip(A_,A_[1:]) if b-a<.1]
    return P_,fx,dict(yaw=yaw,W=420,H=330,ox=0,fox=-40)
B_={'loom-mother':loom,'tungsten-warden':warden,'skyrend':skyrend}
