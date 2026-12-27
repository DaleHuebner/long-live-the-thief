# higher-detail renderer: more tones, metal shine, soft corner shading
from eng import *
def render2(prims,yaw=38,tilt=10,W=208,H=192,ox=0,oy=0,ss=3,light=(-.38,.72,.68),scale=2.76,metal=(),noao=()):
    Rc=rot(yaw,0,0);t=np.radians(tilt);right=V(1,0,0)@Rc;up=V(0,np.cos(t),-np.sin(t))@Rc;back=V(0,np.sin(t),np.cos(t))@Rc
    n=W*ss;m=H*ss;u=((np.arange(n)+.5)/ss-W/2-ox)/scale;v=(H/2-(np.arange(m)+.5)/ss-oy)/scale;U,Vv=np.meshgrid(u,v)
    Z=np.full((m,n),-1e9);M=np.zeros((m,n),int);N=np.zeros((m,n,3));ID=np.full((m,n),-1);PT=np.zeros((m,n,3))
    for pi,pr in enumerate(prims):
        cu,cv,cz=pr.c@right,pr.c@up,pr.c@back;ix=np.where(np.abs(u-cu)<pr.rad)[0];iy=np.where(np.abs(v-cv)<pr.rad)[0]
        if not len(ix) or not len(iy):continue
        sl=(slice(iy[0],iy[-1]+1),slice(ix[0],ix[-1]+1));o=(U[sl][...,None]*right+Vv[sl][...,None]*up+(cz+pr.rad+1)*back).reshape(-1,3)
        T=np.zeros(len(o));act=np.arange(len(o));hit=np.zeros(len(o),bool)
        mr=getattr(pr,'march',None)
        if mr is not None:T,hit=mr(o,back);act=act[:0]
        for _ in range(70 if mr is None else 0):
            d=np.nan_to_num(pr.d(o[act]-T[act][:,None]*back),nan=1.);hit[act]=np.abs(d)<.04;T[act]+=np.clip(d,-1,6)*pr.k
            act=act[(T[act]<2*pr.rad+2)&(np.abs(d)>=.04)]
            if not len(act):break
        shp=U[sl].shape;T=T.reshape(shp);hit=hit.reshape(shp);z=cz+pr.rad+1-T;w=hit&(z>Z[sl])
        if not w.any():continue
        p=(o.reshape(*shp,3)-T[...,None]*back)[w];e=.04
        g=np.stack([pr.d(p+np.eye(3)[i]*e)-pr.d(p-np.eye(3)[i]*e) for i in range(3)],-1);g/=np.maximum(np.linalg.norm(g,axis=-1,keepdims=True),1e-9)
        Z[sl][w]=z[w];N[sl][w]=np.stack([g@right,g@up,g@back],-1);ID[sl][w]=pi;PT[sl][w]=p;M[sl][w]=pr.mat(pr.loc(p)) if callable(pr.mat) else pr.mat
    hit=ID>=0;l=nrm(light);L=N@l;lc=l[0]*right+l[1]*up+l[2]*back;nn=N[hit];nc=nn[:,:1]*right+nn[:,1:2]*up+nn[:,2:]*back
    pts=PT[hit]+nc*.45;sh=np.zeros(len(pts),bool);ao=np.ones(len(pts));aop=PT[hit]+nc*1.3
    for pr in prims:
        rel=pr.c-pts;tt=rel@lc;perp=np.sqrt(np.maximum((rel*rel).sum(-1)-tt*tt,0));c=np.where((~sh)&(perp<pr.rad)&(tt>-pr.rad))[0] if not getattr(pr,'nocast',False) else ()   # light and effects throw no shadow
        if len(c):
            T=np.maximum(tt[c]-pr.rad,0)
            if getattr(pr,'shade',None) is not None:sh[c[pr.shade(pts[c],lc,T)]]=True
            for _ in range(26 if getattr(pr,'shade',None) is None else 0):
                d=np.nan_to_num(pr.d(pts[c]+T[:,None]*lc),nan=1.);sh[c[d<.04]]=True;T=T+np.clip(d,.1,6)*pr.k
        c=np.where(((pr.c-aop)**2).sum(-1)<(pr.rad+1.4)**2)[0]
        if len(c):ao[c]=np.minimum(ao[c],np.clip(np.nan_to_num(pr.d(aop[c]),nan=1.3)/1.3,0,1))
    S=np.zeros((m,n),bool);S[hit]=sh;A=np.ones((m,n));A[hit]=ao
    val=np.where(L>0,.40+.6*L,.40+.32*L);val=np.where(S,np.minimum(val,.42)-.04,val);val=val*(.74+.26*A)+.04*np.clip(N[...,1],-1,1)
    h=nrm(l+V(0,0,1));sp=np.clip(N@h,0,1);mt=np.isin(M,list(metal));val=np.where(mt,.47+(val-.5)*1.12+np.where(S,.0,.36)*sp**45,val)
    rim=np.clip(1-N[...,2],0,1)**3*np.clip(N[...,0]*.8+N[...,1]*.3,0,1);val=val+.16*rim
    g=lambda a:a.reshape(H,ss,W,ss,*a.shape[2:]).swapaxes(1,2).reshape(H,W,ss*ss,*a.shape[2:])
    M_,Z_,v_,h_,I_=g(M),g(Z),g(val),g(hit),g(ID);cov=h_.mean(-1);om=np.zeros((H,W),int);oz=np.full((H,W),-1e9);ov=np.zeros((H,W));oi=np.full((H,W),-1)
    for y,x in zip(*np.where(cov>=.45)):
        hh=h_[y,x];ms=M_[y,x][hh];b=np.bincount(ms).argmax();q=ms==b;om[y,x]=b;oz[y,x]=np.median(Z_[y,x][hh][q]);ov[y,x]=v_[y,x][hh][q].mean();oi[y,x]=np.bincount(I_[y,x][hh][q]).argmax()
    return om,oz,ov,oi
def up7(r,n=7):
    a=np.array([hx(c) for c in r]);t=np.linspace(0,len(a)-1,n);i=np.minimum(t.astype(int),len(a)-2) if len(a)>1 else None
    return a if i is None else a[i]+(a[i+1]-a[i])*(t-i)[:,None]
def paint2(om,oz,ov,oi,ramps,flat,clamp={},noline=(),soft=(),outline='#17111f',inner=.9,thr=(.30,.42,.54,.68,.85,.985)):
    H,W=om.shape;R={k:up7(v) for k,v in ramps.items()};im=np.zeros((H,W,4),np.uint8);op=om>0;band=np.digitize(ov,thr);ol=hx(outline)
    for k,(lo,hi) in clamp.items():band=np.where(om==k,np.clip(band,lo,hi),band)
    # clean single stray pixels inside one surface
    b2=band.copy()
    for y in range(1,H-1):
        for x in range(1,W-1):
            if op[y,x]:
                nb=[band[a,b] for a,b in((y-1,x),(y+1,x),(y,x-1),(y,x+1)) if om[a,b]==om[y,x]]
                if len(nb)>=3 and all(q!=band[y,x] for q in nb):b2[y,x]=int(np.median(nb))
    band=b2
    for y,x in zip(*np.where(op)):
        k=om[y,x];r=R[k];fl=k in flat;c=r[0] if fl else r[band[y,x]]
        if not fl:
            for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
                a,b=y+dy,x+dx
                if 0<=a<H and 0<=b<W and op[a,b] and om[a,b] not in flat and oi[a,b]!=oi[y,x]:
                    dz=oz[a,b]-oz[y,x]
                    if k in soft and om[a,b]==k and (dy,dx) not in((0,-1),(-1,0)):continue   # nose: shade only the side away from the light, and below
                    if dz>inner:c=(r[2] if om[a,b]==k else r[1]) if k in soft else r[0]*.7+ol*.3;break
                    if dz>.22 and om[a,b]!=k:c=r[max(band[y,x]-2,0)]
        im[y,x,:3]=np.clip(c,0,255);im[y,x,3]=255
    out=im.copy()
    for y in range(H):
        for x in range(W):
            if op[y,x]:continue
            nb=[(y+dy,x+dx) for dy,dx in((0,1),(1,0),(0,-1),(-1,0)) if 0<=y+dy<H and 0<=x+dx<W and op[y+dy,x+dx] and om[y+dy,x+dx] not in noline]
            if nb:out[y,x,:3]=R[om[nb[0]]][0]*.3+ol*.7;out[y,x,3]=255
    return Image.fromarray(out)
