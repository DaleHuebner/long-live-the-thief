import sys,json,importlib
from multiprocessing import Pool
from blib import draw
L=[('e1','thorn-slinger',.62),('e2','ridge-bear',.62),('e2','crag-spitter',.62),('e2','quillback',.62),('e3','tungsten-golem',.62),('e3','twinfang-serpent',.62),('e4','shadow-stalker',.62),('e5','ember-oracle',.62),('e6','comet-archer',.62),('e6','nebula-seer',.62)]
def job(t):
    mod,n,sc=t;r=importlib.import_module(mod).B_[n]();P_,F_,o=r[:3];W=int((o['W']+60)*sc/2.72)+10;H=int((o['H']+30)*sc/2.72)+10
    im,_=draw(P_,o['yaw'],W,H,scale=sc,ox=o.get('ox',0)*sc/2.72,oy=-H/2+24*sc/2.72+3,ss=3,tilt=14);b=im.getbbox();im=im.crop(b);im.save(f'out/foe_{n}.png');return 'foe_'+n,im.size,(im.width//2,im.height-1)
if __name__=='__main__':
    ft=json.load(open('out/foot_foes.json'))
    with Pool(3) as p:
        for r in p.imap_unordered(job,L):ft[r[0]]=r[2];print(r[0],r[1],end='; ')
    json.dump(ft,open('out/foot_foes.json','w'))
