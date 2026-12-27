# every class in every tier's armor, holding each kind of weapon: python3 hero.py <class> [tiers] [ss]
import sys,json
from ui3d import *
import icons as ic,am,ar,ag,base
KIND={'melee':('sword','dagger','knucks'),'ranged':('slingshot','bow','blowgun'),'magic':('wand','tome','gloves')}
NOSH={'dagger','knucks','bow','blowgun'}
def held(f,kind,t):
    f.cur='weapon';c=f.cam
    def put(ps,k,off,d,n,s):
        h=f.arm[k][2];d=nrm(d);R=frame(d,n);f.a(place(flat_(ps),h-R@(np.array(off,float)*s),d,n,s))
    Zc=c((.05,0,1))
    if kind=='sword':put(xf(flat_(sword(t)),(0,0,0),rot(0,0,90)),-1,(0,-31,0),c((-.34,1,.28)),c((-.45,.12,1)),.40)
    if kind=='wand':put(xf(flat_(wand(t)),(0,0,0),rot(0,0,90)),-1,(0,-30,0),c((-.30,1,.30)),c((-.3,.1,1)),.33)
    if kind=='dagger':
        put(ic.dagger(t),-1,(0,-5.5,0),c((-.5,1,.35)),c((-.35,.12,1)),.80);put(ic.dagger(t),1,(0,-5.5,0),c((.55,1,.35)),c((-.25,.2,1)),.80)
    if kind=='knucks':
        for k in(-1,1):put(ic.knucks(t),k,(0,-3.4,-3.6),c((k*.75,.45,.5)),c((-.2,-.2,1)),.46)
    if kind=='slingshot':put(ic.slingshot(t),-1,(0,-6,0),c((-.12,1,.15)),c((-.15,-.1,1)),.62)
    if kind=='bow':put(ic.bow(t),-1,(3.0,0,0),c((.10,1,.10)),c((.18,0,1)),1.05)
    if kind=='blowgun':put(ic.blowgun(t)[:6],-1,(0,-1,0),c((-.42,1,.25)),Zc,.95)
    if kind=='tome':put(ic.tome(t),-1,(0,-7.5,-2.5),c((-.12,1,-.05)),c((.25,.18,1)),.62)
    if kind=='gloves':
        for k in(-1,1):
            h=f.arm[k][2]
            if k<0:f.a([E(h+c((-.4,3.6,.6)),1.5,m(GEMM[t])),*[plate(h+c(p),frame(c((0,1,0)),c((0,0,1))),star_poly(4,r,.32*r),.3,'g_white') for p,r in(((-2.6,5.6,.6),1.7),((1.7,6.8,.6),1.3),((-1.4,8.2,.6),1.1))]])
def job(a):
    cls,t,kind,ss=a;md={'melee':am,'ranged':ar,'magic':ag}[cls];RAMP[m('hp')]=MATS[['copper','dam','tung','vsteel','aeth','starm'][t] if kind=='sword' else WOOD[t]]
    w=lambda f:held(f,kind,t);w.sh=kind not in NOSH;f=md.make(t,False,weapon=w);parts=None
    W,H=340,290;im=base.finish(f,parts,W=W,H=H,ss=ss);bx=im.getbbox();im.crop(bx).save(f'out/hero-{cls}-{t+1}-{kind}.png');return f'{cls}-{t+1}-{kind}',W//2-bx[0]
if __name__=='__main__':
    cls=sys.argv[1];T=[int(x)-1 for x in (sys.argv[2] if len(sys.argv)>2 else '123456')];ss=int(sys.argv[3]) if len(sys.argv)>3 else 2
    with Pool(4) as p:r=p.map(job,[(cls,t,k,ss) for t in T for k in (sys.argv[4].split(',') if len(sys.argv)>4 else KIND[cls])],chunksize=1)
    fn=f'out/hero-{cls}.json';old=json.load(open(fn)) if os.path.exists(fn) else {};old.update(dict(r));json.dump(old,open(fn,'w'))
