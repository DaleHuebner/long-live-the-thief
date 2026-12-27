import sys,time;from mobs0 import *
import rigs
def seg(s):a,b=s.split('>');A=[float(q) for q in a.split(',')];B=[float(q) for q in b.split(',')];return V(*A),V(*B[:3]),B[3] if len(B)>3 else 3.
def dist(p,a,b):d=b-a;t=np.clip((p-a)@d/max(d@d,1e-9),0,1);return np.linalg.norm(p-a-t[...,None]*d,axis=-1)
def autolegs(P_,M0,yh=None):
    """legs of beasts from the tagged pieces: -> names per tag, joints"""
    tg={}
    for p in P_:
        for t in getattr(p,'tag',()):
            if t[0] in('leg','fore','hind','paw','pleg','boot'):tg.setdefault(t,[]).append(p)
    big={t:g for t,g in tg.items() if t[0] in('leg','fore','hind','pleg')} or {t:g for t,g in tg.items() if t[0]=='paw'}
    if not big:return {},{}
    ctr={t:np.concatenate([M0[id(p)] for p in g]) for t,g in big.items()}
    bip=any(t[0]=='pleg' for t in big);J={};own={};zs=np.mean([v[:,2].mean() for v in ctr.values()])
    for t,v in ctr.items():
        side='R' if v[:,0].mean()<0 else 'L';foot=v[v[:,1]<v[:,1].min()+2.2]
        if bip:
            for t2,g2 in tg.items():
                if t2[0]=='boot' and abs(np.concatenate([M0[id(p)] for p in g2])[:,0].mean()-v[:,0].mean())<4:
                    foot=np.concatenate([M0[id(p)] for p in g2])
                    for p in g2:own[id(p)]=side
        A,B_=('leg'+side,'shin'+side) if bip else (('F' if v[:,2].mean()>zs else 'B')+side,('F' if v[:,2].mean()>zs else 'B')+side+'2')
        if t[0]=='paw':f=foot.mean(0);h=V(f[0]*.85,yh,f[2]*.8-(2 if A[0]=='F' else -2));k=(f+h)/2
        else:
            y0,y1=v[:,1].min(),v[:,1].max();up=v[v[:,1]>y1-(y1-y0)*.16];md=v[np.abs(v[:,1]-(y0+(y1-y0)*(.52)))<(y1-y0)*.07];h=up.mean(0);k=md.mean(0) if len(md) else (h+foot.mean(0))/2;f=foot.mean(0);h=h-V(0,(y1-y0)*.05,0)
        f=V(f[0],max(f[1]-.6,.4),f[2]);r=2.6 if not bip else 3.
        J[A]=(h,k,r*1.2);J[B_]=(k,f,r)
        for p in big[t]:own[id(p)]=A
    return J,own
def spider(P_,M0,name):
    """eight legs: each made of rods that share joints"""
    from bakelib import nrm
    J={};own={};legs=[]
    rods=[p for p in P_ if getattr(p.f,'kind',('',))[0]=='C' and abs(p.c[0])>8 and p.rad>5]
    up=[]
    for p in rods:
        k=p.f.kind;a=p.c+p.R@k[1];b=p.c+p.R@k[2];up.append((p,a,b))
    thigh=[(p,a,b) for p,a,b in up if min(abs(a[0]),abs(b[0]))<11 and np.linalg.norm(a-b)>9];i=0
    for p,a,b in thigh:
        if abs(a[0])>abs(b[0]):a,b=b,a
        low=[(q,c,d) if np.linalg.norm(c-b)<np.linalg.norm(d-b) else (q,d,c) for q,c,d in up if q is not p and min(np.linalg.norm(c-b),np.linalg.norm(d-b))<1.6]
        if not low:continue
        f=max(low,key=lambda t:np.linalg.norm(t[2]-b))[2]
        for _ in range(2):   # the needle below the shin belongs to the same leg
            more=[(c,d) if np.linalg.norm(c-f)<np.linalg.norm(d-f) else (d,c) for q,c,d in up if min(np.linalg.norm(c-f),np.linalg.norm(d-f))<1.6]
            far=max((e for _,e in more),key=lambda e:np.linalg.norm(e-b),default=f)
            if np.linalg.norm(far-b)<=np.linalg.norm(f-b)+1:break
            f=far
        if name=='loom-mother' and (a[2]>5 or f[1]>6):continue   # her arms and the frame on her back do not walk
        J['S%d'%i]=(a,b,2.);J['S%db'%i]=(b,f,2.);own[id(p)]='S%d'%i
        for q in P_:
            if id(q) in own:continue
            v=M0[id(q)]
            if np.linalg.norm(q.c-b)<3 and q.rad<4.5:own[id(q)]='S%db'%i
            elif dist(v,b,f).max()<2.6:own[id(q)]='S%db'%i
        i+=1
    return J,own
def jobm(a):
    mo,n=a;t0=time.time()
    try:
        P_,_,o=load(mo,n);M0={};keep=[]
        for p in P_:
            r=polygonise(p,2.)
            if r is not None:M0[id(p)]=r[0];keep.append(p)
        P_=keep
        if 'J' in o:kind=o['kind'];J={k:seg(s) for k,s in o['J'].items()};own={};yh=None
        else:
            q=rigs.R[n];kind=q[0];J={k:seg(s) for k,s in q[1].items()};yh=q[2] if len(q)>2 else None;own={}
            if kind=='spider':j2,own=spider(P_,M0,n);J.update(j2)
            elif kind=='quad' and 'FR' not in J or kind=='biped' and 'legR' not in J:j2,own=autolegs(P_,M0,yh);J.update(j2)
        if n=='nebula-seer':J['ring']=(V(0,42,0),V(0,46,0),3.)
        names=['root']+list(J);BI={k:i for i,k in enumerate(names)};fix=rigs.FIX.get(n,[])
        legs2=lambda A:[A,A+'2'] if A+'2' in J else ['leg'+A,'shin'+A] if 'leg'+A in J else [A]
        partner={'armR':'foreR','armL':'foreL','legR':'shinR','legL':'shinL','FR':'FR2','FL':'FL2','BR':'BR2','BL':'BL2','tail':'tail2','wingR':'wingR2','wingL':'wingL2','neck':'head','tail1':'tail2','tail2':'tail3','tail3':'tail4','s1':'s2','s2':'s3','s3':'s4','head':'s1'}
        core=[k for k in J if k in('body','hips','neck','robe','skirt')]
        def bonefn(p,v):
            c=v.mean(0);ext=(v.max(0)-v.min(0)).max();b=getattr(p,'bn',None);only=getattr(p,'only',None);fx=None
            for bone,t in fix:
                if t(*c,p):fx=bone;break
            rob=J.get('robe')
            if b=='rock' or b=='head' and mo[0]=='n':fx=None   # a face is never torn apart by the rules for hands and props
            if fx and not(fx in('cape','robe') and ext>8):b=fx
            if b=='S':b=None
            if b and not(b in('cape','skirt') and ext>8):
                w=np.zeros((len(v),4));w[:,0]=1;i=np.zeros((len(v),4),int);i[:,0]=BI[b];return i,w,b
            if only:cand=list(only)
            elif id(p) in own:
                A=own[id(p)];cand=legs2(A)+(['body'] if 'body' in J else []) if A[0]!='S' else [A,'body'] if A[-1]!='b' else [A]
                if A[0]=='S' and A[-1]=='b':w=np.zeros((len(v),4));w[:,0]=1;i=np.zeros((len(v),4),int);i[:,0]=BI[A];return i,w,A
                if A in('R','L'):cand=['shin'+A]
            elif fx:cand=[fx,'body']
            elif b:cand=[b,'body']
            else:cand=[k for k in J if k not in('ring','cape','shield','crown','rock') and k[0]!='S']
            soft_=ext>7 or only or id(p) in own;x=v if soft_ else c[None]
            D=np.stack([np.maximum(dist(x,*J[k][:2])-J[k][2]*.8,0)+.5 for k in cand],1);pw=4. if soft_ else 5.;W=(1/D)**pw
            if not soft_:
                W=W/W.sum(1,keepdims=True);W=np.where(W.max(1,keepdims=True)>.55,(W>=W.max(1,keepdims=True)).astype(float),W)
            else:   # keep a point on at most two chains that touch each other
                W=W/W.sum(1,keepdims=True);W[W<.06]=0
            if W.shape[1]<4:W=np.c_[W,np.zeros((len(W),4-W.shape[1]))];cand=cand+['root']*(4-len(cand))
            k,w=soft(len(W),W);k=np.array([BI[q] for q in cand])[k]
            if not soft_:k=np.repeat(k,len(v),0);w=np.repeat(w,len(v),0)
            return k,w,(tuple(k[0]) if not soft_ else None)
        CO[0]=1.15;lk=sum(len(p.f.kind[3]) for p in P_ if getattr(p.f,'kind',' ')[0]=='T')   # strands of hair keep their shape
        for _ in range(4):
            M=Model(NAMES);M.add('body',P_,bonefn);nt=sum(len(x[6]) for x in M.parts['body'])-lk
            if nt<62000:break
            CO[0]*=(nt/50000)**.5
        v=np.concatenate([x[0] for x in M.parts['body']]);f=lambda q:[round(float(t),3) for t in q]
        M.bones={'names':names,'pos':[[0,0,0]]+[f(J[k][0]) for k in J],'end':[[0,1,0]]+[f(J[k][1]) for k in J]}
        r=M.save('mob/'+n,PAL,{'kind':kind,'lo':f(v.min(0)),'hi':f(v.max(0))});return n,kind,r,round(CO[0],2),len(names),round(time.time()-t0,1)
    except Exception:
        import traceback;return 'ERROR',n,traceback.format_exc()[-700:]
if __name__=='__main__':
    want=sys.argv[1:];L_=[a for a in lst() if not want or a[1] in want]
    with Pool(2) as p:
        for r in p.imap_unordered(jobm,L_,chunksize=1):print(*r,flush=True)
