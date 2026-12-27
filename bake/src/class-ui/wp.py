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
def scythe():
    o=shaft(-24,23,1.0,True,(-13,14))+wrap(-6,5,1.28)
    o+=[spike((0,-23.5,0),(0,-1,0),6.0,1.35,'blood'),K((0,-22.4,0),(0,-24.4,0),1.5,1.9,m('ebon'))]+[spike((k*1.2,-23.2,0),V(k,-.55,0),3.0,.8,'ebon',(0,-.8,0)) for k in(-1,1)]
    out=curve([(-3.0,23.2),(1.5,29.8),(10,34.2),(20,33.6),(28.5,27.6),(33.8,17.5),(35.2,6.5)],36);inn=curve([(35.2,6.5),(30.5,16.5),(24.0,22.2),(16.0,24.2),(8.0,22.6),(2.6,19.4)],30)
    fingers=[[(.5,24),(6.5,28.4),(12.6,32.0)],[(1.6,23),(14,27.4),(25.4,28.2)]]   # two bones run into the blade
    def mt(q,d):
        x,y=q[...,0]+15,q[...,1]+22;e=poly_dist(x,y,inn);s=poly_dist(x,y,out);v=np.min([poly_dist(x,y,curve(p,10)) for p in(((4.5,30.2),(6.4,26.6),(5.6,23.6)),((16,33.0),(18.6,29.6),(17.4,26.6),(18.4,24.4)),((26.4,28.2),(26.6,24.8),(28.0,22.4),(27.0,20.0)),((32.0,19.4),(31.2,16.4),(32.4,13.2)))],0)
        return WH(e<.62,m('g_red2'),WH(e<1.35,m('g_red'),WH(s<1.0,m('ebon'),WH(v<.30,m('g_red'),WH(e<3.6,m('blood'),m('bloodD'))))))
    pts=[(x-15,y-22) for x,y in out[:-1]+inn[:-1]];o.append(plate((15,22,0),I3,pts,.62,mt,lambda x,y:-.0035*(x+15)**2+0*y))
    zb=lambda x:-.0035*x*x
    for p in fingers:
        q=curve(p,9);L_=len(q);w=[1.15*(1-.9*i/(L_-1))+.05 for i in range(L_)];o+=[C((q[i][0],q[i][1],zb(q[i][0])+.35),(q[i+1][0],q[i+1][1],zb(q[i+1][0])+.35),w[i],w[i+1],m('ebon')) for i in range(L_-1)]
    o+=[spike((x,y,zb(x)),V(dx,dy,0),l,1.25,'ebon',(bx,0,0)) for x,y,dx,dy,l,bx in((7.2,32.4,-.1,1,5.4,-1.2),(17.6,33.6,.3,1,5.0,-.8),(27.2,28.4,.8,.8,4.6,-.4),(33.2,18.8,1,.25,3.8,0))]   # barbs on the back of the blade
    b=[(0,24.5),(-5.5,28.6),(-11.5,28.2),(-15.0,22.5),(-10.6,24.6),(-6.0,23.6),(-2.0,20.6)];o.append(plate((-7,24.5,0),I3,[(x+7,y-24.5) for x,y in b],.55,lambda q,d:(lambda e,s_:WH(s_<.95,m('ebon'),WH(e<.75,m('g_red'),m('blood'))))(poly_dist(q[...,0]-7,q[...,1]+24.5,[(-15,22.5),(-10.6,24.6),(-6,23.6),(-2,20.6)]),poly_dist(q[...,0]-7,q[...,1]+24.5,[(0,24.5),(-5.5,28.6),(-11.5,28.2),(-15,22.5)]))))
    o+=[spike((-.6,25,0),V(-.35,1,0),6.6,1.35,'ebon',(-1.2,0,0))]+eye((0,22.6,1.0),2.6)
    o+=drop(34.4,1.6,1.25)+drop(29.6,9.6,1.0)+drop(21.5,15.8,.85)+drop(-14.6,17.4,.8)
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
def staff():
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
def place(ps,o,d,n,s=1.):   # put a weapon in the world: o = where local (0,0,0) goes, d = along the shaft, n = facing
    from mob import scale
    ps=scale(ps,s) if s!=1 else ps;R=frame(d,n);q=xf(ps,(0,0,0),R,np.asarray(o,float))
    return q
