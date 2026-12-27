import sys,time;from pal import *
from bakelib import *
import importlib
from multiprocessing import Pool
MODS=['e1','e2','e3','e4','e5','e6','a1','a2','a3','a4','a5','a6n','n1','n2','n3','cats']
TAGF=('leg','fore','hind','pleg','boot','paw','memwing','fwing')
def load(mo,n):
    M=importlib.import_module(mo);cnt=[0]
    for fn in TAGF:
        if hasattr(M,fn) and not getattr(getattr(M,fn),'wrapped',0):
            g=getattr(M,fn)
            def w(*a,_g=g,_fn=fn,**k):
                r=_g(*a,**k);cnt[0]+=1;ps=r[0] if isinstance(r,tuple) else r
                for p in flat(ps):p.tag=getattr(p,'tag',())+((_fn,cnt[0]),)
                return r
            w.wrapped=1;setattr(M,fn,w)
    r=M.B_[n]();P_=r[0];o=r[-1] if isinstance(r[-1],dict) else {'J':r[1],'kind':r[2]} if isinstance(r[1],dict) else r[-1];return P_,[],o
def flat(a):
    o=[]
    for x in a:o+=flat(x) if isinstance(x,(list,tuple)) else [x]
    return o
def lst():return [(mo,n) for mo in MODS for n in importlib.import_module(mo).B_ if n!='lookoutflag']
def job(a):
    mo,n=a;t0=time.time()
    try:
        P_,fx,o=load(mo,n);CO[0]=1.
        for _ in range(4):
            M=Model(NAMES);M.add('body',P_,rigid(0),cull=False);nt=sum(len(x[6]) for x in M.parts['body'])
            if nt<95000:break
            CO[0]*=(nt/70000)**.5
        M.bones={'names':['r'],'pos':[[0,0,0]]};v=np.concatenate([x[0] for x in M.parts['body']]);r=M.save('raw/'+n,PAL)
        tg={}
        for p in P_:
            for t in getattr(p,'tag',()):tg.setdefault(t[0]+str(t[1]),[]).append(p.c)
        return n,len(P_),r,o.get('yaw'),v.min(0).round(0).tolist(),v.max(0).round(0).tolist(),{k:np.mean(c,0).round(0).tolist() for k,c in tg.items()},round(time.time()-t0,1)
    except Exception:
        import traceback;return 'ERROR',n,traceback.format_exc()[-500:]
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(job,lst()):print(*r,flush=True)
