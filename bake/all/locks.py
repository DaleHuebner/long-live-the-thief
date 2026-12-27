"""Hair made of single curved locks. Each lock is one smooth tube with a point, light along its back and dark along its sides,
so that every strand reads on its own, like in Dale's picture of the hair styles.
Places are given in head sizes from the middle of the head: x to the figure's left, y up, z to the front."""
import numpy as np
from eng import P,V,nrm,E,C,K,F
def m(n):
    import kit;return kit.ID[n]
rh,ry=7.3,7.5
S_=V(rh,ry,rh)
def curve(pts,n):   # smooth curve through the points, even steps
    p=np.asarray(pts,float);a=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);k=len(p)-1;o=[]
    for t in np.linspace(0,k,k*12+1):
        i=min(int(t),k-1);u=t-i;q=a[i:i+4];o.append(.5*(2*q[1]+(q[2]-q[0])*u+(2*q[0]-5*q[1]+4*q[2]-q[3])*u*u+(3*q[1]-q[0]-3*q[2]+q[3])*u**3))
    o=np.array(o);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];s=np.linspace(0,l[-1],n+1);return np.stack([np.interp(s,l,o[:,i]) for i in range(3)],1)
def tube(q,w,mat,H,flat=.78,tone=0.,nu=12,ridge=None,out=None,both=False):
    """q: points in the world, w: half width at each point, H: middle of the head (tells where outside is)"""
    q=np.asarray(q,float);w=np.maximum(np.asarray(w,float),.04);n=len(q);t=np.gradient(q,axis=0);t/=np.maximum(np.linalg.norm(t,axis=1,keepdims=True),1e-9)
    r=(q-H) if out is None else np.repeat(np.asarray(out,float)[None],n,0);o=r-(r*t).sum(1,keepdims=True)*t;g=np.linalg.norm(o,axis=1)
    j=int(np.argmax(g));o/=np.maximum(g[:,None],1e-9)
    for i in list(range(j+1,n))+list(range(j-1,-1,-1)):   # where a lock points straight out, keep the side it has next to it
        b_=o[i-1] if i>j else o[i+1];k=np.clip(g[i]/(.5*rh)-.2,0,1)*(o[i]@b_>0);v=o[i]*k+(b_-(b_@t[i])*t[i])*(1-k);o[i]=v/max(np.linalg.norm(v),1e-9)
    o/=np.maximum(np.linalg.norm(o,axis=1,keepdims=True),1e-9)
    for _ in range(2):o[1:-1]=(o[:-2]+o[1:-1]*2+o[2:]);o-=(o*t).sum(1,keepdims=True)*t;o/=np.maximum(np.linalg.norm(o,axis=1,keepdims=True),1e-9)
    x=np.cross(t,o);a=np.arange(nu)/nu*2*np.pi;ca,sa=np.cos(a),np.sin(a);th=w*flat;c0=q.mean(0)
    v=q[:,None]+o[:,None]*(ca[None,:,None]*th[:,None,None])+x[:,None]*(sa[None,:,None]*w[:,None,None])
    nn=o[:,None]*(ca[None,:,None]/flat)+x[:,None]*sa[None,:,None];dw=np.gradient(w)/np.maximum(np.linalg.norm(np.gradient(q,axis=0),axis=1),1e-6);nn=nn-t[:,None]*np.clip(dw,-1,1)[:,None,None];nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
    u=np.linspace(0,1,n);tn=np.interp(np.abs(ca) if both else ca,[-1,0.,.45,.82,1],[-1.9,-1.8,-1.35,.65,1.5])[None]+tone-.35*np.clip(1-u/.12,0,1)[:,None]
    if ridge is not None:tn=tn+ridge[:,None]
    v=np.concatenate([v.reshape(-1,3),q[:1]-t[:1]*w[0]*.5,q[-1:]+t[-1:]*w[-1]]);nn=np.concatenate([nn.reshape(-1,3),-t[:1],t[-1:]]);tn=np.r_[tn.ravel(),-.8,tn[-1].mean()]
    i=np.arange(nu);j=(i+1)%nu;f=[]
    for k in range(n-1):f+=[np.stack([k*nu+i,k*nu+j,(k+1)*nu+i],1),np.stack([k*nu+j,(k+1)*nu+j,(k+1)*nu+i],1)]
    f+=[np.stack([i,j,i*0+n*nu],1),np.stack([(n-1)*nu+i,(n-1)*nu+j,i*0+n*nu+1],1)]
    A=q[:-1]-c0;B_=q[1:]-q[:-1];L=np.maximum((B_*B_).sum(1),1e-9);r0,r1=th[:-1],th[1:]
    def fn(p):
        s=np.asarray(p,float);d=np.full(s.shape[:-1],99.)
        for k in range(len(A)):h=s-A[k];tt=np.clip(h@B_[k]/L[k],0,1);d=np.minimum(d,np.linalg.norm(h-tt[...,None]*B_[k],axis=-1)-(r0[k]+(r1[k]-r0[k])*tt))
        return d
    def tf(p):   # the same light and dark for a lock that was cut by a hat: p from the middle of the lock
        d=np.stack([np.linalg.norm(p-A[k]-np.clip((p-A[k])@B_[k]/L[k],0,1)[:,None]*B_[k],axis=1) for k in range(len(A))],1);k=d.argmin(1);h=p-A[k];tt=np.clip((h*B_[k]).sum(1)/L[k],0,1);e=h-tt[:,None]*B_[k];z=(o[k]*(1-tt[:,None])+o[k+1]*tt[:,None])
        c=(e*z).sum(1)/np.maximum(np.linalg.norm(e,axis=1),1e-6);return np.interp(np.abs(c) if both else c,[-1,0.,.45,.82,1],[-1.9,-1.8,-1.35,.65,1.5])+tone
    fn.kind=('T',v-c0,nn,np.concatenate(f),tn);p=P(c0,None,np.linalg.norm(v-c0,axis=1).max()+.3,fn,m(mat) if isinstance(mat,str) else mat,.8);p.locks=True;p.tonefn=tf;return p
def same(n,p):   # keep what a lock knows about its light when a hat cuts it
    for k in('tone','tonefn','round_','axis','locks','clip'):
        if hasattr(p,k):setattr(n,k,getattr(p,k))
    return n
def shape(w,n,base=.62,tip=.10,pw=2.6):u=np.linspace(0,1,n+1);return w*np.minimum(1,base+(1-base)*3.2*u)*(1-u**pw)+tip
def lock(f,mt,pts,w,base=.62,tip=.10,n=11,pw=3.2,tone=0.,flat=.78,out=None,both=False,wob=0.):   # one lock, w in head sizes
    pts=np.array([np.asarray(p,float) for p in pts])
    if wob:   # a little wave to the side, no two the same
        g=np.random.RandomState(int(abs(pts.sum())*1e4)%99991);k=np.arange(len(pts))/(len(pts)-1);sd=np.cross(np.gradient(pts,axis=0),pts);sd/=np.maximum(np.linalg.norm(sd,axis=1,keepdims=True),1e-6);pts=pts+sd*(wob*np.sin(k*np.pi*g.uniform(1.3,2.3)+g.uniform(0,6.3))*np.minimum(1,k*2))[:,None]
    q=f.H+curve(pts,n)*S_;f.a(tube(q,shape(w*rh,n,base,tip,pw),mt,f.H,flat,tone,12,None,out,both))
def rope(f,mt,pts,w,n=26,k=None,bead=0,tone=0.):   # a dreadlock: a rope of short rolls, now and then with a gold ring
    q=f.H+curve(pts,n)*S_;l=np.linalg.norm(np.diff(q,axis=0),axis=1).sum();k=k or max(3,round(l/(w*rh*2.1)));u=np.linspace(0,1,n+1);b=np.abs(np.sin(np.pi*k*u))**.8
    W_=w*rh*(.72+.34*b)*np.minimum(1,.75+1.5*u)*np.where(u>.94,.7,1);f.a(tube(q,W_,mt,f.H,.9,tone,10,-.75*(1-b)))
    if bead:i=int(n*bead);d=nrm(q[i+1]-q[i]);f.a(K(q[i]-d*.45,q[i]+d*.95,w*rh*1.28,w*rh*1.28,m('gold')))
def ball(f,mt,c,r,tone=0.,R=None):   # one round curl, light on the outside and dark where it meets the next one
    p=E(f.H+np.asarray(c)*S_,r,m(mt),R);p.round_=(np.asarray(c)*S_,tone);p.locks=True;f.a(p)
def cap(f,mt,k,cz,cy,off=(0,0,0),tone=-1.0,low=None):   # the dark hair below the locks
    r=np.array([rh*.9,ry,rh*.9])*k;e=E((0,0,0),r,0)
    def fn(q):
        d=np.maximum(e.f(q),-np.maximum(cz*rh-q[...,2],q[...,1]-cy*ry));return d if low is None else np.maximum(d,low*ry-q[...,1])
    p=F(f.H+V(*off),None,max(r)+.6,fn,m(mt),.7);p.tone=tone;f.a(p)
def plait(f,mt,pts,r,n=8,tie='gold',end=2.6,tone=0.,ring0=False):   # a braid: strands that cross left and right
    q=f.H+curve(pts,n)*S_
    for i in range(n+1):
        t=nrm(q[min(i+1,n)]-q[max(i-1,0)]);o=q[i]-f.H;o=o-(o@t)*t;o=nrm(o) if np.linalg.norm(o)>.5 else V(0,0,1);x=np.cross(t,o);s=r*(1-.34*i/n);k=(-1)**i;d=nrm(t*.80-x*k*.62);b=np.cross(d,o)
        p=E(q[i]+x*k*s*.34,(s*.70,s*1.12,s*.82),m(mt),np.stack([b,d,o],1));p.round_=(None,tone);p.locks=True;p.axis=t;f.a(p)
    d=nrm(q[-1]-q[-2]);e=q[-1]+d*r*.55
    f.a(K(e-d*.25,e+d*r*.55,r*.72,r*.70,m(tie)))
    for a in range(3):
        g=2.09*a+.4;x=nrm(np.cross(d,V(.3,.2,.9)));y=np.cross(d,x);z=(x*np.cos(g)+y*np.sin(g))*r;f.a(tube(np.array([e+d*r*.4+z*.12,e+d*(r*.4+end*.5)+z*.42,e+d*(r*.4+end)+z*.18]),[r*.40,r*.42,.08],mt,e,.9,tone,8,None,z))
def ring(f,c,r,w,axis,mat='gold'):
    from blib import torus
    f.a(torus(f.H+np.asarray(c)*S_,r,w,mat,axis))
