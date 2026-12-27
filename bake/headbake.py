"""headbake.py [style,style] : bakes the hair styles anew and puts them into player/heads. --face bakes faces and beards anew (hair then comes from the cache), --all everything"""
import sys,os,pickle,time
from multiprocessing import Pool
C_='/tmp/w/heads.pkl'
def onehair(n):import hairs;return hairs.one_style(n)
def expected():   # every part the game can ask player/heads for
    import hairs,custom as cu
    L=['neck']
    for k in('','_man','_woman'):L+=['face'+k,'face'+k+'_stub'];L+=['beard_'+n+k for n,fn in cu.BEARD.items() if callable(fn)]
    return L+['hair_'+n for n in [*hairs.STYLE,*hairs.UNDER] if n!='bald']
if __name__=='__main__':
    from bake_player import *;import hairs;t0_=time.time();ar_=[x for x in sys.argv[1:] if x[0]!='-']
    if not os.path.exists(C_):pickle.dump({},open(C_,'wb'))
    if '--face' in sys.argv or '--all' in sys.argv or not os.path.exists(C_+'f'):
        box={}
        def sv(M,n):box['M']=M;return 0
        keep=hairs.STYLE;hairs.STYLE={};import bake_player as b;b.save=sv;b.bake_heads(0);hairs.STYLE=keep;pickle.dump((box['M'].names,dict(box['M'].parts)),open(C_+'f','wb'))
    H=pickle.load(open(C_,'rb'));ALL=[*hairs.STYLE,*hairs.UNDER];todo=ar_[0].split(',') if ar_ else ALL if '--face' not in sys.argv else [n for n in ALL if n not in H]
    nm,P_=pickle.load(open(C_+'f','rb'));inv={v:k for k,v in nm.items()}   # the numbers of the materials can have changed since the faces were baked
    with Pool(2) as p:
        for n,L,N_ in p.imap_unordered(onehair,todo):L=[(*x[:3],inv.get(N_.get(x[3]),x[3]),*x[4:]) for x in L];H[n]=L;print(n,sum(len(x[6]) for x in L),sum(len(x[0]) for x in L),flush=True)
    pickle.dump(H,open(C_,'wb'))
    import bake_player as b
    M=Model(nm);M.parts={**P_,**{'hair_'+n:H[n] for n in ALL if H.get(n)}};M.bones=b.extra();gone=[n for n in expected() if not sum(len(x[6]) for x in M.parts.get(n,[]))]
    if gone:sys.exit('NOT SAVED, player/heads would lose: '+', '.join(gone))   # in 2.1 the faces of men and women went missing this way
    print(M.save('player/heads',b.PAL,{'H':[float(x) for x in b.REF.H]}),len(M.parts),'parts')
    print(round(time.time()-t0_,1))
