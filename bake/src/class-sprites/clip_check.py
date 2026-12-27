import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import hd,numpy as np
inv={v:k for k,v in hd.ID.items()}
def surf(p,n=400):   # points on the surface of a shape
    rng=np.random.default_rng(1);d=rng.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];o=p.c+d*(p.rad+1);t=np.zeros(n)
    for _ in range(80):t+=np.clip(np.nan_to_num(p.d(o-d*t[:,None]),nan=1),-1,4)*p.k
    q=o-d*t[:,None];return q[np.abs(p.d(q))<.08]
def report(cls,mat,skip,yaw=38,lim=.25):
    P=hd.BUILD[cls](yaw);res={}
    for i,a in enumerate(P):
        if callable(a.mat) or inv.get(a.mat)!=mat:continue
        s=surf(a)
        for j,b in enumerate(P):
            nm='mixed' if callable(b.mat) else inv.get(b.mat)
            if j==i or nm in skip or not len(s) or np.linalg.norm(a.c-b.c)>a.rad+b.rad:continue
            dep=-np.nan_to_num(b.d(s),nan=9).min()
            if dep>lim:res[(i,j,nm)]=round(float(dep),2)
    return res
if __name__=='__main__':
    r=report('magic','hairG',{'hairG','face','skin'});L=len(hd.BUILD['magic'](38));print('hair',{k:v for k,v in r.items() if k[1]<100})
    print('string',report('ranged','string',{'string'}))
