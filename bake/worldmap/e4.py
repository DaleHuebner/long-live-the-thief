# The Ghostwood: enemies for levels 31 to 40
from mob import *
from a4 import copies
def knight():
    yaw=36;cm=cam(yaw);P_=[];hy,sy=22.0,38.0
    for k in(-1,1):
        o,kn,u=pleg(k,(k*3.6,hy,0),(k*6.0,3.8,3.4*k),10.2,2.9,'vsteelD');P_+=o+boot(V(k*6.0,3.8,3.4*k),k,'vsteel')+[K(kn+u*1.6,V(k*6.0,3.8,3.4*k)-u*.4,3.5,3.3,m('vsteel')),E(kn+V(0,.2,1.5),(3.3,3.2,2.6),m('vsteel'))]
    P_.append(K((0,hy+5,0),(0,hy-5.5,0),6.2,9.0,lambda q:WH(q[...,1]<-4.0,m('vglow'),m('vcape')),8,.7,.86,.2))
    P_.append(blob([E((0,33.5,0),(9.4,8.4,7.4),0),E((0,27.5,0),(7.0,4.4,5.8),0)],2.5,'vsteel'));P_+=[K((0,hy+5.4,0),(0,hy+2.6,0),7.2,7.6,m('strap'),0,0,.84),B((0,hy+4,6.5),(1.9,1.7,.7),.4,m('steelD'))]
    # bucket helm with a thin bright slit
    H=V(0,49.0,1.4);P_+=[K((0,43.5,.4),(0,40.0,.2),4.6,6.8,m('vsteelD'),0,0,.88),K(H+V(0,6.6,0),H+V(0,-6.4,0),6.4,7.0,m('vsteel'),0,0,.98),blob([E(H+V(0,6.4,0),(6.5,3.0,6.4),0)],1,'vsteel'),torus(H+V(0,-6.0,0),6.9,.8,'vsteelD'),torus(H+V(0,5.0,0),6.6,.7,'vsteelD')]
    P_.append(plate(H+V(0,.6,6.4),frame((0,1,0),(0,0,1)),[(-5.0,-1.5),(-.9,-1.7),(-.9,-5.4),(.9,-5.4),(.9,-1.7),(5.0,-1.5),(5.0,1.5),(-5.0,1.5)],.6,'black',lambda x,y:-.078*x*x));P_.append(plate(H+V(0,.6,6.9),frame((0,1,0),(0,0,1)),[(-4.1,-.65),(4.1,-.65),(4.1,.75),(-4.1,.75)],.5,'g_vio',lambda x,y:-.078*x*x))
    for dz in(-3.5,0,3.5):P_.append(shard(H+V(0,8.4-abs(dz)*.12,dz-.4),V(0,1,-.12),6.6-abs(dz)*.35,2.0,'vsteelD',(1,0,0),.6))
    for k in(-1,1):P_+=[E(V(k*10.2,40.2,0),(5.6,4.8,5.4),m('vsteel'),rot(0,0,-k*18)),torus(V(k*11.2,38.2,0),5.0,.7,'vglow',(k*.55,1,0))]
    # far hand: tower shield held up in front; near hand: a short sword drawn back
    sh=V(0,30.0,0)+cm(15.5,0,11.5);n=nrm(cm(.62,.02,.78));SF=frame((0,1,0),n)
    poly=[(-9.4,14.5),(0,18.0),(9.4,14.5),(10.4,3),(8.6,-9),(0,-18.5),(-8.6,-9),(-10.4,3)]
    def sm(q,d):
        x,y=q[...,0],q[...,1]-1.5;eye=np.hypot(x/6.4,y/3.6)-1;return WH(d>-1.3,m('vglow'),WH(np.hypot(x,y)<1.5,m('black'),WH(np.hypot(x,y)<2.9,m('g_vio2'),WH(eye<0,m('vglow'),WH(eye<.22,m('vsteelD'),m('vsteel'))))))
    P_.append(plate(sh,SF,poly,1.3,sm,lambda x,y:-.022*x*x));S=V(9.6,38.5,0);h=sh-n*2.6+V(0,-1,0);A,el,u=arm(S,h,8.6,(.8,-.9,-.3),2.6,'vsteelD');P_+=[A,K(el+u*1.0,h-u*1.0,2.9,3.5,m('vsteel')),E(h,(2.0,2.0,2.0),m('vsteelD'))]
    S=V(-10.0,38.6,0);h=S+cm(-7.5,-11.5,6);A,el,u=arm(S,h,8.4,(-.9,-.5,-.4),2.6,'vsteelD');d=nrm(cm(-.52,1,.25));Y=frame(d,cm(.5,.1,1));P_+=[A,K(el+u*1.0,h-u*1.6,2.9,3.6,m('vsteel'))]+hand(h,d,cm(.4,0,1),'vsteelD',1.6)
    P_+=[C(h-d*3.6,h+d*3.0,.95,.95,m('strap')),E(h-d*4.2,(1.5,1.5,1.5),m('vsteel')),plate(h+d*3.4,Y,[(-4.8,.9),(-4.2,-.9),(4.2,-.9),(4.8,.9)],.9,'vsteel'),plate(h+d*4.2,Y,[(-2.2,0),(2.2,0),(1.9,17.5),(0,22.5),(-1.9,17.5)],.75,lambda q,e:WH(e>-.75,m('vglow'),m('vsteel')),edge=2.0)]
    fx=[];c=sh+cm(9,2,6);fx+=burst(c,cm,12,15,26,1.1,'g_vio',.5,0,lambda t:t<75 or t>285)
    c=V(0,30,0)+cm(40,0,8);fx+=swoosh(c+cm(4,0,0),cm,25,-58,58,2.5,'vglow',.72)+swoosh(c+cm(9,0,0),cm,31,-44,44,1.6,'vglow',.72)
    return P_,fx,dict(yaw=yaw,W=210,H=210,ox=2,fox=-40)
def stalker():
    yaw=36;cm=cam(yaw);P_=[];hy=25
    # a thin hunter whose legs are already turning to smoke
    P_.append(body([(-13,2.5,-7,.4),(-9,5.0,-4.5,2.4),(-4,10,-2,4.4),(-.8,17,0,5.6),(0,26,0,5.2)],'night',2,14));P_+=tube([V(3.2,20,0),V(5.6,11,2.5),V(4.2,4.6,3.2),V(8.5,1.6,2.2)],[3.4,2.9,1.8,.2],'night',12)
    P_.append(blob([E((0,35,.6),(6.4,7.6,4.8),0),E((0,28.5,0),(5.0,4.6,4.0),0)],2,'vsteelD'));P_+=[K((0,29.5,0),(0,26.9,0),5.2,5.5,m('strap'),0,0,.85),C(V(-5.0,41,3.0),V(4.6,29.5,4.3),.9,.9,m('strap'))]
    for i in range(3):c=V(-3.4+i*2.6,38.6-i*3.1,4.9+.1*i);P_+=[shard(c+V(0,1.4,0),V(.3,-1,.05),5.4,1.0,'steel',(0,0,1),.5)]
    H=V(0,46.8,2.4);P_.append(E(H+V(0,-.4,.8),(4.5,5.0,4.2),m('black')))
    for k in(-1,1):P_.append(plate(H+V(k*2.1,.1,4.75),frame((k*.32,1,0),(k*.36,0,1)),[(-1.55,-.7),(1.55,-.7),(1.2,.75),(-1.2,.75)],.45,'g_vio'))
    def hood(q):
        e=np.linalg.norm(q/V(6.2,6.8,6.6),axis=-1);d=(e-1)*6.0;pk=np.linalg.norm((q-V(0,3.6,-5.4))/V(2.8,3.0,6.4),axis=-1);d2=(pk-1)*2.8;h=np.clip(.5+.5*(d-d2)/3,0,1);d=d+(d2-d)*h-3*h*(1-h);op=np.linalg.norm((q-V(0,-1.0,6.2))/V(4.5,4.9,6.0),axis=-1);return np.maximum(d,-(op-1)*4.4)
    P_.append(F(H,None,13,hood,lambda q:WH(np.linalg.norm((q-V(0,-1.0,6.2))/V(4.5,4.9,6.0),axis=-1)<1.15,m('vcape'),m('vsteelD')),.55))
    P_.append(blob([E(H+V(0,-4.6,2.0),(5.0,3.0,4.8),0)],1,'vcape'));P_.append(K((0,42.6,.6),(0,37.0,.3),4.2,8.6,lambda q:WH(q[...,1]<-1.9,m('vcape'),m('vsteelD')),8,.5,.84,.2,.75))
    # scarf streaming back
    for y,l,w in((0,25,2.4),(-2.8,19,2.0)):P_+=tube([H+V(-3.0,-5.0+y*.3,-2),H+cm(-10,-3.5+y,-4),H+cm(-l*.72,-7.5+y,-5),H+cm(-l-2,-3+y,-4)],[w*.8,w,w*.85,.15],'vcape',14)
    # arms: near hand winds up a throwing knife, far hand holds a fan of them
    S=V(-7.0,40.0,0);h=S+cm(-8.0,6.5,8);A,el,u=arm(S,h,7.8,(-.8,-1,-.2),1.9,'night');d=nrm(cm(.75,.62,.2));P_+=[A,K(el+u*1.2,h-u*1.4,2.2,2.5,m('strap'))]+hand(h,d,cm(.2,-.3,1),'dark',1.25)+[C(h-d*2.6,h+d*1.5,.6,.6,m('strap')),shard(h+d*1.4,d,12.0,1.6,'steel',cm(0,0,1),.45)]
    S=V(7.0,40.0,0);h=S+cm(9.0,-8.5,6);A,el,u=arm(S,h,7.4,(.8,-.6,-.4),1.9,'night');P_+=[A,K(el+u*1.2,h-u*1.4,2.2,2.5,m('strap')),E(h,(1.8,1.8,1.8),m('dark'))]
    for a in(-28,6,40):d=cm(np.cos(np.radians(a)),np.sin(np.radians(a)),.25);P_+=[C(h,h+d*2.6,.55,.55,m('strap')),shard(h+d*2.2,d,10.5,1.5,'steel',cm(0,0,1),.45)]
    fx=[]
    for i,(y,x) in enumerate(((40,16),(31,28),(22,16))):p=V(0,y,0)+cm(x+34,0,6);d=cm(1,0,0);fx+=[C(p-d*3.0,p,.6,.6,m('strap')),shard(p,d,11,1.6,'steel',cm(0,0,1),.45),dash(p-d*4.5,d,15,.75,'g_vio')]
    return P_,fx,dict(yaw=yaw,W=210,H=210,ox=6,fox=20,post=copies([(-92,-8)],MATS['vglow'][:4],150))
def witch():
    yaw=36;cm=cam(yaw);P_=[]
    # she is half tree: pale bark skin, roots under a ragged dress
    for a,l in((-70,10),(-25,12),(20,12),(65,10),(130,8),(220,8)):t=np.radians(a);o=V(np.sin(t),0,np.cos(t));P_+=tube([V(0,8,0)+o*4,o*8.5+V(0,3.6,0),o*(8+l*.5)+V(0,1.5,0),o*(9+l)+V(0,.4,0)],[2.6,2.1,1.4,.15],'pale',9)
    P_.append(cape(V(0,41,-3.6),V(-2,7,-13),6.0,13.5,'vsteelD','vcape',(0,.2,-1),3.0,6,3,1.1,seed=41,tw=1.0,curl=2.6))
    P_.append(K((0,34,0),(0,6.5,0),4.6,11.5,lambda q:WH(q[...,1]<-11.6,m('vglow'),WH(q[...,1]<-10.0,m('vcape'),m('vsteelD'))),9,1.0,.92,.4,1.05))
    P_.append(blob([E((0,37.5,0),(5.9,6.8,4.6),0)],1,'vsteelD'));P_+=[K((0,34.2,0),(0,31.4,0),5.3,5.8,m('strap'),0,0,.86)]
    for x,l in((-2.8,5.0),(0,6.2),(2.8,5.0)):P_+=[C(V(x,32,4.8),V(x*1.1,32-l*.5,5.6),.25,.25,m('string')),E(V(x*1.1,32-l*.75,5.8),(1.2,1.6,1.0),m('bone'))]
    P_.append(K((0,44.6,.4),(0,37.8,.2),3.4,8.8,lambda q:WH(q[...,1]<-2.3,m('vcape'),m('vsteelD')),8,.6,.84,.2,.75))
    H=V(0,50.0,1.6);P_+=[C((0,43,0),H,1.8,1.7,m('pale')),blob([E(H,(5.1,5.9,5.0),0),E(H+V(0,-3.8,2.2),(2.7,2.7,2.8),0)],2,'pale'),C(H+V(0,.2,4.6),H+V(.2,-2.0,7.6),.95,.35,m('pale'))]
    for k in(-1,1):P_+=[E(H+V(k*2.2,.5,4.55),(1.5,1.1,.7),m('black'),rot(k*22,0,-k*10)),E(H+V(k*2.2,.45,5.0),(.75,.75,.5),m('g_vio'),rot(k*22)),C(H+V(k*3.6,2.6,3.6),H+V(k*1.1,1.6,5.2),.5,.4,m('paleD'))]
    P_.append(C(H+V(-1.2,-4.0,4.8),H+V(1.4,-3.7,4.8),.3,.3,m('strap')))
    for x,z,l in((-5.0,1.4,17),(-5.4,-1.6,21),(-3.6,-4.4,23),(0,-5.4,23),(3.6,-4.4,22),(5.2,-1.4,18),(5.0,1.6,14)):P_+=tube([H+V(x*.85,3.5,z),H+V(x*1.18,-3,z*1.1),H+V(x*1.35,-l*.6,z*1.4),H+V(x*1.25,-l,z*1.5+1)],[1.6,1.9,1.4,.15],'hairS',9)
    # a hat grown from one bent branch
    hb=H+V(0,4.6,-.6);ax=nrm(V(-.06,1,-.14));P_.append(P(hb,frame(ax,(0,0,1)),16,lambda q:np.maximum(np.hypot(q[...,0],q[...,2])-(13.2+.8*np.cos(np.arctan2(q[...,0],q[...,2])*5)),np.abs(q[...,1]+.012*(q[...,0]**2+q[...,2]**2)-.8)-.75)*.7,lambda q:WH(np.hypot(q[...,0],q[...,2])>11.6,m('vcape'),m('vsteelD')),.6));P_[-1].nocast=True
    P_.append(body([(*(hb+V(0,.5,0)),7.0),(*(hb+V(-.4,7,-1.2)),5.2),(*(hb+V(-2.2,14,-3.5)),3.4),(*(hb+V(-7.5,19.5,-5.5)),2.0),(*(hb+V(-13,18.0,-5.0)),.4)],'vsteelD',1.2,16));P_[-1].nocast=True;P_.append(torus(hb+V(0,2.6,-.3),6.8,1.1,'vglow',ax))
    for p,d,l in((hb+V(-.8,9,-1),(.7,1,.4),8.5),(hb+V(-1.6,12,-2.6),(-.9,1,.5),7.0),(hb+V(-4.6,17.4,-4.4),(.3,1,.2),6.5)):P_+=spike(p,d,l,1.0,'vsteelD',(0,1.2,0),5)
    # crooked staff with three hanging curses
    sx=cm(20,0,9);b=V(sx[0],0,sx[2]);st=[b+V(0,.6,0),b+cm(1.0,20,0)*V(1,1,1),b+cm(-1.2,40,0),b+cm(.8,58,0),b+cm(7.5,65,0),b+cm(13.6,60.0,0)];P_+=tube(st,[1.3,1.5,1.4,1.5,1.3,.8],'pale',30)
    for (px,py),l in(((2.8,61.5),9.5),((8.0,64.0),14.5),((13.2,59.5),12.0)):
        p=b+cm(px,py,.4);P_+=[C(p,p-V(0,l-3,0),.28,.28,m('string')),plate(p-V(0,l,0),frame(cm(0,1,0),cm(0,0,1)),[(0,3.4),(2.2,0),(0,-3.4),(-2.2,0)],.9,'vglow',edge=1.6)]
    for k,h in((1,b+cm(-.4,31,0)),(-1,V(-6.4,40,0)+cm(-8.5,1.5,8))):
        S=V(k*6.4,41.5,0);A,el,u=arm(S,h,7.8,(k*.8,-1,-.3),1.8,'vsteelD');P_+=[A,K(el+u*.6,h-u*2.4,2.1,4.2,lambda q:WH(q[...,1]<-1.9,m('vcape'),m('vsteelD')),6,.4),C(h-u*3,h,1.1,1.0,m('pale'))]
        if k>0:P_+=hand(h,(0,1,0),cm(0,0,1),'pale',1.2)
        else:P_+=[E(h,(1.35,1.35,1.35),m('pale'))]+[C(h+cm(np.sin(t)*.8,.6,.2),h+cm(np.sin(t)*4.8,np.cos(t)*4.8,.8),.55,.12,m('pale')) for t in(-1.0,-.45,.1,.65)]
    fx=[];c=flat(cm(68,0,16));fx+=[gring(c,20,.8,'g_vio'),gring(c,14.5,.6,'g_vio')]
    for i,a in enumerate((205,270,335)):   # three marks to knock out
        o=c+flat(cm(np.cos(np.radians(a))*0+(-15,0,15)[i],0,0))+V(0,(27,33,27)[i],0);fx+=[plate(o,frame(cm(0,1,0),cm(0,0,1)),[(0,7.0),(4.4,0),(0,-7.0),(-4.4,0)],1.2,lambda q,d:WH(d>-1.2,m('g_vio2'),m('vglow'))),C(o-V(0,9,0),o-V(0,14,0),.55,.15,m('g_vio'))]
    return P_,fx,dict(yaw=yaw,W=240,H=260,ox=0,fox=-50)
def shade():
    yaw=30;cm=cam(yaw);P_=[]
    # a floating shroud with one huge eye
    def cloth(q):return WH(q[...,1]>1e3,m('night'),m('vcape'))
    P_.append(body([(-2,16,-3,5.4),(0,25,-1,9.4),(0,37,0,12.4),(0,48,0,12.0),(0,56,-.8,8.4)],'vcape',2.5,14))
    for i in range(11):   # torn strips that trail behind
        t=2*np.pi*i/11+.2;o=V(np.sin(t),0,np.cos(t));l=(17,12,20,14)[i%4];p=V(-1,28,-1)+o*8.4;P_+=tube([p+V(0,3,0),p+o*1.4+V(-1.5,-l*.45,-1.5),p+o*.4+V(-5,-l*.85,-4.5),p-o*1.0+V(-10,-l*1.12,-8)],[3.1,2.9,1.9,.2],'vcape' if i%2 else 'vsteelD',9)
    E0=V(0,43,8.6);P_+=[E(E0,(9.4,8.8,5.6),m('black')),E(E0+V(0,0,1.0),(8.2,7.6,5.6),m('ghost')),E(E0+V(0,0,3.6),(5.3,5.3,3.6),m('vglow')),E(E0+V(0,0,5.5),(2.9,3.3,2.0),m('black')),E(E0+V(-1.6,1.9,6.6),(1.05,1.05,.9),m('g_vio2'))]
    lid=[E0+V(np.cos(t)*9.8,np.sin(t)*9.0,1.6+1.2*np.sin(t)) for t in np.linspace(0,2*np.pi,33)];P_+=[C(lid[i],lid[i+1],1.45,1.45,m('vsteelD')) for i in range(32)]
    P_+=[C(E0+V(-9.5,5.4,2.6),E0+V(1.5,8.4,5.2),2.0,1.5,m('vsteelD')),C(E0+V(9.5,5.4,2.6),E0+V(-1.5,8.4,5.2),2.0,1.5,m('vsteelD'))]
    # hood tip curling back
    P_.append(body([(0,55,-1,8.6),(-1,62,-3.5,6.2),(-4.5,68.5,-7.5,3.6),(-10.5,70.5,-10,1.8),(-14,67.0,-10.5,.3)],'vcape',1.4,14))
    for k in(-1,1):   # hands made of shadow
        h=V(0,31,0)+cm(k*19.5,(2 if k<0 else 5),9);S=V(k*9.5,36,1);P_+=tube([S,(S+h)/2+V(0,-3.5,0),h],[2.9,1.9,1.5],'vsteelD',8)+[E(h,(2.2,2.0,1.8),m('vsteelD'))]+[C(h+cm(np.sin(t)*1.3,.8,.4),h+cm(np.sin(t)*6.4+k*1.2,np.cos(t)*6.0,1.2),.8,.12,m('vsteelD')) for t in(-.95,-.3,.35,1.0)]
    fx=[];c=V(0,34,0)+cm(82,0,10)
    fx+=[torus(c,15.5,1.0,'g_vio',cm(0,0,1)),torus(c,8.0,.8,'g_vio',cm(0,0,1)),E(c,(2.0,2.0,2.0),m('g_vio2'))]+[C(c+cm(np.cos(a)*11.5,np.sin(a)*11.5,0),c+cm(np.cos(a)*21.5,np.sin(a)*21.5,0),.95,.95,m('g_vio')) for a in np.radians((0,90,180,270))]
    d=nrm(c-(E0+V(0,0,7)));p=E0+V(0,0,7)+d*37;fx+=[shard(p-d*2,d,13,3.0,'vglow',cm(0,0,1),.7),dash(p-d*3,d,11,1.0,'g_vio')]
    return P_,fx,dict(yaw=yaw,W=210,H=250,ox=6,fox=-55)
def leech():
    yaw=40;cm=cam(yaw);P_=[]
    # a fat, floating leech: ring mouth, light sloshing inside
    pts=[(-22,19,-17,.8),(-20,26,-16,3.0),(-13,29,-12,6.0),(-4,26,-6,9.0),(3,30,1,10.8),(5,41,7,10.4),(5,49,14,9.4)];n=24;a=np.array(pts,float);q=bez([p[:3] for p in a],n);r=np.interp(np.linspace(0,1,n+1),np.linspace(0,1,len(a)),a[:,3])
    P_.append(blob([C(q[i],q[i+1],r[i]*(1+.05*(i%2)),r[i+1]*(1+.05*((i+1)%2)),0) for i in range(n)],1.0,'vsteelD'))
    for i in range(4,n-1,2):P_.append(torus(q[i],r[i]*1.0+.1,.85,'vsteel',q[i+1]-q[i-1]))
    L=nrm(cm(.80,.04,.60));M=q[-1]+L*5.5;F_=frame(V(0,1,0)-L*L[1],L)
    P_+=[blob([C(q[-1],M,9.4,9.9,0)],1,'vsteelD'),P(M+L*9.2,frame(L,(0,1,0)),11,lambda p:np.maximum(np.hypot(p[...,0],p[...,2])-7.6,np.abs(p[...,1])-1.4)*.8,m('maw'),.8),P(M+L*10.0,frame(L,(0,1,0)),6,lambda p:np.maximum(np.hypot(p[...,0],p[...,2])-3.6,np.abs(p[...,1])-1.2)*.8,m('g_vio2'),.8),torus(M+L*9.4,8.3,2.0,'vcape',L)]
    for j,(R0,c,l) in enumerate(((7.6,11,4.4),)):
        for i in range(c):t=2*np.pi*i/c;o=F_@V(np.cos(t),np.sin(t),0);P_.append(C(M+L*10.9+o*R0,M+L*11.6+o*(R0-l),1.15,.12,m('bone')))
    near=nrm(cm(-.15,.2,1))
    for i in range(6,n,3):   # glowing spots along the near side
        T=nrm(q[min(i+1,n)]-q[i-1]);o=nrm(near-T*(near@T));P_.append(E(q[i]+o*(r[i]*1.03),(r[i]*.24,r[i]*.24,.9),m('vglow'),frame(T,o)))
    fx=[];tg=V(0,33,0)+cm(94,0,16);p0=M+L*13;fx+=[torus(tg,11.5,.95,'g_vio',cm(0,0,1)),E(tg,(3.2,3.2,3.2),m('g_vio2'))]
    b=[p0+(tg-cm(12,0,0)-p0)*t+V(0,3.2*np.sin(t*np.pi*3),0) for t in np.linspace(0,1,31)];fx+=[C(b[i],b[i+1],1.35,1.35,m('vglow')) for i in range(30)]
    for i,s in((6,2.7),(14,3.2),(22,2.7)):fx.append(E(b[i],(s,s,s),m('vglow')))
    return P_,fx,dict(yaw=yaw,W=230,H=210,ox=4,fox=-60)
B_={'voidsteel-knight':knight,'shadow-stalker':stalker,'ghostwood-witch':witch,'blinkshade':shade,'soul-leech':leech}
