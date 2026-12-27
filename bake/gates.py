"""gates.py [names]: the six boss doors. gateN is the wall with the way through, gleafNl / gleafNr the two leaves (their origin is the hinge or the middle), gkeyNl / gkeyNr a half key that sits lit in its slot. Units: 1 = 4 cm, a person is 45 tall, front faces +z."""
import sys;W_=sys.argv[1:];sys.argv=sys.argv[:1]
import props
from props import *
HW=46            # half of the way through
SX,SY=78,50      # middle of a key slot
SLOT={1:('bark','g_sap','moss'),2:('stoneB','g_em2','gold'),3:('tungD','g_blue','brass'),4:('vsteelD','g_vio','vsteel'),5:('marble','g_sun','gold'),6:('night','g_star','starm')}
def mir(f):return f(-1)+f(1)
def inside(h=130,d=58,w=52):return [b(0,h/2,-d,2*w+16,h,4,'black',.4),b(-w-6,h/2,-d/2-3,4,h,d-4,'black',.4),b(w+6,h/2,-d/2-3,4,h,d-4,'black',.4),b(0,h+1,-d/2-6,2*w+16,3,d,'black',.4),b(0,.7,-d/2+2,2*w,1.6,d,'stoneK',.4)]
def slot(i,z,x=SX,y=SY,plate_=True):   # a round plate with the outline of a half key: the ring on the left, the bit on the right
    a,g,r=SLOT[i];P_=[]
    for s in(-1,1):
        c0=V(s*x,y,z);P_+=[P(c0,None,24,lambda q:np.maximum(np.hypot(q[...,0],q[...,1])-20,np.abs(q[...,2])-3),m('ironK'),.8),torus(c0+V(0,0,2.6),20,2.4,r,(0,0,1)),P(c0+V(0,0,3.2),None,18,lambda q:np.maximum(np.hypot(q[...,0],q[...,1])-16.4,np.abs(q[...,2])-.7),m('black'),.8)]
        for q in range(4):t=np.radians(45+q*90);P_.append(e(s*x+20*np.cos(t),y+20*np.sin(t),z+4.2,2.3,r))
        k_='slateD'
        if s<0:P_+=[torus(c0+V(0,2.4,4.),8.4,1.5,k_,(0,0,1)),b(s*x,y-10,z+4,3.4,7,1.6,k_,.4)]
        else:P_+=[b(s*x-1,y+1,z+4,3.4,24,1.6,k_,.4),b(s*x+4,y-4,z+4,8,3.4,1.6,k_,.4),b(s*x+4,y-9.6,z+4,8,3.4,1.6,k_,.4)]
    return P_
def key(i,s):   # origin: the middle of the slot
    g=SLOT[i][1];P_=[torus(V(0,0,5),17.4,1.5,g,(0,0,1))]
    if s<0:P_+=[torus(V(0,2.4,6.4),8.4,2.9,'vsteel',(0,0,1),1.),b(0,-10,6.4,5.6,8,4,'vsteel',1),b(0,-7.2,7.4,8.4,2.4,4,'g_vio',.6),plate(V(0,2.4,6.6),RZ(12),star_poly(4,6.2,2.6),1.2,'g_vio2')]
    else:P_+=[b(-1,1,6.4,5.6,25,4.4,'vsteel',1.4),b(5,-4,6.4,9,4.2,3.6,'vsteel',.8),b(5,-9.8,6.4,9,4.2,3.6,'vsteel',.8),b(-1,10.6,7.2,9,2.6,4.4,'g_vio',.6),e(-1,15,6.4,3.2,'g_vio2')]
    return P_
def vein(L_,mat,r=1.1):return [c(a,b_,r,mat) for a,b_ in zip(L_,L_[1:])]
# ---- 1 the Hollow Stag: the foot of a dead giant tree, roots all over, his skull and antlers above the way in
def gate1():
    g=G(4);P_=inside(126)
    P_+=[k((0,206,-34),(0,120,-34),84,104,'barkD',sq=.44,folds=11,amp=4,ph=1.),k((0,207.4,-34),(0,205,-34),78,78,'plank',sq=.44)]+[P(V(0,207,-34),None,80,lambda q,r=r:np.hypot(np.hypot(q[...,0],q[...,2]/.44)-r,q[...,1])*.44-.55,m('plankD'),.8) for r in(20,42,62)]
    for j in range(15):t=np.radians(j*360/15+g.uniform(-5,5));P_.append(shard(V(84*np.cos(t),196,-34+37*np.sin(t)),V(np.cos(t)*.16,1,np.sin(t)*.08),g.uniform(16,34)*(1.15 if np.sin(t)<0 else .75),9.5,'bark' if j%2 else 'barkD',(np.cos(t),0,np.sin(t)),.5))
    def side(s):
        o=[b(s*84,64,-24,66,130,26,'barkD',6)]
        for j,(x,z,r) in enumerate(((56,4,12),(70,6,13),(86,4,14),(102,-3,14),(116,-14,13))):
            w=g.uniform(-5,5);o+=tube([(s*(x+7),-2,z+9),(s*(x-1)+w,44,z),(s*(x+3)-w,96,z-3),(s*(x*.88),150,z-10),(s*(x*.70),208,z-20)],[r*1.35,r,r*.95,r*.9,r*.55],'bark' if j%2 else 'barkD',9)
        for L_,r in(([(104,46,2),(132,24,16),(150,8,24),(184,2,30)],(13,3)),([(110,72,-8),(146,46,0),(168,16,8),(200,3,10)],(14,3)),([(92,20,10),(108,9,26),(126,4,36),(142,1,44)],(9,2)),([(118,104,-20),(150,84,-16),(176,40,-12),(206,2,-10)],(13,5)),([(64,14,12),(72,6,26),(84,2,38)],(7,2))):o+=tube([(s*a,b_,c_) for a,b_,c_ in L_],r,'bark' if r[0]!=13 else 'barkD',8)
        o+=[E(V(s*x,y,z),r,m('moss')) for x,y,z,r in((140,20,14,(13,5,8)),(120,112,-8,(16,6,9)),(102,8,16,(10,5,7)),(170,18,2,(12,5,8)),(74,152,4,(13,5,6)))]
        o+=[E(V(s*x,y,z),(4.6*q,2.6*q,4.6*q),m('g_sap')) for x,y,z,q in((128,30,24,1.),(136,24,28,.7),(154,34,10,1.1),(112,96,6,1.),(120,90,4,.7))]+[c((s*x,y-5,z),(s*x,y,z),1.2,'bone') for x,y,z in((128,30,24),(154,34,10),(112,96,6))]
        return o
    P_+=mir(side)
    for q,(z,r,t) in enumerate(((10,8,'bark'),(16,6,'barkD'),(6,9,'barkD'))):   # roots that wind over the arch
        P_+=tube([(-56+q*3,0,z+4),(-55+q*2,50,z),(-50+q*2,92,z+2),(-26,118+q*4,z+2),(0,125+q*3,z+(3 if q%2 else 0)),(27,117+q*4,z+2),(51-q*2,90,z),(55-q*2,48,z+2),(57-q*3,0,z+4)],[r*1.2,r,r,r*.95,r*1.2],t,16)
    P_+=slot(1,19)
    P_+=[blob([E(V(0,162,22),(19,17,15),0),C(V(0,156,30),V(0,124,42),13,8.4,0),E(V(-13,160,31),(7,6,6),0),E(V(13,160,31),(7,6,6),0)],6,'bone')]   # the skull
    P_+=mir(lambda s:[E(V(s*10.5,153,41),(5.4,6.4,4.4),m('black')),E(V(s*10.5,153,44.4),(3.,3.8,2.2),m('g_sap')),E(V(s*3.6,124,49.6),(2.,3.6,1.6),m('black'))])
    def horn(s):
        o=tube([(s*12,174,20),(s*38,184,28),(s*70,186,28),(s*98,206,22),(s*108,236,16)],[7.2,6.4,5.6,4.4,1.4],'bone',10)
        for p,d,l,r in(((38,184,28),(.1,1,.2),36,4.6),((62,187,28),(.25,1,.1),44,4.6),((84,195,25),(-.1,1,0),42,4.),((90,198,24),(1,.25,.2),36,4.),((104,220,18),(1,.55,0),24,3.),((26,180,26),(.35,-.2,1),22,3.6)):o+=spike(V(s*p[0],p[1],p[2]),V(s*d[0],d[1],d[2]),l,r,'bone',(s*3,3,0))
        o+=[E(V(s*x,y,z),2.8,m('g_sap')) for x,y,z in((43,222,32),(73,232,30),(82,238,24),(128,207,28),(128,236,16))]+[E(V(s*x,y,z),(9,4,5),m('moss')) for x,y,z in((52,189,29),(80,194,27))]+[E(V(s*x,y,z),(3,8,2.4),m('moss')) for x,y,z in((56,181,30),(78,185,28))]
        return o
    return P_+mir(horn)
def leaf1(s):
    P_=[]
    for j in range(4):
        x=5.7+j*11.4;h=121-(x/HW)**2*27;P_+=[b(s*x,h/2,-8,11.2,h,8+(j%2)*1.6,'plank' if j%2 else 'bark',1.4)]
    for L_,r in(([(3,14,0),(20,30,2),(30,58,1),(44,70,0)],(5,3)),([(44,16,0),(26,34,3),(14,64,2),(4,100,0)],(5.4,3)),([(2,56,2),(18,76,1),(36,84,1),(45,96,-2)],(4,2.4)),([(4,4,2),(22,8,3),(44,5,1)],(4.6,3))):P_+=tube([(s*a,b_,c_) for a,b_,c_ in L_],r,'barkD',6)
    P_+=vein([(s*3,30,-2.4),(s*9,46,-2.2),(s*5,64,-2.2),(s*12,86,-2.4),(s*8,108,-2.8)],'g_sap')+vein([(s*9,46,-2.2),(s*22,54,-2.2),(s*34,46,-2.2)],'g_sap',.9)+[E(V(s*4,58,3),(4.6,6,4),m('barkD')),E(V(s*4,58,6),(2.4,3.4,1.6),m('g_sap'))]
    return P_
# ---- 2 Gravelmane: his face cut out of the mountain. The way in is his mouth
def gate2():
    P_=inside(112);g=G(7)
    def side(s):
        o=[]
        for r_ in range(4):   # cut blocks
            y=14+r_*27;x=52;first=r_%2
            for w in((20,30) if first else (32,18)):o.append(b(s*(x+w/2),y,1+g.uniform(-1.5,1.5),w-.9,26.2,17,'stoneA' if (r_+first)%2 else 'slate',2));x+=w
        o+=[b(s*78,1.5,6,60,6,26,'stoneB',1.4)]
        for x,y,z,r,q,mt in((124,26,-6,40,1,'slate'),(118,78,-26,36,2,'slate'),(158,22,-8,30,3,'slateD'),(150,62,-30,34,4,'slate'),(182,12,-4,20,5,'slate'),(112,122,-40,34,6,'slateD'),(136,8,20,13,8,'stoneA'),(176,4,16,10,9,'slateD')):o.append(rock(V(s*x,y,z),r,mt,q+int(s)+1,(1.05,1.12,.8)))
        o+=[E(V(s*x,y,z),r,m('frost' if 'frost' in ID else 'white')) for x,y,z,r in((116,108,-20,(24,5,17)),(152,92,-24,(24,5,16)),(184,30,0,(13,4,10)),(110,152,-36,(22,5,15)),(158,50,2,(14,4,8)))]
        o+=[blob([E(V(s*62,10,24),(17,11,20),0)]+[E(V(s*62+q*9.4,7,40),(6.4,7.4,8),0) for q in(-1,0,1)],5,'lion')]+[t for q in(-1,0,1) for t in spike(V(s*62+q*9.4,7,46),V(0,-.25,1),9,3,'bone',(0,-2,0),3)]   # the paws
        return o
    P_+=mir(side)+[b(0,117,-2,124,16,16,'slate',2)]
    c0=V(0,150,-14)
    for row,(n,l,w,r0,mt) in enumerate(((13,66,15,46,'slateD'),(12,52,14,44,'slate'),(11,36,12,42,'stoneB'))):   # the mane
        for j in range(n):
            t=np.radians(-28+236*(j+(.5 if row==1 else 0))/(n-1+(1 if row==1 else 0)));d=V(np.cos(t),np.sin(t)*.92,.06+row*.16);P_.append(shard(c0+V(np.cos(t)*r0,np.sin(t)*r0*.8,row*7),d,l*(1+.08*np.cos(j*2.7)),w,mt,(0,0,1),.6))
    P_+=[blob([E(V(0,152,0),(52,38,20),0),E(V(-20,128,17),(27,17,17),0),E(V(20,128,17),(27,17,17),0),C(V(0,172,12),V(0,142,28),13,12,0),E(V(-33,150,8),(18,14,12),0),E(V(33,150,8),(18,14,12),0)],8,'lion')]
    P_+=[blob([E(V(0,143,36),(13,7.4,7),0),E(V(0,137,37),(6,5,5),0)],4,'slateD')]
    P_+=mir(lambda s:[C(V(s*13,167,24),V(s*42,178,8),6.4,5,m('lionD')),E(V(s*24,160,21),(9.4,6.2,5),m('black')),E(V(s*23,160,24.4),(5.6,4.6,3),m('g_em')),E(V(s*22,160.4,26.8),(1.6,3.8,1.2),m('black')),E(V(s*50,178,-4),(12,13,6),m('lion')),E(V(s*50,177,1),(7,8,4),m('lionD'))]+[t for x,l,r in((37,30,6.4),(20,15,4.4),(8,11,3.6)) for t in spike(V(s*x,118,14),V(0,-1,.05),l,r,'bone',(0,0,1),4)])
    P_+=[k((0,199,-2),(0,187,-2),39,36,'gold',sq=.62),torus(V(0,188,-2),36.4,2.6,'sun',sq=1.)][:1]
    for j,x in enumerate((-32,-16,0,16,32)):h=30 if x==0 else 24 if abs(x)==16 else 19;P_+=[shard(V(x,196,18-abs(x)*.42),V(x*.006,1,.05),h,8,'gold',(0,0,1),.5),E(V(x,193,23-abs(x)*.42),(3.2,3.6,2.2),m('red' if x else 'g_em'))]
    return P_+slot(2,12)
def leaf2(s):
    P_=[b(s*23,55,-15,45.6,110,10,'stoneB',1.4),b(s*23,8,-9.4,44,9,3,'slate',.8),b(s*23,101,-9.4,44,9,3,'slate',.8),b(s*43,55,-9.4,4,84,3,'slate',.8),b(s*3.4,55,-9.,6,106,3,'gold',.8)]
    for y in(28,82):P_+=[b(s*23,y,-9.2,40,5,3,'gold',.8)]+[e(s*x,y,-7,2.4,'sun') for x in(12,24,36)]
    return P_+[P(V(s*0,55,-8.4),None,30,lambda q,s=s:np.maximum(np.maximum(np.hypot(q[...,0],q[...,1])-18,np.abs(q[...,2])-2.4),-q[...,0]*s),m('gold'),.8)]+[shard(V(s*4,55,-6),V(s*np.cos(np.radians(t)),np.sin(np.radians(t)),0),17,4,'slateD') for t in(-60,-30,0,30,60)]
# ---- 3 Skyrend: he spreads his wings over the gate and holds it shut, and chains hold him
def scales(x0,x1,y0,y1,z,s,mt=('scale','scale'),r=8.6,skip=None):
    P_=[];n=int((y1-y0)/9.4)
    for j in range(n):
        y=y1-j*9.4;c_=int((x1-x0)/13)+1
        for q in range(c_):
            x=x0+q*13+(6.5 if j%2 else 0)
            if x>x1 or (skip and skip(x,y)):continue
            P_.append(E(V(s*x,y,z+.12*(j%2)),(r,r*1.12,2.6),m(mt[(j+q)%len(mt)]),RX(-16)))
    return P_
def gate3():
    P_=inside(126)
    def side(s):
        o=[b(s*78,64,-10,54,132,18,'tungD',3),b(s*52,62,2,9,128,12,'tung',2),b(s*104,62,0,8,126,12,'tung',2),b(s*78,5,4,64,12,22,'tung',2)]+scales(57,100,16,124,0,s,('scale','scaleD' if 'scaleD' in ID else 'scale'),skip=lambda x,y:np.hypot(x-SX,y-SY)<14)
        W=[(30,150),(66,196),(116,214),(172,196)];o+=tube([(s*x,y,-14) for x,y in W],[11,9,7,4],'scale',10)+spike(V(s*116,214,-14),V(s*.2,1,.2),18,4.4,'scaleB')   # the wing: arm, fingers, skin
        F=[((116,214),(190,120),(206,38)),((116,214),(166,110),(168,20)),((112,212),(138,120),(134,24))]
        for a,md,z_ in F:o+=tube([(s*a[0],a[1],-15),(s*md[0],md[1],-13),(s*z_[0],z_[1],-12)],[5.4,4,1.2],'scale',8)+spike(V(s*z_[0],z_[1]+2,-12),V(s*.1,-1,.2),9,2.4,'scaleB')
        poly=[(34,146),(66,190),(116,208),(172,190),(182,150),(200,84),(206,42),(188,52),(168,24),(152,44),(134,28),(120,52),(104,60),(60,80)];cx,cy=120,110
        pl=[(s*(x-cx),y-cy) for x,y in poly];o.append(plate(V(s*cx,cy,-20),None,pl if s>0 else pl[::-1],1.6,'membrane'))
        for x,y,z in((112,30,-2),(140,10,8),(176,8,4),(196,14,-8)):o.append(rock(V(s*x,y*.6,z+4),15 if y>9 else 11,'slateD',abs(int(x)),(1.2,1,.9)))
        for x in(20,33,46):o+=tube([(s*x,146,8),(s*(x+1),138,20),(s*(x+1),124,20)],[6.4,5,4],'scale',5)+spike(V(s*(x+1),126,20),V(0,-1,.1),17,4,'scaleB',(0,0,-5))   # claws over the edge
        o+=[E(V(s*33,146,2),(24,12,16),m('scale'))]
        return o
    P_+=mir(side)+[b(0,133,-4,122,14,18,'tung',2)]
    P_+=[blob([C(V(0,150,-14),V(0,186,-2),20,16,0),E(V(0,190,8),(18,15,20),0),C(V(0,186,22),V(0,168,52),11,7.4,0),E(V(-11,194,16),(7,5,8),0),E(V(11,194,16),(7,5,8),0)],7,'scale'),blob([C(V(0,176,18),V(0,160,44),8,5,0)],2,'scaleB')]
    P_+=mir(lambda s:[E(V(s*12.4,189,25),(4.4,3.8,4.4),m('g_lamp')),E(V(s*13.8,189,28.4),(1.3,3.2,1.6),m('black')),E(V(s*3.6,174,58),(1.6,1.6,1.4),m('black'))]+spike(V(s*10,201,2),V(s*.5,1,-.3),44,5.6,'scaleB',(s*8,-6,-8),6)+spike(V(s*17,190,2),V(s*1,.25,-.2),26,4.4,'scaleB',(s*2,8,0),5)+[t for q in range(3) for t in spike(V(s*(7.6-q*.6),172-q*4.4,30+q*8),V(0,-1,.3),7,1.9,'bone',(0,0,0),3)])
    P_+=[torus(V(0,163,-8),21,3,'gold',(0,.94,.34))]+sum([spike(V(0,196+q*0,-10-q*6),V(0,1,-.4),14-q*3,3.6,'scaleB') for q in range(2)],[])
    return P_+slot(3,6)
def leaf3(s):
    P_=[b(s*23,62,-10,45.6,124,8,'tungD',1.2),b(s*43.4,62,-5,4.6,124,4,'tung',.8),b(s*2.6,62,-5,5,124,4,'tung',.8)]+[b(s*23,y,-5,44,6,4,'tung',.8) for y in(4,120)]+scales(9,40,12,116,-5,s,('scale','scale'),7.4)
    return P_+chain([(s*45,112,3),(s*24,84,6),(s*3,62,7)],'ironK',6,1.9)+chain([(s*45,12,3),(s*24,38,6),(s*3,60,7)],'ironK',6,1.9)+([b(0,61,9,24,22,8,'brass',2.4),torus(V(0,74,9),8,2.4,'ironK',(0,0,1)),E(V(0,63,13.4),(3,3,1),m('black')),b(0,58,13,2.4,7,1.4,'black',.3)] if s<0 else [])
# ---- 4 the Void Regent: a black hall front with violet light in every crack, and a crown that broke in two
def gate4():
    P_=inside(150)
    def side(s):
        o=[]
        for x,w,h,z in((55,14,134,6),(80,36,166,0),(110,22,142,-6),(136,28,112,-12),(166,30,78,-16)):
            o+=[b(s*x,h/2,z-8,w,h,22,'stoneK',1.2),b(s*x,3,z-2,w+4,8,24,'vsteelD',1),b(s*x,h,z-6,w+4,5,24,'vsteelD',1),shard(V(s*x,h+1,z-8),V(s*.04,1,0),34 if x in(80,136) else 24,w*.42,'vsteel')]
            if x>60:o+=[c((s*(x-w*.5+.4),10,z+3.2),(s*(x-w*.5+.4),h-4,z+3.2),.9,'g_vio')]
        o+=[c((s*47.6,4,18),(s*47.6,118,18),1.1,'g_vio')]
        for a,b_ in(((47,120),(26,146)),((26,146),(0,164))):o+=[C(V(s*a[0],a[1]+4,4),V(s*b_[0],b_[1]+4,4),9,9,m('stoneK')),C(V(s*a[0],a[1]-1.5,13),V(s*b_[0],b_[1]-1.5,13),1.2,1.2,m('g_vio'))]
        o+=[C(V(s*58,152,-6),V(s*4,196,-6),9,8,m('vsteelD')),C(V(s*50,140,-10),V(0,180,-10),16,16,m('stoneK'))]
        o+=vein([(s*70,86,12),(s*78,98,12),(s*74,112,12),(s*86,126,12),(s*82,146,12)],'g_vio',1.)+vein([(s*78,98,12),(s*90,102,12)],'g_vio',.8)+vein([(s*132,24,3),(s*140,44,3),(s*134,62,3),(s*142,84,3)],'g_vio')
        o+=chain([(s*62,158,14),(s*90,122,22),(s*112,132,12)],'ironK',5,1.6)+chain([(s*120,120,8),(s*146,76,16),(s*170,82,4)],'ironK',5,1.6)
        for x,z,l,w in((150,8,34,8),(182,-2,46,10),(192,10,24,7),(126,14,18,6),(204,-8,60,10)):o.append(shard(V(s*x,-2,z),V(s*.25,1,.1),l,w,'vshard' if 'vshard' in ID else 'purple'))
        q=V(s*30,214,16);R=RZ(-s*22)   # half of the crown, hanging in the air
        for j in range(8):
            t0,t1=[np.radians(90+s*(-90)+s*(-78+v*156/8)) for v in(j,j+1)];A=[q+R@V(np.cos(t)*24-s*20,0,np.sin(t)*10) for t in(t0,t1)];o.append(C(A[0],A[1],4.6,4.6,m('starm')))
        for x,h in((-14,22),(-2,27),(9,20)):o+=[shard(q+R@V(s*x,0,8 if x>-10 else 5),R@V(s*x*.012,1,.05),h*1.15,7,'starm'),e(*(q+R@V(s*x,1,12 if x>-10 else 8)),2.8,'g_vio')]
        return o
    P_=inside(118);P_+=[b(0,142,-58,100,50,4,'black',.4)]+[C(V(q*46,130,z),V(0,170,z),3,3,m('black')) for z in(-14,-30,-46) for q in(-1,1)]+[C(V(q*62,118+w*12,-12),V(0,172+w*9,-12),9,9,m('stoneK')) for w in range(3) for q in(-1,1)]
    P_+=mir(side)+[E(V(0,173,14),(9,12,4),m('vsteelD')),E(V(0,173,17.4),(5.4,8,2.4),m('g_vio')),E(V(0,173,19.6),(1.5,6,1),m('black'))]
    return P_+slot(4,8)
def leaf4(s):
    P_=[]
    for j in range(4):
        x=5.75+j*11.5;h=160-(x+5)*.94 if x<24 else 172-(x+5)*1.24;P_.append(b(s*x,h/2,-8,11.3,h,9,'stoneK' if j%2 else 'vsteelD',.8))
    P_+=[b(s*23,y,-2.6,44,4.4,2.6,'vsteel',.8) for y in(12,70,108)]
    P_+=vein([(s*8,18,-2.4),(s*8,40,-2.4),(s*18,50,-2.4),(s*18,64,-2.4)],'g_vio',1.2)+vein([(s*30,18,-2.4),(s*30,36,-2.4),(s*40,46,-2.4),(s*40,66,-2.4)],'g_vio',1.)+vein([(s*8,76,-2.4),(s*20,88,-2.4),(s*8,100,-2.4)],'g_vio',1.2)+vein([(s*32,76,-2.4),(s*32,104,-2.4)],'g_vio')+vein([(s*6,114,-2.4),(s*14,122,-2.4),(s*6,138,-2.4)],'g_vio',1.1)
    return P_+[torus(V(s*13,70,2),7.4,1.6,'brass',(0,0,1)),E(V(s*13,78,1.6),(3.4,3.4,3),m('vsteel'))]
# ---- 5 Solmarch: a temple front of white marble, and a round vault door of gold
def gate5():
    P_=inside(124);g=G(3)
    for j in range(14):   # the ring of stones around the way in
        t=np.radians(-26+232*(j+.5)/14);P_.append(b(67*np.cos(t),61+67*np.sin(t),0,17,16.6*1.62,18 if j%2 else 15,'marble' if j%2 else 'stoneW',1.4,RZ(np.degrees(t))))
    P_+=[torus(V(0,61,8),58,2.4,'gold',(0,0,1))]
    def side(s):
        o=[b(s*104,62,-10,88,124,14,'stoneW',2),b(s*58,14,-8,20,28,12,'marble',2),b(s*50,112,-10,60,40,10,'stoneW',2),b(s*168,48,-14,40,96,16,'stoneW',2),b(s*168,99,-12,46,8,22,'marble',1.4),b(s*168,104,-12,42,4,18,'gold',1)]
        for x,h in((126,122),(150,122)):o+=[k((s*x,h-8,6),(s*x,14,6),9,10.4,'marble',folds=10,amp=.9),b(s*x,7,6,28,14,26,'marble',1.6),torus(V(s*x,15.4,6),11,1.8,'gold'),torus(V(s*x,h-8,6),10,1.8,'gold'),b(s*x,h-1,6,28,10,24,'marble',1.6)]
        o+=[k((s*184,72,-2),(s*184,58,-2),12,7,'gold'),k((s*184,58,-2),(s*184,0,-2),9,12,'marble')]+flame(s*184,70,-2,2.2,'g_sun','g_sun2')
        o+=[b(s*92,84,1,34,3,3,'gold',.6),b(s*92,18,1,34,3,3,'gold',.6)]
        return o
    P_+=mir(side)+[b(0,133,-2,330,14,30,'marble',2),b(0,142,-3,338,5,32,'gold',1.2)]+[b(-150+j*30,133,13.4,12,8,2,'gold',.6) for j in range(11)]
    for s in(-1,1):P_+=[C(V(s*160,150,0),V(0,206,0),7,7,m('marble')),C(V(s*160,155,6),V(0,212,6),2.6,2.6,m('gold'))]
    P_+=[P(V(0,146,-6),None,170,lambda q:np.maximum(np.maximum(q[...,1]+np.abs(q[...,0])*.35-56,-q[...,1])*.94,np.abs(q[...,2])-6),m('stoneW'),1.2)]
    P_+=[plate(V(0,172,3),None,star_poly(12,33,20),2.6,'gold'),E(V(0,172,6),(17,17,6),m('sun')),E(V(-5.4,175,11),(2.8,1.8,1.6),m('g_aeth')),E(V(5.4,175,11),(2.8,1.8,1.6),m('g_aeth')),b(0,166,11.4,8,1.6,1.4,'gold',.4),E(V(0,185,9.6),(3.4,3.4,2.4),m('g_aeth'))]
    return P_+slot(5,9,93,SY)
def leaf5(s):   # one round door for both: it rolls away. Origin: its middle
    if s>0:return None
    Q5=8
    disc=lambda r,z,t,mt:P(V(0,0,z+Q5),None,r+3,lambda q:np.linalg.norm(np.maximum(np.stack([np.hypot(q[...,0],q[...,1])-r+1,np.abs(q[...,2])-t+1],-1),0),axis=-1)-1,m(mt),1.)
    P_=[disc(57,-19,7,'white'),torus(V(0,0,-12+Q5),52,3.6,'gold',(0,0,1)),torus(V(0,0,-12+Q5),33,2.6,'gold',(0,0,1)),disc(18,-9,5,'gold'),disc(12,-5,4,'sun'),E(V(0,0,-1.6+Q5),(6,6,3),m('g_aeth'))]
    for q in range(8):
        t=np.radians(q*45);u=V(np.cos(t),np.sin(t),0);P_+=[C(u*17+V(0,0,-10+Q5),u*51+V(0,0,-10+Q5),3.6,2.8,m('gold')),E(u*43+V(0,0,-8.6+Q5),(5.4,5.4,4),m('sun'))]
        t=np.radians(q*45+22.5);u=V(np.cos(t),np.sin(t),0);P_+=[shard(u*34+V(0,0,-11+Q5),u,15,5,'gold'),C(u*56+V(0,0,-14+Q5),u*60+V(0,0,-14+Q5),3.4,3.4,m('brass'))]
    return P_
# ---- 6 Himothy: a cage for a star, under an eclipse with his crown of light
def gate6():
    P_=inside(126);g=G(9)
    P_+=[P(V(x,y,-54),None,3,lambda q:np.linalg.norm(q,axis=-1)-1.3,m('g_star'),.8) for x,y in((-30,96),(22,104),(34,70),(-14,70),(6,88),(-36,50))]
    def side(s):
        o=[b(s*56,62,4,15,126,20,'night',3),b(s*56,4,6,22,10,26,'starmD',1.6),b(s*56,126,4,20,8,24,'starmD',1.6)]
        for j,(x,h) in enumerate(((78,150),(100,140),(122,122),(144,98),(166,66))):   # the bars of the cage bend toward the sun above
            o+=tube([(s*x,0,2-j*3),(s*(x+4),h*.5,4-j*3),(s*(x*.93),h*.86,2-j*3),(s*(x*.62),h+18,-2-j),(s*(18+j*5),178-j*4,0)],[3.8,3.6,3.4,3.,2.4],'gold' if j%2==0 else 'starg',14)
        o+=[C(V(s*(64+j*22.4),y-(j*(j-1))*k_,3-j*3),V(s*(86.4+j*22.4),y-(j*(j+1))*k_,0-j*3),3,3,m('starm')) for y,k_ in((102,3.4),(14,0)) for j in range(4)]
        for x,y,z,r,q in((92,14,-20,30,1),(124,20,-22,34,2),(158,16,-20,32,3),(188,10,-12,24,4),(110,54,-34,32,5),(146,48,-34,30,6),(204,4,2,14,7),(84,84,-36,30,8)):o.append(rock(V(s*x,y,z),r,'night' if q%3 else 'starmD',q+5*(s>0),(1.1,1.15,.8)))
        for x,y,z,l,w in((130,36,0,34,8),(168,24,2,28,7),(192,14,8,22,6),(150,2,12,16,5)):o.append(shard(V(s*x,y*.5,z),V(s*.3,1,.2),l,w,'starg'))
        o+=[P(V(s*78,50,-3),None,30,lambda q:np.maximum(np.hypot(q[...,0],q[...,1])-25,np.abs(q[...,2])-5),m('starmD'),1.)]
        return o
    P_+=mir(side)+[b(0,130,2,122,10,20,'starmD',2),torus(V(0,130,12),0.1,3.,'starg',(0,0,1))]
    C0=V(0,178,8)
    for n,r0,l,w,mt,z in((17,34,44,8,'starg',-6),(16,33,27,7,'gold',-3)):
        for j in range(n):t=np.radians(-42+264*(j+(.5 if n==16 else 0))/(n-1 if n==17 else n));P_.append(shard(C0+V(np.cos(t)*r0*.9,np.sin(t)*r0*.9,z),V(np.cos(t),np.sin(t),0),l*(1 if j%2 else .74),w,mt,(0,0,1),.45))
    P_+=[P(C0,None,40,lambda q:np.maximum(np.hypot(q[...,0],q[...,1])-32,np.abs(q[...,2])-4),m('black'),1.),torus(C0+V(0,0,3),32,2.6,'g_star',(0,0,1)),torus(C0+V(1.6,-1.6,4.4),28.6,1.1,'g_sun',(0,0,1))]
    return P_+slot(6,12,88)
def leaf6(s):
    P_=[b(s*23,y,-14,46,5,6,'starm',1) for y in(5,60,120)]+[c((s*x,2,-14),(s*x,123,-14),3.,'gold') for x in(6,16,26,36,44)]+[E(V(s*x,y,-14),(4.4,4.4,4.4),m('starg')) for x in(16,36) for y in(32,90)]
    return P_+[P(V(0,60,-10),None,24,lambda q,s=s:np.maximum(np.maximum(np.hypot(q[...,0],q[...,1])-20,np.abs(q[...,2])-3.4),-q[...,0]*s),m('black'),.8)]+[C(V(s*20*np.sin(np.radians(a)),60+20*np.cos(np.radians(a)),-7),V(s*20*np.sin(np.radians(a+15)),60+20*np.cos(np.radians(a+15)),-7),1.8,1.8,m('g_star')) for a in range(0,180,15)]
GATE=[None,gate1,gate2,gate3,gate4,gate5,gate6];LEAF=[None,leaf1,leaf2,leaf3,leaf4,leaf5,leaf6]
def hung(i,s):   # swinging leaves turn about their outer edge
    L=[p for p in LEAF[i](s)]
    if i in(1,3,4):
        for p in L:p.c=p.c-V(s*HW,0,-8)
    return L
J.clear()   # only the doors from here on
for i in range(1,7):
    J[f'gate{i}']=(GATE[i],(),(165,12))
    J[f'gleaf{i}l']=(hung,(i,-1),0)
    if i!=5:J[f'gleaf{i}r']=(hung,(i,1),0)
    J[f'gkey{i}l']=(key,(i,-1),0);J[f'gkey{i}r']=(key,(i,1),0)
def job(n):   # like props.job, with larger triangles: these are big
    t0=time.time();CO[0]=2.7;LITE[0]=True
    try:
        fn,a,col=J[n];fl=[p for p in fn(*a) if p];M=Model(NMS);M.add('a',fl,rigid(0),cull=True,det=1.9 if n.startswith('gkey') else 2.5);v=np.concatenate([x[0] for x in M.parts['a']]);M.bones={'names':['w'],'pos':[[0,0,0]]}
        r=M.save('prop/'+n,PAL,{'lo':v.min(0).round(1).tolist(),'hi':v.max(0).round(1).tolist(),'col':list(col) if isinstance(col,tuple) else col});return n,*r,round(time.time()-t0,1)
    except Exception:
        import traceback;return 'ERROR',n,traceback.format_exc()[-600:]
if __name__=='__main__':
    w=[n for n in J if not W_ or any(n==q or (q.endswith('*') and n.startswith(q[:-1])) for q in W_)]
    with Pool(2) as p:
        for r in p.imap_unordered(job,w,chunksize=1):print(*r,flush=True)
