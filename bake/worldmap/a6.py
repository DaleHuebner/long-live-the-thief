from blib import *
def blackstar(c,r,cm,halo=True):   # a ball of nothing with a bright, tilted ring
    o=[E(c,(r,r,r),m('black')),torus(c,r*1.55,r*.15,'g_vio2',cm(.28,1,.42)),torus(c,r*1.95,r*.09,'g_vio',cm(.28,1,.42))]
    if halo:
        for i in range(8):t=i*np.pi/4+.2;d=cm(np.cos(t),np.sin(t),0);o.append(shard(np.asarray(c)-cm(0,0,r*.4)+d*r*.92,d,r*(1.15 if i%2==0 else .7),r*.26,'vglow',cm(0,0,1),.4))
    return o
def eater():
    yaw=36;cm=cam(yaw);P_=[]
    C0=V(0,37,0);r0=V(27,25.5,25);mc=V(0,31.5,21);mr=V(20.5,13.5,15.5)
    body=blob([E(C0,r0,0),E(C0+V(0,-9,-3),(25,19,23),0)],5,'glass')
    ell=lambda q,c,r:(np.linalg.norm((q-c)/r,axis=-1)-1)*r.min()
    bm=lambda q:WH(ell(q,mc,mr)<.35,WH(np.linalg.norm((q-mc)*V(1,1.2,0),axis=-1)<8.6,m('black'),m('maw')),m('glass'))
    P_.append(P(body.c,None,body.rad,lambda q:np.maximum(body.f(q),-ell(q+body.c,mc,mr)),lambda q:bm(q+body.c),.6))
    # lips and glass teeth round the opening
    def rim(t,s=1.0):   # the edge where the mouth meets the body, found by stepping forward
        x,y=np.cos(t)*mr[0]*.93*s,mc[1]+np.sin(t)*mr[1]*.93*s;z=np.linspace(34,-6,500);q=np.stack([z*0+x,z*0+y,z],-1);i=np.argmax(body.f(q-body.c)<0);return V(x,y,z[i])
    T=np.linspace(0,2*np.pi,49);rp=[rim(t) for t in T];P_+=[C(rp[i],rp[i+1],1.9,1.9,m('glass')) for i in range(48)]
    for i in range(17):
        t=2*np.pi*(i+.5)/17;p=rim(t,.95);o=V(np.cos(t),np.sin(t),0);l=(8.0 if abs(np.sin(t))>.55 else 5.6)*(1.12 if i%2 else .88);P_.append(shard(p+V(0,0,-.6),-o*V(.55,1,0)+V(0,0,.16),l,2.5,'silk',V(0,0,1),.7))
    # the pull comes from a Black Star in its throat
    P_+=[E(mc+V(0,-.5,-7.5),(5.4,5.4,4.0),m('black')),torus(mc+V(0,-.5,-5.5),7.0,.75,'g_vio2',(.12,.3,1)),torus(mc+V(0,-.5,-5.5),9.0,.45,'g_vio',(.12,.3,1))]
    for k in(-1,1):   # wide, greedy eyes
        e=C0+V(k*11.0,17.0,17.4);P_+=[E(e,(5.4,5.2,4.6),m('glass')),E(e+V(k*.6,.6,2.2),(4.0,4.0,3.2),m('starg')),E(e+V(k*.75,.5,4.7),(1.15,2.7,1.0),m('black'))];P_.append(C(e+V(k*4.6,4.4,2.0),e+V(-k*4.0,3.0,4.2),1.7,1.3,m('glass')))
    # stars it has swallowed shine through its skin
    def on(px,py):   # nearest skin point as seen from the near side
        bk=V(0,np.sin(np.radians(10)),np.cos(np.radians(10)))@rot(yaw);rt=V(1,0,0)@rot(yaw);b=C0+rt*px+V(0,py,0);z=np.linspace(45,-20,600);q=b+z[:,None]*bk;v=body.f(q-body.c)<0
        if not v.any():return None
        p=q[np.argmax(v)];g=np.array([body.f(p-body.c+np.eye(3)[j]*.05)-body.f(p-body.c-np.eye(3)[j]*.05) for j in range(3)]);return p,nrm(g)
    for px,py,r,mt in((-19,3,3.8,'starg'),(-22,-10,2.7,'g_star'),(-13,-19,3.2,'starg'),(-12,14,2.4,'g_star'),(-20.5,13,1.9,'g_vio2'),(1,-23.0,2.6,'g_star'),(-24.5,-1.5,1.6,'g_vio2'),(-7,-15,1.7,'g_vio2'),(-4,20.5,1.9,'g_star')):
        z_=on(px,py)
        if z_ is None:continue
        p,n=z_;P_.append(plate(p+n*.25,frame(V(.12,1,0),n),star_poly(5 if mt=='starg' else 4,r,r*(.45 if mt=='starg' else .3)),.5,mt))
    # crest of black glass, feet, thin arms
    for i,(y,z,l) in enumerate(((60,6,8),(62,-1,11),(60,-9,12),(54,-17,11),(45,-22.5,9.5))):P_.append(shard(V(0,y-2,z),V(0,1,-.12-.28*i),l+2,3.6,'glass',(1,0,.2),.7))
    for k in(-1,1):
        an=V(k*14,3.2,6);P_+=[blob([C(V(k*12,18,1),an,7.6,5.2,0)],1,'glass')]+claw(V(k*14,2.8,9),V(k*.12,-.05,1),(0,1,0),7.5,2.2,'starm',.5,3,'glass')
    for k,h in((-1,V(0,33,0)+cm(-33,13,15)),(1,V(0,33,0)+cm(33,-9,13))):
        S=V(k*23.0,45,3);A,el,u=arm(S,h,13.6,(k*.8,.6,-.5),3.5,'glass',2.6);P_+=[A,shard(el-V(0,.5,0),nrm(el-(S+h)/2),6.5,2.2,'glass',(0,1,0),.7)]
        if k<0:
            st=h+cm(-.5,6.8,2.0);P_+=[E(h,(3.0,2.6,3.0),m('glass')),plate(st,frame(cm(.12,1,0),cm(0,0,1)),star_poly(5,6.6,3.0),1.7,'starg',edge=2.6)]
            for t in(-1.15,0,1.15):o=cm(np.sin(t),0,np.cos(t)*.9);P_+=tube([h+o*2.0,h+o*5.6+V(0,2.0,0),h+o*6.4+V(0,6.4,0)],[1.5,1.2,.15],'starm',7)
        else:P_+=[E(h,(3.0,2.8,3.0),m('glass'))]+claw(h+u*1.0,nrm(u+cm(.2,.1,.4)),cm(0,1,0),9.0,1.5,'starm',.75,4,'glass')
    # bait: a small bright star on a long stalk
    b=[C0+V(0,24,6),C0+V(0,37,6),C0+V(0,45,15),C0+V(0,40,25)];P_+=tube(b,[2.0,1.3,.9,.7],'glass',18);P_+=[C(b[-1],b[-1]-V(0,3.2,0),.5,.5,m('glass')),plate(b[-1]-V(0,7.6,0),frame(cm(0,1,0),cm(0,0,1)),star_poly(5,5.0,2.2),1.2,'starg',edge=2.0)]
    fx=[];c=cm(78,0,24)*V(1,0,1)+V(0,30,0);fx+=blackstar(c,10,cm,False)
    for i in range(12):t=i*np.pi/6+.13;d=cm(np.cos(t),np.sin(t),0);l=(9,6)[i%2];fx.append(C(c+d*(25+3*(i%2)),c+d*(25+l+3*(i%2)),.15,.75,m('g_vio2')))
    return P_,fx,dict(yaw=yaw,W=300,H=290,ox=8,fox=-60)
def titan():
    yaw=36;cm=cam(yaw);P_=[]
    # one knee down, weight on the sword: he never got back up
    hip={-1:V(-6.5,27,-4),1:V(7.0,27,-2)}
    kn,an=V(-9.5,6.0,6.5),V(-9.0,5.0,-16);P_+=[blob([C(hip[-1],kn,7.4,5.6,0),C(kn,an,5.2,4.0,0)],1.5,'starmD'),K(hip[-1]+(kn-hip[-1])*.22,kn+V(0,2.4,-1),8.3,7.4,m('starm')),E(kn+V(0,-.4,2.2),(6.0,5.8,5.0),m('starm')),E(kn+V(0,.6,6.6),(1.6,1.9,1.0),m('brass')),blob([E(an+V(0,-.6,-2),(4.4,3.8,5.4),0)],1,'starm')]
    kn,an=V(11.0,28.5,16.5),V(10.5,5.0,14.0);u=nrm(an-kn);P_+=[blob([C(hip[1],kn,7.4,5.6,0),C(kn,an,5.2,4.0,0)],1.5,'starmD'),K(hip[1]+(kn-hip[1])*.30,kn-nrm(kn-hip[1])*1.5,8.0,7.2,m('starm')),K(kn+u*3.4,an-u*1.0,6.9,6.0,m('starm')),torus(an-u*2.4,6.2,.9,'brass',u),E(kn+V(0,.4,1.6),(6.2,6.0,5.4),m('starm')),E(kn+V(0,.8,6.4),(1.7,2.0,1.0),m('brass')),B(V(10.7,1.0,17),(5.0,1.0,8.6),.6,m('starmD'),rot(8)),blob([E((10.6,3.8,14.5),(5.0,3.8,5.4),0),E((11.2,3.0,21),(4.0,2.8,5.0),0)],1,'starm')]
    P_.append(cape(V(0,60.5,-8.0),V(-3,3.5,-25),12.5,18.5,'navy','starmD',(0,.25,-1),12,7,3,1.8,seed=51,curl=4.0,tw=1.1,th=.45))
    lean=V(0,0,4.0);W0=V(0,29.5,-2.5);P_+=[blob([E(W0,(11.5,7.0,9.5),0)],1,'starmD'),K(W0+V(0,6.4,.8),W0+V(0,1.6,0),10.8,11.8,m('strap'),0,0,.82),B(W0+V(0,3.8,9.6),(3.0,2.6,1.0),.6,m('brass'))]
    for k in(-1,0,1):P_.append(plate(W0+V(k*7.4,1.6,8.4-abs(k)*2.6),frame(nrm(V(-k*.18,1,-.35)),V(k*.7,.2,1)),[(-4.3,0),(4.3,0),(4.4,-8.5),(0,-12),(-4.4,-8.5)],.9,'starm' if k else 'navy',lambda x,y:-.03*x*x))
    CH=V(0,50,2.0);P_.append(blob([E(CH,(16.5,13.0,11.5),0),E(CH+V(0,-10.5,-2.0),(11,7,8.6),0),E(CH+V(0,7.5,-1.5),(14.5,6.5,9.5),0)],4,'starm'))
    P_.append(plate(CH+V(0,1.0,11.4),frame((0,1,-.12),(0,0,1)),star_poly(5,7.6,3.3),1.0,lambda q,d:WH(d>-.9,m('brass'),m('starmD'))))
    # the wound that never closed: one clean crack with starlight inside
    ck=[CH+V(*v) for v in((-14.0,9.5,6.2),(-10.6,5.0,10.2),(-12.2,1.4,9.6),(-8.8,-3.2,10.6),(-10.2,-7.4,8.2))];P_+=[C(ck[i],ck[i+1],r1,r2,m('g_star')) for i,(r1,r2) in enumerate(((.5,1.0),(1.0,1.0),(1.0,.7),(.7,.15)))]
    # helm with half its crest gone
    H=V(0,68.5,8.0);P_+=[K((0,63.5,5.0),(0,58.5,3.0),6.4,9.8,m('starmD')),blob([E(H,(7.6,8.6,8.0),0),E(H+V(0,-4.8,3.4),(5.4,4.8,5.4),0)],2.4,'starm'),torus(H+V(0,3.6,0),7.75,1.0,'brass',(0,1,.12))]
    P_.append(plate(H,frame((0,1,0),(0,0,1)),[(-5.6,1.0),(-1.3,-.2),(-.85,-7.0),(.85,-7.0),(1.3,-.2),(5.6,1.0),(5.6,2.4),(0,1.3),(-5.6,2.4)],.6,'black',lambda x,y:8.6-.075*x*x+.03*np.clip(-y-1,0,9)))
    for k in(-1,1):P_+=[E(H+V(k*3.2,1.1,8.4),(1.5,.6,.7),m('g_star'),rot(k*18,0,k*10))]
    P_.append(plate(H+V(-7.6,2.5,-.5),frame(nrm(V(-.55,1,-.25)),V(-.3,.1,1)),[(-2.2,-1.5),(2.2,-1.5),(2.6,8),(.6,17),(-1.2,19.5),(-3.4,9)],.9,'brass',lambda x,y:-.02*y*y))
    P_.append(plate(H+V(7.6,2.5,-.5),frame(nrm(V(.55,1,-.25)),V(.3,.1,1)),[(-2.2,-1.5),(2.2,-1.5),(2.8,3.0),(1.0,4.2),(.2,6.6),(-1.4,4.6),(-2.6,6.0)],.9,'brass'))
    # near arm is made of light and holds the broken sword; far arm carries the star shield
    g=V(0,45,0)+cm(-25.5,0,17);S=V(-17.0,56.0,1.5);A,el,u=arm(S,g,14.4,(-.9,-.2,-.6),4.4,'starg',3.4);P_+=[A]+hand(g,(0,1,0),cm(.35,0,1),'starg',2.9);P_+=[torus(S+(el-S)*.36,5.2,1.1,'brass',nrm(el-S)),torus(g-u*3.6,4.2,.9,'brass',u)]
    P_+=[C(g-V(0,3.5,0),g+V(0,7.5,0),1.6,1.6,m('strap')),E(g+V(0,9.0,0),(2.7,2.7,2.7),m('brass')),plate(g+V(0,-4.6,0),frame((0,1,0),cm(.2,0,1)),[(-10.5,2.2),(-9.6,-1.6),(0,-2.4),(9.6,-1.6),(10.5,2.2),(4,1.4),(-4,1.4)],1.7,'brass')]
    y0=g[1]-6.6;P_.append(plate(V(g[0],y0,g[2]),frame((0,1,0),cm(.2,0,1)),[(-4.9,0),(4.9,0),(4.7,-15),(2.0,-17.5),(4.5,-21),(4.4,-y0),(-4.4,-y0),(-4.6,-28),(-2.4,-25.5),(-4.7,-22)],1.4,lambda q,d:WH(np.abs(q[...,0])<.75,m('starmD'),m('starm')),edge=3.2))
    for x,z,r,s in((-5.5,3,3.6,1),(5.0,4.5,3.0,2),(1.5,6.5,2.2,3)):P_.append(rock(V(g[0],r*.42,g[2])+cm(x,0,z)*V(1,0,1),r,'glass',60+s,(1.1,.8,1)))
    S=V(17.5,55.5,1.5);h=S+cm(11.5,-11.5,16);A,el,u=arm(S,h,13.4,(.9,-.6,-.5),4.8,'starmD');P_+=[A,K(el+u*1.5,h-u*1.0,5.6,5.6,m('starm')),torus(el+u*2.2,5.7,.9,'brass',u),E(h,(3.6,3.6,3.6),m('starmD'))]
    n=nrm(cm(.30,.06,1));SR=frame((0,1,0),n);sc=h+n*5.2+cm(3,0,0)+V(0,1.0,0);P_.append(plate(sc,SR,star_poly(5,23,11.8),1.5,lambda q,d:WH(d>-1.7,m('brass'),WH((d<-6.0)&(d>-6.9),m('brass'),WH(d<-6.9,m('navy'),m('starm')))),lambda x,y:-.008*(x*x+y*y)));P_.append(plate(sc+n*1.4,SR,star_poly(5,6.2,2.7),1.5,'starg',edge=2.6))
    for i in range(5):t=np.radians(90+72*i);x,y=np.cos(t)*17.6,np.sin(t)*17.6;P_.append(E(sc+SR@V(x,y,1.6-.008*(x*x+y*y)),(1.0,1.0,.8),m('brass')))
    for k in(-1,1):
        S=V(k*18.0,57.5,1.0)
        if k>0:
            for j in range(3):P_.append(E(S+V(k*(1.4+j*2.0),3.8-j*3.8,0),(9.4-.6*j,6.2-.5*j,9.0-.6*j),(lambda q:WH(q[...,1]<-1.9,m('brass'),m('starm'))),rot(0,0,-k*(20+8*j))))
        else:P_+=[E(S+V(-1.0,2.6,0),(7.4,5.2,7.6),lambda q:WH(q[...,1]<-1.5,m('brass'),m('starm')),rot(0,0,20)),shard(S+V(-4.4,5.0,1.5),V(-.6,1,.1),6.5,2.8,'starmD',(0,0,1),.7)]
    fx=[];pc=V(0,41,0)+cm(6,0,38);PF=frame(cm(0,1,0),cm(0,0,1));sp=star_poly(5,56,33);
    for i in range(10):
        p,q=np.array(sp[i]),np.array(sp[(i+1)%10]);d=(q-p)
        if not(p[1]<-40 and q[1]<-40):fx.append(C(pc+PF@V(*(p+d*.07),0),pc+PF@V(*(p+d*.93),0),1.25,1.25,m('g_blue')))
        fx.append(E(pc+PF@V(*p,0),(2.4,2.4,1.6),m('thread')))
    return P_,fx,dict(yaw=yaw,W=300,H=290,ox=0,fox=20)
def himothy():
    yaw=34;cm=cam(yaw);P_=[]
    H=V(0,97,3);FR=frame(cm(0,1,0),cm(0,0,1))
    # corona: long and short rays of light behind an eclipse
    P_.append(plate(H-cm(0,0,9.5),FR,star_poly(8,43,17.5),1.6,'starg',edge=9))
    P_.append(plate(H-cm(0,0,11.5),FR@rot(0,0,22.5),star_poly(8,35,11.0),1.4,'sun',edge=5))
    P_+=[E(H,(15.0,15.0,13.5),m('night')),torus(H-cm(0,0,1.0),15.4,1.35,'g_sun2',cm(0,0,1)),torus(H-cm(0,0,2.0),17.0,1.1,'g_sun',cm(0,0,1))]
    # a calm face: two crescent eyes and a small smile, cut out of the dark
    sf=lambda x,y,dz=.3:H+V(x,y,np.sqrt(max(1-(x/15)**2-(y/15)**2,.02))*13.5+dz)
    for k in(-1,1):
        q=[sf(k*x,y) for x,y in((8.6,.6),(7.3,2.6),(5.2,3.3),(3.2,2.4),(2.1,.4))];P_+=tube(q,[.35,1.15,1.35,1.1,.3],'g_star',14)
    P_+=tube([sf(-4.2,-4.8),sf(-2.2,-6.3),sf(0,-6.8),sf(2.2,-6.3),sf(4.2,-4.8)],[.2,.62,.7,.62,.2],'g_star',14)
    P_.append(plate(sf(0,8.6,.4),frame((0,1,-.55),(0,.55,1)),star_poly(4,3.4,1.0),.5,'g_vio2'))
    # robe of night sky that trails off like a comet
    P_.append(blob([E((0,71,0),(12.0,11.5,8.4),0),E((0,60,0),(8.6,8.0,6.8),0)],3,'night'))
    rb=[V(0,62,0),V(0,48,1),V(-3,33,1),V(-11,20,-3),V(-24,11,-10),V(-38,10,-15),V(-48,15,-17)];P_+=[blob([C(a_,b_,r1,r2,0) for a_,b_,r1,r2 in zip(bez(rb,18),bez(rb,18)[1:],np.interp(np.linspace(0,1,18),[0,.25,.45,.7,1],[8.4,12.5,13.0,9.0,.8]),np.interp(np.linspace(.055,1,18),[0,.25,.45,.7,1],[8.4,12.5,13.0,9.0,.6]))],2,'night')]
    body=P_[-1]
    P_+=[K((0,64.5,0),(0,60.0,0),9.6,10.2,m('sun'),0,0,.82),plate(V(0,62.2,9.2),frame((0,1,0),(0,0,1)),star_poly(8,4.4,2.4),.9,'starg')]
    for i in range(9):   # long points of cloth from the belt, edged in light
        t=2*np.pi*(i+.5)/9;o=V(np.sin(t),0,np.cos(t));l=(25,19)[i%2];P_.append(plate(V(0,60.5,0)+o*V(9.6,0,8.2),frame(nrm(V(0,1,0)-o*.42),o),[(-4.0,0),(4.0,0),(4.4,-l*.5),(0,-l),(-4.4,-l*.5)],.5,lambda q,d:WH(d>-.9,m('sun'),m('navy')),lambda x,y:-.03*x*x))
    # star-shaped collar
    for i in range(8):t=2*np.pi*(i+.5)/8;o=V(np.sin(t),0,np.cos(t));P_.append(plate(V(0,78.5,0)+o*V(8,0,6),frame(nrm(o+V(0,-.62,0)),V(0,1,0)+o*.62),[(-4.6,-3),(4.6,-3),(3.8,5),(0,13.5),(-3.8,5)],.8,lambda q,d:WH(d>-1.2,m('starg'),m('navy')),lambda x,y:-.022*np.clip(y,0,30)**2))
    # stars it has eaten, still shining inside the robe
    def on(px,y0):
        bk=V(0,np.sin(np.radians(10)),np.cos(np.radians(10)))@rot(yaw);rt=V(1,0,0)@rot(yaw);b=rt*px+V(0,y0,0);z=np.linspace(45,-45,900);q=b+z[:,None]*bk;v=body.f(q-body.c)<0
        if not v.any():return None
        p=q[np.argmax(v)];g=np.array([body.f(p-body.c+np.eye(3)[j]*.05)-body.f(p-body.c-np.eye(3)[j]*.05) for j in range(3)]);return p,nrm(g)
    for px,y,r,mt in((-6,33,2.8,'g_star'),(4,27,2.1,'g_vio2'),(-14,21,2.4,'g_star'),(1,18,1.8,'g_star'),(-9,12,1.7,'g_vio2'),(-24,12,2.0,'g_star'),(8,36,1.8,'g_star'),(-22,20,1.5,'g_vio2'),(-31,12,1.4,'g_star')):
        z=on(px,y)
        if z is not None:P_.append(plate(z[0]+z[1]*.25,frame(V(.1,1,0),z[1]),star_poly(4,r,r*.3),.5,mt))
    # arms: one hand holds a Black Star, the other a shard of the Star Shield
    bs=V(0,72,0)+cm(43,-6,14);ss_=V(0,72,0)+cm(-43,3,12)
    for k,t in((-1,ss_-V(0,9.5,0)),(1,bs-V(0,10.0,0))):
        S=V(k*13.0,75,0);A,el,u=arm(S,t,19.0,(k*.6,-1,-.4),4.4,'night',3.0);P_+=[A,torus(S+(el-S)*.40,4.7,.9,'sun',nrm(el-S)),K(el+u*3.0,t-u*1.6,3.9,5.4,lambda q:WH(q[...,1]<-5.6,m('sun'),m('starg')),0,0),E(t,(4.6,3.5,4.6),m('starg'))]
        for a_ in(-1.35,-.45,.45,1.35):o=cm(np.sin(a_),0,np.cos(a_)*.85);P_+=tube([t+o*2.4,t+o*7.6+V(0,1.2,0),t+o*9.4+V(0,6.6,0)],[1.5,1.25,.2],'starg',8)
    P_+=blackstar(bs+V(0,2.5,0),6.6,cm,False);P_.append(plate(ss_+V(0,3.0,0),frame(cm(-.12,1,0),cm(.1,0,1)),star_poly(5,10.5,4.8),1.5,lambda q,d:WH(d>-1.3,m('sun'),m('starm')),edge=3.5))
    # broken seals still circle him
    c=V(0,40,0);ax=nrm(cm(.13,1,.42))
    for a0,a1 in((-72,38),(62,118),(150,232)):P_+=ring(c,33,1.7,'brass',ax,26,a0,a1)
    for q in P_[-78:]:q.nocast=True   # thin floating rings would leave a stripe on the robe
    X=nrm(np.cross(ax,V(.13,.2,1)));Z=np.cross(X,ax)
    for an in(-72,38,62,118,150,232):t=np.radians(an);P_.append(shard(c+(X*np.cos(t)+Z*np.sin(t))*33,(-X*np.sin(t)+Z*np.cos(t))*(1 if an in(38,118,232) else -1),4.2,2.0,'brass',ax,.9))
    for an in(-46,10,90,190):t=np.radians(an);P_.append(torus(c+(X*np.cos(t)+Z*np.sin(t))*33,2.3,.8,'tung',-X*np.sin(t)+Z*np.cos(t)))
    fx=[];q0=cm(112,0,30)*V(1,0,1)+V(0,58,0);fx+=blackstar(q0,14,cm,False)
    for i in range(12):t=i*np.pi/6+.13;d=cm(np.cos(t),np.sin(t),0);l=(12,8)[i%2];fx.append(C(q0+d*(34+3*(i%2)),q0+d*(34+l+3*(i%2)),.15,.85,m('g_vio2')))
    pc=V(0,64,0)+cm(0,0,44);PF=frame(cm(0,1,0),cm(0,0,1));sp=star_poly(5,72,46)
    for i in range(10):p,q=np.array(sp[i]),np.array(sp[(i+1)%10]);d=(q-p);fx+=[C(pc+PF@V(*(p+d*.07),0),pc+PF@V(*(p+d*.93),0),1.3,1.3,m('g_blue')),E(pc+PF@V(*p,0),(2.6,2.6,1.6),m('thread'))]
    return P_,fx,dict(yaw=yaw,W=360,H=420,ox=0,fox=-85,fH=460,fW=720)
B_={'star-eater':eater,'fallen-titan':titan,'himothy':himothy}
