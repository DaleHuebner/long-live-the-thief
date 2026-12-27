# trees, ore rocks, bosses and enemies at map size
import sys,json,importlib,time
from multiprocessing import Pool
from trees import *
from rocks import ROCK
from flora import make
import blib
from blib import draw
B={'a1':None,'a2':None,'a3':None,'a4':None,'a5':None,'a6':None}
def job(t):
    k,i,sc,sd=t
    if k in('tree','stump'):im,ft=make(TREE[i-1](k),sc,tilt=22,seed=sd,yaw=(20,70,-40)[sd%3]);n=f'{k}{i}_{sd}'
    elif k=='rock':im,ft=make(ROCK[i-1](True),sc,tilt=26);n=f'rock{i}_{sd}'
    im.save(f'out/{n}.png');return n,im.size,ft
def boss(t):
    mod,n,sc=t;r=importlib.import_module(mod).B_[n]();P_,F_,o=r[:3];W=int((o['W']+60)*sc/2.72)+10;H=int((o['H']+30)*sc/2.72)+10
    im,_=draw(P_,o['yaw'],W,H,scale=sc,ox=o.get('ox',0)*sc/2.72,oy=-H/2+24*sc/2.72+3,ss=4,tilt=14);b=im.getbbox();im=im.crop(b);n='boss_'+n.replace(' ','-');im.save(f'out/{n}.png');return n,im.size,(im.width//2,im.height-1)
if __name__=='__main__':
    from blib import draw
    ft=json.load(open('out/foot.json'));J=[('tree',i,s,sd) for i,s in((1,.40),(2,.46),(3,.44),(4,.46),(5,.46),(6,.46)) for sd in(1,2,3)]+[('rock',i,.62,1) for i in range(1,7)]+[('stump',1,.5,1),('stump',2,.5,1)]
    if sys.argv[1]=='n':
        with Pool(4) as p:
            for r in p.imap_unordered(job,J):ft[r[0]]=r[2];print(*r[:2],end='; ')
    else:
        J=[(m_,n,.80) for m_ in B for n in importlib.import_module(m_).B_]
        with Pool(4) as p:
            for r in p.imap_unordered(boss,J):ft[r[0]]=r[2];print(*r[:2],end='; ')
    json.dump(ft,open('out/foot.json','w'))
