import sys,json,importlib
from multiprocessing import Pool
from blib import draw
L=[('e1','mossback-toad',.72),('e1','briar-boar',.62),('e1','candle-wisp',.62),('e1','goldhorn-ram',.62),('e2','bloodmane-wolf',.66),('e2','fog-caller',.62),('e3','silkweaver',.58),('e3','boulderback',.62),('e3','cave-wyvern',.62),('e4','blinkshade',.6),('e4','ghostwood-witch',.62),('e4','soul-leech',.55),('e4','voidsteel-knight',.62),('e5','sunscale-drake',.66),('e5','glowbark-titan',.95),('e5','dawn-phoenix',.72),('e5','aether-sentinel',.62),('e6','starmetal-colossus',.85),('e6','starscale-wyrm',.8),('e6','supernova-hawk',.6)]
def job(t):
    mod,n,sc=t;r=importlib.import_module(mod).B_[n]();P_,F_,o=r[:3];W=int((o['W']+60)*sc/2.72)+10;H=int((o['H']+30)*sc/2.72)+10
    im,_=draw(P_,o['yaw'],W,H,scale=sc,ox=o.get('ox',0)*sc/2.72,oy=-H/2+24*sc/2.72+3,ss=3,tilt=14);b=im.getbbox();im=im.crop(b);im.save(f'out/foe_{n}.png');return 'foe_'+n,im.size,(im.width//2,im.height-1)
if __name__=='__main__':
    ft={}
    with Pool(3) as p:
        for r in p.imap_unordered(job,L):ft[r[0]]=r[2];print(r[0],r[1],end='; ')
    json.dump(ft,open('out/foot_foes.json','w'))
