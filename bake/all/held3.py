# the three weapons in the hands of their classes, wearing the level 50 sets
import sys,am,ar,ag,capes,wp3
TI=int(sys.argv[2])-1
from wp import *
from wp3 import scythe3,crossbow3,staff3
from multiprocessing import Pool
def grip(f,o,d,n,ys):   # where each hand holds the weapon
    R=frame(d,n);f.grips={k:o+R@V(0,y,0) for k,y in ys.items()};f.gd=nrm(d);f.gR=R
def job(a):
    cls,ss=a;H0=None
    if cls=='melee':md,ps=am,scythe3();dc,nc,oc,ys,s=(.10,1,.06),(.12,.0,1),(-10.6,2.6,8.2),{-1:1.5},.92
    if cls=='magic':md,ps=ag,staff3();dc,nc,oc,ys,s=(-.17,1,-.16),(.12,.0,1),(-14.6,-1.0,7.6),{-1:0},.88
    if cls=='ranged':md,ps=ar,crossbow3();dc,nc,oc,ys,s=(.80,-.52,.30),(.05,.42,.90),(1.6,-8.6,8.4),{-1:-8.,1:3.6},.80
    import base
    def wrap_arms(f,pose=None,sx=sw,sy=1.6):
        f.arm={};c=V(0,f.shY,0);o=c+f.cam(oc);d,n=f.cam(dc),f.cam(nc);grip(f,o,d,n,{k:y*s for k,y in ys.items()})
        free={1:(.62,-.80,.30)}
        for k in(-1,1):
            S=V(k*sx,f.shY-sy,f.lean*.8);h=f.grips[k] if k in f.grips else S+f.cam(free[k])*AL*2
            L_=np.linalg.norm(h-S)
            if L_>AL*2.0:h=S+(h-S)*AL*2.0/L_
            el=ik(S,h,AL*1.02,(k*.6,-.4,-.7));f.arm[k]=(S,el,h,nrm(h-el))
    def fist_(f,k,mat,r=1.5):
        S,el,h,u=f.arm[k]
        if k in f.grips:f.hand(h,f.gd,f.cam((0,0,1)) if cls!='ranged' else (f.gR[:,2] if k<0 else -f.gR[:,2]*.2+f.cam((0,0,1))),mat,r)
        else:f.hand(h+u*.4,nrm(np.cross(u,f.cam((1,0,.25)))),u+f.cam((0,0,.25)),mat,r)
    md.arms=wrap_arms;md.fist=fist_
    def weapon(f):
        capes.capeof(f,TI);f.cur='weapon';k=-1;h=f.arm[k][2];o=h-f.gd*list(ys.values())[0]*s;f.a(place(ps,o,f.gd,f.gR[:,2],s))
    f=md.make(TI,False,weapon=weapon);im=base.finish(f,None,W=340,H=290,ss=ss);bx=im.getbbox();im=im.crop(bx);im.save(f'out/held3-{cls}-{TI+1}.png');return cls,170-bx[0]
if __name__=='__main__':
    ss=int(sys.argv[1]) if len(sys.argv)>1 else 2
    with Pool(3) as p:r=dict(p.map(job,[(c,ss) for c in('melee','ranged','magic')]))
    import json;json.dump(r,open(f'out/held3-{TI+1}.json','w'));print(r)
