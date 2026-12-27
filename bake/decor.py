# decor.py: what lies about on the ground, many shapes of each so that no two look the same.
# Boulders are cut by planes and layered, logs and stumps have ridged bark and rings. Each area has its own stone and what grows on it.
import sys
what=sys.argv[1:];sys.argv=sys.argv[:1]
from props import *
import props as PR
from skimage.measure import marching_cubes
def smooth(v,f,hard=.72):   # corners are doubled where two faces meet sharply, so that stone keeps its edges
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);ar=np.linalg.norm(fn,axis=1,keepdims=True);fu=fn/np.maximum(ar,1e-9);by=[[] for _ in v]
    for i,t in enumerate(f):
        for q in t:by[q].append(i)
    V_=[];N_=[];F_=np.zeros_like(f);src=[]
    for q,L in enumerate(by):
        gs=[]
        for i in L:
            for g_ in gs:
                if fu[i]@fu[g_[0]]>hard:g_.append(i);break
            else:gs.append([i])
        for g_ in gs:
            n=fn[g_].sum(0);n/=max(np.linalg.norm(n),1e-9);o=len(V_);V_.append(v[q]);N_.append(n);src.append(q)
            for i in g_:F_[i][list(f[i]).index(q)]=o
    return np.array(V_),np.array(N_),F_,np.array(src)
def ico(n):
    t=(1+5**.5)/2;v=[nrm(V(*q)) for q in((-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1))]
    f=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    for _ in range(n):
        c_={};g=[]
        def mid(a,b_):
            k_=(min(a,b_),max(a,b_))
            if k_ not in c_:v.append(nrm(v[a]+v[b_]));c_[k_]=len(v)-1
            return c_[k_]
        for a,b_,d in f:x,y,z=mid(a,b_),mid(b_,d),mid(d,a);g+=[(a,x,z),(b_,y,x),(d,z,y),(x,y,z)]
        f=g
    return np.array(v),np.array(f)
I3=ico(3)
def nz(p,s):   # soft noise
    return (np.sin(p@V(1.7,2.3,-1.1)+s)+np.sin(p@V(-2.9,1.3,2.1)+s*2.1)+.6*np.sin(p@V(4.1,-3.7,3.3)+s*3.7))/2.6
def facing(f,v):   # clockwise seen from outside
    return f[:,[0,2,1]]
def stone(at,r,mat,seed=0,sq=(1,1,1),cuts=11,rough=.05,layers=0,top=None,cover=.55,lean=0.):
    """a boulder. top = what grows on it, cover = how far up it has to face"""
    g=G(seed);d,f=I3;R=np.ones(len(d))*1.
    for _ in range(cuts):
        n=nrm(g.normal(size=3)*V(1,.8,1));h=g.uniform(.66,.92);q=d@n;R=np.where(q>1e-3,np.minimum(R,h/np.maximum(q,1e-3)),R)
    R=R+rough*nz(d*2.4,seed);v=d*R[:,None]*r*np.array(sq,float)
    if layers:   # beds of stone, with a small step between them
        y=v[:,1]/r*layers+seed*.3;k_=np.floor(y);u=y-k_;s=1+.07*np.sin(k_*2.4+seed)-.09*np.exp(-((u-.5)/.5)**8*0)*0-.08*(np.minimum(u,1-u)<.16);v[:,[0,2]]*=s[:,None]
    v[:,0]+=v[:,1]*lean;v[:,1]=np.maximum(v[:,1],-at[1]-1.);V_,N_,F_,src=smooth(v,f)
    lo,hi=v[:,1].min(),v[:,1].max();h=(V_[:,1]-lo)/(hi-lo);sh=.62+.4*np.clip(h*1.5,0,1)+.1*nz(V_/r*5.,seed+2)
    if layers:y=V_[:,1]/r*layers+seed*.3;u=y-np.floor(y);sh-=.2*(np.minimum(u,1-u)<.16)
    P_=[raw(V(*at),V_,N_,facing(F_,V_),mat,np.clip(sh,.4,1.1))]
    if top:   # moss, snow or dust on what faces up: the same skin, a little higher
        c_=(v[f].mean(1));n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);k_=n[:,1]+.22*nz(c_/r*3.,seed+5)>cover
        if k_.sum()>6:
            g_=f[k_];un=np.unique(g_);mp=np.full(len(v),-1);mp[un]=np.arange(len(un));w=v[un];e_=np.zeros(len(un))
            ed={}
            for t in g_:
                for a,b_ in((0,1),(1,2),(2,0)):q=tuple(sorted((t[a],t[b_])));ed[q]=ed.get(q,0)+1
            rim=set(sum([list(q) for q,n_ in ed.items() if n_==1],[]));up=np.array([.05*r/9 if q in rim else 1.15+.3*np.sin(q*7.) for q in un]);dr=w/np.linalg.norm(w,axis=1,keepdims=True)*.35+V(0,.8,0);w2=w+dr*up[:,None]
            nn=np.zeros_like(w2);gg=mp[g_];fn=np.cross(w2[gg[:,1]]-w2[gg[:,0]],w2[gg[:,2]]-w2[gg[:,0]])
            for i in range(3):np.add.at(nn,gg[:,i],fn)
            nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9);P_.append(raw(V(*at),w2,nn,facing(gg,w2),top,np.where([q in rim for q in un],.74,1.)))
    return P_
def bark(pts,rs,mat,seed=0,nu=22,ridge=.09,ends=('wood','wood'),step=3.,moss=None,hollow=False,cut=0.):
    """a trunk along points, with ridges in its bark and rings where it was cut"""
    pts=np.array(pts,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];n=max(3,int(L[-1]/step));t=np.linspace(0,L[-1],n+1)
    q=np.stack([np.interp(t,L,pts[:,i]) for i in range(3)],-1)
    if len(pts)>2:
        for _ in range(2):q[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4
    r=np.interp(t,L,rs);tn=np.gradient(q,axis=0);v=[];n_=[];s=[];c0=q.mean(0);x=None
    for i,(a,d) in enumerate(zip(q,tn)):
        d=nrm(d);x=nrm(np.cross(d,V(.13,.21,.97) if abs(d[2])<.8 else V(0,1,0))) if x is None else nrm(x-d*(x@d));z=np.cross(d,x);an=np.arange(nu)/nu*2*np.pi
        w=np.sin(an*7+seed+.5*np.sin(i*.7+seed))*.6+np.sin(an*11+seed*2+i*.25)*.4;kn=.05*np.sin(an*2+i*.5+seed);rr=r[i]*(1+ridge*w+kn);o=x*np.cos(an)[:,None]+z*np.sin(an)[:,None];v.append(a-c0+o*rr[:,None]);n_.append(o-0.0*d);s.append(.72+.26*w+.05*np.sin(i*1.9+seed))
    v=np.concatenate(v);n_=np.concatenate(n_);s=np.concatenate(s);f=[]
    for i in range(len(q)-1):
        a=i*nu+np.arange(nu);b_=i*nu+(np.arange(nu)+1)%nu;f+=[np.stack([a,b_,a+nu],-1),np.stack([b_,b_+nu,a+nu],-1)]
    f=np.concatenate(f);fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);bad=(fn*n_[f].sum(1)).sum(1)>0;f=np.where(bad[:,None],f[:,[0,2,1]],f)
    P_=[raw(c0,v,n_,f,mat,np.clip(s,.4,1.1))]
    for k_,mt in enumerate(ends):   # the cut faces: a pale ring under the bark, growth rings, a dark heart
        if not mt:continue
        rim=v[:nu] if k_==0 else v[-nu:];d=nrm(tn[0])*-1 if k_==0 else nrm(tn[-1]);ce=rim.mean(0);vs=[];ss=[];nr=7
        for j,u in enumerate(np.linspace(.985,.04,nr)):vs.append(ce+(rim-ce)*u+d*(.25+(-abs(cut)*0 if not hollow else -(1-u)*0)));ss.append(np.full(nu,[.72,1.08,.88,1.06,.86,1.02,.7][j]))
        vs=np.concatenate(vs);ff=[]
        for j in range(nr-1):
            a=j*nu+np.arange(nu);b_=j*nu+(np.arange(nu)+1)%nu;ff+=[np.stack([a,b_,a+nu],-1),np.stack([b_,b_+nu,a+nu],-1)]
        ff=np.concatenate(ff);fn=np.cross(vs[ff[:,1]]-vs[ff[:,0]],vs[ff[:,2]]-vs[ff[:,0]]);ff=np.where((fn@d>0)[:,None],ff[:,[0,2,1]],ff);P_.append(raw(c0,vs,np.tile(d,(len(vs),1)),ff,mt,np.concatenate(ss)))
        if hollow:P_.append(raw(c0,np.concatenate([(ce+(rim-ce)*.66+d*.5),[ce+d*.5]]),np.tile(d,(nu+1,1)),np.array([[i,(i+1)%nu,nu] if np.cross(rim[i]-ce,rim[(i+1)%nu]-ce)@d<0 else [(i+1)%nu,i,nu] for i in range(nu)]),'dark',np.full(nu+1,.5)))
    if moss:   # a rug of moss along the top
        for a,b_,w in moss:
            i0=int(a*(len(q)-1));i1=max(i0+2,int(b_*(len(q)-1)));vs=[];ss=[];m_=7
            for i in range(i0,min(i1,len(q)-1)+1):
                u=(i-i0)/(i1-i0);wd=w*np.sin(np.pi*np.clip(u,.06,.94))**.5*(1+.2*np.sin(i*2.+seed));d=nrm(tn[i]);sx=nrm(np.cross(d,V(0,1,0)));up=np.cross(sx,d)
                for j in range(m_):an=(j/(m_-1)-.5)*2*wd;vs.append(q[i]-c0+(up*np.cos(an)+sx*np.sin(an))*(r[i]*(1.1 if 0<j<m_-1 else 1.0)+(.9+.4*np.sin(i*3+j*2) if 0<j<m_-1 else -.3)));ss.append(1. if 0<j<m_-1 else .74)
            vs=np.array(vs);k_=len(vs)//m_;ff=[]
            for i in range(k_-1):
                for j in range(m_-1):a_=i*m_+j;ff+=[[a_,a_+1,a_+m_],[a_+1,a_+m_+1,a_+m_]]
            ff=np.array(ff);ce=np.repeat((q[i0:i0+k_]-c0),m_,0);nn=vs-ce;nn/=np.linalg.norm(nn,axis=1,keepdims=True);fn=np.cross(vs[ff[:,1]]-vs[ff[:,0]],vs[ff[:,2]]-vs[ff[:,0]]);ff=np.where(((fn*nn[ff].sum(1)).sum(1)>0)[:,None],ff[:,[0,2,1]],ff);P_.append(raw(c0,vs,nn,ff,TOP[AR[0]][0],np.array(ss)))
    return P_
AR=[1]
TOP={1:('moss','leaf'),2:('white','moss'),3:('moss','g_blue2'),4:('purpleD','purple'),5:('moss','sun'),6:('sky','g_star')}
STONE={1:('stoneA','stoneB'),2:('stoneA','stoneB'),3:('stoneK','slate'),4:('stoneK','slateD'),5:('stoneW','marble'),6:('stoneK','night')}
BK={1:('bark','barkD','wood'),2:('bark','barkD','wood'),4:('ebark','ebarkD','ewood')}
# ---- small things that grow or lie next to them
def fern(x,z,s=1.,seed=0,mat='leaf',n=7,y=0.):
    g=G(seed);P_=[]
    for i in range(n):
        a=i/n*6.28+g.uniform(-.3,.3);l=g.uniform(9,13)*s;o=V(np.cos(a),0,np.sin(a));pts=[V(x,y,z)+o*l*u+V(0,l*.75*np.sin(u*2.3),0) for u in np.linspace(0,1,6)];sd=V(-o[2],0,o[0])
        for j in range(1,6):
            w=3.4*s*(1-j/6.6)
            for k_ in(-1,1):P_.append(prick(pts[j],nrm(sd*k_+o*.55-V(0,.12,0)),w+1.6*s,1.*s,mat,.75))
        P_.append(prick(pts[0],nrm(pts[-1]-pts[0]),l*.9,.7*s,mat,.7))
    return P_
def blades(x,z,s=1.,seed=0,mat='leaf',n=9,y=0.):
    g=G(seed);return [prick(V(x+g.uniform(-2.4,2.4)*s,y,z+g.uniform(-2,2)*s),nrm(V(g.uniform(-.5,.5),1,g.uniform(-.4,.5))),g.uniform(6,12)*s,.95*s,mat,.62) for _ in range(n)]
def toad(x,y,z,h,r,capm='red',st='page',dots=True):
    P_=[c((x,y,z),(x+.3,y+h,z),r*.3,st,r*.24),k((x+.3,y+h+r*.85,z),(x+.3,y+h-r*.12,z),r*.22,r,capm,curve=.5)]
    if dots:P_+=[E(V(x+.3+np.cos(a)*r*.5,y+h+r*.45,z+np.sin(a)*r*.5),(r*.15,r*.1,r*.15),m('white')) for a in(.6,1.9,3.4,5.)]
    return P_
def shelf_f(x,y,z,r,n,mat='must'):   # flat mushrooms that grow out of bark, n = the way out
    n=nrm(V(*n));return [E(V(x,y,z)+n*r*.3,(r,r*.28,r),m(mat)),E(V(x,y-.5*r*.3,z)+n*r*.25,(r*.86,r*.2,r*.86),m('page'))]
def bloom(x,y,z,s=1.,mat='white',eye='sun'):return [E(V(x+np.cos(a)*1.5*s,y,z+np.sin(a)*1.5*s),(1.2*s,.7*s,1.2*s),m(mat)) for a in np.arange(5)*1.257]+[e(x,y+.4*s,z,.8*s,eye)]
def flowers(x,z,s=1.,seed=0,mat='white',n=4,eye='sun'):
    g=G(seed);P_=blades(x,z,s*.7,seed,'leaf',6)
    for i in range(n):a,b_=x+g.uniform(-4,4)*s,z+g.uniform(-2.6,3)*s;h=g.uniform(5,9)*s;P_+=[c((a,0,b_),(a+.4,h,b_+.2),.35,'leafD')]+bloom(a+.4,h,b_+.2,s*.95,mat,eye)
    return P_
def pebbles(seed,R0,R1,mat,n=5):
    g=G(seed);P_=[]
    for _ in range(n):a=g.uniform(0,6.28);r=g.uniform(1.5,3.2);q=g.uniform(R0,R1);P_+=[rock(V(np.cos(a)*q,r*.45,np.sin(a)*q),r,mat,int(g.randint(99)),(1.2,.7,1))]
    return P_
def grown(ar,x,z,seed,s=1.):   # what grows beside it in this area
    if ar==1:return [fern,flowers][seed%2](x,z,s,seed)
    if ar==2:return blades(x,z,s,seed,'thatch',10)
    if ar==3:return toad(x,0,z,6*s,3.*s,'g_blue2','white',False)+toad(x+4*s,0,z+2,3.6*s,2.*s,'g_blue2','white',False)
    if ar==4:return toad(x,0,z,7*s,3.*s,'g_vio','page',False)+blades(x+3,z,s*.8,seed,'purpleD',6)
    if ar==5:return flowers(x,z,s,seed,'ember' if seed%2 else 'white',4)
    return [shard(V(x+a,-1,z+b_),V(a*.06,1,b_*.06),l*s,2.1*s,q) for a,b_,l,q in((0,0,13,'gem'),(4,2,8,'gem'),(-3,3,7,'g_star'))]
# ---- the shapes. Every one keeps the width of the old one, because you walk around it
def B_(ar,i):   # boulders
    AR[0]=ar;a,b_=STONE[ar];t=TOP[ar][0];se=ar*17+i;P_=[]
    if i==0:P_=stone((-2,11,-1),19,a,se,(1.05,.86,.9),12,top=t)+stone((14,5,8),9,b_,se+1,(1.1,.8,1),9)+grown(ar,-15,10,se)+pebbles(se,19,25,b_,4)
    if i==1:P_=stone((3,16,-2),16,a,se,(.92,1.5,.8),10,top=t,cover=.6,lean=.12)+stone((-13,6,5),10,a,se+2,(1.2,.75,1),9,top=t)+grown(ar,12,10,se)+pebbles(se,18,24,a,3)   # a tall one that leans
    if i==2:P_=stone((0,4,0),20,b_,se,(1.05,.36,.86),12)+stone((-2,11.5,-2),16,a,se+3,(1.1,.36,.85),11)+stone((3,18,-1),11.5,b_,se+5,(1.15,.38,.95),10,top=t,cover=.35)+grown(ar,-17,9,se+1)+pebbles(se,20,25,a,3)   # flat beds on top of each other
    if i==3:P_=stone((-9,10,-2),13,a,se,(.9,1.15,1.1),12,top=t,lean=-.16)+stone((9,9,1),12.5,a,se+4,(.85,1.05,1.1),12,top=t,lean=.2)+grown(ar,0,9,se,.85)+pebbles(se,16,22,b_,5)   # split in two, with something growing in the gap
    if i==4:   # many small ones
        g=G(se)
        for x,z,r in((-12,-3,9),(3,-6,10.5),(14,1,7.5),(-4,6,8),(8,10,5.5),(-15,9,5)):P_+=stone((x,r*.42,z),r,a if g.rand()<.6 else b_,int(g.randint(999)),(1.1,.82,1),9,top=t if r>7.8 else None,cover=.62)
        P_+=grown(ar,17,9,se,.8)
    if ar==5 and i<4:P_+=[E(V(x,y,z),(1.1,.8,.8),m('gold')) for x,y,z in((-6,8,15.5),(-3,11,15),(6,6,15))][:0]
    return P_
def L_(ar,i):   # fallen wood
    AR[0]=ar;a,b_,w=BK[ar];t=TOP[ar][0];P_=[]
    if i==0:P_=bark([(-27,7,1),(-8,7.4,-1),(10,7,1),(27,6.4,3)],[7.6,7.,6.6,5.8],a,1,moss=[(.18,.62,1.05),(.72,.9,.8)],hollow=True,ends=(w,w))+bark([(8,10,0),(12,18,4),(13,24,5)],[2.4,1.7,1.2],a,2,9,ends=(None,w))+shelf_f(-4,6,6.6,3.4,(0,.1,1))+shelf_f(1,9,6.6,2.6,(0,.1,1))+shelf_f(-9,9.4,6.,2.2,(0,.1,1))+grown(ar,-24,11,3,.8)
    if i==1:   # a tree the wind pushed over, with its roots in the air
        P_=bark([(-16,11,0),(2,9,1),(20,7,2),(31,5.6,3)],[8.2,6.8,5.6,4.4],a,4,ends=(None,w),moss=[(.3,.75,.95)]);g=G(5);P_+=stone((-20,11,0),12,'dirtC' if ar!=4 else b_,9,(.42,1.05,1.),8)
        for j in range(9):q=j/9*6.28+.2;l=g.uniform(8,13);P_+=[cane([V(-19,11,0),V(-22.5,11+np.sin(q)*9,np.cos(q)*9),V(-24+g.uniform(-3,2),max(1.,11+np.sin(q+.2)*(9+l*.7)),np.cos(q+.2)*(9+l*.7))],1.1,a,5)]
        P_+=bark([(12,11,2),(15,18,-2),(14,23,-4)],[1.9,1.3,.9],a,6,8,ends=(None,w))+grown(ar,10,13,2,.9)
    if i==2:   # cut and stacked, somebody will come back for it
        g=G(8)
        for x,y in((-13,5.4),(-2,5.4),(9,5.4),(-7.6,14.4),(3.4,14.4),(-2.2,23)):q=g.uniform(4.7,5.6);dz=g.uniform(-1.6,1.6);P_+=bark([(x,y,-13+dz),(x+.3,y,13+dz)],[q,q*.96],a if g.rand()<.6 else b_,int(g.randint(99)),16,step=6.,ends=(w,w))
        P_+=[b(-20,7,0,2.6,15,2.6,b_,.6,RZ(6)),b(16,7,0,2.6,15,2.6,b_,.6,RZ(-6))]+grown(ar,21,8,6,.7)
    if i==3:   # broken in two, one half leaning on a stone
        P_=bark([(-28,5.6,4),(-12,6,2),(-1,6.4,0)],[5.6,6.2,6.4],a,11,ends=(w,None),moss=[(.25,.8,.95)])+bark([(3,7,-1),(16,12,-3),(28,16,-4)],[6.3,5.4,4.6],a,12,ends=(None,w))+stone((22,5,-3),9,STONE[ar][0],33,(1.1,.8,1),9,top=t);g=G(3)
        for j in range(7):P_+=[prick(V(-1,6.4+g.uniform(-4,4),g.uniform(-4,4)),nrm(V(1,g.uniform(-.2,.4),0)),g.uniform(4,9),1.4,w),prick(V(3.4,7+g.uniform(-4,4),g.uniform(-4,3)),nrm(V(-1,g.uniform(-.3,.3),0)),g.uniform(3,7),1.4,w)]
        P_+=grown(ar,6,10,4,.9)
    return P_
def roots(a,r,se,n=7,l=13):
    g=G(se);P_=[]
    for j in range(n):q=j/n*6.28+g.uniform(-.25,.25);o=V(np.cos(q),0,np.sin(q));L=g.uniform(.8,1.2)*l;P_+=bark([o*r*.55+V(0,7,0),o*(r+L*.3)+V(0,3.,0),o*(r+L)+V(g.uniform(-2,2),-.6,g.uniform(-2,2))],[r*.42,r*.3,.8],a,j,8,ends=(None,None),step=4.)
    return P_
def S_(ar,i):   # stumps
    AR[0]=ar;a,b_,w=BK[ar];t=TOP[ar][0];P_=[]
    if i==0:P_=bark([(0,-1,0),(0,6,0),(.6,13,0)],[12.4,10.2,9.8],a,1,26,ends=(None,w),step=3)+roots(a,9.6,2)+shelf_f(-8.5,7,6,3.,(-.8,.1,.6))+shelf_f(-6,10,7.6,2.3,(-.5,.1,.8))+grown(ar,13,9,2,.8)
    if i==1:   # snapped off high up, splinters and a hole
        P_=bark([(0,-1,0),(-.6,14,0),(1.6,30,-1)],[9.8,7.,6.3],a,3,20,ends=(None,None))+roots(a,7,4,6,11);g=G(6)
        for j in range(12):q=j/12*6.28;P_+=[prick(V(1.6+np.cos(q)*4.4,29,-1+np.sin(q)*4.4),nrm(V(np.cos(q)*.12,1,np.sin(q)*.12)),g.uniform(6,17) if np.cos(q)<.3 else g.uniform(3,8),2.2,w if j%2 else a)]
        P_+=[E(V(0,18,6.7),(2.6,3.6,1.4),m('dark'))]+bark([(1,20,0),(9,26,2),(13,34,1)],[2.2,1.5,.9],a,8,8,ends=(None,w))+[e(1.6,29,-1,4.6,b_)]+grown(ar,-12,9,4,.9)
    if i==2:P_=bark([(0,-1,0),(0,4,0),(0,8,0)],[14.4,12.6,12.2],a,9,28,ends=(None,w),step=2.5,)+roots(a,11,7,8,10)+stone((-3,8.6,-3),8.4,t if ar!=2 else 'moss',5,(1.2,.24,1),8)+(toad(6,8,3,5,2.6)+toad(9.4,8,-1,3.4,1.8) if ar<4 else toad(6,8,3,5,2.6,'g_vio','page',False))+blades(2,-6,.8,4,'leaf' if ar<4 else 'purpleD',8,8)   # low and old, a small garden
    if i==3:   # used for chopping: marks on top, split wood around it
        P_=bark([(0,-1,0),(0,7,0),(0,15,0)],[10.6,9.4,9.5],b_,12,24,ends=(None,w),step=3)+roots(b_,8.4,9,5,8)+[b(x,15.6,z,l,.3,.6,b_,.1,RY(q)) for x,z,l,q in((-1,1,9,20),(1,-2,7,-30),(2,3,6,70))]
        for x,z,q in((15,9,20),(-14,8,-35),(12,-9,60),(18,2,80)):R_=RY(q);P_+=[raw(V(x,2.6,z),(np.array([[-7,-2.6,-3],[-7,-2.6,3],[-7,2.8,0],[7,-2.6,-3],[7,-2.6,3],[7,2.8,0]]*1)@R_.T)[ix_],np.repeat(((nn_/np.linalg.norm(nn_,axis=1,keepdims=True))@R_.T),3,0),np.arange(24).reshape(8,3),mt_,np.full(24,1.)) for ix_,nn_,mt_ in(WEDGE,)]
    return P_
def wedge():
    v=np.array([[-7,-2.6,-3],[-7,-2.6,3],[-7,2.8,0],[7,-2.6,-3],[7,-2.6,3],[7,2.8,0]],float);F=[(0,1,2),(3,5,4),(0,3,4),(0,4,1),(1,4,5),(1,5,2),(2,5,3),(2,3,0)];ix=[];nn=[]
    for t in F:
        n=np.cross(v[t[1]]-v[t[0]],v[t[2]]-v[t[0]]);o=n@v[list(t)].mean(0);n_=n if o>0 else -n;ix+=list(t if o<0 else (t[0],t[2],t[1]));nn.append(n_)
    return np.array(ix),np.array(nn),'wood'
WEDGE=wedge()
def cairn(i):   # stones somebody piled up to show the way
    AR[0]=2;P_=[];y=0;g=G(40+i)
    for j,r in enumerate([(12,9.6,7.6,5.4,3.4),(11,10,6,4.4)][i%2]):P_+=stone((g.uniform(-1.3,1.3),y+r*.42,g.uniform(-1,1)),r,'stoneA' if j%2 else 'stoneB',60+i*9+j,(1.12,.5,1),9,top='white' if j in(0,3) else None);y+=r*.82
    return P_+pebbles(i,13,18,'stoneB',4)+(grown(2,-12,8,3) if i else [])
def bush(i):   # low mountain bushes with berries
    g=G(90+i);P_=[]
    for j in range(9):a=g.uniform(0,6.28);q=g.uniform(0,10);x,z=np.cos(a)*q,np.sin(a)*q*.8;r=g.uniform(5,7.4);y=r*.7+(10-q)*.5;P_.append(E(V(x,y,z),(r,r*.8,r),m('mossr' if i else 'leafD')));P_+=[prick(V(x,y,z)+d*r*.6,d,g.uniform(4,6),1.5,'leafD' if j%2 else 'moss') for d in [nrm(V(*g.uniform(-1,1,3))+V(0,.5,0)) for _ in range(9)]]+[e(x+g.uniform(-4,4),y+r*.6,z+r*.6,1.15,'red' if not i else 'white') for _ in range(2)]
    return P_
def shards(i):   # pieces of the star that fell
    AR[0]=6;g=G(70+i);P_=stone((0,3,0),13,'night' if i else 'stoneK',80+i,(1.2,.4,1),10)
    for j in range(6 if i else 4):a=j*1.1+i;q=g.uniform(3,9);l=g.uniform(12,24) if j else 30;P_+=[shard(V(np.cos(a)*q,0,np.sin(a)*q*.8),V(np.cos(a)*.4,1,np.sin(a)*.3),l,3.6,['gem','vshard','g_star'][j%3 if i else j%2])]
    return P_+pebbles(i+5,15,20,'gem',4)
J2={}
for a in range(1,7):
    for i in range(5):J2[f'boulder{a}_{i}']=(B_,(a,i),20)
for a in(1,2,4):
    for i in range(4):J2[f'snag{a}_{i}']=(S_,(a,i),14)
for a in(1,2):
    for i in range(4):J2[f'log{a}_{i}']=(L_,(a,i),(33,8))
for i in range(2):J2.update({f'cairn_{i}':(cairn,(i,),14),f'bush_{i}':(bush,(i,),12),f'starbit_{i}':(shards,(i,),13)})
PR.J.update(J2)
if __name__=='__main__':
    w=[n for n in J2 if not what or any(n==q or (q.endswith('*') and n.startswith(q[:-1])) for q in what)]
    with Pool(4) as p:
        for r in p.imap_unordered(job,w,chunksize=1):print(*r,flush=True)
