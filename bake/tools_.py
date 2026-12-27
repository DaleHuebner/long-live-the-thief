"""The hatchet and the pickaxe, one of each metal. The hand is at the middle, the handle runs along y, the hatchet's edge looks to -x."""
from bakelib import *
import sys;sys.path.insert(0,'/home/user/bake/all')
from wp import *
I3=np.eye(3)
def handle(a,b,r,wood,bend=.5):
    n=10;q=[V(bend*np.sin(np.pi*t*1.1),a+(b-a)*t,0) for t in np.linspace(0,1,n+1)];w=[r*(1.22-.34*np.sin(np.pi*min(1,.12+t))) for t in np.linspace(0,1,n+1)]
    return [C(q[i],q[i+1],w[i],w[i+1],m(wood)) for i in range(n)]+[E(q[0],(r*1.45,r*1.1,r*1.45),m(wood))]+[K((0,-2.6+k*1.5,0),(0,-1.7+k*1.5,0),r*1.22,r*1.22,m('strap')) for k in range(4)]
def hatchet(metal,wood):
    y=15.;o=handle(-7.5,y+2.8,.95,wood)
    out=[(1.9,2.0),(1.9,-1.9),(-1.6,-1.7),(-4.2,-3.6),(-6.9,-5.6),(-8.3,-2.6),(-8.6,.4),(-7.9,3.4),(-6.2,5.0),(-3.8,2.9),(-1.6,2.0)];edge=[(-6.9,-5.6),(-8.3,-2.6),(-8.6,.4),(-7.9,3.4),(-6.2,5.0)]
    def mt(q,d):e=poly_dist(q[...,0]-3.4,q[...,1],edge);return WH(e<1.35,m('pale'),m(metal))
    o.append(plate((-3.4,y,0),I3,[(x+3.4,v) for x,v in out],.95,mt,lambda x,v:0*x));o.append(B((.2,y,0),(1.75,2.1,1.35),.5,m(metal)));o.append(K((0,y+1.9,0),(0,y+3.0,0),1.0,.9,m(wood)))
    return flat_(o)
def pickaxe(metal,wood):
    y=17.;o=handle(-9.5,y+2.2,1.0,wood)
    for k in(-1,1):
        q=curve([(0,.7),(k*4.2,.9),(k*8.6,-.8),(k*12.2,-4.6)],14);w=np.linspace(1.75,.30,15) if k<0 else np.linspace(1.75,.75,15)
        o+=[C((q[i][0],y+q[i][1],0),(q[i+1][0],y+q[i+1][1],0),w[i],w[i+1],m(metal) if i<10 else m('pale')) for i in range(14)]
    o+=[B((0,y+.4,0),(2.1,1.9,1.7),.5,m(metal)),K((0,y+1.8,0),(0,y+2.9,0),1.05,.95,m(wood))]
    return flat_(o)

def ak(kind=0):
    """The dev weapon: a chunky toy rifle. The right hand is at the middle, on the pistol grip; y is where it shoots, z is up."""
    YZ=np.stack([V(0,1,0),V(0,0,1),V(1,0,0)],1);W_,M_,D_=(('mahog','tung','tungD'),('g_vio','ghost','purpleD'),('ember','dark','redD'))[kind]   # flat shapes are drawn from the side: first forward, then up
    def side(pts,c,th,mat,k=.5):return plate((0,c[0],c[1]),YZ,[(y-c[0],z-c[1]) for y,z in pts],th,mat,None,k)
    o=[C((0,.5,1.4),(0,-1.5,-3.2),1.0,1.12,m(W_)),E((0,-1.6,-3.5),(1.15,1.3,.8),m(W_))]
    o+=[B((0,2.6,3.1),(1.35,4.8,1.75),.45,m(M_)),C((0,-1.4,4.7),(0,6.4,4.7),1.18,1.18,m(D_)),B((1.36,2.6,3.7),(.16,1.9,.5),.12,m('steel')),B((1.4,-.2,2.6),(.2,1.3,.28),.12,m('steel')),E((1.7,4.8,3.9),(.9,.45,.45),m('steel'))]   # body, lid, the opening for spent shells, the switch, the handle to load it
    o+=[side([(-1.8,4.6),(-2.0,1.7),(-5.4,1.1),(-12.0,-1.9),(-12.7,2.7),(-11.2,4.0),(-5.4,4.4)],(-7,1.5),1.12,W_),side([(-11.8,-2.1),(-12.9,-1.7),(-13.6,2.7),(-12.4,3.2)],(-12.7,.4),1.2,D_)]
    mg=curve([(4.0,2.2),(4.2,-1.4),(5.6,-4.8),(8.2,-7.6)],9)
    for i in range(9):
        (y0,z0),(y1,z1)=mg[i],mg[i+1];d=nrm(V(0,y1-y0,z1-z0));R=np.stack([V(1,0,0),np.cross(d,V(1,0,0)),d],1);w=1.02+.05*(i%2);o.append(B((0,(y0+y1)/2,(z0+z1)/2),(w,1.62+.10*(i%2),np.hypot(y1-y0,z1-z0)*.62),.22,m('steelD' if i%2 else M_),R))
    o+=torus_(V(0,1.9,.6),1.45,.24,D_)+[C((0,1.8,1.4),(0,2.2,-.1),.24,.2,m('steel'))]
    o+=[C((0,6.6,3.1),(0,13.4,3.1),1.18,1.10,m(W_)),C((0,7.4,4.9),(0,12.8,4.9),.92,.85,m(W_)),B((0,7.4,3.6),(1.45,.55,1.9),.3,m(D_)),B((0,13.4,3.6),(1.35,.5,1.75),.3,m(D_))]
    o+=[C((0,13,3.2),(0,22,3.2),.70,.66,m(D_)),C((0,13,4.9),(0,16.8,4.9),.56,.52,m(D_)),B((0,17.0,4.0),(.75,.8,1.35),.25,m(M_)),B((0,19.8,4.6),(.55,.8,1.3),.2,m(M_)),C((0,19.8,5.6),(0,19.8,7.0),.26,.22,m('steel')),K((0,23.6,3.2),(0,21.4,3.2),1.12,.98,m(M_)),E((0,23.6,3.2),(.55,.12,.55),m('inside')),B((0,5.8,6.0),(.65,.9,.5),.2,m(M_)),B((0,5.2,6.6),(.55,.25,.45),.12,m('steel'))]
    o+=[B((s_*1.3,10.6,3.1),(.12,1.6,.16),.08,m('dark')) for s_ in(-1,1)]+[E((s_*1.36,6.0,2.2),(.22,.36,.36),m('steel')) for s_ in(-1,1)]
    return flat_(o)
def torus_(c,R_,r,mat,n=10):q=[c+V(0,np.cos(a)*R_,np.sin(a)*R_*.9) for a in np.linspace(-np.pi*1.02,.02,n+1)];return [C(q[i],q[i+1],r,r,m(mat)) for i in range(n)]
