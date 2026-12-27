from flora import *
g_=np.random.RandomState
def roots(R,n,l,r,ph=0,seed=0,drop=0,hh=1.5):   # roots that spread flat on the ground
    g=g_(seed);o=[]
    for i in range(n):
        a=np.radians(ph+i*360/n+g.uniform(-12,12));d=V(np.cos(a),0,np.sin(a));L=l*g.uniform(.8,1.2);o+=limb([tuple(d*R*.35+V(0,R*hh,0)),tuple(d*(R+L*.30)+V(0,R*hh*.30,0)),tuple(d*(R+L*1.1)+V(0,-r*.15,0))],[r*1.2,r*.9,r*.25],7)
    return o
def rblob(parts,k,mat,kk=.6):return blob(parts,k,mat,kk,-.4)
def ringtop(R,y,a,b,c=None,n=4,star=False,glow=None,core=None):   # sawn wood with rings
    def f(q):
        x,z=q[...,0],q[...,2];rr=np.hypot(x,z)/R;an=np.arctan2(z,x)
        if star:rr=rr*(1+.22*np.cos(5*an))
        rr=rr+.035*np.sin(3*an+1)+.02*np.sin(7*an);v=WH((rr*n*1.0)%1<.36,m(b),m(a));v=WH(rr>.90,m(c or b),v)
        if core:v=WH(rr<.16,m(core),v)
        if glow:v=WH((np.abs((rr*n)%1-.18)<.13)&(rr>.2)&(rr<.86),m(glow),v)
        return v
    q=K((0,y+1.0,0),(0,y-.6,0),R,R,f,curve=1);return q
def stump(R,h,bark,barkD,wood,woodD,n=5,l=7,r=2.6,seed=0,**k):
    mt=barkmat(bark,barkD,1,seed);P_=[rblob([C((0,-1,0),(0,h-R*.15,0),R*1.12,R,0)]+roots(R,n,l,r,20,seed),2.2,k.pop('mat',None) or mt),ringtop(R*1.0,h+R*.80,wood,woodD,bark,**k)]
    P_[0]=cutabove(P_[0],h+R*.78);return P_
def cutabove(p,y):   # saw the shape off at height y
    p.args[7]=float(y);return p
def onskin(b,a,y,off=.35,R=22):   # point on the bark at angle a and height y
    d=V(np.cos(a),0,np.sin(a));z=np.linspace(R,0,600);q=V(0,y,0)+z[:,None]*d;i=np.argmax(b.d(q)<0);return q[i]+d*off
def wind(b,a0,a1,y0,y1,n,off=.35):return [onskin(b,a,y,off) for a,y in zip(np.radians(np.linspace(a0,a1,n)),np.linspace(y0,y1,n))]
def cone(p,d,l=3.4,r=1.7):   # pine cone
    d=nrm(d);return [K(np.asarray(p)+d*l*.5,np.asarray(p)-d*l*.5,r*.35,r,lambda q:WH((np.floor(q[...,1]*1.7)+np.floor(np.arctan2(q[...,2],q[...,0])*1.9))%2==0,m('pbark'),m('pbarkD')),curve=.7),E(np.asarray(p)-d*l*.5,(r,r*.7,r),m('pbarkD'))]
def rose(p,n,r=2.0,mat='rose'):
    p=np.asarray(p,float);n=nrm(n);R=frame(n,V(0,.3,1));return [E(p,(r,r*.62,r),m(mat),R)]+[E(p+R@V(np.cos(a)*r*.62,r*.15,np.sin(a)*r*.62),(r*.62,r*.42,r*.62),m(mat),R) for a in np.arange(5)*1.257]+[E(p+R@V(0,r*.5,0),(r*.4,r*.35,r*.4),m('gold'))]
# 1. Briarwood pine: soft layered boughs, a briar with roses climbing the trunk
def t1(stage='tree'):
    if stage=='stump':
        P_=[cutabove(rblob([C((0,-1,0),(0,14,0),6.8,6.2,0)]+roots(6,5,9,2.6,20,3,hh=1.0),2.2,barkmat('pbark','pbarkD',1.2,3)),12),ringtop(6.3,12,'pwood','pwoodD','pbark',n=5)];q=bez([V(9,0,6),V(7.2,4,6.6),V(2,7,8.2),V(-4,5,8.6),V(-8,1,7)],14);P_+=tube(q,[1.0,1.0,.9,.7,.3],'leafD',14)+sum([spike(q[i],V(*(q[i]*V(1,0,1)))+V(0,g_(i).uniform(-4,8),0),2.4,.5,'bone',n=2) for i in range(1,14,2)],[])+rose(q[6]+V(0,1.2,.8),(0,.4,1),1.9);return P_,[],dict(W=130,H=100,yaw=30)
    P_=[rblob([C((0,-1,0),(0,40,0),6.8,5.2,0),C((0,40,0),(0,92,0),5.0,1.0,0)]+roots(6.4,5,8,2.7,20,3),2.4,barkmat('pbark','pbarkD',1.2,3))]
    q=wind(P_[0],-40,560,2,40,46,.6);P_+=[blob([C(q[i],q[i+1],1.05,1.05,0) for i in range(45)],.05,m('leafD'))]
    for i in range(1,45,3):P_+=spike(q[i],q[i]*V(1,0,1)+V(0,g_(i).uniform(-5,9),0),2.9,.55,'bone',n=2)
    for i in(7,13):P_+=rose(q[i]+nrm(q[i]*V(1,0,1))*1.0,q[i]*V(1,0,1),2.3)
    cl=[];g=g_(4)
    for j,(y,R,n) in enumerate(((44,33,9),(58,28.5,9),(71,24,8),(83,18.5,7),(94,13,6),(103,8,5))):
        cl.append((V(0,y+1,0),(R*.56,R*.42,R*.56),'pine','needle',2.4,{'lift':-.05}))
        for i in range(n):
            a=2*np.pi*(i+.5*(j%2)+g.uniform(-.12,.12))/n;d=V(np.cos(a),0,np.sin(a));L=R*g.uniform(.92,1.08)
            for t_,rr,dy in((.40,.27,-.02),(.62,.225,-.14),(.82,.165,-.28),(.98,.10,-.40)):cl.append((V(0,y+dy*R,0)+d*L*t_,(R*rr,R*rr*.80,R*rr),'pine','needle',2.0,{'lift':.03-.05*(t_<.5)}))
    cl+=[(V(0,110,0),(3.8,6,3.8),'pine','needle',2.8,{'lift':.06}),(V(0,115.5,0),(2.0,4.5,2.0),'pine','needles',6,{'lift':.10})]
    for a,y,R in((64,33,29),(24,46,27),(98,50,24),(48,64,20),(126,62,19),(78,78,14)):
        d=V(np.cos(np.radians(a)),0,np.sin(np.radians(a)));P_+=cone(d*(R+1)+V(0,y-4,0),(0,1,0),4.6,2.1)
    return P_,cl,dict(W=230,H=370,yaw=30,crown=(0,66,0))
# 2. Greyfog mahogany: heavy buttress roots, a wind-bent crown the color of rust, grey moss hanging down
def t2(stage='tree'):
    if stage=='stump':
        P_=stump(8.6,10,'mbark','mbarkD','mwood','mwoodD',6,10,3.4,8,n=6) if False else [cutabove(rblob([C((0,-1,0),(0,12,0),9.6,8.6,0)]+fins(8,7),2.4,barkmat('mbark','mbarkD',1.4,8)),15),ringtop(8.6,15,'mwood','mwoodD','mbark',n=5)];return P_,[],dict(W=170,H=110,yaw=20)
    tr=[(0,-1,0),(1,18,0),(-1,38,0),(5,56,0),(13,70,0)];B_=limb(tr,[9.6,8.2,7.0,6.2,4.6],12)+fins(8,9)
    B_+=limb([(5,54,0),(-6,66,2),(-16,73,3)],[4.4,3.2,2.0],6)+limb([(12,68,0),(26,78,2),(39,81,0)],[4.2,3.0,1.6],6)+limb([(13,70,0),(14,82,-3),(20,92,-3)],[4.2,3.0,1.6],6)+limb([(1,44,0),(12,53,6),(24,58,7)],[3.6,2.4,1.3],6)
    P_=[rblob(B_,2.4,barkmat('mbark','mbarkD',1.5,8))]
    C_=[((-18,76,2),(15,9,13)),((-4,86,-2),(17,11,14)),((14,96,-2),(19,11,15)),((34,92,-1),(18,10,14)),((50,85,0),(14,8,11)),((6,80,8),(15,8,10)),((27,83,8),(17,8,10)),((25,60,8),(11,6,9)),((63,81,0),(8,5,7)),((-29,71,3),(8,5,7))]
    cl=[(c,r,'mah','oval',2.5) for c,r in C_]
    for x,y,z,l in((-22,69,9,9),(-9,74,12,12),(5,71,15,8),(17,74,14,13),(33,75,13,10),(45,78,9,12),(24,53,14,9),(56,79,6,7)):[cl.append((V(x+dx,y-l*q*.5,z),(.55,l*q*.6,.5),'lich','dripS',13,{'lift':.04})) for dx,q in((-2.1,.55),(-.7,1.05),(.8,.8),(2.2,.45))]
    return P_,cl,dict(W=350,H=330,yaw=0,ox=-34,crown=(18,84,0))
def fins(R,n,seed=5):
    g=g_(seed);o=[]
    for i in range(n):a=np.radians(i*360/n+g.uniform(-9,9));d=V(np.cos(a),0,np.sin(a));L=g.uniform(8,13);o+=limb([tuple(d*R*.5+V(0,17,0)),tuple(d*(R*.95)+V(0,8,0)),tuple(d*(R+L*.55)+V(0,2.6,0)),tuple(d*(R+L)+V(0,-.8,0))],[2.0,2.8,2.6,.9],8)
    return o
# 3. Loomdeep ebony: black twisted wood, blue leaves, glowing thread wound round the trunk, lantern cocoons
def t3(stage='tree'):
    tw=barkmat('ebark','ebarkD',1.2,4,.11)
    if stage=='stump':
        P_=[cutabove(rblob([C((0,-1,0),(0,12,0),7.6,6.6,0)]+roots(6.8,6,9,2.6,10,6,hh=1.0),2,tw),13),ringtop(6.7,13,'ewood','ewoodD','ebark',n=5,core='thread')]
        q=wind(P_[0],-60,320,5,10,34,-.1);P_+=[blob([C(q[i],q[i+1],.55,.55,0) for i in range(33)],.05,m('thread'))]+[];return P_,[],dict(W=130,H=100,yaw=30)
    B_=[]
    for k in range(3):   # three trunks wound into one
        a0=k*2.094;pts=[(np.cos(a0+y*.055)*3.6*(1.25-y*.006),y,np.sin(a0+y*.055)*3.6*(1.25-y*.006)) for y in range(-1,62,7)];B_+=limb(pts,[5.2,4.6,4.0,3.6],16)
    B_+=roots(6.2,6,11,2.8,10,6)
    for a,r_,y1 in((200,27,76),(330,26,73),(85,22,80),(265,14,90)):
        d=V(np.cos(np.radians(a)),0,np.sin(np.radians(a)));B_+=limb([tuple(V(0,54,0)),tuple(d*r_*.45+V(0,65,0)),tuple(d*r_*.8+V(0,69 if a!=265 else 82,0)),tuple(d*r_+V(0,y1,0))],[4.0,3.0,2.2,1.2],8)
    P_=[rblob(B_,1.7,tw)]
    q=wind(P_[0],0,1080,9,50,96,-.15);P_+=[blob([C(q[i],q[i+1],.62,.62,0) for i in range(95)],.05,m('thread'))]
    cl=[]
    for a,r_,y,s in((200,31,79,16),(330,30,77,16),(85,25,82,15),(265,15,93,15),(140,24,85,13),(20,26,85,14),(0,2,98,16),(230,16,92,13),(45,16,92,13)):
        d=V(np.cos(np.radians(a)),0,np.sin(np.radians(a)));cl.append((d*r_+V(0,y,0),(s,s*.55,s),'eb','point',2.6))
    for x,y,z,l,s in((-25,72,13,17,3.4),(24,70,16,21,3.9),(-10,74,24,20,3.0),(10,74,25,9,2.6)):   # cocoon lanterns on threads
        p=V(x,y,z);P_+=[C(p+V(0,5,0),p-V(0,l,0),.42,.42,m('thread')),E(p-V(0,l+s*1.4,0),(s,s*1.75,s),lambda q_,s=s:WH(np.abs((q_[...,1]+.35*q_[...,0])%2.3-1.1)<.42,m('silkD'),m('thread'))),E(p-V(0,l-s*.2,0),(s*.4,s*.4,s*.4),m('silk'))]
    return P_,cl,dict(W=270,H=330,yaw=20,crown=(0,86,0))
# 4. Ghostwood: white bark with a sleepy face in it, glowing strands like a willow
def t4(stage='tree'):
    gb=barkmat('gbark','gbarkD',1.4,2)
    if stage=='stump':
        P_=[cutabove(rblob([C((0,-1,0),(0,12,0),8.0,7.0,0)]+roots(7,5,10,2.8,40,2,hh=1.0),2.2,gb),13),ringtop(7.1,13,'gwood','gwoodD','gbark',n=5,core='vglow')]
        P_+=[body([(1,15.5,1,2.6),(2,20,1,3.2),(0,25,0,2.5),(3,30,0,1.2),(1,34,0,.2)],'ghost',.8,10)]+[E((k*1.3+1.8,21.4,4.2),(.6,1.0,.5),m('black')) for k in(-1,1)];return P_,[],dict(W=130,H=130,yaw=0)
    B_=limb([(-2,-1,0),(0,16,0),(3,34,0),(0,50,0),(-3,62,0)],[8.8,7.6,7.4,6.4,4.6],12)+roots(7,6,12,2.8,40,2)
    E_=[((-4,58,0),(-17,72,2),(-32,75,3)),((-3,60,0),(-8,78,-2),(-16,90,-2)),((0,56,0),(14,72,1),(32,77,2)),((-2,62,0),(6,80,-2),(14,92,-2)),((2,40,0),(16,49,3),(27,50,5)),((-2,60,0),(0,72,7),(2,79,13))]
    for a,b,c in E_:B_+=limb([a,b,c],[4.2,2.8,1.1],8)
    P_=[rblob(B_,2.0,gb)]
    # the face: two drooping eye hollows and a small round mouth
    F0=V(2.6,36,0)
    for k in(-1,1):P_+=[E(F0+V(k*3.0,2.2,6.2),(1.65,2.5,1.5),m('black'),rot(0,0,k*16)),E(F0+V(k*3.0,1.4,7.35),(.62,.8,.45),m('g_vio'))]
    P_+=[E(F0+V(0,-5.0,6.9),(1.35,2.0,1.3),m('black'))]
    cl=[]
    for (x,y,z),s in(((-32,77,3),8),((-16,92,-2),10),((32,79,2),8),((14,94,-2),10),((0,98,-2),9),((2,81,13),7),((-24,85,0),8),((24,87,0),8),((27,52,5),5)):cl.append(((x,y,z),(s,s*.45,s*.8),'gh','round',2.2))
    g=g_(3)
    for (x,y,z),s,n in(((-32,77,3),8,7),((-16,90,2),9,4),((32,79,2),8,7),((14,92,2),9,4),((-24,82,4),7,5),((24,84,4),7,5),((27,51,6),5,5)):
        for i in range(n):
            px=x+g.uniform(-1,1)*s;l=g.uniform(12,30)*(1 if s>5 else .55)
            if abs(px-1)<9 and l>14:l=10
            cl.append((V(px,y-l*.5+.5,z+g.uniform(-3,4)),(.5,l*.5,.5),'gh','dripS',17,{'lift':.02}))
    return P_,cl,dict(W=280,H=330,yaw=0,crown=(0,80,0))
# 5. Sunhold glowbark: light runs up the cracks in the bark into golden leaves
def crackmat(a,b,g,s=1.,seed=0,w=.10,ymax=70):
    bm=barkmat(a,b,s,seed)
    def f(q):
        an=np.arctan2(q[...,2],q[...,0]);v=np.sin(an*2.5+1.5*np.sin(q[...,1]*.13+seed)+.7*np.sin(q[...,1]*.31));return WH((np.abs(v)<w*(1.35-q[...,1]/ymax))&(q[...,1]<ymax),m(g),bm(q))
    return f
def t5(stage='tree'):
    cm_=crackmat('lbark','lbarkD','aether',1.3,2)
    if stage=='stump':return [cutabove(rblob([C((0,-1,0),(0,12,0),8.2,7.2,0)]+roots(7.2,6,8,3.0,15,9,hh=1.0),2.2,cm_),13.5),ringtop(7.3,13.5,'lwood','lwoodD','lbark',n=4,glow='aether')],[],dict(W=130,H=100,yaw=30)
    B_=limb([(0,-1,0),(-1,16,0),(1,34,0),(0,50,0)],[9.4,7.8,7.2,6.4],10)+roots(7.6,7,9,3.0,15,9)
    for a,r_,y1,w in((180,24,74,4.4),(0,24,74,4.4),(90,18,76,3.8),(270,16,84,3.8),(45,10,90,3.4)):
        d=V(np.cos(np.radians(a)),0,np.sin(np.radians(a)));B_+=limb([(0,46,0),tuple(d*r_*.5+V(0,60,0)),tuple(d*r_+V(0,y1,0))],[w+1,w*.8,1.6],7)
    P_=[rblob(B_,2.2,cm_)];cl=[]
    for (x,y,z),s in(((-27,76,2),15),((27,76,2),15),((0,80,18),16),((-14,90,-4),16),((15,91,-4),16),((0,101,0),15),((-19,70,12),11),((19,70,12),11)):cl.append(((x,y,z),(s,s*.72,s),'gl','big',1.9))
    for (x,y,z),s in(((-22,68,14),7),((9,72,24),8),((33,70,6),7),((-34,72,5),6)):cl.append(((x,y,z),(s,s*.5,s),'glE','big',1.8))
    for x,y,z in((-24,58,17),(23,59,18),(3,62,26),(-36,63,8),(38,62,8)):P_+=[C(V(x,y+8,z),V(x,y+2,z),.4,.4,m('lbark')),E((x,y,z),(2.3,2.9,2.3),m('aether')),torus(V(x,y+2.3,z),1.1,.5,'sun')]
    return P_,cl,dict(W=270,H=330,yaw=0,crown=(0,82,0))
# 6. Starfall starbark: night-blue wood with stars in the grain, a nebula for a crown
def starmat(a,b,seed=0,dens=.988):
    bm=barkmat(a,b,1.3,seed)
    def f(q):
        c=np.floor(q/1.25).astype(int);h=(c[...,0]*73856093^c[...,1]*19349663^c[...,2]*83492791)&1023;fr=q/1.25-np.floor(q/1.25)-.5;return WH((h>1023*dens)&(np.abs(fr).max(-1)<.40),m('g_star'),bm(q))
    return f
def t6(stage='tree'):
    sm=starmat('sbark','sbarkD',5)
    if stage=='stump':return [cutabove(rblob([C((0,-1,0),(0,12,0),8.0,7.2,0)]+roots(7,5,10,2.8,55,4,hh=1.0),2.2,sm),13.5),ringtop(7.3,13.5,'swood','swoodD','sbark',n=4,star=True,core='g_star')],[],dict(W=130,H=100,yaw=20)
    tr=[(np.sin(y*.075)*6,y,np.cos(y*.075)*3-3) for y in range(-1,60,6)];B_=limb(tr,[8.8,7.6,6.6,5.6,4.6],14)+roots(7,6,11,2.8,55,4);e=V(*tr[-1])
    T_=[(-30,74,2),(29,78,3),(-9,92,-2),(12,96,-2),(4,74,16),(30,55,6)]
    for t in T_[:-1]:t=V(*t);B_+=limb([tuple(e-V(0,3,0)),tuple(e*.5+t*.5+V(0,-3,0)),tuple(t)],[4.2,3.0,1.2],7)
    a=V(*tr[6]);B_+=limb([tuple(a),(17,48,4),T_[-1]],[3.6,2.4,1.1],7)
    P_=[rblob(B_,2.0,sm)];cl=[]
    for (x,y,z),s,c in(((-32,78,2),15,'nebB'),((-18,88,0),16,'neb'),((-6,99,-3),16,'nebP'),((12,101,-3),16,'neb'),((29,86,1),16,'nebP'),((40,77,2),11,'neb'),((4,80,17),15,'neb'),((-14,76,14),11,'nebB'),((19,76,14),11,'nebP'),((31,58,6),9,'nebB'),((-42,72,3),8,'neb')):cl.append(((x,y,z),(s,s*.60,s*.9),c,'round',2.5))
    for x,y,z,l in((-29,66,10,10),(-6,69,24,8),(17,67,22,13),(46,70,8,5),(31,50,11,7),(-41,66,6,6)):
        p=V(x,y,z);P_+=[C(p+V(0,6,0),p-V(0,l-2,0),.35,.35,m('gold')),plate(p-V(0,l+1.5,0),frame((0,1,0),(0,0,1)),star_poly(5,4.2,1.9),1.0,'starg',edge=2.0)]
    g=g_(8)
    for _ in range(26):   # stars caught in the crown
        c=cl[g.randint(0,len(cl))];v=nrm(V(g.uniform(-1,1),g.uniform(-.4,1),g.uniform(.2,1)));P_.append(E(c[0]+v*np.array(c[1])*1.10,.62,m('g_star')))
    return P_,cl,dict(W=300,H=340,yaw=0,crown=(0,86,0))
TREE=[t1,t2,t3,t4,t5,t6];TN=['Pine','Mahogany','Ebony','Ghostwood','Glowbark','Starbark']
if __name__=='__main__':
    sc=float(sys.argv[2]) if len(sys.argv)>2 else 2.72
    for a in sys.argv[1].split(','):
        i=int(a[0]);st='stump' if a.endswith('s') else 'tree';t=time.time();im,ft=make(TREE[i-1](st),sc,tilt=10 if st=='tree' else 24);im.save(f'out/{st}-{i}{"" if sc==2.72 else f"-{sc:.2f}"}.png');print(a,im.size,ft,round(time.time()-t,1),flush=True)
