"""props25.py: what version 2.5 added: Cragjaw's nest with the carved stones, the hole of the Deep Shaft and the walls inside it, the ladder in Starbrook, the rocks the golem breaks.
python3 props25.py NAME ... bakes those, without a name all of them"""
import sys;W25=sys.argv[1:];sys.argv=sys.argv[:1]
from props23c import *
import props23c as LAST
J5={}
# ---- stones with the word HOLD, and the nest they lie in
def hold(i=0,lit='g_cold'):
    pts=[[(-10,0),(10,0),(10.6,17),(8.4,30),(1.6,34),(-7.6,32),(-10.4,18)],[(-9.6,0),(9.8,0),(10.8,14),(7.2,31),(-2,35),(-9,28)],[(-10.4,0),(9.4,0),(9.8,20),(5.4,33),(-6,33),(-10.8,20)]][i]
    R=RZ([5,-7,3][i])@RX(-9);mt=['stoneA','stoneB','stoneA'][i];T=lambda x,y,z=3.62:R@V(x,y,z)+V(0,-1.5,0)
    P_=[slab((0,-1.5,0),chip(pts,i+12,.6),7,mt,R,1.5)]
    q=words([('HOLD',150,60,92,0,FX)],300,120,3,.6);P_.append(ink(q,T(0,19),18,8.4,lit,R))
    for y in(12.4,25.6):P_.append(b(*T(0,y),14,.7,.4,lit,.1,R))
    return P_+[mb(T(-7,30,.4),(4,2.4,3.6),'mossS')]+pebbles(i+50,11,15,mt,4)
for i in range(3):J5[f'holdst{i}']=(hold,(i,),(11,6))
def nest(rx=74,rz=34,n=58):   # a ring of torn-out trees and branches, open at the front, rocks pushed up against it
    g=G(77);P_=[slab((0,.2,3),[(np.cos(a)*rx*.92*(1+.05*np.sin(a*7)),np.sin(a)*rz*.86*(1+.07*np.sin(a*9+1))) for a in np.arange(60)/60*6.283],.8,'thatchD',RX(-90),.3,False)]
    for i in range(n):
        a=np.pi*(.86+1.28*(i+g.uniform(-.3,.3))/n);la=i%3;r=1+.05*la+g.uniform(-.05,.05);x,z=np.cos(a+np.pi/2-np.pi/2)*rx*r,np.sin(a)*rz*r
        if z>rz*.55:continue
        t=V(-np.sin(a)*rx,g.uniform(-.28,.34)*rx*.6,np.cos(a)*rz);t=t/np.linalg.norm(t);l=g.uniform(17,30);y=4+la*6.4+g.uniform(-1,2);c0=V(x,y,z);rr=g.uniform(1.6,3.6)
        P_+=bark([c0-t*l,c0+V(0,g.uniform(-1,2),0),c0+t*l],[rr,rr*.95,rr*.55],['bark','barkD' if 'barkD' in ID else 'bark'][i%2],i+5,9,.08,step=6.)
        if i%4==0:P_.append(c(c0,c0+t*l*.4+V(0,l*.6,g.uniform(-3,3)),1.2,'bark',.3))
    for i,(x,z,r) in enumerate(((-70,8,13),(-60,22,9),(69,6,14),(58,21,10),(-40,-30,12),(36,-31,13),(2,-37,11))):P_+=stone((x,r*.4,z),r,'stoneB' if i%2 else 'stoneA',70+i,(1.1,.85,.95),10,top='white')
    for i in range(16):   # straw that sticks out
        x,z=g.uniform(-52,52),g.uniform(-14,22);P_.append(c((x-g.uniform(3,7),1,z),(x+g.uniform(3,7),1.6,z+g.uniform(-3,3)),.45,'straw'))
    return P_
J5['nest']=(nest,(),(74,20))
# ---- the way down: a deep hole in the ground with a frame over it. The camera always looks from the south, so the far wall of the hole is what you see on the ground
def hole(rx=62,rz=40):
    g=G(9);P_=[]
    out=lambda a,k_=1.:(np.cos(a)*rx*k_*(1+.05*np.sin(a*5+1)+.04*np.sin(a*9)),np.sin(a)*rz*k_*(1+.05*np.sin(a*4)))
    def f(u,v):   # from the far rim toward the near one: layers of rock that sink into the dark
        a=u*np.pi;x0,z0=out(np.pi+a);x1,z1=out(np.pi-a);return (x0,.5+.02*np.sin(v*40),z0+(z1-z0)*v)
    L=[(0,.10,'stoneK',1.5,1.1),(.10,.12,'black',.1,.1),(.12,.23,'pitR',1.25,.85),(.23,.25,'black',.1,.1),(.25,.37,'stoneK',.85,.5),(.37,.52,'pitR',.5,.22),(.52,.70,'pitD',.3,.06),(.70,1.,'black',.05,.02)]
    ed=lambda u,q:q+(.022*np.sin(u*23+q*30)+.014*np.sin(u*51+q*9))*(0<q<1)   # where one layer ends the next begins
    for a,b_,mt,s0,s1 in L:P_+=surf(lambda u,v,a=a,b_=b_:f(u,ed(u,a)*(1-v)+ed(u,b_)*v),60,3,mt,lambda u,v,s0=s0,s1=s1:s0+(s1-s0)*v)[1:]
    for i in range(26):   # stones around the rim
        a=i/26*6.283;x,z=out(a,1.05);r=g.uniform(5.,8.4);P_+=stone((x,r*.12,z),r,['stoneK','pitR'][i%2],200+i,(1.15,.55,1.),9)
    for s in(-1,1):   # the frame
        x=s*(rx+9);P_+=[c((x,-1,-4),(x*.97,74,-4),3.1,'plank',2.7),c((x,-1,18),(x*.98,44,-4),2.1,'plankD'),c((x,-1,-28),(x*.98,44,-4),2.1,'plankD'),b(x,44,-4,8,4,8,'ironK',1)]
    P_+=[c((-(rx+14),74,-4),(rx+14,74,-4),3.3,'plank'),c((-(rx*.62),74,-4),(rx*.62,74,-4),4.2,'plankD')]
    for x in(-30,0,30):
        P_+=[torus(V(x,74,-4),4.8,1.3,'ropeC',(1,0,0)),torus(V(x+3,74,-4),4.8,1.3,'ropeC',(1,0,0)),c((x,70,-3),(x,1.2,-3),1.15,'ropeC')]
        for z0,z1,mt in((-3,5,'plank'),(5,12,'plankD'),(12,19,'soot')):P_.append(b(x,1.1,(z0+z1)/2,2.2,.3,z1-z0+.2,mt,.05))   # under the ground it goes on into the dark
    for s in(-1,1):P_+=[c((s*(rx+9),62,-1),(s*(rx+9),62,5),1.1,'ironK'),b(s*(rx+9),55,5,6.4,8.4,6.4,'g_blue',1.4),b(s*(rx+9),60,5,7.6,1.4,7.6,'ironK',.4),b(s*(rx+9),50.4,5,7.6,1.4,7.6,'ironK',.4)]
    return P_
J5['shafthole']=(hole,(),(64,36))
def landing():   # where you get off: the three ropes come down from above
    P_=[]
    for x in(-26,0,26):
        P_+=[tube([V(x,300,0),V(x+.6,150,0),V(x,16,0),V(x+4,2,3)],[1.15]*4,'ropeC',12)]+[torus(V(x+7,1.6+j*2.2,4),7-j*.8,1.15,'ropeC') for j in range(2)]
    P_+=[b(0,.6,2,84,1.4,30,'plankD',.4)]+[b(-38+i*8.4,1.6,2,7.4,1.4,32,'plank' if i%2 else 'plankD',.3) for i in range(10)]
    return P_
J5['shaftland']=(landing,(),0)
# ---- inside the shaft: pieces of its wall, left and right of the ropes. x 0 is the edge toward the ropes, the rock goes on to +x
def wallbit(i):
    g=G(300+i);P_=[]
    for r_ in range(6):   # layers of rock, each 24 high
        y=r_*24+12;d=g.uniform(4,20);mt=['stoneK','pitR','stoneK','pitD'][(r_+i)%4]
        for j in range(3):
            r=g.uniform(21,27);P_+=stone((d+18+j*36,y+g.uniform(-3,3),-4-j*3+g.uniform(-3,3)),r,mt,300+i*40+r_*5+j,(1.05,.62,.8),10,.05,2)
    P_.append(b(92,72,-26,150,146,8,'pitD',1))
    led=lambda y,l:stone((30-l*.3,y,8),26,'stoneK',500+i*9+int(y),(1.25,.34,.9),10,.05,1)+pebbles(i+int(y),8,20,'pitR',0)
    if i==0:   # crystals that grow out of a ledge
        P_+=led(52,20)
        for x,dx,l,w in((14,-.5,26,4.4),(22,-.1,36,5.6),(31,.3,28,4.6),(8,-.8,16,3.2),(38,.6,17,3.4)):P_.append(gem_((x,58,12),(dx,1,.25),l,w,'crystal',int(l)))
        for x,y,l in((10,112,14),(17,117,20)):P_.append(gem_((x,y,12),(-1,.25,.3),l,3.2,'crystal',int(l)+3))
    if i==1:   # mushrooms on two ledges
        P_+=led(36,20)+led(104,10)
        for x,y,h,r in((8,42,16,7),(20,42,24,10),(33,42,14,6.4),(22,110,18,8),(34,110,12,6)):P_+=[c((x,y,14),(x+1,y+h,15),1.7,'page',1.2),E(V(x+1,y+h,15),(r,r*.5,r),m('g_blue')),E(V(x+1,y+h-1.6,15),(r*.9,r*.24,r*.9),m('teal'))]
    if i==2:   # webs and cocoons that hang from a ledge
        P_+=led(112,24)
        for x,l,r in((2,34,7.4),(17,52,9),(33,30,6.6)):P_+=[c((x,108,14),(x,108-l+r,14),.5,'white'),E(V(x,108-l-r*.6,14),(r,r*1.9,r),m('silk'))]+[torus(V(x,108-l-r*.6+q*r*.7,14),r*(1.02-.18*abs(q)),.55,'white') for q in(-1.1,-.4,.4,1.1)]
        H=V(40,20,12)   # a web between two rocks
        for a in np.arange(7)/6*1.9+1.5:P_.append(c(H,H+V(np.cos(a)*44,np.sin(a)*44+6,0),.32,'white'))
        for q in(.3,.5,.7,.9):
            L=[H+V(np.cos(a)*44*q,(np.sin(a)*44+6)*q,0) for a in np.arange(7)/6*1.9+1.5];P_+=[c(u,w,.28,'white') for u,w in zip(L,L[1:])]
    if i==3:   # an old hoist of Threadwell: a beam, a wheel, a lantern, planks
        P_+=[c((60,96,10),(-6,102,14),3,'plank'),c((40,66,10),(6,101,14),2.1,'plankD'),torus(V(-2,93,14),7,1.6,'plankD'),torus(V(-2,93,14),7,.8,'ironK'),e(-2,93,14,2,'ironK'),c((5,93,14),(5,40,14),.7,'ropeC'),k((5,41,14),(5,29,14),6.6,5,'plankD'),torus(V(5,38,14),6.2,.7,'ironK')]
        P_+=[c((24,98,12),(24,86,16),.6,'ironK'),b(24,79,16,7,10,7,'g_lamp',1.6),b(24,85,16,8.6,1.6,8.6,'ironK',.4),b(24,73.4,16,8.6,1.6,8.6,'ironK',.4)]
        P_+=[b(34,14,12+j*7,58,2.2,6,'plank' if j%2 else 'plankD',.4,RZ(1.5*j-2)) for j in range(3)]+[c((14,-6,14),(14,13,14),1.8,'plankD'),c((52,-6,14),(52,13,14),1.8,'plankD')]
    if i==4:   # bare rock with a small crystal in a crack
        P_+=led(70,6);P_+=[gem_((-1,30,8),(-1,.4,.3),13,2.8,'crystalv' if 'crystalv' in ID else 'crystal',5),gem_((3,24,9),(-1,-.1,.3),9,2.2,'crystal',6)]
    return P_
for i in range(5):J5[f'shaftw{i}']=(wallbit,(i,),0)
def shaftend():   # the floor of the shaft, comes up at the end
    P_=[b(0,-20,-10,420,30,90,'pitD',2)]
    for i in range(16):P_+=stone((-190+i*25,-4+(i%3)*2,18+(i%2)*8),18,['stoneK','pitR'][i%2],700+i,(1.2,.5,1),9)
    for x in(-65,0,65):P_+=[torus(V(x,2+j*3,6),13-j*2,2,'ropeC') for j in range(3)]
    return P_
J5['shaftend']=(shaftend,(),0)
# ---- a ladder that leans on a house: its foot at the origin, its top at (0,h,-lean)
def ladder(h=66,lean=20,w=15):
    d=V(0,h,-lean);P_=[]
    for s in(-1,1):P_.append(c((s*w/2,-1,0),V(s*w/2*.9,0,0)+d*1.1,1.5,'plank',1.3))
    n=int(h/9.5)
    for i in range(n):q=d*((i+.8)/n*1.04);P_.append(c(q+V(-w/2-.6,0,0),q+V(w/2+.6,0,0),1.,'plankD'))
    return P_+[torus(V(s*w/2*.92,0,0)+d*1.02,2,.6,'ropeC') for s in(-1,1)]
J5['ladder']=(ladder,(),0)
# ---- the wall of rock across the tunnel in the Rockfall. n 0 whole, 1 cracked, 2 half gone
def rockwall(n):
    g=G(41);P_=[];w=150
    for i in range(30):
        r_=i//10;x=-w/2+(i%10+.5+(r_%2)*.4)*w/10;y=r_*21+g.uniform(-2,4);z=g.uniform(-9,9)-r_*3;r=g.uniform(15,20)
        if n==2 and abs(x)<38 and r_>0:continue
        P_+=stone((x,y+6,z),r,['stoneK','stoneB','pitR'][i%3],800+i,(1.05,.9,.95),10)
        if n and (i*7)%3==0 and abs(x)<62:   # glowing cracks where it has been hit
            for q in range(3):a=g.uniform(0,6.28);P_.append(c((x,y+6,z+r*.86),(x+np.cos(a)*r*.6,y+6+np.sin(a)*r*.6,z+r*.62),.9,'g_em',.2))
    return P_+pebbles(4,60,84,'stoneB',12)
for i in range(3):J5[f'rockwall{i}']=(rockwall,(i,),(78,17))
LAST.J3.update(J5)
if __name__=='__main__':
    PR.J.update(LAST.J3);w=[n for n in J5 if not W25 or any(n==q or (q.endswith('*') and n.startswith(q[:-1])) for q in W25)]
    with Pool(4) as p:
        for r in p.imap_unordered(PR.job,w,chunksize=1):print(*r,flush=True)
