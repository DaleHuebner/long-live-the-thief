# The Sunhold: enemies for levels 41 to 49
from mob import *
def sentinel():
    yaw=36;cm=cam(yaw);P_=[];hy,sy=27.0,44.0
    # a marble guard with a sword held high: the longer it waits, the worse the hit
    for k in(-1,1):
        an=V(k*6.0,3.8,3.6*k);o,kn,u=pleg(k,(k*3.7,hy,0),(k*6.0,3.8,3.6*k),12.4,2.9,'marbleD');P_+=o+boot(an,k,'marble','sun')+[K(kn+u*1.8,an-u*.6,3.5,3.2,m('marble')),torus(an-u*1.2,3.3,.6,'sun',u),E(kn+V(0,.2,1.4),(3.2,3.2,2.6),m('sun'))]
    P_.append(blob([E((0,38.5,0),(8.8,8.4,6.6),0),E((0,31.5,0),(6.6,4.6,5.4),0)],2.5,'marble'))
    P_+=[K((0,hy+5.4,0),(0,hy+2.8,0),6.8,7.2,m('sun'),0,0,.84),E((0,hy+4.0,6.3),(2.2,2.2,.9),m('aether'))]
    for i,x in enumerate((-6.6,-3.4,0,3.4,6.6)):P_.append(plate(V(x,hy+3.0,5.4-abs(x)*.42),frame(nrm(V(-x*.045,1,-.12)),V(x*.16,.1,1)),[(-1.9,0),(1.9,0),(2.1,-8.2),(0,-10.2),(-2.1,-8.2)],.6,lambda q,d:WH(d>-.62,m('sun'),m('marble')),lambda x,y:-.05*x*x))
    P_.append(cape(V(0,45.5,-4.4),V(-2,6,-14),6.6,12.5,'emcloth','sun',(0,.2,-1),0,6,3,1.2,seed=51,tw=1.1,curl=2.8))
    P_+=[torus(V(0,45.6,.4),5.2,1.3,'sun',(0,1,.10)),plate(V(0,39.5,6.6),frame((0,1,-.1),(0,0,1)),star_poly(8,4.4,2.5),.7,'sun'),E((0,39.4,7.3),(1.7,1.7,1.0),m('aether'))]
    # a smooth helm with a sunrise crest
    H=V(0,54.0,1.6);P_+=[C((0,46,0),H,2.4,2.3,m('marbleD')),blob([E(H,(5.8,6.6,5.9),0),E(H+V(0,-3.9,2.0),(3.7,3.4,3.7),0)],2,'marble'),torus(H+V(0,2.9,0),5.7,.85,'sun',(0,1,.08))]
    P_.append(plate(H+V(0,-.2,5.2),frame((0,1,0),(0,0,1)),[(-4.2,.9),(-.8,-.1),(-.7,-4.6),(.7,-4.6),(.8,-.1),(4.2,.9),(4.2,2.0),(0,1.2),(-4.2,2.0)],.8,'g_aeth',lambda x,y:-.09*x*x))
    for i,(a,l) in enumerate(((-62,6.5),(-31,8.5),(0,11.5),(31,8.5),(62,6.5))):t=np.radians(a);P_.append(shard(H+V(np.sin(t)*4.4,3.2+np.cos(t)*2.6,1.6),V(np.sin(t),np.cos(t),-.12),l,1.7,'sun',(0,0,1),.6))
    for k in(-1,1):P_+=[E(V(k*9.6,44.6,0),(5.2,4.6,5.2),m('marble'),rot(0,0,-k*16)),torus(V(k*10.6,42.7,0),4.7,.75,'sun',(k*.5,1,0))]
    # both hands on a raised sword
    d=nrm(cm(-.50,1,-.05));g=V(0,60.5,0)+cm(-10.0,0,9.5);Y=frame(d,cm(.35,0,1))
    for k,hh in((-1,g-d*3.6),(1,g+d*1.6)):
        S=V(k*8.8,43.5,.6);A,el,u=arm(S,hh,10.6,(k*.9,.1,.5),2.5,'marbleD');P_+=[A,K(el+u*1.0,hh-u*1.8,2.8,3.4,m('marble')),torus(hh-u*2.0,3.2,.55,'sun',u)]+hand(hh,d,cm(.3,0,1),'marble',1.6)
    P_+=[C(g-d*7.0,g+d*4.5,1.0,1.0,m('strap')),E(g-d*7.6,(1.7,1.7,1.7),m('sun')),plate(g+d*4.6,Y,[(-7.6,2.8),(-6.0,-.6),(0,-1.4),(6.0,-.6),(7.6,2.8),(3.6,1.2),(-3.6,1.2)],1.0,'sun'),E(g+d*4.8+Y@V(0,0,1),(1.6,1.6,1.0),m('aether'),Y)]
    P_.append(plate(g+d*5.6,Y,[(-3.0,0),(3.0,0),(3.5,20),(4.4,26),(0,35),(-4.4,26),(-3.5,20)],.85,lambda q,e:WH(e>-.9,m('sun'),WH(np.abs(q[...,0])<.5,m('g_aeth'),m('marble'))),edge=2.4))
    fx=[];c=V(0,38,0)+cm(24,0,10);fx+=swoosh(c,cm,40,-46,84,4.0,'aether',.78,0,30)+swoosh(c+cm(6,2,0),cm,46,-36,72,1.8,'g_aeth',.78,0,26)
    c=flat(cm(66,0,14));fx+=[gring(c,12,.9,'g_aeth')]+[C(c+V(0,.6,0)+flat(cm(np.cos(a)*14.5,0,np.sin(a)*14.5)),c+V(0,.6,0)+flat(cm(np.cos(a)*21,0,np.sin(a)*21)),.9,.15,m('g_aeth')) for a in np.arange(8)*np.pi/4+.2]
    return P_,fx,dict(yaw=yaw,W=230,H=290,ox=8,fox=-40,fH=360)
def drake():
    yaw=46;cm=cam(yaw);P_=[]
    # a low lizard with a frill that opens like the sun
    b=body([(0,20,-19,7.0),(0,21.5,-9,9.6),(0,22,2,10.4),(0,24.5,12,8.4),(0,29,19,6.4),(0,33,24,5.6)],'sun',2,18);P_.append(b)
    P_.append(body([(0,14.4,-15,5.0),(0,14.0,-5,7.0),(0,14.8,5,7.2),(0,19.0,14,6.0),(0,26,22,4.4)],'marble',1.6,14))
    H=V(0,37,31);P_+=[blob([E(H,(6.2,5.4,6.2),0),C(H+V(0,-.8,3),H+V(0,-2.6,12.5),4.4,3.0,0)],1.6,'sun'),blob([C(H+V(0,-4.4,2),H+V(0,-7.4,10.5),3.2,2.1,0)],1,'marble'),blob([C(H+V(0,-3.4,4.5),H+V(0,-5.2,11.6),2.8,2.0,0)],1,'g_aeth')]
    for k in(-1,1):
        P_+=[E(H+V(k*4.6,1.4,4.4),(1.5,1.5,1.5),m('g_aeth')),E(H+V(k*5.2,1.3,5.2),(.5,1.2,.7),m('black')),C(H+V(k*5.3,3.4,2.4),H+V(k*2.6,2.3,7.6),1.1,.85,m('brass')),E(H+V(k*1.4,-.9,14.8),(.6,.5,.45),m('black'))]
        for z,l in((12.0,2.8),(9.0,2.0)):P_.append(C(H+V(k*(3.1-z*.06),-2.8,z),H+V(k*(3.0-z*.06),-2.8-l,z+.3),.65,.1,m('bone')))
    # the frill: alternating rays round the neck
    fc=H+V(0,-3.0,-5.0);FN=nrm(V(0,.10,1));FR=frame(V(0,1,-.10),FN);pl=[]
    for i in range(24):a=np.radians(i*15+90);R_=(25.5 if i%2==0 else 19.0);pl.append((np.cos(a)*R_,np.sin(a)*R_*(1 if np.sin(a)>-.3 else .80)))
    P_.append(plate(fc,FR,pl,.8,lambda q,d:WH(d>-1.3,m('sun'),WH((np.floor(np.degrees(np.arctan2(q[...,1],q[...,0]))/15+.5).astype(int)%2==0),m('ember'),m('emcloth'))),lambda x,y:.006*(x*x+y*y)));P_[-1].nocast=True
    for i in range(12):a=np.radians(i*30+90);R_=24.0*(1 if np.sin(a)>-.3 else .80);e=fc+FR@V(np.cos(a)*R_,np.sin(a)*R_,.006*R_*R_+.9);P_.append(C(fc+FR@V(np.cos(a)*6,np.sin(a)*6,1.0),e,1.0,.35,m('sun')))
    for i in range(9):z=12-i*4.6;y=np.interp(z,[-26,-19,-9,2,12],[22,26.4,30.4,31.8,32.2]);P_.append(shard(V(0,y-1.6,z),V(0,1,-.55),7.2-abs(i-2.5)*.55,2.3,'ember',(1,0,0),.6))
    for k,z,s in((-1,12,4),(1,12,-2)):P_+=fore(k,7.6,z,19,3.0,'sun',s,'bone',1.25,3.0)
    for k,z,s in((-1,-13,3),(1,-13,-4)):P_+=hind(k,7.0,z,20,3.3,'sun',s,'bone',1.25,3.0)
    P_.append(body([(0,20,-22,6.4),(-3,14,-34,4.4),(-9,8,-44,3.0),(-18,5,-50,1.8),(-26,6.5,-51,.3)],'sun',1.4,16))
    P_=scale(P_,.94);fx=[];p0=(H+V(0,-4.5,12.5))*.94;tg=flat(cm(108,0,18))+V(0,1,0);d=nrm(tg-p0)
    fx+=[C(p0+d*2,tg,1.8,4.6,m('g_aeth')),C(p0+d*2+cm(0,.2,1.8),tg+cm(0,.2,3.4),1.0,2.6,m('g_blue2'))]+[gring(tg,10.5,.9,'g_aeth')]
    q=[tg+flat(cm(np.cos(a)*30-6,0,np.sin(a)*15)) for a in np.radians(np.linspace(35,140,14))];fx+=[C(q[i]*V(1,0,1)+V(0,.6,0),q[i+1]*V(1,0,1)+V(0,.6,0),.8,.8,m('g_aeth')) for i in range(0,13,2)] if 0 else []
    return P_,fx,dict(yaw=yaw,W=310,H=210,ox=-4,fox=-50,fW=500)
def oracle():
    yaw=36;cm=cam(yaw);P_=[]
    # a blindfolded seer floating cross-legged over a bowl of embers
    y=22
    P_.append(blob([E((0,y+1,2),(15.5,5.4,11.5),0),C(V(-11,y,8),V(5,y-1.5,12.5),5.0,4.0,0),C(V(11,y,8),V(-5,y-1.2,11.5),5.0,4.0,0)],3,'emcloth'))
    for i,(x,l,z) in enumerate(((-11,13,1),(-6.5,17,3),(-1.5,20,3.5),(4,18,3),(9,14,1))):P_.append(plate(V(x,y-1,z+3),frame(nrm(V(.06*x*-.3,1,-.05)),V(x*.03,.05,1)),[(-3.3,0),(3.3,0),(2.7,-l*.7),(0,-l),(-2.7,-l*.7)],.5,lambda q,d:WH(d>-.75,m('sun'),m('emclothD' )),lambda x,y:-.04*x*x+.3*np.sin(y*.3)))
    P_.append(blob([E((0,y+13,0),(7.0,9.5,5.4),0),E((0,y+5,0),(7.6,4.6,6.2),0)],3,'emcloth'));P_.append(K((0,y+7.6,0),(0,y+4.6,0),6.9,7.5,m('sun'),0,0,.84))
    P_.append(K((0,y+23.0,.4),(0,y+14.0,.2),3.8,10.2,lambda q:WH(q[...,1]<-3.3,m('sun'),WH(q[...,1]<-1.8,m('ember'),m('marble'))),9,.45,.82,.3,.75))
    H=V(0,y+30.0,1.4);P_+=[C((0,y+22,0),H,2.1,2.0,m('marbleD')),blob([E(H,(5.3,6.1,5.2),0),E(H+V(0,-3.9,2.0),(3.0,2.8,3.0),0)],2,'marble')]
    P_.append(P(H+V(0,.4,0),None,9,lambda q:np.maximum((np.linalg.norm(q/V(5.9,6.6,5.8),axis=-1)-1)*5.6,np.abs(q[...,1])-1.9),m('emcloth'),.7));P_.append(plate(H+V(0,.4,5.75),frame((0,1,0),(0,0,1)),[(-2.3,0),(0,1.35),(2.3,0),(0,-1.35)],.45,'g_em',lambda x,y:-.09*x*x))
    P_+=[C(H+V(-1.0,-4.6,4.7),H+V(1.0,-4.6,4.7),.28,.28,m('strap'))]
    # tall veil and a flame-shaped headpiece
    P_.append(blob([E(H+V(0,2.6,-1.6),(6.5,6.0,6.2),0),C(H+V(0,2,-3),H+V(0,-9,-5.0),5.6,6.4,0)],2,'marble') if 0 else cape(H+V(0,5.0,-4.4),H+V(0,-24,-10),4.8,9.5,'marble','sun',(0,.2,-1),0,6,3,.8,seed=61,tw=.9,curl=2.4));P_.append(blob([E(H+V(0,3.2,-1.2),(6.1,5.0,5.8),0)],1,'marble'))
    P_.append(torus(H+V(0,3.6,-.6),6.0,.95,'sun',(0,1,-.12)))
    for a,l in((-50,8),(-25,11),(0,15),(25,11),(50,8)):t=np.radians(a);P_.append(shard(H+V(np.sin(t)*4.4,4.0,np.cos(t)*4.2-.4),V(np.sin(t)*.55,1,.10),l,1.8,'sun' if a else 'ember',V(np.sin(t),0,np.cos(t)),.55))
    # bowl held between two open hands
    B0=V(0,y+13.5,0)+cm(3.5,0,16);P_+=[P(B0,None,9,lambda q:np.maximum((np.linalg.norm(q/V(8.4,6.6,8.4),axis=-1)-1)*6.6,q[...,1]),m('brass'),.7),torus(B0+V(0,.1,0),8.2,.95,'sun'),blob([E(B0+V(0,.4,0),(7.0,1.6,7.0),0)],1,'ember')]
    for x,z,h,r in((-3.4,.5,7.5,2.2),(.2,1.8,11.0,2.8),(3.6,.2,7.0,2.2)):P_+=flame(B0+cm(x,1.4,z),h,r,('ember',),cm(.5,0,0))
    for k in(-1,1):
        S=V(k*7.6,y+18.5,0);h=B0+cm(k*8.8,-3.0,1.6);A,el,u=arm(S,h,8.8,(k*.9,-.9,-.3),2.2,'emcloth');P_+=[A,K(el+u*.4,h-u*1.8,2.5,4.4,lambda q:WH(q[...,1]<-2.2,m('sun'),m('emcloth')),6,.4),E(h,(1.7,1.7,1.7),m('marble'))]+[C(h+cm(0,-.4+t*.9,.6),h+cm(-k*3.4,-.9+t*1.3,1.4),.6,.45,m('marble')) for t in(-1,0,1)]
    fx=[];c=flat(cm(66,0,20))
    for R0,mt in((9,'g_em2'),(20,'g_em'),(32,'g_em2')):fx.append(gring(c,R0,.9,mt))   # three rings that roll outward, one after another
    for i in range(9):a=np.pi+np.pi*(i+.5)/9 if i<9 else 0;o=cm(np.cos(a),0,np.sin(a));o=flat(o);h=10 if i%2 else 7;fx+=[K(c+o*32+V(0,h,0),c+o*32+V(0,.8,0),.12,1.7,m('g_em'))]
    return P_,fx,dict(yaw=yaw,W=210,H=250,ox=-2,fox=-50)
def treant():
    yaw=36;cm=cam(yaw);P_=[]
    # an old glowbark: light runs in the cracks of its trunk
    tr=blob([E((0,34,0),(14,16,12.0),0),E((0,50,0),(16.5,13.5,13),0),E((0,62,1.5),(13,11,11),0),E((0,22,0),(12,8,10.5),0)],5,'bark');P_.append(tr)
    for k in(-1,1):
        P_.append(blob([C(V(k*7,24,0),V(k*11.5,13,3.5*k+2),7.0,5.6,0),C(V(k*11.5,13,3.5*k+2),V(k*11.5,5,3*k),5.4,6.2,0)],2.5,'bark'))
        for a in(-75,-25,25,75):t=np.radians(a+k*10);o=V(np.sin(t),0,np.cos(t));f=V(k*11.5,3.4,3*k);P_+=tube([f+o*2,f+o*8-V(0,.8,0),f+o*13.5-V(0,2.7,0)],[3.4,2.3,.3],'bark',7)
    # glowing seams that follow the skin of the trunk
    near=lambda x,y,z=1.0:nrm(cm(x,y,z))
    def seam(P3,w):   # points given as (screen x, height)
        q=[];
        for x,yy in P3:
            z=np.linspace(40,-5,900);s=V(0,yy,0)+cm(x,0,0);pp=s+z[:,None]*cm(0,0,1);i=np.argmax(tr.d(pp)<0);q.append(pp[i])
        n=4*(len(q)-1);qq=bez(q,n);return [C(qq[i],qq[i+1],max(w*np.sin(np.pi*(i+.3)/(n+.6)),.12),max(w*np.sin(np.pi*(i+1.3)/(n+.6)),.12),m('aether')) for i in range(n)]
    P_+=seam([(-9,57),(-7,49),(-10.5,42),(-6.5,34),(-9,25)],1.5)+seam([(4,44),(1.5,37),(5,30),(2.5,21)],1.5)+seam([(-1.5,31),(-3.0,25),(-1.5,18)],1.1)+seam([(11,49),(9.0,43),(11,37)],1.1)
    # face in the wood
    F0=V(0,60,0);FZ=12.0
    for k in(-1,1):P_+=[E(V(k*5.0,61.0,FZ+.2),(2.9,2.3,1.8),m('black'),rot(k*22,0,k*12)),E(V(k*5.0,61.0,FZ+1.3),(1.6,1.4,1.2),m('g_aeth'),rot(k*22)),C(V(k*9.0,65.8,FZ-3.0),V(k*1.8,62.8,FZ+2.4),2.3,1.8,m('bark'))]
    P_+=[blob([C(V(0,61,FZ+1),V(0,55.5,FZ+2.6),1.8,2.3,0)],1,'bark'),blob([C(V(-4.6,50.5,FZ+.2),V(4.6,50.5,FZ+.2),1.6,1.6,0)],.5,'black')]
    for x in(-3,0,3):P_.append(C(V(x,52.4,FZ+1.3),V(x,50.2,FZ+1.7),.8,.3,m('bone')))
    for a,l in((-34,9),(-14,12),(10,11.5),(32,8)):t=np.radians(a);P_+=spike(V(np.sin(t)*7,48.5,FZ-1.5+np.cos(t)*1.6),V(np.sin(t)*.25,-1,.10),l,1.7,'leafD',(0,0,0),4)
    # crown of golden leaves on short branches
    g=np.random.RandomState(7)
    for (x,z,h),r in(((-13,-2,82),1),((-4,-4,88),1),((6,-3,87),1),((14,0,80),1)):
        b=V(x*.55,68,z*.5);e=V(x,h-6,z);P_+=tube([b,(b+e)/2+V(x*.08,0,0),e],[3.2,2.4,1.5],'bark',7)
    lv=[]
    for i in range(62):
        u=1-1.45*(i+.5)/62;t=i*2.39996;d=V(np.sqrt(max(1-u*u,0))*np.cos(t),u,np.sqrt(max(1-u*u,0))*np.sin(t));c=V(0,81,-1)+d*V(19.5,12.5,14.5);lv.append(leaf(c-d*3.5,nrm(d*V(1,.6,1)+V(0,-.32,0)),nrm(d+V(0,.7,0)),11.5,4.6,'sun' if i%3 else 'ember',None,.03,.5))
    P_.append(blob([E((0,81,-1),(18,11,13),0)],1,'brass'));P_+=lv
    # heavy arms, roots for fingers
    for k,p,pl in((-1,(-19,-23,10),(-.9,.1,-.3)),(1,(20,-20,7),(.9,.1,-.3))):
        S=V(k*14.5,58,0);h=S+cm(*p);A,el,u=arm(S,h,17.0,pl,5.8,'bark',5.4);P_+=[A,blob([E(h+u*1.5,(6.4,6.4,6.0),0)],1,'bark')]
        for t in(-1.05,-.35,.35,1.05):P_+=tube([h+u*4+cm(t*4.0,0,1.5),h+u*10+cm(t*6.4,0,3.6),h+u*15.5+cm(t*5.0,0,5.0)],[2.5,1.9,.2],'bark',6)
        for a,b_,mt in((-1.1,.55,'sun'),(-.55,.9,'ember'),(0,1.0,'sun'),(.55,.9,'ember'),(1.1,.55,'sun')):d=nrm(V(k*.8,b_*.75,a));P_.append(leaf(S+V(k*2.0,2.6,0)+d*2.2,d,nrm(V(-k*.5,1,.15)),10.5,3.9,mt,None,.02,.5))
    fx=[];c=flat(cm(82,0,22))
    for i in range(11):t=np.radians(i*360/11+10);p=c+V(np.cos(t)*18.5,-1,np.sin(t)*18.5);d=V(-np.cos(t),0,-np.sin(t));h=(19,24,21)[i%3];fx+=tube([p,p-d*2.4+V(0,h*.45,0),p+d*1.5+V(0,h*.82,0),p+d*8+V(0,h,0)],[2.6,2.0,1.3,.2],'bark',10)+[C(p-d*3.2+V(0,h*.28,0)+cm(0,0,1.2),p-d*2.4+V(0,h*.56,0)+cm(0,0,1.2),.8,.5,m('aether'))]
    fx.append(gring(c,25,.95,'g_aeth'))
    return P_,fx,dict(yaw=yaw,W=290,H=300,ox=0,fox=-60,fH=360)
def fwing(S,X,Y,span,mats,k,n=11,s=1.):   # feathered wing: arm, small feathers on top, long ones below
    N=nrm(np.cross(X,Y));N=N*(1 if N[2]>0 else -1);o=[];w=lambda x,y,z=0:S+(X*x+Y*y)*s+N*z
    arm_=[(0,0),(10,9),(22,19),(33,22)];q=[np.array(p) for p in(bez([V(a,b,0) for a,b in arm_],24))]
    for row,(l0,l1,wd,mt,z,a0,a1) in enumerate(((22,span,3.8,mats[0],-.8,-100,18),(14,span*.55,3.3,mats[1],.0,-104,8),(8,span*.27,2.8,mats[2],.8,-108,0))):
        for i in range(n):
            t=i/(n-1);p=q[int(round(t*24))];a=np.radians(a0+(a1-a0)*t**1.35);l=l0+(l1-l0)*t**1.1*(1-.10*max(t-.85,0)/.15);d=X*np.cos(a)+Y*np.sin(a)
            o.append(plate(w(p[0],p[1],z+.05*i),frame(d,N),leaf_poly(l*s,wd*s,8),.42,(lambda mt,l:lambda q_,e:WH(q_[...,1]>l*s*.80,m(mt[1]),m(mt[0])) if isinstance(mt,tuple) else m(mt))(mt,l) if isinstance(mt,tuple) else mt,lambda x,y:-.02*x*x))
    o+=[C(w(q[i][0],q[i][1],1.0),w(q[i+2][0],q[i+2][1],1.0),(3.0-.075*i)*s,(3.0-.075*(i+2))*s,m(mats[3])) for i in range(0,23,2)];return o
def phoenix():
    yaw=38;cm=cam(yaw);P_=[];y=66
    P_.append(body([(0,y+9,5,6.2),(0,y+1,2.5,8.6),(0,y-8,-3,7.6),(0,y-15,-8,4.2)],'ember',2,12))
    P_.append(body([(0,y+7,7.4,4.6),(0,y-1,6.8,6.0),(0,y-8,1.5,5.0)],'sun',1.5,8))
    H=V(0,y+20.5,11);P_+=[body([(0,y+8,5,5.8),(0,y+15,7.6,4.6),(0,y+20,10,4.6)],'ember',1.5,6),blob([E(H,(5.4,5.3,5.6),0)],1,'ember'),blob([E(H+V(0,-.8,2.2),(4.5,3.9,4.2),0)],1,'sun')]
    P_+=tube([H+V(0,.2,5.0),H+V(0,-.4,9.4),H+V(0,-3.6,12.2)],[2.5,1.7,.15],'brass',8)+[blob([C(H+V(0,-2.2,4.6),H+V(0,-2.9,8.0),1.5,.6,0)],.5,'brass')]
    for k in(-1,1):P_+=[E(H+V(k*3.8,.6,3.6),(1.5,1.5,1.4),m('black')),E(H+V(k*4.1,1.0,4.5),(.65,.7,.6),m('g_em2')),C(H+V(k*4.5,2.7,2.2),H+V(k*2.0,1.6,6.0),.9,.65,m('emcloth'))]
    for i,(a,l) in enumerate(((8,17),(-14,15),(-36,12.5),(26,13))):t=np.radians(a);P_+=tube([H+V(0,4.0,-1.0),H+V(0,4+l*.55*np.cos(t),-1-l*.45+l*.35*np.sin(t)),H+V(0,4+l*np.cos(t)*.95,-3-l*.60+l*.7*np.sin(t))],[1.5,1.4,.15],'sun' if i%2 else 'ember',7)
    for k in(-1,1):
        X=nrm(cm(k*.96,.14,-.24 if k<0 else -.20));Y=nrm(V(0,1,0)-X*X[1]);P_+=fwing(V(k*5.2,y+6,1.0),X,Y,39,(('emcloth','ember'),('ember','sun'),'sun','ember'),k)
        hip=V(k*3.6,y-11,-2);an=V(k*4.4,y-22,2.5);P_+=[blob([C(hip,V(k*4.4,y-15.5,2.5),3.6,2.2,0)],1,'sun'),C(V(k*4.4,y-15.5,2.5),an,1.1,.95,m('brass'))]+claw(an,V(k*.15,-.55,.85),V(0,.8,.5),6.0,.85,'hoof',.7,3,'brass')
    # long streaming tail
    for i,(x,l,mt,w) in enumerate(((-16,46,'emcloth',3.4),(-9,54,'ember',3.8),(-2,58,'sun',3.8),(5,52,'ember',3.6),(12,42,'emcloth',3.2))):
        b=V(0,y-14,-7);e=b+cm(x-14,-l*.80,-6);md=(b+e)/2+cm(-7,-2,-2);q=bez([b,md,e],14);r=np.interp(np.arange(15),[0,4,11,14],[1.6,2.2,1.9,.3]);P_+=[C(q[j],q[j+1],r[j],r[j+1],m(mt)) for j in range(14)];d=nrm(q[14]-q[12]);P_.append(plate(q[12],frame(d,cm(0,0,1)),leaf_poly(13,w+1.0),.7,(lambda mt:lambda q_,e_:WH(np.hypot(q_[...,0],q_[...,1]-5.0)<1.7,m('g_em2'),m(mt)))(mt)))
    fx=[];c=flat(cm(112,0,16));fx+=[gring(c,17,1.0,'g_em'),gring(c,10,.8,'g_em')]
    q=bez([V(0,y+36,0)+cm(50,0,8),V(0,y+44,0)+cm(82,0,8),V(0,y+22,0)+cm(108,0,10),c+V(0,14,0)],26);fx+=[C(q[i],q[i]+(q[i+1]-q[i])*1.8,.5+i*.05,.55+i*.05,m('g_em')) for i in range(6,24,3)];d=nrm(q[26]-q[23]);fx.append(plate(q[24],frame(d,cm(0,0,1)),[(-6.0,0),(6.0,0),(0,11.5)],.6,'g_em'))
    for i in range(10):a=2*np.pi*i/10;o=V(np.cos(a),0,np.sin(a));fx.append(K(c+o*17+V(0,(9,6)[i%2],0),c+o*17+V(0,.2,0),.12,1.8,lambda q:WH(q[...,1]>.6,m('g_em'),m('g_em2'))))
    return P_,fx,dict(yaw=yaw,W=340,H=400,ox=0,fox=-80,fW=640,fH=420)
B_={'aether-sentinel':sentinel,'sunscale-drake':drake,'ember-oracle':oracle,'glowbark-titan':treant,'dawn-phoenix':phoenix}
