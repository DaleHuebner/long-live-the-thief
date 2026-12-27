# Turns the drawn shapes (signed distance primitives) into triangle meshes with bones and palette ids.
import sys,os,json,struct,zlib
sys.path.insert(0,'/home/user/bake/all')
import numpy as np
from skimage.measure import marching_cubes
from eng import P,V,nrm,rot,frame
OUT='/home/user/game/data/mesh/'
LITE=[False]
CO=[1.]   # more than 1 makes coarser meshes
def grad(p,q,e=.04):
    g=np.stack([p.f(q+np.eye(3)[i]*e)-p.f(q-np.eye(3)[i]*e) for i in range(3)],-1);g=np.nan_to_num(g);n=np.linalg.norm(g,axis=-1,keepdims=True);return g/np.maximum(n,1e-9)
def grid_tri(nu,nv,wrap=True):   # nu around, nv rings
    i=np.arange(nu);j=np.arange(nv-1);I,J=np.meshgrid(i,j);a=J*nu+I;b=J*nu+(I+1)%nu;c=(J+1)*nu+I;d=(J+1)*nu+(I+1)%nu
    if not wrap:k=I<nu-1;a,b,c,d=a[k],b[k],c[k],d[k]
    return np.concatenate([np.stack([a.ravel(),b.ravel(),c.ravel()],-1),np.stack([b.ravel(),d.ravel(),c.ravel()],-1)])
def ball(r,seg):
    r=np.asarray(r,float);nu=max(6,int(round(2*np.pi*r.max()/seg)));nv=max(4,nu//2+1);nu=min(nu,64);nv=min(nv,33)
    t=np.linspace(0,np.pi,nv);a=np.arange(nu)/nu*2*np.pi;T,A=np.meshgrid(t,a,indexing='ij');v=np.stack([np.sin(T)*np.cos(A),np.cos(T),np.sin(T)*np.sin(A)],-1).reshape(-1,3)*r;return v,grid_tri(nu,nv)
def iris(r,at,size,off,nu=22,nr=4):   # rings of points on the ball, lifted by off
    a=np.arange(nu)/nu*2*np.pi;t=np.linspace(.02,1,nr+1);T,A=np.meshgrid(t,a,indexing='ij');q=at+np.stack([np.cos(A)*T*size[0],np.sin(A)*T*size[1]],-1).reshape(-1,2)
    k=np.linalg.norm(q/r[:2],axis=1);q=q*np.minimum(1,.985/np.maximum(k,1e-9))[:,None];z=r[2]*np.sqrt(np.maximum(1-((q/r[:2])**2).sum(1),0));v=np.c_[q,z];n=v/(r*r);n/=np.linalg.norm(n,axis=1,keepdims=True);return v+n*off,grid_tri(nu,nr+1)
def caps(a,b,r1,r2,seg,ls):
    L=np.linalg.norm(b-a)
    if L<1e-6:v,f=ball([r1]*3,seg);return v+a,f
    d=(b-a)/L;x=nrm(np.cross(d,V(.31,.17,.93) if abs(d[2])<.9 else V(1,0,0)));z=np.cross(d,x);R=max(r1,r2);nu=int(np.clip(round(2*np.pi*R/seg),6,48));nc=max(2,nu//5);rs=[];n=max(1,int(np.ceil(L/ls)))
    for t in np.linspace(-np.pi/2,0,nc+1):rs.append((np.sin(t)*r1,np.cos(t)*r1))
    for u in np.linspace(0,1,n+1)[1:]:rs.append((L*u,r1+(r2-r1)*u))
    for t in np.linspace(0,np.pi/2,nc+1)[1:]:rs.append((L+np.sin(t)*r2,np.cos(t)*r2))
    an=np.arange(nu)/nu*2*np.pi;h=np.array(rs);v=a+d*h[:,None,:1]+(x*np.cos(an)[:,None]+z*np.sin(an)[:,None])[None]*h[:,None,1:2];return v.reshape(-1,3),grid_tri(nu,len(rs))
def box(h,rd,seg):
    h=np.maximum(np.asarray(h,float),1e-3);rd=min(rd,h.min()*.999);V_=[];F_=[];o=0
    if LITE[0]:ax=lambda k:np.unique(np.array([-h[k],-(h[k]-rd),h[k]-rd,h[k]]).round(5))
    else:ax=lambda k:np.unique(np.concatenate([[-h[k],-(h[k]-rd*.3),-(h[k]-rd)],np.linspace(-(h[k]-rd),h[k]-rd,max(2,int(np.ceil(2*(h[k]-rd)/seg))+1)),[h[k]-rd,h[k]-rd*.3,h[k]]]).round(5))
    for k in range(3):
        i,j=[q for q in range(3) if q!=k];A,B_=np.meshgrid(ax(i),ax(j))
        for s in(-1,1):
            p=np.zeros((A.size,3));p[:,i]=A.ravel();p[:,j]=B_.ravel();p[:,k]=s*h[k];inn=np.clip(p,-(h-rd),h-rd);d=p-inn;p=inn+d/np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-9)*rd;V_.append(p);F_.append(grid_tri(A.shape[1],A.shape[0],False)+o);o+=len(p)
    return np.concatenate(V_),np.concatenate(F_)
def cone(kd,seg,ls):
    _,L,rt,rb,folds,amp,sq,ph,curve=kd;R=max(rt,rb)+amp;nu=int(np.clip(max(2*np.pi*R/seg,folds*8),10,110));n=max(2,int(np.ceil(L/ls)))
    if curve!=1:n=max(n,6)
    h=np.linspace(0,1,n+1);a=np.arange(nu)/nu*2*np.pi;Hh,A=np.meshgrid(h,a,indexing='ij');r=rt+(rb-rt)*Hh**curve+amp*Hh*np.cos(folds*A+ph)
    v=np.stack([r*np.cos(A),(.5-Hh)*L,r*np.sin(A)*sq],-1).reshape(-1,3);f=grid_tri(nu,n+1);vs=[v];fs=[f];o=len(v)
    for row,y in((0,L/2),(n,-L/2)):   # caps, with rings so that patterns still show
        rr=v[row*nu:(row+1)*nu];m=max(1,int(np.ceil(R/ls)));c=V(0,y,0);rings=[c+(rr-c)*t for t in np.linspace(1,.02,m+1)];q=np.concatenate(rings);vs.append(q);fs.append(grid_tri(nu,m+1)+o);o+=len(q)
    return np.concatenate(vs),np.concatenate(fs)
def mesh_mc(p,cell0,plain):
    R=p.rad;n=26;g=np.linspace(-R,R,n);h=g[1]-g[0];X=np.stack(np.meshgrid(g,g,g,indexing='ij'),-1).reshape(-1,3);d=np.nan_to_num(p.f(X),nan=9.);k=d<h*1.25
    if not k.any():return None
    inr=max(-np.nanmin(d),.05);lo=X[k].min(0)-h*.8;hi=X[k].max(0)+h*.8;ext=hi-lo
    # refine the inner radius on the shape itself
    X2=X[k][np.argsort(d[k])[:400]];j=np.random.RandomState(0).uniform(-h/2,h/2,(len(X2)*4,3));inr=max(inr,-np.nanmin(np.nan_to_num(p.f(np.repeat(X2,4,0)+j),nan=9.)))
    cell=np.clip(inr*.42,.2,cell0 if plain else min(cell0,.62))*CO[0];s=np.sort(ext);cell=max(cell,(np.prod(ext)/4.5e6)**(1/3),np.sqrt(s[2]*s[1]/7000) if not plain else np.sqrt(s[2]*s[1]/3500));cell=min(cell,max(inr*1.2,.2));cell=max(cell,(np.prod(ext)/1.2e7)**(1/3))
    ns=np.ceil(ext/cell).astype(int)+1;ax=[lo[i]+np.arange(ns[i])*cell for i in range(3)];D=np.empty(ns,np.float32)
    YZ=np.stack(np.meshgrid(ax[1],ax[2],indexing='ij'),-1)
    st=max(1,int(4e5/YZ[...,0].size))
    for a in range(0,ns[0],st):
        b=min(ns[0],a+st);q=np.empty((b-a,*YZ.shape[:2],3));q[...,0]=ax[0][a:b,None,None];q[...,1:]=YZ;D[a:b]=np.nan_to_num(p.f(q),nan=9.)
    D[[0,-1]]=np.maximum(D[[0,-1]],.01);D[:,[0,-1]]=np.maximum(D[:,[0,-1]],.01);D[:,:,[0,-1]]=np.maximum(D[:,:,[0,-1]],.01)
    if D.min()>=0:return None
    v,f,_,_=marching_cubes(D,0.);v=v*cell+lo
    for _ in range(2):   # pull the points onto the exact skin
        d=np.nan_to_num(p.f(v));v=v-grad(p,v)*np.clip(d,-cell*.5,cell*.5)[:,None]*.8
    return v,f
def fix_wind(v,n,f):
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);s=(fn*(n[f].sum(1))).sum(1);return np.where((s>0)[:,None],f[:,[0,2,1]],f)
def polygonise(p,det=1.):
    r=polygonise_(p,det);c=getattr(p,'clip',None)
    if r is None or c is None:return r
    v,n,f,mt=r;k=(~c(v))[f].all(1);return (v,n,f[k],mt[k]) if k.any() else None
def polygonise_(p,det=1.):
    """-> world vertices, normals, triangle list, material id per triangle"""
    kd=getattr(p.f,'kind',None);plain=not callable(p.mat);ls=99. if plain else .62*CO[0];v=None
    if kd and kd[0]=='T':return p.c+kd[1],kd[2],fix_wind(kd[1],kd[2],kd[3]),np.full(len(kd[3]),int(p.mat))
    if kd:
        if kd[0]=='E':
            r=np.array(kd[1],float);seg=kd[2] if len(kd)>2 else np.clip(r.max()*.5,.45,1.7)*det*CO[0] if plain else .62*CO[0];v,f=ball(r,seg)
        elif kd[0]=='I':v,f=iris(*kd[1:])
        elif kd[0]=='C':
            r=max(kd[3],kd[4]);seg=np.clip(r*.85,.4,1.6)*det*CO[0] if plain else .62*CO[0];v,f=caps(kd[1],kd[2],max(kd[3],.01),max(kd[4],.01),seg,ls)
        elif kd[0]=='B':v,f=box(kd[1],kd[2],99. if plain else .62*CO[0])
        elif kd[0]=='K':v,f=cone(kd,1.4*det if plain else .62,3. if plain else .62)
    if v is None:
        r=mesh_mc(p,1.15*det,plain)
        if r is None:return None
        v,f=r
    f=f[(np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1)>1e-7)]
    if not len(f):return None
    ok=np.isfinite(v).all(1);f=f[ok[f].all(1)];v=np.nan_to_num(v)
    if not len(f) or not np.isfinite(p.c).all():return None
    n=grad(p,v)
    if kd and kd[0]=='K':   # sharp rim: the slope is not defined on the edge, take it a little inside
        n2=grad(p,v*np.array([.985,.97,.985]));bad=np.abs(np.abs(v[:,1])-kd[1]/2)<1e-3;n[bad]=n2[bad]
    # outward winding (clockwise seen from outside, as Godot wants)
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);s=(fn*(n[f].sum(1))).sum(1);f=np.where((s>0)[:,None],f[:,[0,2,1]],f)
    if plain:mt=np.full(len(f),int(p.mat))
    else:
        c=v[f].mean(1)-n[f].mean(1)*.03;mt=np.asarray(p.mat(c)).astype(int)*np.ones(len(f),int)
    return p.c+v@p.R.T,n@p.R.T,f,mt
def tone(p,v,n):   # hair: light along the back of a lock, dark along its sides
    kd=getattr(p.f,'kind',None)
    if kd and kd[0]=='T':return kd[4].copy()
    if getattr(p,'tonefn',None):return p.tonefn((v-p.c)@p.R)
    r=getattr(p,'round_',None)
    if r is None:return None
    if r[0] is None:return np.interp(1-np.abs(n@p.axis),[0,.22,.55,1],[-1.6,-1.2,.6,1.35])+r[1]   # a strand of a braid: dark where it meets the next one
    o=np.asarray(r[0],float)
    o=o/max(np.linalg.norm(o),1e-9);return np.interp(n@o,[-1,-.1,.35,.72,1],[-1.6,-1.5,-.7,.85,1.4])+r[1]
class Model:
    """collects parts -> arrays"""
    def __init__(s,names):s.names=names;s.parts={};s.bones=[]
    def add(s,part,prims,bonefn,occl=None,det=1.,cull=True,dedup=True):
        """bonefn(prim, verts)-> (idx [n,4], w [n,4], rigidkey or None)"""
        data=[]
        for p in prims:
            r=polygonise(p,det)
            if r is None:continue
            bi,bw,key=bonefn(p,r[0]);data.append((p,*r,bi,bw,key))
        occl=prims if occl is None else occl
        for p,v,n,f,mt,bi,bw,key in data:
            # shade in corners
            ao=np.ones(len(v));q=v+n*1.3;q2=v+n*3.2;c0=v.mean(0);r0=np.linalg.norm(v-c0,axis=1).max();hid=np.zeros(len(f),bool);tc=v[f].mean(1)
            own=tone(p,v,n)
            for o in (occl if own is None else ()):
                if np.linalg.norm(o.c-c0)>o.rad+r0+3.4 or getattr(o,'nocast',False):continue
                k=((q-o.c)**2).sum(1)<(o.rad+1.4)**2
                if k.any():ao[k]=np.minimum(ao[k],np.clip(np.nan_to_num(o.d(q[k]),nan=1.3)/1.3,0,1))
                if o is not p:
                    k=((q2-o.c)**2).sum(1)<(o.rad+.4)**2
                    if k.any():ao[k]=np.minimum(ao[k],.45+.55*np.clip(np.nan_to_num(o.d(q2[k]),nan=2)/2.,0,1))
            if own is not None:ao=own
            elif getattr(p,'tone',None) is not None:ao=ao*0+p.tone
            if cull:
                for o,*_r in data:
                    if o is p or _r[-1]!=key or key is None:continue
                    if np.linalg.norm(o.c-c0)>o.rad+r0:continue
                    k=np.where(~hid&(((tc-o.c)**2).sum(1)<o.rad**2))[0]
                    if len(k):
                        t=v[f[k]];dd=np.nan_to_num(o.d(t.reshape(-1,3)),nan=1.).reshape(-1,3).max(1);hid[k[dd<-.10]]=True
            f=f[~hid];mt=mt[~hid]
            if not len(f):continue
            # one vertex set per material so that colors stay flat
            for g in np.unique(mt):
                ff=f[mt==g];u,inv=np.unique(ff,return_inverse=True);s._put(part,v[u],n[u],ao[u],g,bi[u],bw[u],inv.reshape(-1,3))
    def _put(s,part,v,n,ao,g,bi,bw,f):s.parts.setdefault(part,[]).append((v,n,ao,g,bi,bw,f))
    def save(s,name,pal,extra=None):
        head={'bones':s.bones,'parts':{},**(extra or {})};blob=b'';tot=0
        for part,L in s.parts.items():
            o=0;fs=[];
            for x in L:fs.append(x[6]+o);o+=len(x[0])
            v=np.concatenate([x[0] for x in L]);n=np.concatenate([x[1] for x in L]);ao=np.concatenate([x[2] for x in L]);g=np.concatenate([np.full(len(x[0]),pal[s.names[x[3]]]) for x in L]);bi=np.concatenate([x[4] for x in L]);bw=np.concatenate([x[5] for x in L]);f=np.concatenate(fs)
            ar=[np.round(v*256)/256,np.round(n*64)/64,np.stack([g+.5,np.round(ao*32)/32],-1)];a=[x.astype('<f4').tobytes() for x in ar]+[bi.astype('<i4').tobytes(),(np.round(bw*64)/64).astype('<f4').tobytes(),f.astype('<i4').tobytes()]
            raw=b''.join(a);z=zlib.compress(raw,6);head['parts'][part]={'nv':len(v),'ni':int(f.size),'off':len(blob),'len':len(z),'raw':len(raw)};blob+=z;tot+=len(f)
        h=json.dumps(head).encode();os.makedirs(os.path.dirname(OUT+name),exist_ok=True)
        with open(OUT+name+'.msh','wb') as w:w.write(struct.pack('<I',len(h))+h+blob)
        return tot,len(h)+len(blob)
def rigid(i):
    def g(p,v):b=np.zeros((len(v),4),int);b[:,0]=i;w=np.zeros((len(v),4));w[:,0]=1;return b,w,i
    return g
def soft(n,W):   # W: [verts, bones] -> best four
    k=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,k,1);w[w<.02]=0;w=w/np.maximum(w.sum(1,keepdims=True),1e-9);return k,w
