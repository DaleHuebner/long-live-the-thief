# Draws every hair style and beard for one class once, as (material, tone) maps: python3 bake.py <class>
import sys,pickle,time
from multiprocessing import Pool
from custom import *
HS=['messy','short','swept','buzz','mohawk','afro','viking','tail','bob','long','braids','bun','bald'];BS=['none','stubble','tache','goatee','full','long','viking'];HU=['messy','long','braids','bald']
def jobs(c):
    if c=='melee':return [(c,h,b,0,0) for h in HS for b in BS]
    if c=='magic':return [(c,h,b,0,t) for t in(1,0) for h in HS for b in BS]
    return [(c,h,b,0,0) for h in HS for b in BS]+[(c,h,'none',1,0) for h in HS]+[(c,h,b,0,1) for h in HU for b in BS]+[(c,h,'none',1,1) for h in HU]
def one(j):c,h,b,mk,hd_=j;K_,T_=index(c,style=h,beard=b,mask=bool(mk),head=bool(hd_));return j,(K_.astype(np.uint8),T_)
if __name__=='__main__':
    c=sys.argv[1];t=time.time()
    with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 4) as p:R=dict(p.imap_unordered(one,jobs(c),chunksize=2))
    pickle.dump(R,open(f'bake-{c}.pkl','wb'));print(c,len(R),round(time.time()-t))
