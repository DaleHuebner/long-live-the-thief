# the three bags, closed and open
from ui3d import *
def buckle(x,y,z,mt='gold',s=1.):return [B((x,y,z),(1.5*s,1.3*s,.5),.3,m(mt)),B((x,y,z+.25),(.85*s,.65*s,.5),.15,m('strap'))]
def backpack(op):
    st=lambda q:WH((np.minimum(11.2-np.abs(q[...,0]),11.4-np.abs(q[...,1]))<1.9)&(np.minimum(11.2-np.abs(q[...,0]),11.4-np.abs(q[...,1]))>1.35)&(((q[...,0]+q[...,1])/1.5)%1<.55),m('straw'),m('hide'))
    o=[B((0,0,0),(12.4,12.6,7.0),3.2,st)]
    for k in(-1,1):   # iron corners, side pouches
        o+=[B((k*9.4,-9.6,3.6),(3.9,3.9,4.2),1.6,m('steelD')),E((k*9.6,-8.4,7.9),(.8,.8,.5),m('steel')),E((k*7.0,-10.8,7.9),(.8,.8,.5),m('steel'))]
        o+=[B((k*14.2,-2.2,.6),(3.4,6.0,4.6),1.8,m('hideD')),B((k*14.6,2.8,.9),(3.6,2.2,5.0),1.1,m('hide'))]+buckle(k*15.0,.4,5.9,'gold',.7)
    o+=[B((0,-5.6,6.6),(6.6,5.0,3.0),1.6,m('hideD')),B((0,-2.2,7.4),(7.0,2.3,3.0),1.2,m('hide'))]+buckle(0,-4.4,10.2)
    o+=[C((-13.5,17.4,-1.5),(13.5,17.4,-1.5),4.6,4.6,m('red'))]+[torus((k*13.9,17.4,-1.5),r,.55,'redD' if i%2 else 'page',(1,0,0)) for k in(-1,1) for i,r in enumerate((3.4,2.1,.9))]+[torus((x,17.4,-1.5),4.75,.75,'strap',(1,0,0)) for x in(-7.5,7.5)]
    if not op:
        o+=[B((0,7.8,1.2),(12.9,6.2,7.4),3.2,m('hideD')),B((0,2.6,8.0),(12.0,1.0,1.0),.6,m('strap'))]
        for x in(-7.0,7.0):o+=[C((x,12.8,5.2),(x,8.6,8.6),1.35,1.35,m('strap')),C((x,8.6,8.6),(x,-1.8,8.8),1.35,1.35,m('strap'))]+buckle(x,1.0,10.1)
        o+=[pl((0,7.8,8.9),Z,(0,1,0),[(0,-4.6),(3.6,-1.4),(3.6,3.4),(-3.6,3.4),(-3.6,-1.4)],.6,lambda q,d:WH(d>-.8,m('gold'),m('red')))]+[plate((0,8.0,9.7),I3,star_poly(4,2.4,.8),.35,'gold')]
    else:
        o+=[B((0,12.4,-1.0),(11.0,1.2,5.6),1.0,m('inside')),B((0,21.6,-6.4),(12.6,8.6,1.8),1.6,m('hideD'),rot(0,-14,0)),B((0,21.4,-4.7),(11.0,7.2,.6),.5,m('hide'),rot(0,-14,0))]
        for x in(-7,7):o+=[C((x,14.2,-3.4),(x,28.0,-5.6),1.3,1.3,m('strap'))]
        o=[p for p in o if not(callable(p.mat)==False and p.mat in(m('red'),m('redD'),m('page')) and p.c[1]>15)]
        o=[p for p in o if not(p.c[1]==17.4)]
        o+=[C((-6.2,10,1.5),(-9.4,22.4,2.2),1.05,1.05,m('strap')),B((-9.0,19.4,2.1),(4.2,.95,1.1),.4,m('gold'),rot(0,0,14)),E((-9.8,23.8,2.2),1.7,m('gold'))]
        o+=[B((3.2,14.6,1.0),(5.6,1.9,2.6),.8,m('copper'),rot(18,0,-14)),B((5.6,17.4,.2),(5.4,1.9,2.6),.8,m('dam'),rot(-14,0,10)),B((-1.4,17.4,-1.6),(4.6,1.8,2.4),.8,m('tung'),rot(30,0,6))]
        o+=[C((0,14.6,3.6),(-3.6,14.2,4.4),1.7,1.7,m('leafD'))]
    p=V(17.6,-8.8,2.4);o+=[torus(p,4.4,.7,'steelD',Z),P(p,frame((0,0,1),(0,1,0)),5.6,lambda q:np.maximum(np.hypot(q[...,0],q[...,2])-4.4,np.abs(q[...,1])-.6)*.8,m('steel'),.8),C(p+V(0,4.2,0),p+V(.4,10.2,0),.8,.8,m('steelD'))]   # the frying pan every adventurer needs
    return flat_(o)
def quiver(op):
    d=nrm(V(.30,1,0));R=frame(d,Z);X=R[:,0];o=[];top,bot=d*11.0,-d*17.0;L_=28.0
    lf=lambda q:WH((np.abs(q[...,1]+.3*0)<0),0,WH((np.abs(((np.arctan2(q[...,2],q[...,0])*8/np.pi+q[...,1]/3.6)%1)-.5)<.10)|(np.abs(((np.arctan2(q[...,2],q[...,0])*8/np.pi-q[...,1]/3.6)%1)-.5)<.10),m('straw'),m('hide')))
    o+=[K(top,bot,7.4,5.4,lf),E(bot,(5.4,2.8,5.4),m('hideD'),R)]
    for t,h in((1.0,2.2),(.60,1.2),(.12,2.0)):c=bot+d*L_*t;r=5.4+2.0*t+.7;o+=[K(c+d*h*.6,c-d*h*.6,r,r,m('greenD')),torus(c+d*h*.6,r,.45,'gold',d),torus(c-d*h*.6,r,.45,'gold',d)]
    o+=[K(top+d*1.35,top+d*1.25,7.2,7.2,m('inside'))]
    F_=[(-4.6,1.2,'red','page',10.5,-.30),(-1.7,3.2,'leaf','moss',13.0,-.12),(1.8,2.4,'red','page',14.6,.03),(4.7,.8,'must','page',11.5,.22),(0,-2.6,'leaf','moss',16.0,-.02),(3.0,-2.4,'page','red',16.6,.14),(-3.2,-2.2,'must','page',15.0,-.18)]
    for x,z,c1,c2,l,sp in F_:
        l*=1.12 if op else .86;dd=nrm(d+X*sp*(1.9 if op else .75));b=top+X*x+V(0,0,z);e=b+dd*l;o.append(C(b-dd*3,e,.62,.62,m('wood')))
        for n_ in(Z,X):
            FR=frame(dd,n_);o.append(plate(e-dd*3.6,FR,[(-.3,-3.6),(-2.4,-2.6),(-2.6,.4),(-2.2,1.2),(-2.6,2.2),(-2.0,4.2),(-.3,4.6),(.3,4.6),(2.0,4.2),(2.6,2.2),(2.2,1.2),(2.6,.4),(2.4,-2.6),(.3,-3.6)],.26,lambda q,dd_,c1=c1,c2=c2:WH(np.abs(((q[...,1]*.8-np.abs(q[...,0])*.8)/2.2)%1-.5)<.16,m(c2),m(c1))))
        o.append(E(e+dd*.4,.8,m('gold')))
    s0,s1=bot+d*L_*.97-X*7.4+Z*1.,bot+d*1.5-X*3.8;q=bez([s0,s0-X*4.2-d*6.,(s0+s1)/2-X*6.4-d*4,s1-X*5.2-d*4.2,s1-X*1.2-d*4.4,s1],30);o+=[B((q[i]+q[i+1])/2,(1.0,np.linalg.norm(q[i+1]-q[i])/2+.35,.55),.3,m('strap'),frame(q[i+1]-q[i],Z)) for i in range(30)];mid=q[13];o+=[B(mid+V(0,0,.6),(1.6,1.4,.5),.3,m('gold')),B(mid+V(0,0,.8),(.8,.6,.5),.15,m('strap'))]
    for t,s_,z_ in((.80,1.0,5.8),(.34,1.12,5.2)):   # two pockets on the front
        c=bot+d*L_*t+Z*(z_+.6);o+=[B(c,(3.9*s_,3.3*s_,2.0),1.2,m('hideD'),R)]
        if op:o+=[B(c+d*3.1*s_+V(0,0,-.1),(3.2*s_,.5,1.4),.3,m('inside'),R),B(c+d*5.0*s_-V(0,0,.6),(3.9*s_,2.0*s_,.6),.5,m('hide'),R)]+([E(c+d*3.8*s_-X*1.4,1.35,m('crystal')),E(c+d*4.0*s_+X*1.2,1.5,m('gem'))] if t>.5 else [spike(c+d*2.6*s_+X*x_,d+X*x_*.1,4.2,1.0,'steel') for x_ in(-1.8,0,1.8)])
        else:o+=[B(c+d*1.6*s_+V(0,0,.5),(4.2*s_,2.1*s_,2.0),1.1,m('hide'),R),E(c+d*.2+V(0,0,2.5),1.0,m('gold'))]
    o+=[leaf(bot+d*L_*.60+Z*6.9-X*.6,V(-1,-.5,0),Z,5.6,1.9,'leaf','moss',0),leaf(bot+d*L_*.60+Z*7.0+X*.6,V(1,-.4,0),Z,5.2,1.8,'leafD','moss',0),E(bot+d*L_*.60+Z*7.5,1.1,m('gold'))]
    return flat_(o)
def satchel(op):
    ng=spots('purple','g_sun2',26,5,.30,12);o=[blob([B((0,-1.5,0),(12.5,8.6,4.6),3.6,0),E((0,-6.5,.6),(13.4,6.8,5.6),0)],3.0,'purple')]
    q=bez([V(-12.6,3.5,0),V(-15.2,13,-.6),V(-8,24.5,-1),V(8,24.5,-1),V(15.2,13,-.6),V(12.6,3.5,0)],34);o+=[C(q[i],q[i+1],1.15,1.15,m('purpleD')) for i in range(34)]+[C(q[i]+V(0,0,.85),q[i+1]+V(0,0,.85),.36,.36,m('gold')) for i in range(34)];o+=[torus((k*12.8,4.4,.6),1.9,.6,'gold',Z) for k in(-1,1)]
    def flap(c,R,dz=0):
        a=np.radians(np.linspace(0,-180,19));pts=[(-12.9,4.2)]+[(12.9*np.cos(x) if 1 else 0,11.5*np.sin(x)*.98+.6) for x in a[::-1]]+[(12.9,4.2)];return plate(c,R,pts,.75,lambda q,d:WH(d>-1.15,m('gold'),WH((d<-1.9)&(d>-2.4),m('purple'),spots('purpleD','g_sun2',20,8,.30,11)(q*V(1,1,0)))),lambda x,y:-.011*x*x-.012*(y-2)**2)
    def clasp(c):
        t=np.radians(np.linspace(-150,150,21));r=lambda i:.35+1.15*np.sin(np.pi*i/20);return [C(c+V(-np.cos(t[i])*3.7,np.sin(t[i])*3.7,0),c+V(-np.cos(t[i+1])*3.7,np.sin(t[i+1])*3.7,0),r(i),r(i+1),m('gold')) for i in range(20)]+[plate(c+V(1.6,0,.5),I3,star_poly(5,2.7,1.15),.5,'star'),]
    if not op:
        o+=[flap(V(0,3.6,7.5),I3)]+clasp(V(0,-4.4,8.2))
        st=[(-17.5,9.5,2.0,4),(17.8,-1.5,1.6,4),(-16.4,-9.8,1.3,4),(16.8,14.0,1.3,4),(3.0,14.5,1.4,4)]
    else:
        o+=[B((0,6.0,-.4),(11.4,1.4,4.0),1.0,m('g_vio')),flap(V(0,9.2,-5.0),rot(0,-10,0)@np.diag([1,-1,-1.]))]+clasp(V(0,-4.4,6.4))
        o+=[E((0,8.0,.6),(9.0,3.4,2.6),m('vglow')),C((-6.4,7,1.6),(-9.0,17.6,2.2),1.7,1.7,m('page')),torus((-9.0,17.6,2.2),1.75,.5,'gold',(-.25,1,0)),torus((-7.0,9.6,1.8),1.95,.6,'red',(-.25,1,0))]
        o+=[C((6.4,7,1.8),(8.6,16.0,2.2),.62,.52,m('wood')),plate((9.3,19.0,2.4),I3,star_poly(5,3.4,1.5),.6,'starg'),E((9.3,19.0,3.0),.9,m('g_white'))]
        o+=[E((.4,12.6,2.0),(3.1,3.1,2.8),m('crystal')),C((.4,15.2,2.0),(.4,17.4,2.0),1.0,1.1,m('crystal')),E((.4,18.2,2.0),(1.3,.9,1.3),m('wood'))]
        st=[(-3.6,22.6,1.9,4),(4.8,24.8,1.5,4),(-14.8,20.8,1.6,4),(15.6,24.4,1.8,4),(-17.5,6.5,1.4,4),(17.8,3.5,1.6,4),(0,28.6,1.3,4)]
    for x,y,r,n in st:s_=plate((x,y,4.0),I3,star_poly(n,r*1.35,r*.42),.35,'star');s_.nocast=True;o.append(s_)
    return flat_(o)
BAG={'melee':(backpack,-22),'ranged':(quiver,-6),'magic':(satchel,-16)}
def jbag(a):
    c,op=a;fn,yaw=BAG[c];(im,),_=shoot(fn(op),yaw=yaw,W=170,H=190,oy=-14,tilt=12);im=im.crop(im.getbbox());n='open' if op else 'closed';im.save(f'out/bag-{c}-{n}.png');return c,n,im.size
if __name__=='__main__':
    with Pool(4) as p:print(p.map(jbag,[(c,o) for c in BAG for o in(False,True)]))
    ims=[Image.open(f'out/bag-{c}-{n}.png') for c in BAG for n in('closed','open')];z=3;S=Image.new('RGB',(sum(i.width for i in ims)*z+110,max(i.height for i in ims)*z+20),(132,134,142));x=10
    for i in ims:b=i.resize((i.width*z,i.height*z),0);S.paste(b,(x,S.height-10-b.height),b);x+=b.width+18
    S.save('out/bags.png');print(S.size)
