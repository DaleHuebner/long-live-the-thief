from blib import *
def sunspear():
    yaw=36;cm=cam(yaw);P_=[];hy,sy=31.0,50.5
    for k in(-1,1):
        hip=V(k*3.2,hy,0);an=V(k*5.8,4.0,4.6*k-1);kn=ik(hip,an,14.2,(k*.4,0,1));u=nrm(an-kn);v=nrm(kn-hip)
        P_+=[C(hip,kn,3.1,2.6,m('marbleD')),K(hip+v*3,kn-v*1.6,3.6,3.1,m('marble')),C(kn,an,2.4,2.0,m('marbleD')),K(kn+u*2.0,an-u*.6,3.0,2.6,m('marble')),K(an-u*1.6,an-u*.3,2.9,3.1,m('sun')),E(kn+V(0,.2,1.5),(2.5,2.9,2.1),m('sun'))]
        P_+=[B(V(an[0]+k*.4,.6,an[2]+1.4),(2.3,.6,5.0),.4,m('sun'),rot(k*10)),blob([E((an[0]+k*.2,2.4,an[2]+.4),(2.4,2.2,3.0),0),E((an[0]+k*.8,1.7,an[2]+4.2),(1.9,1.5,3.0),0)],1,'marble')]
    P_.append(cape(V(1.5,sy+.6,-4.2),V(-5,9,-15),6.6,12.0,'marble','sun',(-.1,.2,-1),0,6,3,1.3,seed=31,tw=1.4,under='marbleD'))
    # pleated war skirt with gold strips
    P_.append(K((0,hy+3.5,0),(0,hy-8.5,.4),5.4,8.6,m('marble'),0,0,.9))
    for an_ in(-52,-18,18,52):
        t=np.radians(an_);o=V(np.sin(t),0,np.cos(t));P_.append(plate(V(0,hy+2.6,.2)+o*5.9,frame(nrm(V(0,1,0)-o*.28),o),[(-1.35,0),(1.35,0),(1.6,-9.5),(0,-11.6),(-1.6,-9.5)],.5,lambda q,d:WH(d>-.45,m('marble'),m('sun'))))
    P_+=[K((0,hy+5.6,0),(0,hy+2.8,0),5.6,6.0,m('sun'),0,0,.82),plate(V(0,hy+4.2,5.3),frame((0,1,0),(0,0,1)),star_poly(8,2.6,1.6),.6,'aether')]
    P_.append(blob([E((0,44.8,0),(8.0,8.0,5.8),0),E((0,38.0,0),(5.4,4.6,4.6),0)],2.4,'marble'))
    P_.append(blob([C((-6.0,49.5,3.6),(0,43.4,6.1),.75,.75,0),C((6.0,49.5,3.6),(0,43.4,6.1),.75,.75,0),C((0,43.4,6.1),(0,37.5,5.0),.7,.6,0)],.4,'sun'));P_+=[E((0,43.8,6.4),(1.9,1.9,1.0),m('sun')),E((0,43.8,7.2),(1.1,1.1,.7),m('aether'))]
    # helm: smooth face plate with one line of light, and a sun of rays behind it
    H=V(0,60.5,1.2);P_+=[C((0,50,0),H,2.4,2.4,m('marbleD')),K((0,55.4,.3),(0,50.6,.2),3.4,5.6,m('sun'),0,0,.86)]
    P_.append(torus(H+V(0,1.4,-4.6),9.6,.95,'sun',(0,0,1)))
    for i in range(12):
        t=2*np.pi*i/12;o=V(np.sin(t),np.cos(t),0);P_.append(shard(H+V(0,1.4,-4.6)+o*9.4,o,(7.0 if i%2==0 else 4.4),1.7,'sun',(0,0,1),.5))
    P_.append(blob([E(H,(5.2,6.3,5.5),0),E(H+V(0,-3.8,2.4),(3.4,3.4,3.4),0)],2,'marble'));P_.append(K(H+V(0,4.6,.1),H+V(0,2.6,.1),4.7,5.45,m('sun')))
    for k in(-1,1):P_+=[plate(H+V(0,.4,0),frame((0,1,0),(0,0,1)),[(k*.9,-.35),(k*3.9,.35),(k*4.0,1.2),(k*.9,.65)],.5,'g_aeth',lambda x,y:5.75-.115*x*x)]
    # spear held out, its head is a round mirror
    d=nrm(cm(.36,1,.18));g=V(0,41.0,0)+cm(13.5,0,9.5);P_+=[C(g-d*31,g+d*27,.95,.95,lambda q:WH(np.abs(np.mod(q@d+3,13)-6.5)<.9,m('sun'),m('marble'))),shard(g-d*30.5,-d,5.5,1.6,'sun',(0,0,1),.8)]
    c=g+d*33.5;MR=frame(d,cm(-.15,.05,1));P_+=[P(c,frame(MR[:,2],d),7.5,lambda q:np.maximum(np.hypot(q[...,0],q[...,2])-5.4,np.abs(q[...,1])-.55),m('aether'),.8),torus(c,5.8,1.05,'sun',MR[:,2]),shard(c+d*5.6,d,15,2.9,'sun',MR[:,2],.4)]
    for k in(-1,1):P_+=[shard(c+MR[:,0]*k*5.4+d*1.0,nrm(MR[:,0]*k+d*.9),8.5,2.0,'sun',MR[:,2],.45),shard(c+MR[:,0]*k*4.2-d*3.6,nrm(MR[:,0]*k-d*.7),5.2,1.6,'sun',MR[:,2],.45)]
    P_.append(K(g+d*27.6,g+d*25.4,2.2,1.4,m('sun')))
    # round mirror shield on the near arm
    for k in(-1,1):
        S=V(k*8.6,49.0,.2);h=g if k>0 else S+cm(-7.0,-10.0,8.5);A,el,u=arm(S,h,10.4,(k*.9,-.8,-.4),2.4,'marbleD');P_+=[A,K(el+u*1.0,h-u*1.6,2.7,3.0,m('marble')),K(h-u*2.4,h-u*1.4,3.1,3.2,m('sun')),E(el,(2.6,2.6,2.6),m('sun'))]
        for j in range(3):P_.append(E(S+V(k*(.9+j*1.05),2.2-j*2.1,0),(4.9-.3*j,3.3-.25*j,4.8-.3*j),(lambda jj:lambda q:WH(q[...,1]<-.9,m('sun'),m('marble')))(j),rot(0,0,-k*(20+8*j))))
        if k>0:P_+=hand(h,d,cm(.1,0,1),'marbleD',1.55)
        else:
            n=nrm(cm(-.30,.12,1));sc=h+n*2.4;SR=frame(n,(0,1,0));P_+=[E(h,(1.7,1.7,1.7),m('marbleD')),P(sc,SR,11.5,lambda q:np.maximum(np.linalg.norm(q+V(0,14,0),axis=-1)-17.0,-(q[...,1])-.2),lambda q:(lambda r:WH(r<5.9,m('aether'),WH(r<7.2,m('sun'),m('marble'))))(np.hypot(q[...,0],q[...,2])),.7),torus(sc,9.4,1.0,'sun',n)]
            for i in range(8):t=i*np.pi/4+.2;o=SR@V(np.cos(t),0,np.sin(t));P_.append(E(sc+o*8.3+n*1.2,(.7,.7,.7),m('sun')))
    fx=[];p=c+cm(0,0,1.5);e=cm(118,0,34)*V(1,0,1)+V(0,1,0);bk=V(0,np.sin(np.radians(10)),np.cos(np.radians(10)))@rot(yaw);fx+=[C(p+bk*4.4,e+bk*7.8,1.9,4.2,m('g_sun2')),C(p,e,4.0,7.4,m('g_sun')),torus(e*V(1,0,1)+V(0,.6,0),12,1.0,'g_sun')]
    for i in range(8):t=i*np.pi/4+.39;fx.append(shard(p+cm(np.cos(t),np.sin(t),.4)*7,cm(np.cos(t),np.sin(t),0),6.5,1.2,'g_sun2',cm(0,0,1),.5))
    return P_,fx,dict(yaw=yaw,W=280,H=290,ox=-14,fox=-60)
def ember():
    yaw=36;cm=cam(yaw);P_=[]
    # floating robe that ends in a point of cloth and sparks
    P_.append(K((0,48,0),(0,14,0),4.8,14.5,m('emcloth'),8,.8,.9,.4,1.15))
    for i in range(10):   # long tails of cloth under the hem, all of one kind
        t=2*np.pi*i/10;o=V(np.sin(t),0,np.cos(t));l=15 if i%2 else 11;P_.append(plate(V(0,17.5,0)+o*V(11.6,0,10.4),frame(nrm(V(0,1,0)+o*.30),o),[(-4.3,1.5),(4.3,1.5),(3.4,-l*.5),(0,-l),(-3.4,-l*.5)],.6,'emclothD' if i%2 else 'emcloth',lambda x,y:-.03*x*x))
    q=[V(np.sin(t)*13.9,16.0,np.cos(t)*12.5) for t in np.linspace(0,2*np.pi,49)];P_+=[C(q[i],q[i+1],.95,.95,m('sun')) for i in range(48)]
    P_.append(blob([E((0,54.5,0),(7.0,7.6,4.9),0),E((0,47.5,0),(5.0,4.4,4.2),0)],2.4,'emcloth'));P_+=[K((0,49.4,0),(0,45.6,0),5.3,5.7,m('sun'),0,0,.85),plate(V(0,47.5,4.9),frame((0,1,0),(0,0,1)),star_poly(4,2.7,1.2),.6,'ember')]
    P_.append(cape(V(0,46.2,4.6),V(0,19,13.0),2.6,4.0,'marble','sun',(0,.3,1),2.5,2,1,.3,seed=41,tw=.95,curl=.3))
    for k in(-1,1):P_.append(C((k*3.0,59.5,3.0),(k*.3,51,4.9),.7,.6,m('sun')))
    # the mask has no mouth
    H=V(0,68.5,1.4);P_.append(C((0,60,0),H,2.0,2.0,m('emclothD')));P_.append(K((0,63.6,.4),(0,57.2,.2),3.3,8.2,lambda q:WH(q[...,1]<-2.2,m('sun'),m('emclothD')),9,.4,.84))
    P_.append(blob([E(H+V(0,.8,-1.2),(6.2,7.2,6.0),0)],1,'emcloth'));P_.append(blob([E(H+V(0,0,.9),(4.9,6.4,4.8),0),E(H+V(0,-4.6,2.4),(2.7,2.8,2.6),0)],2,'marble'))
    for k in(-1,1):P_+=[C(H+V(k*3.7,.35,4.55),H+V(k*1.7,-.35,5.6),.5,.42,m('emclothD')),C(H+V(k*2.6,-1.5,5.1),H+V(k*2.4,-4.4,4.6),.42,.12,m('ember'))]
    P_.append(plate(H+V(0,3.6,5.1),frame((0,1,-.35),(0,.35,1)),star_poly(4,2.0,.9),.4,'sun'))
    # loom halo: a gold ring strung with threads of light
    hc=H+V(0,2.5,-7.5);P_+=[torus(hc,17.5,1.35,'sun',(0,0,1)),torus(hc,10.5,.85,'sun',(0,0,1))]
    for i in range(24):t=2*np.pi*i/24;o=V(np.sin(t),np.cos(t),0);P_.append(C(hc+o*10.5,hc+o*17.5,.34,.34,m('ember')))
    for i in range(12):t=2*np.pi*i/12;o=V(np.sin(t),np.cos(t),0);P_.append(shard(hc+o*18.2,o,(8.0 if i%2==0 else 4.6),1.9,'sun',(0,0,1),.5))
    # four arms weave the ring of embers
    rc=V(0,46,0)+cm(0,0,18.5);ra=nrm(cm(0,.42,1));X=nrm(np.cross(V(0,1,0),ra));Y=np.cross(ra,X);RR=15.5
    q=[rc+(X*np.cos(t)+Y*np.sin(t))*(RR) for t in np.linspace(0,2*np.pi,65)];P_+=[C(q[i],q[i+1],1.1,1.1,m('ember')) for i in range(64)]+[shard(rc+(X*np.cos(t)+Y*np.sin(t))*RR,X*np.cos(t)+Y*np.sin(t),3.6,1.0,'ember',ra,.6) for t in np.linspace(0,2*np.pi,13)[:-1]]
    for k in(-1,1):
        for j,(sy_,an,bl) in enumerate(((58.0,(148 if k<0 else 32),11.6),(53.5,(207 if k<0 else -27),10.2))):
            S=V(k*(7.4-j*.6),sy_,-.4-j*1.0);t=np.radians(an);h=rc+(X*np.cos(t)+Y*np.sin(t))*RR;A,el,u=arm(S,h,bl,(k*1.0,(.35 if j==0 else -1),-.4),1.75,'marbleD');e=h-u*3.4
            P_+=[A,K(S+(el-S)*.1,el-nrm(el-S)*.6,2.5,2.9,lambda q:WH(q[...,1]<-3.8,m('sun'),m('emcloth')),6,.3),K(h-u*4.4,h-u*2.0,2.1,1.9,m('sun'))]+[E(h,(1.95,1.95,1.95),m('marble'))]
        P_.append(E(V(k*7.4,59.0,0),(3.9,3.1,3.8),m('sun')))
    
    fx=[];c=cm(74,0,18)*V(1,0,1)
    for R_,h in((30,11),(17,0)):
        if h:
            n=26
            for i in range(n):t=2*np.pi*i/n;o=V(np.cos(t),0,np.sin(t));l=h*(1+.35*(i%2)+.15*((i*7)%3));fx+=[P(c+o*R_+V(0,l*.42,0),None,l,(lambda ll:lambda q:np.maximum(np.hypot(q[...,0],q[...,2])-2.5*np.clip(1.0-np.maximum(q[...,1]/ll+.42,0)**1.5,0.02,1)*np.clip((q[...,1]/ll+.6)*4,0,1),np.abs(q[...,1])-ll*.58)*.6)(l),(lambda ll:lambda q:WH(q[...,1]<-ll*.12,m('g_em2'),WH(q[...,1]<ll*.18,m('g_sun'),m('g_em'))))(l),.7)]
            fx.append(torus(c+V(0,.7,0),R_,1.2,'g_em'))
        else:
            fx.append(torus(c+V(0,.5,0),R_,.6,'g_em2'))
            for i in range(4):t=i*np.pi/2+.8;o=V(np.cos(t),0,np.sin(t));fx.append(plate(c+o*24.5+V(0,.8,0),frame(-o,(0,1,0)),[(-2.4,-2),(0,-.6),(2.4,-2),(0,3)],.4,'g_em2'))
    return P_,fx,dict(yaw=yaw,W=280,H=310,ox=0,fox=-60)
def solmarch():
    yaw=34;cm=cam(yaw);P_=[]
    gold=lambda p,q,r=1.0:C(V(*p),V(*q),r,r,m('sun'))
    # short pillar legs
    for k in(-1,1):
        x=k*13.5;z=(4 if k>0 else -2);P_+=[B(V(x,3.2,z+2.5),(9.0,3.3,10.0),1.4,m('marbleD')),torus(V(x,7.6,z),8.6,1.3,'sun'),K(V(x,27,z),V(x,7.0,z),7.6,8.4,m('marble'),14,.45),torus(V(x,26.4,z),8.0,1.4,'sun'),E(V(x*.92,31,z*.6),(9.5,8.5,9.0),m('marbleD'))]
    # torso: broad at the top, a jar of pure magic set in the chest
    P_.append(blob([E((0,40,0),(15.5,9.5,11.5),0),E((0,58,0),(24.0,17.0,14.5),0),E((0,70,-3),(22,10,12.5),0)],7,'marble'))
    P_+=[K((0,43.2,0),(0,37.4,0),16.6,17.4,m('sun'),0,0,.76),plate(V(0,40.4,13.4),frame((0,1,0),(0,0,1)),star_poly(8,6.6,4.0),1.4,lambda q,d:WH(d>-1.2,m('sun'),m('marble')))]
    for k in(-1,0,1):P_.append(plate(V(k*9.6,37.6,11.6-abs(k)*2.4),frame((0,1,-.08),V(k*.55,0,1)),[(-4.6,0),(4.6,0),(4.4,-15+abs(k)*3),(0,-19+abs(k)*3),(-4.4,-15+abs(k)*3)],.8,lambda q,d:WH(d>-1.2,m('sun'),m('emcloth')),lambda x,y:-.02*x*x+.01*y*0))
    J=V(0,58.5,13.0);jr=8.4;P_+=[torus(J,jr+1.2,2.0,'sun',(0,.05,1)),E(J+V(0,0,-1.5),(jr,jr,5.6),m('aether'))]
    for i in range(8):t=i*np.pi/4;o=V(np.sin(t),np.cos(t),0);P_.append(shard(J+o*(jr+2.4)+V(0,0,1.0),o+V(0,0,.10),(8.5 if i in(2,6) else 5.0),2.5,'sun',(0,0,1),.5))
    P_.append(plate(J+V(0,0,3.6),frame((0,1,0),(0,0,1)),star_poly(4,4.6,1.5),.8,'g_aeth'))
    # small calm head sunk between the shoulders, crown of sun rays
    H=V(0,82.5,5.0);P_+=[K((0,79.5,2.5),(0,74,1.5),7.4,10.8,m('sun'))]
    P_.append(torus(H+V(0,4.5,-6.5),13.0,1.4,'sun',(0,0,1)))
    for i in range(14):
        t=2*np.pi*i/14;o=V(np.sin(t),np.cos(t),0)
        if o[1]>-.75:P_.append(shard(H+V(0,4.5,-6.5)+o*12.8,o,(12.0 if i%2==0 else 7.5),2.6,'sun',(0,0,1),.5))
    P_.append(blob([E(H,(7.6,8.8,7.4),0),E(H+V(0,-5.4,3.0),(5.2,4.6,4.8),0)],2.5,'marble'));P_.append(C(H+V(0,1.2,7.2),H+V(0,-2.4,8.1),.85,1.1,m('marble')))
    P_.append(K(H+V(0,9.0,0),H+V(0,3.6,.2),7.9,8.2,m('sun')));P_.append(plate(H+V(0,6.4,7.7),frame((0,1,0),(0,0,1)),star_poly(4,3.4,1.3),.7,'aether'))
    for k in(-1,1):P_+=[E(H+V(k*3.3,.2,6.7),(1.9,.85,.8),m('g_aeth'),rot(k*22)),C(H+V(k*5.4,2.0,5.4),H+V(k*1.5,1.5,7.6),.75,.7,m('marble'))]
    P_.append(C(H+V(-1.8,-5.6,7.2),H+V(1.8,-5.6,7.2),.34,.34,m('marbleD')))
    # shoulders are broken palace pillars, arms reach the floor
    for k in(-1,1):
        S=V(k*28.5,70,-1);P_+=[blob([E(S,(12.5,12.0,12.5),0)],1,'marble'),torus(S+V(k*.5,-3.0,0),12.3,1.7,'sun',(k*.32,1,0))]
        pc=S+V(k*3.0,9.5,-2.0);pd=nrm(V(k*.24,1,-.10));P_+=[K(pc+pd*3.0,pc-pd*1.5,8.4,9.0,m('sun')),K(pc+pd*19,pc+pd*2.8,6.4,6.8,m('marble'),12,.55),K(pc+pd*21.6,pc+pd*18.6,7.9,7.0,m('sun')),K(pc+pd*24.0,pc+pd*21.4,8.6,8.6,m('marble'))]
        if k<0:el,h=V(-38.5,47,7),V(-36.5,20,18)
        else:el,h=V(39.5,49,2),V(38,22,12)
        P_+=[blob([C(S+V(k*2,-4,0),el,7.8,6.8,0)],1,'marbleD'),E(el,(8.0,8.0,8.0),m('sun'))];u=nrm(h-el)
        P_+=[K(el+u*4.0,h-u*1.0,8.4,11.4,m('marble')),torus(h-u*2.0,11.2,1.7,'sun',u),torus(el+u*5.0,8.6,1.2,'sun',u)]
        # fists
        FR=frame(-u,cm(0,0,1));f0=h+u*6.4;P_.append(blob([B(f0+FR@V(0,.6,-1.0),(8.6,6.6,6.4),3.4,0,FR),E(f0+FR@V(0,3.0,1.5),(8.6,4.4,6.4),0,FR)],2.5,'marbleD'))
        for i in range(4):
            x=(i-1.5)*4.35;q0,q1,q2=(f0+FR@V(x,3.0,5.6),f0+FR@V(x,-2.6,8.0),f0+FR@V(x,-5.4,3.2));P_+=[blob([C(q0,q1,2.35,2.25,0),C(q1,q2,2.25,2.0,0)],.8,'marble'),E(q0+FR@V(0,.6,1.0),(1.9,1.5,1.4),m('sun'),FR)]
        P_.append(blob([C(f0+FR@V(-k*8.2,.5,2.5),f0+FR@V(-k*6.6,-3.0,9.2),2.8,2.5,0),C(f0+FR@V(-k*6.6,-3.0,9.2),f0+FR@V(-k*.6,-4.2,10.2),2.5,2.1,0)],1.0,'marble'))
    fx=[];p=J+V(0,0,4);e=cm(128,0,34)*V(1,0,1)+V(0,1,0);bk=V(0,np.sin(np.radians(10)),np.cos(np.radians(10)))@rot(yaw);fx+=[C(p+bk*6.4,e+bk*10,3.2,5.6,m('g_sun2')),C(p,e,6.0,9.6,m('g_sun'))]
    n=30;R_=26;c=e*V(1,0,1)
    for i in range(n):t=2*np.pi*i/n;o=V(np.cos(t),0,np.sin(t));l=11*(1+.35*(i%2)+.15*((i*7)%3));fx+=[P(c+o*R_+V(0,l*.42,0),None,l,(lambda ll:lambda q:np.maximum(np.hypot(q[...,0],q[...,2])-2.6*np.clip(1.0-np.maximum(q[...,1]/ll+.42,0)**1.5,0.02,1)*np.clip((q[...,1]/ll+.6)*4,0,1),np.abs(q[...,1])-ll*.58)*.6)(l),(lambda ll:lambda q:WH(q[...,1]<-ll*.12,m('g_em2'),WH(q[...,1]<ll*.18,m('g_sun'),m('g_em'))))(l),.7)]
    fx.append(torus(c+V(0,.7,0),R_,1.2,'g_em'))
    return P_,fx,dict(yaw=yaw,W=320,H=330,ox=0,fox=-80,fW=680)
B_={'sunspear':sunspear,'emberweaver':ember,'solmarch':solmarch}
