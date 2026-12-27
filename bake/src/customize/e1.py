# The Briarwood: enemies for levels 1 to 10
from mob import *
def boar():
    yaw=50;cm=cam(yaw);P_=[];a=P_.extend
    b=blob([E((0,24,9),(10.6,12.4,11.5),0),E((0,30,7),(7.6,9.5,10),0),E((0,21.5,-7),(9.4,10,12),0),E((0,22,-17),(8.4,9.6,8),0),E((0,24,19),(8.2,9.4,8),0)],4,'fur');P_.append(b)
    H=V(0,21,28);P_.append(blob([E(H,(7.4,8.2,8),0),C((0,18.5,32),(0,16.2,41),5.2,3.8,0),E((0,14.8,33),(4.6,3.8,7),0)],2.2,'fur'))
    P_.append(E((0,16.4,44),(4.2,3.6,1.5),m('snout')));a([E((k*1.6,16.8,45.3),(.85,1.15,.5),m('black')) for k in(-1,1)])
    for k in(-1,1):
        P_+=[E((k*4.9,23.2,33.6),(1.7,1.6,1.5),m('g_sap')),E((k*5.5,23.0,34.6),(.7,1.1,.7),m('black')),C((k*6.2,26.0,32.4),(k*2.8,24.3,35.9),1.0,.8,m('furD'))]
        P_.append(plate(V(k*5.8,26.5,25),frame(nrm(V(k*.6,.9,-.3)),V(k*.25,.1,1)),leaf_poly(8.5,3.2),.7,'furD',lambda x,y:-.09*x*x))
        a(tube([(k*4.2,14.2,37.5),(k*7.8,13.0,40),(k*9.0,17.5,41.5),(k*8.2,22.0,40.5)],[1.6,1.5,1.0,.15],'bone',14))
    # a stiff mohawk of bristles from head to tail
    for i in range(13):
        z=25-i*3.7;y=np.interp(z,[-24,-17,-7,7,19,25],[27,30.4,31,38.6,33.2,29.4]);l=10.5-abs(i-4.5)*.55
        for k in(-1,1):P_+=spike(V(k*1.4,y-1.4,z),V(k*.20,1,-.55-.02*i),l*(1 if (i+k)%2 else .82),1.75,'furD',(0,0,-1.6),4)
    # one loop of briar caught round its middle
    lp=hug(b,(0,23,-6),(-1,0,-.22),(0,1,.18),range(-100,101,20),.7);a(vine(lp,(1.25,1.25,1.25),'leafD','bone',4,3,2.6,30))
    for i,d in((3,(-1,-.6,.7)),(5,(-1,.1,-.8)),(7,(-1,.8,.6))):P_.append(leaf(lp[i]+V(-1.1,0,0),d,(-1,.3,.2),6.2,2.2,'leaf'))
    a(leg((6.6,20,15),(7.6,11.5,19),(7.2,3.6,17.5),3.0,'fur','black',1,1));a(leg((-6.6,20,15),(-7.4,12.0,22),(-7.2,4.0,24),3.0,'fur','black',1,1))
    a(leg((6.4,19,-16),(7.6,11,-14),(7.0,3.6,-18),3.1,'fur','black',1,1));a(leg((-6.4,19,-16),(-7.2,11,-10),(-7.0,3.6,-12),3.1,'fur','black',1,1))
    a(tube([(0,26,-24),(0,28,-28.5),(1.5,24.5,-32)],[1.2,.95,.8],'fur'));tufts(P_,[(V(1.5,24.8,-32),V(.2,-1,-.3))],'furD',5,1.6)
    P_=scale(P_,.72);c=V(0,20,31)
    fx=swoosh(c+cm(2,0,0),cm,17,-58,62,2.3,'g_sap',.8)+swoosh(c+cm(3,0,0),cm,23,-40,46,1.4,'g_sap2',.8)
    return P_,fx,dict(yaw=yaw,W=230,H=150,ox=-10,fox=-40)
def slinger():
    yaw=36;cm=cam(yaw);P_=[]
    # a walking seed: root legs, bulb body, a hood of two leaves
    for k in(-1,1):
        an=V(k*4.6,1.2,2.5*k+1);P_+=tube([V(k*2.6,12,0),V(k*5.2,7.4,2.6*k+1.5),an],[2.4,1.9,1.7],'bark',8)
        for t in(-.7,0,.7):P_+=spike(an,V(np.sin(t)+k*.15,-.05,np.cos(t)),5.2,1.35,'bark',(0,-.6,0),3)
    P_.append(body([(0,24,0,3.6),(0,20,0,6.4),(0,14,0,7.2),(0,8.6,0,4.2)],'plantskin',2,8))
    for i in range(8):t=2*np.pi*(i+.5)/8;o=V(np.sin(t),0,np.cos(t));P_.append(leaf(V(0,18.4,0)+o*5.6,o*.62+V(0,-1,0),o+V(0,.6,0),9.5,3.2,'leaf' if i%2 else 'leafD','sap' if i%2 else None))
    H=V(0,32.5,.8);P_.append(blob([E(H,(9.0,8.4,8.6),0),E(H+V(0,-3.4,2.0),(6.8,5.0,6.4),0)],2,'plantskin'))
    for k in(-1,1):
        P_+=[E(H+V(k*3.9,-1.2,7.3),(2.15,2.7,1.3),m('black'),rot(k*24)),E(H+V(k*3.6,-.4,8.35),(.9,1.05,.55),m('g_sap'),rot(k*22)),C(H+V(k*6.3,2.6,6.0),H+V(k*2.3,1.6,8.2),.75,.55,m('leafD'))]
    P_+=[C(H+V(-1.5,-6.2,8.35),H+V(1.7,-5.8,8.35),.5,.45,m('leafD'))]
    P_.append(blob([E(H+V(0,3.0,-1.6),(9.9,7.6,9.4),0)],1,lambda p:WH(np.abs(p[...,0])<.55,m('sap'),m('leaf'))))
    for k in(-1,1):P_.append(leaf(H+V(k*4.6,7.0,-2.4),V(k*.42,1,-.42),V(-k*.25,.35,1),15.5,5.0,'leaf','sap',.02,.5))
    # near hand: a vine sling with one big thorn in it
    S=V(-5.8,21.5,0);h=S+cm(-9.5,8.5,5);P_+=[*[arm(S,h,7.4,(-.7,-.8,-.2),1.55,'plantskin')[0]],E(h,(1.9,1.9,1.9),m('plantskin'))]
    e=h+cm(-9.5,17.0,3);P_+=tube([h,h+cm(-4.6,8,1.0),e+cm(-2.4,1.5,0)],[.62,.62,.62],'bark',12)+tube([h,h+cm(.2,9,1.0),e+cm(3.0,1.0,0)],[.62,.62,.62],'bark',12)
    P_+=tube([e+cm(-2.4,1.5,0),e+cm(-.3,-1.6,1.2),e+cm(3.0,1.0,0)],[1.0,1.7,1.0],'strap',8)
    td=nrm(cm(.75,.75,0));P_+=[*spike(e-td*5+cm(.4,1.8,.8),td,17,2.9,'bone',cm(1.2,-1.0,0),7)]
    # far hand: a leaf pouch of spare thorns
    S=V(5.8,21.0,0);h=S+cm(8.6,-4.5,3);P_+=[arm(S,h,6.2,(.7,-.6,-.3),1.5,'plantskin')[0],E(h,(1.8,1.8,1.8),m('plantskin'))]
    b=h+cm(1.2,-5.5,1.0);P_+=[K(b+V(0,4.0,0),b-V(0,4.4,0),2.7,4.2,m('leafD'),7,.4),E(b-V(0,4.4,0),(4.3,2.4,4.3),m('leafD')),torus(b+V(0,3.4,0),2.8,.55,'bark')]
    for d in(cm(-.45,1,.2),cm(.1,1,.4),cm(.55,1,0)):P_+=spike(b+V(0,3.2,0),d,6.2,1.1,'bone',(0,0,0),3)
    d=nrm(cm(1,-.10,.12));fx=[];p=e+cm(80,-22,6);fx+=spike(p-d*9,d,20,3.3,'bone',cm(0,1.2,0),7)+[dash(p-d*11+cm(0,y,0),d,l,.75,'g_sap') for y,l in((0,17),(3.6,11),(-3.6,11))]
    return P_,fx,dict(yaw=yaw,W=170,H=190,ox=8,fox=-60)
def wisp():
    yaw=20;cm=cam(yaw);P_=[];y0=19
    # a stub of candle in an acorn cup, floating on its own light
    P_.append(body([(-9,2.5,-6,.3),(-6.5,4.0,-3.5,1.6),(-2,8.5,-.6,3.2),(0,14,0,5.0),(0,y0+1,0,6.6)],'sap',1.6,14))
    P_.append(blob([E((0,y0+2,0),(9.6,6.8,9.6),0)],1,lambda p:WH((np.floor(p[...,1]/2.1)+np.floor(np.degrees(np.arctan2(p[...,0],p[...,2]))/20+(np.floor(p[...,1]/2.1)%2)*.5))%2==0,m('bark'),m('barkD'))))
    P_.append(torus((0,y0+5.4,0),8.9,1.35,'bark'))
    wax=[C((0,y0+4,0),(0,y0+24,0),7.0,6.5,0)]
    for an,l,r in((-74,12,1.9),(-46,6,1.7),(0,4.5,1.7),(47,7,1.8),(84,13,1.9),(150,10,1.8),(215,12,1.8)):
        t=np.radians(an);o=V(np.sin(t),0,np.cos(t));wax+=[C(o*6.4+V(0,y0+24.5,0),o*6.9+V(0,y0+24.5-l,0),r*.85,r,0)]
    P_.append(blob(wax,1.6,'bone'));P_.append(blob([E((0,y0+29.6,0),(5.6,2.4,5.6),0)],1,'g_sap2'))
    P_.append(torus((0,y0+29.8,0),5.6,1.5,'bone'))
    H=V(0,y0+15.5,0)
    for k in(-1,1):   # drowsy face in the wax
        R=rot(k*24);c=H+V(np.sin(np.radians(24))*k*7.0,1.0,np.cos(np.radians(24))*7.0);P_+=[E(c,(1.45,2.1,.9),m('black'),R),E(c+R@V(-k*.2,.5,.75),(.55,.65,.4),m('g_sap'),R),C(c+R@V(k*1.7,2.4,.2),c+R@V(-k*1.4,2.9,.3),.42,.42,m('strap'))]
    P_.append(E(H+V(0,-3.2,7.0),(1.0,1.3,.7),m('black')))
    P_.append(C((0,y0+29,0),(.3,y0+33.5,0),.6,.5,m('black')))
    P_+=flame(V(0,y0+36.0,0),17,5.2,('sap',),cm(-1.5,0,0));P_.append(body([(0,y0+36.5,0,2.3),(0,y0+41,0,2.1),(0,y0+46,0,.3)],'g_sap2',.6,6)) if 0 else None
    for k in(-1,1):   # twig arms cupped round the light
        S=V(k*7.6,y0+11,0);h=S+cm(k*7.5,5.5,4.5);P_+=tube([S,S+cm(k*5.4,-1.8,2.4),h],[1.05,.9,.8],'bark',8)
        for t in(-.6,.1,.8):P_+=spike(h,cm(-k*(.2+.3*t),1,.15)+cm(k*np.sin(t),0,0),4.2,.6,'bark',(0,0,0),3)
    c=V(0,y0+44,0);fx=burst(c,cm,14,12.5,21,.85,'g_sap',.0,0,lambda t:t<205 or t>335)
    d=nrm(cm(1,-.30,.1));p=c+cm(47,-16,4);fx+=[E(p,(4.4,4.4,4.4),m('sap'))]+[dash(p-d*5+cm(0,y,0),d,l,.8,'g_sap') for y,l in((2.4,10),(0,16),(-2.4,10))]+[spark(p+cm(9,5,2),cm,3.4,'g_sap2'),spark(p+cm(5,-8,2),cm,2.4,'g_sap2')]
    return P_,fx,dict(yaw=yaw,W=150,H=240,ox=2,fox=-60)
def ram():
    yaw=50;cm=cam(yaw);P_=[];a=P_.extend;g=np.random.RandomState(5)
    base=[E((0,33,8),(10.5,11.5,11),0),E((0,32,-8),(11,11.5,12),0)];pf=[]
    for i in range(64):   # wool in round curls
        u=1-2*(i+.5)/64;t=i*2.39996;d=V(np.sqrt(1-u*u)*np.cos(t),u*.95,np.sqrt(1-u*u)*np.sin(t));p=V(0,32.5,0)+d*V(11.2,11.6,20.5)
        if p[1]>23.5:pf.append(E(p,3.9+.5*(i%3),0))
    P_.append(blob(base+pf,1.0,lambda p:WH((p[...,1]>41.4+1.2*np.sin(p[...,2]*.9)+1.0*np.sin(p[...,0]*1.3)),m('moss'),m('linen'))))
    H=V(0,44,24);P_+=[body([(0,36,14,6.6),(0,41,19,5.6),(0,44,23,5.4)],'furD',1.5,6),blob([E(H,(5.8,6.0,6),0),C(H+V(0,-1,2),H+V(0,-6.5,10.5),4.7,3.1,0)],1.8,'furD'),E(H+V(0,-6.0,12.6),(2.5,1.9,1.3),m('snout'))]
    P_.append(blob([E(H+V(x,y,z),r,0) for x,y,z,r in((0,6,0,3.6),(-3,5.4,-1,3.2),(3,5.4,-1,3.2),(0,5.2,3.6,2.8),(0,5,-4,3.6))],.8,'linen'))
    for k in(-1,1):
        P_+=[E(H+V(k*4.5,-.4,4.8),(1.35,1.5,1.5),m('g_sap')),E(H+V(k*5.1,-.5,5.5),(.6,1.1,.7),m('black')),C(H+V(k*5.6,2.3,3.6),H+V(k*2.8,1.0,7.0),.95,.75,m('furD')),E(H+V(k*1.1,-6.0,13.7),(.5,.7,.4),m('black'))]
        T=np.linspace(0,2.55*np.pi,34);q=[H+V(k*(5.4+3.6*(i/33)**.8+4.2*(i/33)**3),5.0+np.sin(np.pi*.62+t)*0,0)+V(0,np.sin(np.pi*.50+t)*(9.4-5.2*i/33)-9.4+4.4,-3.4-np.sin(t)*(9.0-5.0*i/33)) for i,t in enumerate(T)]
        r=np.interp(np.arange(34),[0,8,24,33],[3.6,3.5,2.0,.3]);P_.append(blob([C(q[i],q[i+1],r[i],r[i+1],0) for i in range(33)],.6,'sun'))
        for i in range(2,27,3):P_.append(torus(q[i],r[i]+.05,.42,'brass',q[i+1]-q[i-1]))
        P_.append(leaf(H+V(k*4.8,1.0,-1.5),V(k*.7,-.75,-.2),V(k*.5,.4,.8),6.5,2.2,'furD',None,.05,.55))
    for k,z,s in((-1,12,4),(1,12,-1),(-1,-12,3),(1,-12,-3)):P_+=leg((k*6,26,z),(k*6.8,15,z+(1.5 if z>0 else 3.5)+s*.5),(k*6.6,4.2,z+s),2.3,'furD','hoof',1.05,1)
    P_.append(blob([E((0,34,-21),(3.2,3.8,3.2),0),E((0,31,-22.5),(2.4,3.0,2.4),0)],1,'linen'))
    P_+=[leaf(V(-8.5,41.6,z),(-.8,.2,dz),(-.5,1,0),6.0,2.2,'leaf') for z,dz in((4,.5),(-6,-.5))]
    P_=scale(P_,.86);fx=[]
    for i,(y,l) in enumerate(((36,20),(27,28),(18,22),(9,14))):fx.append(dash(V(0,y,0)+cm(-33-3*(i%2),0,4),cm(1,0,0),l,1.15,'g_sap'))
    for x,z,r in((-34,2,5.2),(-44,6,4.0),(-52,0,2.8)):fx.append(puff(flat(cm(x,0,z))+V(0,r*.6,0),r,int(-x),'sand',5,.7))
    for s in(-7,7):p=flat(cm(36,0,4+s*1.4))+V(0,.6,0);fx+=[C(p+flat(cm(i*13,0,0)),p+flat(cm(i*13+7.5,0,0)),.8,.8,m('g_sap')) for i in range(3)]
    return P_,fx,dict(yaw=yaw,W=230,H=200,ox=-10,fox=30)
def toad():
    yaw=40;cm=cam(yaw);P_=[];a=P_.extend
    b=blob([E((0,19,-4),(20,16,20),0),E((0,16,7),(18.5,12.5,15),0),E((0,27,9),(13.5,9.5,11),0)],6,'leaf');P_.append(b)
    P_.append(shell(b,1.5,lambda p:(24.5+2.0*np.sin(p[...,2]*.5+p[...,0]*.2)+1.3*np.sin(p[...,0]*.75)+np.maximum(p[...,2]-5,0)*1.25-p[...,1])*.6,'moss'))
    P_.append(blob([E((0,13.2,14.5),(15.5,8.8,9.8),0)],1,'sap'))   # glowing throat
    lips=[V(np.sin(t)*17.4,21.2-2.4*np.cos(t)**2+1.6*abs(np.sin(t))**4,6.4+np.cos(t)*16.2) for t in np.linspace(-1.35,1.35,23)];P_+=[C(lips[i],lips[i+1],1.35,1.35,m('leafD')) for i in range(22)]
    for k in(-1,1):
        e=V(k*9.6,34.5,10.5);P_+=[E(e,(5.6,5.6,5.6),m('leaf')),E(e+V(k*.9,.4,2.0),(4.6,4.4,4.4),m('sun')),E(e+V(k*1.6,.3,5.7),(2.7,1.15,1.0),m('black'),rot(k*16)),C(e+V(k*5.2,3.2,2.6),e+V(-k*3.4,3.6,4.8),1.5,1.3,m('leafD')),E((k*2.2,26.3,19.2),(.7,.6,.6),m('black'))]
        # folded back legs, planted front legs
        P_+=[blob([C(V(k*17,14,-10),V(k*23,16,2),7.6,5.6,0),C(V(k*23,15,2),V(k*21.5,4,-7),5.0,3.4,0)],2,'leaf')]+[C(V(k*21.5,3,-7),V(k*(23.5+3*t),1.4,4.5-1.3*abs(t)),2.2,1.5,m('leaf')) for t in(-1,0,1)]
        P_+=[blob([C(V(k*14,14,11),V(k*18.5,8.5,15),4.4,3.2,0),C(V(k*18.5,8.5,15),V(k*16.8,2.4,18.5),3.0,2.4,0)],1.4,'leaf')]+[C(V(k*16.8,2.2,18.5),V(k*(16.8+3.4*t),1.2,24.2-abs(t)*1.2),1.7,1.25,m('leaf')) for t in(-1,0,1)]
    # a little garden on its back
    for x,y,z,s,c in((-8.5,35.0,-6,1.0,'rose'),(-1.5,38.5,-7,1.35,'rose'),(-12.5,29.5,-13.5,.8,'rose')):
        t=V(x,y,z);n=nrm(V(x*.04,1,-.12));P_+=[C(t-n*3,t+n*5.2*s,1.7*s,1.3*s,m('bone')),blob([E(t+n*5.8*s,(5.0*s,3.4*s,5.0*s),0,frame(n,(0,0,1)))],1,'rose'),K(t+n*5.4*s,t+n*4.2*s,4.6*s,4.0*s,m('bone'))]
        P_+=[E(t+n*(5.8*s)+V(dx*s,dy*s,dz*s),(1.05*s,.95*s,1.05*s),m('bone')) for dx,dy,dz in((-2.6,2.0,2.0),(.6,2.9,1.6),(-3.6,.9,-1.2),(1.9,1.5,3.6))]
    for p,d in(((7,36,-7),(.5,1,.1)),((7,36,-7),(-.5,1,.3)),((-15.5,28,-3),(-.6,1,.3)),((-15.5,28,-3),(-.8,.4,-.6)),((3,37.2,0),(.5,1,.6))):P_.append(leaf(V(*p),d,cm(0,.3,1),8.0,2.7,'leaf','sap'))
    P_=scale(P_,.90);fx=[];c=V(0,29,0)+cm(56,0,10)
    for c_,r in((c,13.5),(c+cm(19,14,0),5.4),(c+cm(-15,17,2),3.6)):
        fx+=[torus(c_,r,r*.075+.25,'g_sap',cm(0,0,1))]+swoosh(c_,cm,r*.72,105,165,r*.07+.2,'g_sap2',1,1,10)+[E(c_+cm(r*.42,-r*.46,1),(r*.10+.2,)*3,m('g_sap2'))]
    q=[c+cm(-31+i*6.0,-4+i*.7,0) for i in range(3)];fx+=[E(p,(1.2+.5*i,)*3,m('g_sap')) for i,p in enumerate(q)]
    return P_,fx,dict(yaw=yaw,W=230,H=180,ox=0,fox=-50)
B_={'briar-boar':boar,'thorn-slinger':slinger,'candle-wisp':wisp,'goldhorn-ram':ram,'mossback-toad':toad}
