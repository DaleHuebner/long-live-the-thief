# The three big two-handed weapons, one matching set: black bone, blood red blades, a red eye
from base import *
CL[m('blood')]=(1,4);CL[m('bloodD')]=(1,4)
def poly_dist(x,y,pts):
    a=np.array(pts,float);d=np.full(x.shape,1e9)
    for (ax,ay),(bx,by) in zip(a,a[1:]):
        ex,ey=bx-ax,by-ay;t=np.clip(((x-ax)*ex+(y-ay)*ey)/(ex*ex+ey*ey+1e-9),0,1);d=np.minimum(d,np.hypot(x-ax-ex*t,y-ay-ey*t))
    return d
def curve(pts,n):return [tuple(p[:2]) for p in bez([V(*p,0) for p in pts],n)]
Z=V(0,0,1);I3=np.eye(3)
def eye(c,r,R=I3):   # the red eye every weapon of the set carries
    c=np.asarray(c,float);X,Y,N=R[:,0],R[:,1],R[:,2]
    return [E(c,(r*1.25,r*1.25,r*.75),m('ebon'),R),E(c+N*r*.35,(r*.98,r*.98,r*.72),m('blood'),R),E(c+N*r*.82,(r*.66,r*.66,r*.42),m('g_red'),R),E(c+N*r*1.15,(r*.17,r*.52,r*.2),m('black'),R),E(c+N*r*1.05+(X*-.42+Y*.42)*r,(r*.2,)*3,m('g_red2'))]
def drop(x,y,s=1.,z=0.):return [C((x,y,z),(x,y+1.9*s,z),.72*s,.12,m('blood')),E((x-.2*s,y+.1*s,z+.55*s),(.22*s,.26*s,.25*s),m('g_red2'))]
def wrap(y0,y1,r,a='bloodD',b='strap'):return [C((0,y0,0),(0,y1,0),r,r,lambda q:WH(np.sin(q[...,1]*4.2+np.arctan2(q[...,2],q[...,0]))>.0,m(a),m(b)))]
def shaft(y0,y1,r=.95,vein=True,knots=()):
    n=16;q=[V(.35*np.sin(t*7),y0+(y1-y0)*t,0) for t in np.linspace(0,1,n+1)];o=[C(q[i],q[i+1],r,r,m('ebon')) for i in range(n)]
    if vein:
        N=64;p=[V(.35*np.sin(t*7),y0+(y1-y0)*t,0)+V(np.cos(t*(y1-y0)*.62),0,np.sin(t*(y1-y0)*.62))*r*.86 for t in np.linspace(0,1,N+1)];o+=[C(p[i],p[i+1],.32,.32,m('blood')) for i in range(N)]
    for y in knots:
        o+=[K((0,y+.9,0),(0,y-.9,0),r*1.25,r*1.75,m('ebon'))]+[spike((k*r,y-.4,0),V(k,.55,0),2.2,.62,'ebon') for k in(-1,1)]
    return o
def scythe():   # Red Harvest: a red harvest moon caught on a black thorny stem, with a sheaf of red wheat (since 2.1; the older one was too close to another game)
    q=[V(.42*np.sin(u*5+.6),-21+43*u,.3*np.cos(u*6)) for u in np.linspace(0,1,40)];o=[C(q[i],q[i+1],1.0,1.0,m('ebon')) for i in range(39)]+foot_()+wrap(-14,4.6,1.14)
    c1,r1,c2,r2=V(17.0,17.6,0),20.8,V(14.9,10.7,0),18.2   # the moon: a round disc with a smaller one taken away
    d=c2-c1;L_=np.linalg.norm(d);k=(r1*r1-r2*r2+L_*L_)/(2*L_);h=np.sqrt(r1*r1-k*k);u=d/L_;v=V(-u[1],u[0],0);A,B_=c1+u*k+v*h,c1+u*k-v*h   # its two horns
    an=lambda p,c:np.arctan2(p[1]-c[1],p[0]-c[0]);l,r=(A,B_) if A[0]<B_[0] else (B_,A)
    arc=lambda c,R,t0,t1,n:[(c[0]+R*np.cos(t),c[1]+R*np.sin(t)) for t in np.linspace(t0,t1,n)];lt=lambda t:t if t>0 else t+2*np.pi
    out=arc(c1,r1,lt(an(l,c1)),an(r,c1),54);inn=arc(c2,r2,an(r,c2),lt(an(l,c2)),44)
    seas=((6.0,29.6,2.7),(12.2,33.6,1.9),(20.4,33.0,2.9),(28.6,28.0,2.3),(25.2,32.0,1.1),(2.0,22.8,1.7),(33.6,20.6,1.5),(15.8,31.2,.9))
    O=V(16,22,0)
    def mt(q,d_):
        x,y=q[...,0]+O[0],q[...,1]+O[1];e=np.hypot(x-c2[0],y-c2[1])-r2;s_=r1-np.hypot(x-c1[0],y-c1[1]);cr=np.min([np.hypot(x-a_,y-b_)-R for a_,b_,R in seas],0)
        return WH(e<.5,m('g_red2'),WH(e<1.15,m('g_red'),WH(s_<1.25,m('ebon'),WH(np.abs(cr)<.26,m('ebon'),WH(cr<0,m('ebon'),WH(e<3.3+.5*np.sin(x*.9+y*.7),m('blood'),m('bloodD')))))))
    zb=lambda x:-.0032*x*x
    o.append(plate(O,I3,[(x-O[0],y-O[1]) for x,y in out[:-1]+inn[:-1]],.66,mt,lambda x,y:-.0032*(x+O[0])**2+0*y))
    for x,y,dx,dy,l_ in((3.4,33.2,-.5,1,3.6),(12.6,38.0,-.1,1,4.2),(23.0,37.4,.4,1,4.0),(32.0,31.4,1,.8,3.4)):o.append(spike((x,y,zb(x)),V(dx,dy,0),l_,1.15,'ebon',(.5,0,0)))   # thorns on its back
    for t,R,w_,z in((116,11.6,1.30,-.7),(147,12.6,1.40,-1.2),(178,9.8,1.20,-.5)):   # the sheaf, behind the stem
        a=np.radians(t);D=V(np.cos(a),np.sin(a),0);N_=V(-D[1],D[0],0);p0=V(-.2,17.6,z);tip=p0+D*R+N_*(-1.8);cv=[p0,p0+D*R*.5+N_*.5,tip];o+=tube(cv,[.42,.38,.30],'ebon',9)
        t_=nrm(tip-cv[1]);n_=V(-t_[1],t_[0],0)
        for i in range(4):
            y0=tip+t_*(i*1.55*w_-1.4)
            for s_ in(-1,1):g=nrm(t_+n_*s_*.55);o.append(E(y0+n_*s_*.95*w_,(.74*w_,1.35*w_,.72*w_),m('blood' if i%2 else 'bloodD'),frame(g,V(0,0,1))))
        o.append(E(tip+t_*(4*1.55*w_-1.0),(.7*w_,1.5*w_,.7*w_),m('g_red'),frame(t_,V(0,0,1))));o+=[spike(tip+t_*(4*1.5*w_)+n_*s_*.5,t_+n_*s_*.25,2.9,.22,'g_red2',(0,0,0)) for s_ in(-1,0,1)]
    o+=[C((0,15.4,0),(0,17.0,0),1.75,1.75,m('bloodD')),C((0,14.8,0),(0,15.5,0),1.95,1.95,m('g_red'))]+tube([V(-.6,15.4,1.5),V(-3.0,12.8,1.9),V(-2.4,9.8,1.6),V(-4.2,7.2,1.4)],[.5,.72,.6,.12],'blood',12)+tube([V(.4,15.4,1.6),V(2.4,12.4,2.0),V(1.6,10.2,1.7)],[.5,.66,.12],'blood',10)   # a ribbon ties it
    o+=[E((0,20.4,.2),(3.5,3.5,1.7),m('ebon'))]+[spike(V(np.cos(a),np.sin(a),0)*2.7+V(0,20.4,.2),V(np.cos(a),np.sin(a),0),2.7,.95,'ebon',(0,0,0)) for a in np.radians((90,142,-142,-38,38))]+eye((0,20.4,2.2),2.6)
    for y,k_ in((9.6,1),(-15.8,-1),(-18.2,1)):o.append(spike((k_*.8,y,0),V(k_,.5,0),2.6,.7,'ebon',(0,.5,0)))
    o+=leaf_(V(.6,11.6,0),V(1,.35,.3),5.6,1.8)+leaf_(V(-.6,-17.0,0),V(-1,.42,.3),6.0,1.9)
    return flat_(o)
def crossbow():   # local y points where it shoots, x is the span of the bow
    o=[C((0,-15,0),(0,12,0),1.75,1.55,m('ebon')),B((0,-1,1.15),(1.45,11.5,.75),.4,m('ebon')),B((0,0,1.85),(.42,11.5,.22),.1,m('g_red')),C((0,-10,-.6),(0,-17,-2.0),2.0,2.6,m('ebon')),plate((0,-18.6,-1.6),I3,[(-4.6,-2.6),(-2.6,.9),(2.6,.9),(4.6,-2.6),(1.8,-1.2),(-1.8,-1.2)],1.3,'bloodD'),C((0,-6.6,-1.0),(0,-9.2,-5.8),1.05,1.25,m('strap')),C((0,-3.6,-1.4),(0,-4.8,-3.4),.34,.30,m('blood'))]
    o+=wrap(-13.6,-10.2,2.25)+[B((0,4.2,-1.4),(1.6,3.2,1.0),.5,m('bloodD'))]
    for k in(-1,1):
        S=lambda p:[(k*x,y) for x,y in p]
        top=curve([(0,12.5),(6,15.2),(12.5,14.4),(18.5,9.4),(22.6,.4)],16);low=[(22.6,.4),(17.6,3.6),(14.6,1.6),(12.2,5.8),(8.4,4.4),(6.6,8.2),(3.4,6.8),(0,8.6)]
        def mt(q,d):
            x,y=np.abs(q[...,0]+k*11),q[...,1]+8;e=poly_dist(x,y,low);return WH(e<.60,m('g_red'),WH(e<2.4,m('blood'),m('bloodD')))
        pts=[(x-k*11,y-8) for x,y in S(top[:-1]+low[:-1])];o.append(plate((k*11,8,0),I3,pts,.50,mt))
        w=np.linspace(1.6,.35,17);o+=[C((k*top[i][0],top[i][1],.1),(k*top[i+1][0],top[i+1][1],.1),w[i],w[i+1],m('ebon')) for i in range(16)]
        for a_,b_ in(((3.5,13.6),(6.6,8.4)),((8.2,15.0),(12.2,6.0)),((14.4,13.2),(17.6,3.9))):o.append(C((k*a_[0],a_[1],.45),(k*b_[0],b_[1],.45),.72,.16,m('ebon')))
        o+=[spike((k*7.4,15.0,0),V(k*.25,1,0),4.4,1.1,'ebon',(k*-.5,0,0)),spike((k*14.6,13.2,0),V(k*.65,1,0),4.0,1.0,'ebon',(k*-.4,0,0)),spike((k*22.4,.8,0),V(k*.35,-1,0),4.2,.9,'blood',(k*-1.0,0,0))]
        o+=[C((k*22.0,1.6,.2),(0,-5.4,2.2),.24,.24,m('g_red2'))]+drop(k*22.9,-8.0,.95)
    o+=[C((0,-5.0,2.5),(0,15.5,2.5),.46,.46,m('pale')),shard((0,14.6,2.5),(0,1,0),8.6,1.75,'blood',Z),C((0,16.4,3.2),(0,22.0,2.8),.28,.12,m('g_red2'))]+[plate((0,-3.2,2.6),frame((0,1,0),n),[(-1.7,-2.0),(0,-.6),(1.7,-2.0),(1.7,1.0),(0,2.4),(-1.7,1.0)],.24,'blood') for n in((0,0,1),(1,0,0))]
    return flat_(o+eye((0,10.2,2.1),2.5))
def staff_old():   # until 2.0.2, not used any more
    t=np.linspace(0,1,41);o=[]
    for ph in(0,np.pi):q=[V(np.cos(ph+u*15)*.72*(1+.25*np.sin(u*9)),-24+41*u,np.sin(ph+u*15)*.72) for u in t];o+=[C(q[i],q[i+1],.78,.78,m('ebon')) for i in range(40)]
    o+=[C((0,-23,0),(0,17,0),.52,.52,m('g_red'))]+wrap(-5,5,1.62)+[spike((0,-23.2,0),(0,-1,0),6.0,1.4,'blood'),K((0,-21.8,0),(0,-23.8,0),1.6,2.0,m('ebon')),K((0,14.6,0),(0,17.6,0),1.5,3.0,m('ebon'))]+[spike((k*1.2,-22.6,0),V(k,-.55,0),2.8,.75,'ebon') for k in(-1,1)]
    c=V(0,26.5,0)
    for k in(-1,1):   # two wings close around the orb
        ot=curve([(0,16.4),(6.4,17.6),(10.6,23.4),(10.8,31.0),(6.6,38.6)],18);it=curve([(6.6,38.6),(7.6,31.0),(6.6,25.2),(3.6,21.4),(0,20.0)],16)
        def mt(q,d,it=it,ot=ot):
            x,y=np.abs(q[...,0]+k*5),q[...,1]+27;e=poly_dist(x,y,it);return WH(e<.6,m('g_red'),WH(poly_dist(x,y,ot)<.95,m('ebon'),m('blood')))
        o.append(plate((k*5,27,-.4),I3,[(k*x-k*5,y-27) for x,y in ot[:-1]+it[:-1]],.7,mt))
        for (x,y),d,l in(((7.6,18.8),(1,-.05),4.8),((10.6,24.6),(1,.35),5.0),((10.4,31.6),(1,.85),4.6)):o.append(spike((k*(x-.6),y,-.4),V(k*d[0],d[1],0),l,1.15,'ebon',(0,1.0,0)))
        o.append(spike((k*2.2,17.6,1.2),V(k*.5,1,.5),5.6,1.05,'ebon',(k*.6,0,-.8)))
    o+=[E(c,(5.0,5.0,4.6),lambda q:WH(q[...,1]<-1.5+.7*np.sin(q[...,0]*1.5+.6),m('blood'),m('bloodD')))]+[E(c+V(0,0,3.4),(3.0,2.1,1.6),m('g_red')),E(c+V(0,0,4.7),(.62,1.95,.6),m('black')),E(c+V(-2.0,2.5,3.7),(.9,.7,.5),m('g_red2'))]
    for a_,r_,s in((62,14.5,1.15),(118,14.8,.9),(90,17.4,1.35)):t_=np.radians(a_);o.append(E(c+V(np.cos(t_)*r_*.75,np.sin(t_)*r_*.92,0),(s,s*1.15,s),m('blood')))
    return flat_(o+drop(-11.4,13.2,.95)+drop(11.6,11.6,1.15))
def foot_(y=-22.5):return [E((0,y,0),(2.3,2.5,2.3),m('ebon')),torus((0,y+2.0,0),1.75,.5,'blood'),E((0,y-2.6,0),(1.0,1.1,1.0),m('blood'))]
def leaf_(p,d,l,w):   # black leaf with a red vein and a pointed tip
    d=nrm(np.asarray(d,float));R=frame(d,nrm(V(0,0,1)-d*d[2]));N_=R[:,2];return [E(p+d*l*.42,(w,l*.42,.42),m('ebon'),R),E(p+d*l*.66,(w*.62,l*.36,.40),m('ebon'),R),E(p+d*l*.80,(w*.30,l*.28,.36),m('ebon'),R),C(p+d*l*.12+N_*.34,p+d*l*.92+N_*.34,.32,.20,m('blood')),C(p+d*l*.12-N_*.34,p+d*l*.92-N_*.34,.32,.20,m('blood'))]
def staff():   # Bloodshot: a black stem and a red rose with the eye for a heart (since 2.0.3; the older claws around an orb looked too much like another game)
    from mob import scale
    c=V(-3.8,26.8,0);o=[];lean=lambda y:-3.8*np.clip((y-7)/17,0,1)**1.6   # the flower leans away from the hat
    q=[V(.42*np.sin(u*5)+lean(-21+42*u),-21+42*u,.3*np.cos(u*6)) for u in np.linspace(0,1,40)];st=[C(q[i],q[i+1],1.0,1.0,m('ebon')) for i in range(39)]+foot_()+wrap(-12,4.6,1.14)
    for r,n,l,w,z,tl,mm,ph in((7.4,6,5.4,5.2,-1.6,18,'bloodD',0),(5.4,5,4.6,4.4,.2,34,'blood',.5),(3.7,5,3.4,3.3,1.9,52,'bloodD',.2),(2.7,4,2.3,2.4,3.2,66,'blood',.6)):
        for i in range(n):
            a=(i+ph)*2*np.pi/n+.5;u=V(np.cos(a),np.sin(a),0);nn=nrm(V(0,0,1)*np.cos(np.radians(tl))-u*np.sin(np.radians(tl)));Rm=frame(nrm(np.cross(nn,np.cross(u,nn))),nn)
            p=c+u*r+V(0,0,z);N_=Rm[:,2];hi='g_red' if mm=='blood' else 'blood';o+=[E(p-N_*.62,(w+.25,l+.25,.5),m(mm),Rm),E(p-N_*.22,(w+.42,l+.42,.42),m(hi),Rm),E(p+N_*.10-Rm[:,1]*.1,(w,l,.72),m(mm),Rm)]   # back, bright edge, front
    o+=eye(c+V(0,0,3.6),2.5)
    for a in(59,119,179,-1,-61,-121):a=np.radians(a);u=V(np.cos(a),np.sin(a),0);o+=leaf_(c+V(0,0,-3.9)+u*1.5,u+V(0,0,.20),13.6,3.0)
    o+=[E(c+V(0,0,-3.7),(3.6,3.6,1.7),m('ebon'))]
    o=scale(flat_(o),.87,c*.13)+st+tube([V(lean(19),19,0),V(lean(22),22,-2.4),c+V(0,-.4,-3.4)],[1.0,1.2,1.8],'ebon',8)
    for y,k in((12,1),(8.5,-1),(-14.2,1)):o.append(spike((k*.8+lean(y),y,0),V(k,.5,0),2.6,.7,'ebon',(0,.5,0)))
    o+=leaf_(V(.6+lean(13.5),13.5,0),V(1,.35,.3),6.4,2.)+leaf_(V(-.6,-16.6,0),V(-1,.42,.3),6.4,2.)
    return flat_(o)
def place(ps,o,d,n,s=1.):   # put a weapon in the world: o = where local (0,0,0) goes, d = along the shaft, n = facing
    from mob import scale
    ps=scale(ps,s) if s!=1 else ps;R=frame(d,n);q=xf(ps,(0,0,0),R,np.asarray(o,float))
    return q
