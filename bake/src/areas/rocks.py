from flora import *
from trees import onskin
def stone(c,r,mat,seed,sq=(1,1,1),n=16,ylo=-.4,lo=.70,hi=.90):   # cut stone that sits flat on the ground
    g=np.random.RandomState(seed);nn=np.array([nrm(v) for v in g.normal(size=(n,3))]);h=r*g.uniform(lo,hi,n);s=np.array(sq,float);c=np.asarray(c,float)
    def f(q):
        p=q/s;d=np.maximum(np.linalg.norm(p,axis=-1)-r,np.max(p@nn.T-h,-1))*s.min();return np.maximum(d,ylo-c[1]-q[...,1])
    return P(c,None,r*s.max()+.5,f,m(mat) if not callable(mat) else (lambda q:mat(q+c)),.85)
def two(a,b,s=6,seed=0,k=.35,top=None,ty=0,tk=.0):   # stone with darker streaks, and moss or frost on the upper faces
    def f(q):
        v=nz(q*V(1,2.2,1),s,seed);r=WH(v>k,m(b),m(a))
        if top is not None:r=WH(q[...,1]+3.4*nz(q,5,seed+7)>ty,m(top),r)
        return r
    return f
def seat(shapes,p,d):   # move a point inward along d until it touches one of the shapes
    p=np.asarray(p,float);d=nrm(d);z=np.linspace(0,75,1500);q=p+z[:,None]*d;D=np.min([s.d(q) for s in shapes],0);i=np.argmax(D<0);return q[i] if D.min()<0 else p
CY=lambda a,e:V(np.sin(np.radians(a))*np.cos(np.radians(e)),np.sin(np.radians(e)),np.cos(np.radians(a))*np.cos(np.radians(e)))   # direction: a=0 faces the viewer
def bed(R,spots,c,out=60):return [(seat(R,V(*c)+CY(a,e)*out,-CY(a,e)),CY(a,e)) for a,e in spots]
def pit(p,d,r,g):return [E(p-d*r*.15,(r,r,r*.34),m('hole'),frame(V(0,1,.01),d)),E(p+d*r*.02+V(r*.05,-r*.40,0),(r*.6,r*.35,r*.34),m(g),frame(V(0,1,.01),d))]
def rubble(mat,pts,seed=3):return [stone((x,r*.5,z),r,mat,seed+i,(1.2,.8,1)) for i,(x,z,r) in enumerate(pts)]
def shroom(p,h,r):p=np.asarray(p,float);return [C(p,p+V(0,h,0),r*.42,r*.34,m('stem')),K(p+V(0,h+r*.8,0),p+V(0,h-r*.15,0),r*.25,r,m('cap'),curve=.5),E(p+V(-r*.3,h+r*.5,r*.62),(r*.2,r*.2,r*.12),m('white')),E(p+V(r*.35,h+r*.25,r*.75),(r*.2,r*.2,r*.12),m('white'))]
SD=35
O=dict(W=190,H=170,yaw=0)
def r1(full=True):   # Copper: mossy boulders with fat orange nuggets and green tarnish
    base=two('cstone','cstoneD',7,3,.42,'mossr',18.5)
    def s(q):   # a bright copper vein runs through the stone
        v=q[...,1]-9.5-3.2*np.sin(q[...,0]*.23+.6)-1.8*np.sin(q[...,0]*.61)-.9*np.sin(q[...,0]*1.4+q[...,2]);w=1.5+.9*np.sin(q[...,0]*.5+2);r=base(q);return WH((np.abs(v)<w)&(q[...,2]>-4),m('copore'),r) if full else r
    R=[stone((0,9,0),16,s,4,(1.15,.95,1)),stone((-15,5,5),9,two('cstone','cstoneD',6,5,.4,'mossr',9.5),8,(1.1,.9,1)),stone((15,4,6),8,two('cstone','cstoneD',6,9,.4),12,(1.2,.85,1))];P_=list(R)+rubble('cstoneD',[(-24,12,2.2),(25,11,1.8)]);g=np.random.RandomState(2)
    tar=lambda q:WH(nz(q,2.6,4)+q[...,1]*.10>.62+1.2,m('patina'),m('copore'))
    for n_,(p,d,r) in enumerate([(*u,r) for u,r in zip(bed(R,[(-16,40),(36,42),(12,14),(58,14),(-46,26),(-22,2)],(0,9,2)),(4.4,4.0,4.4,3.4,3.3,2.8))]):
        if full:
            for k,(a,b,f_) in enumerate(((0,0,1),(.75,.35,.62),(-.65,-.45,.55))):P_.append(stone(p+nrm(np.cross(d,V(0,1,.1)))*a*r+V(0,b*r,0)+d*r*.10,r*f_,WH(k==1,1,0) and 'patina' if False else ('patina' if k==1 and r>4.1 else 'copore'),int(r*50)+k,(1,.9,1),9,lo=.62,hi=.85))
        elif n_ in(0,2,3,4):P_+=pit(p,d,r*(1.05,0,.85,.9,.75)[n_],'cstoneD')
    if not full:P_+=[stone((-9,1.6,19),1.7,'copore',5,(1.2,.9,1),9),stone((4,1.3,20),1.3,'copore',9,(1.2,.9,1),9)]   # crumbs the pick left behind
    P_+=shroom((22,0,12),3.6,2.8)+shroom((26,0,9),2.4,1.9)
    return P_,[((-20,2.5,12),(5,3.2,4),'moss','long',2.2),((10,1.5,16),(4,2.2,3),'moss','long',2.2)],O
def wave(a,b,s=1.,seed=0):   # folded steel: thin light and dark lines that swirl like wood grain
    def f(q):
        v=nz(q*V(1,.62,1),6.0*s,seed)*3.1+q[...,1]*.10;return WH(np.sin(v*6.28)>.12,m(a),m(b))
    return f
def r2(full=True):   # Damascus: sheets of wavy folded steel standing up out of split slate
    s=two('dstone','dstoneD',6,2,.45,'dfrost',99);R=[stone((0,5,-2),15,s,71,(1.4,.66,1)),stone((-19,4.2,6),7.6,s,74,(1.15,1.0,1)),stone((18,3.6,7),7.4,s,79,(1.2,.85,1))];P_=list(R)+rubble('dstoneD',[(-28,11,1.9),(28,11,2.2)])
    Q=[((-9,4,-2),-15,10,28,7.0,3),((3,4,0),4,-14,35,7.6,5),((12,4,3),20,12,24,6.2,9),((-15,4,6),-34,24,17,5.0,12),((-3,4,8),-9,-8,18,5.6,15),((8,3,10),17,20,13,4.6,18)]
    for (x,y,z),ro,yw,h,w,sd in Q:
        if not full:h=9.5+sd%3*.8
        top=[(w,h*.84),(w*.62,h*.90),(w*.40,h),(-w*.25,h*.95),(-w*.45,h*.80),(-w,h*.74)] if full else [(w,h*.8),(w*.5,h*.98),(w*.1,h*.78),(-w*.4,h),(-w,h*.8)]
        P_.append(plate(V(x,y,z),rot(yw,-6,-ro),[(-w*.8,-3),(w*.8,-3)]+top,1.5,(lambda q,d,sd=sd:WH(d>-.75,m('dam1'),wave('dam1','dam2',1.15,sd)(q))) if full else 'dam2',edge=1.6))
    return P_,[((-24,1.6,13),(4,2.6,3),'lich','long',2.0),((24,1.4,16),(3.6,2.2,3),'lich','long',2.0)],dict(O,H=190)
def cube(c,h,R,mat='tcube'):   # metal cube with stepped sides, the way heavy ore grows
    c=np.asarray(c,float)
    def f(q):
        a=np.abs(q);mx=np.sort(a,-1);d=B(np.zeros(3),(h,h,h),.35,0).f(q);g1=np.maximum(np.maximum(mx[...,1]-h*.62,h*.90-mx[...,2]),-9);return np.maximum(np.maximum(d,-g1),-.4-(c[1]+q@R.T[:,1]))
    return P(c,R,h*1.75+.5,f,m(mat),.8)
def r3(full=True):   # Tungsten: heavy dark metal cubes pushing out of blue stone, tied up in glowing thread
    s=two('tstone','tstoneD',7,6,.4);R=[stone((0,6,-1),15,s,21,(1.35,.72,1)),stone((-17,4,6),8,s,25,(1.1,.9,1)),stone((17,3.4,7),7.4,s,29,(1.2,.8,1))];P_=list(R)+rubble('tstoneD',[(-27,11,2.0),(26,13,2.4)])
    Q=[((-3,19,1),7.6,(24,16,8)),((10,15.5,3),5.6,(-18,-12,24)),((-14,13,6),5.0,(50,10,-20)),((3,11,13),4.6,(12,28,10)),((14,7,12),3.8,(40,-8,14)),((-6,27.5,0),3.6,(-10,20,30)),((-8,6,15),3.2,(22,4,-9))]
    if full:
        P_+=[cube(c,h,rot(*r)) for c,h,r in Q]
        for a,b,cc in(((-24,9,10),(-2,17,14),(16,20,9)),((-14,21,9),(3,14,20),(20,7,15)),((-3,30,6),(-1,18,13),(-10,4,20))):
            q=[seat(P_,p+V(0,2,26),V(0,-.05,-1))+V(0,.1,.5) for p in bez([V(*a)*V(1,1,0),V(*b)*V(1,1,0),V(*cc)*V(1,1,0)],16)];P_=P_+[blob([C(q[i],q[i+1],.42,.42,0) for i in range(16)],.05,m('thread'))]
    else:
        P_+=[B(c if c[1]<12 else (c[0]*.9,12.4,c[2]),(h*.8,.9 if c[1]>=12 else h*.5,h*.8),.2,m('hole'),rot(r[0],r[1]*.3,r[2]*.2)) for c,h,r in Q[:4]]+rubble('tstoneD',[(-6,18,2.2),(8,19,1.8)])
        P_+=tube([V(-13,10,14),V(-9,3,18),V(-3,.6,20),V(3,.6,19)],[.42,.42],'thread',10)
    return P_,[],O
def r4(full=True):   # Voidsteel: a rock split open from inside, with sharp pieces floating over a purple light
    s=two('vstone','vstoneD',7,4,.4);cut=lambda p,k:(lambda f:P(p.c,p.R,p.rad,lambda q:np.maximum(f(q),k(q+p.c)),p.mat,.7))(p.f)
    A=stone((-2,9,-3),16,s,33,(1.3,.95,1));gap=lambda q:5.8-np.abs(q[...,0]*.92+(q[...,1]-8)*.22+1.5*np.sin(q[...,1]*.5))-np.maximum(0,(9-q[...,1])*.62)
    P_=[cut(A,gap)]+[stone((-20,4,7),7.6,s,37,(1.1,.95,1)),stone((19,3.8,7),7.4,s,41,(1.2,.9,1))]+rubble('vstoneD',[(-28,11,1.8),(27,12,2.2)])
    if full:
        P_+=[E((-.6,8,-5),(8.5,9.5,5.5),m('vglow')),shard(V(-3,3,5),V(-.25,1,.15),17,3.6,'vshard',(0,0,1),.6),shard(V(3.4,3,6),V(.35,1,.2),13,3.0,'vshard',(0,0,1),.6),shard(V(-12,12,6),V(-.8,1,.3),9,2.4,'vshard'),shard(V(13,12,5),V(.9,1,.3),10,2.5,'vshard')]
        for x,y,z,l,w,a in((0,29,0,13,3.8,(.12,1,0)),(-11,27,2,8,2.6,(-.4,1,0)),(11,28,1,9,2.8,(.45,1,0)),(-5,42,0,5.5,2.0,(-.2,1,0)),(7,42,0,4.5,1.7,(.3,1,0)),(-17,36,0,3.6,1.4,(-.6,1,0)),(18,37,0,3.6,1.4,(.6,1,0))):P_.append(shard(V(x,y,z),V(*a),l,w,'vshard',(0,0,1),.6))
    else:P_+=[E((-.6,6,-6),(8.5,8.5,4),m('hole'))]+[E((-1,2.2,0),(3.2,2.0,2),m('vshard'))]+rubble('vstoneD',[(-5,17,2.2),(6,18,1.8)])
    return P_,[],dict(O,H=200)
def prism(p,d,l,w,mat,sides=6,ph=0):   # crystal column with a pointed end
    d=nrm(d);R=frame(d,V(.2,.1,1));an=np.arange(sides)*2*np.pi/sides+ph;nn=np.stack([np.cos(an),np.sin(an)],-1);p=np.asarray(p,float);c=p+d*l/2
    def f(q):
        e=np.max(q[...,[0,2]]@nn.T,-1);tip=(q[...,1]-(l/2-w*1.5))*.60+e*.80-w*.80;return np.maximum(np.maximum(e-w,tip),np.maximum(-l/2-q[...,1],-.4-(c[1]+q@R.T[:,1])))
    return P(c,R,np.hypot(l/2,w)*1.1+.5,f,m(mat) if not callable(mat) else mat,.8)
def r5(full=True):   # Aetherium: white marble with gold seams and tall sky-blue crystals
    def s(q):v=np.sin(q[...,0]*.21+q[...,1]*.33+1.7*np.sin(q[...,2]*.16+q[...,1]*.12));return WH(np.abs(v)<.09,m('sun'),WH(nz(q,8,3)>.45,m('wstoneD'),m('wstone')))
    P_=[stone((0,6,-1),15,s,52,(1.4,.75,1.05)),stone((-19,4,6),7.6,s,55,(1.1,.95,1)),stone((18,3.6,8),7.2,s,58,(1.2,.9,1))]+rubble('wstoneD',[(-28,11,1.9),(27,14,2.1)])
    Q=[((0,8,1),(.02,1,.05),32,4.6),((-8,8,3),(-.42,1,.15),23,3.6),((9,8,3),(.46,1,.12),24,3.7),((-3,8,8),(-.16,1,.5),16,2.9),((5,7,9),(.25,1,.55),13,2.5),((-15,8,5),(-.95,1,.25),13,2.5),((15,7,6),(1.05,1,.3),12,2.4)]
    if full:P_+=[prism(p,d,l,w,'aether',6,i*.4) for i,(p,d,l,w) in enumerate(Q)]
    else:P_+=[prism(V(*p),V(*d),l*.18+4.4,w*.98,'aetherD',6,i*.4) for i,(p,d,l,w) in enumerate(Q[:5]) if i!=9]
    return P_,[((-23,1.6,12),(4,2.4,3),'gl','long',2.0),((24,1.4,16),(3.4,2.0,3),'gl','long',2.0)],dict(O,H=190)
def r6(full=True):   # Starmetal: a lump of sky metal stuck in black glass
    def s(q):
        v=np.abs(np.sin(q[...,0]*.30+q[...,1]*.42+1.3*np.sin(q[...,2]*.27)));return WH(v<.10,m('nedge'),WH(nz(q,6,5)>.4,m('nstoneD'),m('nstone')))
    P_=[stone((0,5,-3),15,s,61,(1.4,.72,1)),stone((-18,3.6,7),7.2,s,64,(1.2,.95,1)),stone((18,3.8,6),7.4,s,69,(1.1,1,1))]+rubble('nstoneD',[(-28,12,2.0),(28,11,1.8),(9,18,1.6)])
    if full:   # sharp cut chunks of silver metal, with thin gold seams that still glow
        def met(c,a,o,w):
            def f(q):
                p=q-c;v=p@nrm(V(*a))-o-1.5*np.sin(p[...,1]*.55+p[...,0]*.3)-.7*np.sin(p[...,1]*1.3+1);return WH(np.abs(v)<w,m('starg'),WH(nz(p,6,31)>.5,m('starmD'),m('starm')))
            return f
        for c,r,sq,sd,a,o,w in((V(1,20,0),12.6,(.95,1.18,.9),83,(1,.35,.2),1.5,.62),(V(-13,14.5,6),8.0,(1,1.1,.9),91,(.8,-.5,.3),-.5,.5),(V(14,13.5,7),7.2,(1.05,1.05,.9),97,(-.7,-.5,.3),.5,.5),(V(3,9.5,14),5.2,(1.15,.95,.9),103,(1,.6,0),0,.45)):P_.append(stone(c,r*1.38,met(c,a,o,w),sd+SD,sq,15,lo=.60,hi=.72))
    else:P_+=[E((-3,14.6,3),(8.0,2.4,5),m('hole')),E((7,13.6,5),(4.4,2.0,3.6),m('hole')),E((-15.5,9.6,9),(3.4,1.6,2.6),m('hole'))]+[stone((x,h,z),r,'starm',sd,(1.15,.95,1),12,lo=.62,hi=.8) for x,h,z in((-7,1.8,19),(12,1.5,20)) for r,sd in((2.9,int(x+40)),)]
    return P_,[],dict(O,H=190)
addm({'dfrost':['#8fa0b0','#b4c3cf','#d5e0e7','#f0f6f9','#ffffff'],'aetherD':['#0f5a6e','#1f8f9e','#4cc4c4','#9ae8dc','#e4fff8']});blib.METAL.add(m('aetherD'))
ROCK=[r1,r2,r3,r4,r5,r6];RN=['Copper','Damascus','Tungsten','Voidsteel','Aetherium','Starmetal']
if __name__=='__main__':
    sc=float(sys.argv[2]) if len(sys.argv)>2 else 2.72
    for a in sys.argv[1].split(','):
        i=int(a[0]);st='empty' if a.endswith('s') else 'rock';t=time.time();im,ft=make(ROCK[i-1](st=='rock'),sc,tilt=16);im.save(f'out/{st}-{i}{"" if sc==2.72 else f"-{sc:.2f}"}.png');print(a,im.size,ft,round(time.time()-t,1),flush=True)
