# (the six boss doors are in gates.py)
# every house and object in the world. Units: 1 = 4 cm, a person is 45 tall. Front faces +z (toward the viewer).
import sys,time;what=sys.argv[1:];sys.argv=sys.argv[:1]
from pal import *
from bakelib import *
from blib import blob,tube,shard,rock,ring,torus,chain,plate,star_poly,puff,spike
from multiprocessing import Pool
from eng import E,C,B,K
Yr=lambda a:rot(np.radians(a),0,0) if np.allclose(rot(np.radians(90),0,0)@V(1,0,0),V(0,0,-1),atol=.1) or np.allclose(rot(np.radians(90),0,0)@V(1,0,0),V(0,0,1),atol=.1) else rot(a,0,0)
def RX(a):a=np.radians(a);c,s=np.cos(a),np.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def RY(a):a=np.radians(a);c,s=np.cos(a),np.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def RZ(a):a=np.radians(a);c,s=np.cos(a),np.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
b=lambda x,y,z,w,h,d,mat,r=.6,R=None:B(V(x,y,z),V(w/2,h/2,d/2),min(r,w*.45,h*.45,d*.45),m(mat),R)
c=lambda a,b_,r,mat,r2=None:C(V(*a),V(*b_),r,r if r2 is None else r2,m(mat))
e=lambda x,y,z,r,mat:E(V(x,y,z),r if np.ndim(r) else (r,r,r),m(mat))
k=lambda t,b_,rt,rb,mat,**q:K(V(*t)+(V(.02,.02,0) if t[0]==b_[0] and t[1]==b_[1] else 0),V(*b_),rt,rb,m(mat),**q)
G=np.random.RandomState
def flame(x,y,z,s=1.,a='g_em',b_='g_em2'):return [E(V(x,y+3*s,z),(2.2*s,4.4*s,2.2*s),m(a)),E(V(x,y+2.4*s,z+.9*s),(1.2*s,2.6*s,1.6*s),m(b_))]
ST={ # wall, frame, roof, stone foot, door, window, lamp, flower
1:('plaster','plank','thatch','stoneA','plankD','glassY','g_lamp','rose'),2:('stoneA','plankD','roofR','stoneB','plankD','glassY','g_lamp','lich' if 'lich' in ID else 'frost' if 'frost' in ID else 'white'),
3:('silk','tung','roofB','stoneK','teal','glassY','g_blue','crystal'),4:('stoneK','plankD','roofV','stoneK','purpleD','g_vio2','g_vio','purple'),5:('stoneW','gold','roofS','marble','wood','glassY','g_sun','sun'),6:('stoneK','gold','roofB','stoneK','navy','g_star','g_star','star')}
def roof(w,d,y,h,mat,over=9,rows=7,frame_='plankD',seed=1,mx=0,ends=(-1,1)):   # ridge along x, rows of tiles on both slopes
    P_=[];g=G(seed);D=d/2+over;L=np.hypot(D,h);a=np.degrees(np.arctan2(h,D))
    for s in(1,-1):
        for i in range(rows):
            u=(i+.5)/rows;yy=y+h*(1-u);zz=s*D*u;n=max(3,int(w/18)) if s>0 else 1
            for j in range(n):
                ww=(w+2*over)/n;x=mx-(w/2+over)+ww*(j+.5);P_.append(b(x,yy+.6+g.uniform(-.25,.25),zz,ww-.5,2.6,L/rows*1.28,mat,.8,RX(s*(a-5))))
    P_.append(c((mx-(w/2+over+1),y+h+1.2,0),(mx+w/2+over+1,y+h+1.2,0),2.6,mat))
    for x in[mx+q*w/2 for q in ends]:   # gable ends
        n=7
        for i in range(n):
            u=(i+.5)/n;P_.append(b(x,y+h*u-.5,0,3.0,h/n+.4,2*(D-over)*(1-u)+2,'plaster' if mat in('thatch','roofR') else mat,.3))
        for s in(1,-1):P_.append(c((x+np.sign(x-mx)*(over-1),y+h,0),(x+np.sign(x-mx)*(over-1),y-over*h/D+1,s*D),1.5,frame_))
    return P_
def window(x,y,z,st,s=1.,box=True):
    P_=[b(x,y,z,15*s,17*s,2.6,st[1],.5),b(x,y,z+1.0,11*s,13*s,2,st[5],.3),b(x,y,z+1.9,1.4,13*s,1.4,st[1],.3),b(x,y,z+1.9,11*s,1.4,1.4,st[1],.3)]
    if box:P_+=[b(x,y-10.5*s,z+3,17*s,4,5,st[1],.5)]+[e(x+(i-1.5)*4*s,y-7.6*s,z+3.4,2.1,st[7] if i%2 else 'leaf') for i in range(4)]
    return P_
def door(x,z,st,h=44,w=26):
    return [b(x,h/2,z,w+6,h+5,3,st[1],.6),b(x,h/2-1,z+1.2,w,h,2.4,st[4],.6)]+[b(x+i*w/4,h/2-1,z+2.6,.9,h-3,.6,st[1],.2) for i in(-1,0,1)]+[e(x+w*.33,h*.45,z+3.6,1.5,'brass'),b(x,1,z+6,w+12,2.6,11,st[3],.6),b(x,h+4.5,z+4,w+14,2.6,9,st[2],.6,RX(12))]
def house(i,w=112,d=84,h=52,rh=46,seed=1,chim=True,big=False):
    st=ST[i];P_=[b(0,4,0,w+5,8,d+5,st[3],1),b(0,h/2,0,w,h,d,st[0],.8)]
    for x in(-w/2+2,w/2-2):
        for z in(-d/2+2,d/2-2):P_.append(b(x,h/2,z,5.5,h,5.5,st[1],.6))
    P_+=[b(0,h-2,d/2,w,4.5,3,st[1],.5),b(0,h-2,-d/2,w,4.5,3,st[1],.5)]
    dx=0 if big else (-w*.22 if seed%2 else w*.22);P_+=door(dx,d/2+.6,st)
    for x in ([-w*.33,w*.33,] if big else [w*.20 if seed%2 else -w*.20]):P_+=window(x,31,d/2+1,st)
    for s in(1,-1):
        P_+=[b(s*(w/2+1),31,0,2.6,17,15,st[1],.5),b(s*(w/2+1.6),31,0,2.4,13,11,st[5],.3)]
        P_+=[b(s*(w/2+.6),h/2,0,1.2,3,d,st[1],.3)] if i in(1,2,4) else []
    if i==5:
        P_+=[b(0,h+3,0,w+8,6,d+8,'stoneW',1)]+[k((0,h+6+30*np.cos(np.radians(q)),0),(0,h+6+30*np.cos(np.radians(q+10)),0),38*np.sin(np.radians(max(q,.5))),38*np.sin(np.radians(q+10)),'roofS') for q in range(0,90,10)]+[c((0,h+34,0),(0,h+48,0),1.4,'gold'),e(0,h+49,0,3,'gold')]
        P_+=[b(sx*(w/2-4),h+12,sz*(d/2-4),9,14,9,'stoneW',.8) for sx in(1,-1) for sz in(1,-1)]
    elif i==6:
        P_+=roof(w,d,h,rh*.8,'roofB',7,6,'gold',seed)+[plate(V(0,h+rh*.8+13,0),np.eye(3),star_poly(5,11,4.8),1.6,'g_star')]
    elif i==3:   # hanging silk house: round, with a pointed cap and threads
        P_=[k((0,54,0),(0,6,0),44,34,'silk',folds=12,amp=2.0),k((0,7,0),(0,1,0),36,38,'stoneK'),k((0,108,0),(0,52,0),2,55,'roofB',folds=10,amp=3.5,curve=1.35),c((0,106,0),(0,116,0),2,'teal'),e(0,118,0,4,'g_blue')]
        for q in(-46,46):s,co=np.sin(np.radians(q)),np.cos(np.radians(q));P_+=[E(V(41*s,34,41*co),(7,9,3),m('tung'),RY(q)),E(V(42*s,34,42*co),(5.2,7.2,3.4),m('glassY'),RY(q))]
        P_+=[b(0,22,36,26,44,6,'tung',2.4),b(0,21,38,20,40,5,'teal',2),e(6,20,41,1.5,'gold')]+ring(V(0,30,0),41.5,1.1,'thread',n=22)+ring(V(0,46,0),44,1.1,'thread',n=22)
    else:
        P_+=roof(w,d,h,rh,st[2],10,7,st[1],seed)
        if chim:P_+=[b(w*.28,h+rh*.72,-d*.12,14,40,14,'stoneA',1.5),b(w*.28,h+rh*.72+20,-d*.12,18,5,18,'stoneB',1)]
        if i==4:P_+=[c((-w*.36,h+rh*.4,d*.30),(-w*.36,h+rh*.4+8,d*.30),2.4,'page')]+flame(-w*.36,h+rh*.4+8,d*.30,.8,'g_vio','g_vio2')
    return P_
def myhouse():   # the player's own house: a round tower with a star on top, a porch and a banner. The roof (roofG), the door (clothD) and the banner (bannerR) get the player's colors
    w,d,h,rh=112,84,52,44;st=list(ST[1]);st[2]='roofG';st[4]='clothD';P_=[b(0,4,0,w+5,8,d+5,'stoneW',1),b(0,h/2,0,w,h,d,'plaster',.8)]
    for x in(-w/2+2,w/2-2):
        for z in(-d/2+2,d/2-2):P_.append(b(x,h/2,z,5.5,h,5.5,'plankD',.6))
    P_+=[b(0,h-2,d/2,w,4.5,3,'plankD',.5)]+door(-w*.22,d/2+.6,st)+window(6,31,d/2+1,st)
    P_+=roof(86,d,h,rh,'roofG',10,7,'plankD',5,-13,(-1,))   # it ends at the tower
    P_+=[b(-w*.22+s*19,24,d/2+13,3,48,3,'plankD',.6) for s in(1,-1)]+[b(-w*.22,50,d/2+9,46,3,24,'roofG',1,RX(16)),b(-w*.22,46,d/2+20,44,3,3,'plankD',.6)]   # porch
    X,Z=w/2-8,d/2-10   # tower
    P_+=[k((X,92,Z),(X,0,Z),21,23,'stoneW'),k((X,95,Z),(X,89,Z),25,22,'plankD'),k((X,140,Z),(X,94,Z),1,28,'roofG'),c((X,138,Z),(X,150,Z),1.1,'gold'),plate(V(X,155,Z),np.eye(3),star_poly(5,9,4.),2.2,'g_star')]
    P_+=[E(V(X,70,Z+20.5),(7.5,9.5,3),m('plankD')),E(V(X,70,Z+22),(5.6,7.6,2.6),m('glassY')),b(X,70,Z+23.6,1.3,15,1.4,'plankD',.3),b(X,70,Z+23.6,11,1.3,1.4,'plankD',.3)]
    P_+=[c((X,50,Z+20),(X,50,Z+31),1.4,'gold'),b(X,33,Z+29,15,32,1.4,'bannerR',.3),b(X-4,15.5,Z+29,6,6,1.4,'bannerR',.3),b(X+4,15.5,Z+29,6,6,1.4,'bannerR',.3),plate(V(X,35,Z+30.6),np.eye(3),star_poly(5,5.4,2.5),1.,'gold')]
    P_+=[b(-w*.36,h+rh*.55,-d*.10,13,34,13,'stoneA',1.5),b(-w*.36,h+rh*.55+17,-d*.10,17,5,17,'stoneB',1)]
    for x,q in((-52,'rose'),(-44,'rose'),(0,'purple'),(12,'purple')):P_+=[e(x,5,d/2+7,4.6,'leaf'),e(x+1,9,d/2+9,2.4,q)]
    return P_
def healing():   # Remy's healing house: larger, with a red lantern sign
    P_=house(1,176,96,56,54,2,True,True);st=ST[1];P_+=window(-24-34,31,49,st)[:0]
    P_+=[c((46,70,49),(46,70,66),1.5,'ironK'),b(46,58,64,20,18,3,'plank',1),b(46,58,65.6,4.4,13,1.6,'red',.4),b(46,58,65.6,13,4.4,1.6,'red',.4)]
    for x in(-52,-1,52):
        if abs(x)>10:P_+=[b(x,h_:=66,37,20,20,18,'plaster',1),b(x,66,47,11,12,2,'glassY',.4)]+[b(x+s*6,80,38,17,3,26,'thatch',1,RZ(-s*40)) for s in(1,-1)]
    return P_
def lamp(i):
    st=ST[i];gl=st[6]
    if i==5:return [k((0,34,0),(0,2,0),3.4,4.6,'stoneW'),b(0,2,0,14,4,14,'gold',1),b(0,36,0,10,3,10,'gold',1),e(0,40,0,3.4,'gold'),tube([V(0,40,0),V(1,49,0),V(9,51,0),V(13,45,0)],[1.7,1.5,1.3,1.1],'gold',7),c((13,45,0),(13,41,0),.5,'gold'),k((13,40.4,0),(13,37,0),.9,4.8,'gold'),e(13,33.4,0,(4.9,5.4,4.9),gl),torus(V(13,33.4,0),5.0,.6,'gold'),b(13,27.8,0,4,1.6,4,'gold',.6)]
    if i==3:return [c((0,0,0),(0,38,-2),1.6,'tung',1.2),c((0,38,-2),(9,44,0),1.2,'tung'),c((9,44,0),(9,38,0),.4,'thread'),e(9,32,0,(4.8,6.4,4.8),gl)]+[torus(V(9,32+q,0),4.7,.5,'thread') for q in(-2.5,2.5)]+[b(0,1.4,0,9,3,9,'stoneK',1)]
    if i==6:return [b(0,1.4,0,11,3,11,'stoneK',1),tube([V(0,0,0),V(-1,30,0),V(2,50,0),V(13,46,0)],[1.9,1.6,1.4,1.0],'starm',9),c((13,46,0),(13,41,0),.4,'starm'),plate(V(13,33.4,0),np.eye(3),star_poly(5,8.2,3.7),2.2,gl)]
    if i==1:   # the woods: a grown, crooked branch with ivy and a round lantern of glass
        return [tube([V(0,-1,0),V(-2,14,0),V(1.6,28,.6),V(0,42,0),V(5,49,0),V(12,46,0)],[2.9,2.4,2.1,1.9,1.5,1.0],'bark',9),c((0,30,0),(-6,37,1),1.1,'bark',.5),rock(V(-3,1.6,2),3.6,'stoneA',2),rock(V(3.4,1.2,1),2.8,'stoneB',4)]+[E(V(x,y,z),(2.4,1.5,1.6),m(q)) for x,y,z,q in((-2.6,10,2,'moss'),(.4,16,2.4,'leaf'),(2.8,24,1.6,'moss'),(-1,33,2,'leaf'),(3,47.4,1.6,'moss'),(-6.4,38,1,'leaf'),(8,48.4,1,'leaf'))]+[c((12,46,0),(12,41.4,0),.5,'ropeC'),k((12,42,0),(12,39.2,0),1.2,3.8,'plankD'),E(V(12,33.6,0),(5.2,5.8,5.2),m(gl)),torus(V(12,33.6,0),5.3,.5,'plankD'),torus(V(12,33.6,0),5.3,.5,'plankD',(0,0,1)),torus(V(12,33.6,0),5.3,.5,'plankD',(1,0,0)),k((12,28.6,0),(12,27,0),3.4,2.2,'plankD')]
    if i==2:   # the ridge: a miner's lamp of copper on two iron legs, with a wheel and snow on its hood
        return [c((-5,0,0),(0,44,0),1.7,'ironK',1.4),c((5,0,0),(0,44,0),1.7,'ironK',1.4),c((-3.2,14,0),(3.2,14,0),1.1,'ironK'),c((-1.8,28,0),(1.8,28,0),1.1,'ironK'),b(0,1.2,0,17,2.4,9,'stoneB',.9),c((-5,44,0),(14,44,0),1.6,'plankD'),torus(V(0,45,0),4.4,1.0,'copper',(0,0,1))]+[c((0,45,0),(4.2*np.cos(q),45+4.2*np.sin(q),0),.5,'copper') for q in np.arange(5)*2*np.pi/5]+[c((13,44,0),(13,40,0),.5,'ironK'),k((13,40.4,0),(13,36,0),1.6,6.2,'copper',curve=.7),E(V(13,40.0,0),(4.4,1.5,4.4),m('white')),k((13,36,0),(13,27.6,0),4.6,5,gl),k((13,28,0),(13,25.4,0),5.8,5.8,'copper'),torus(V(13,32,0),5.2,.5,'copper')]+[c((13+4.9*np.sin(q),36,4.9*np.cos(q)),(13+5.1*np.sin(q),28,5.1*np.cos(q)),.45,'copper') for q in np.arange(6)*np.pi/3]
    return [b(0,1.8,0,10,3.6,10,'stoneK',1.2),b(0,4.4,0,6.6,3,6.6,'stoneK',.8),c((0,4,0),(0,40,0),1.5,'ironK',1.2)]+[torus(V(0,y,0),2.1,.6,'ironK') for y in(10,24,36)]+[tube([V(0,38,0),V(s*2,47,0),V(s*9,49,0),V(s*12.4,43,0)],[1.2,1.2,1.0,.7],'ironK',7) for s in(1,-1)]+[e(0,43,0,2.4,'vsteel'),shard(V(0,43,0),V(0,1,0),13,2.2,'vsteel')]+sum([[c((s*12.4,43,0),(s*12.4,39.6,0),.4,'ironK'),k((s*12.4,43,0),(s*12.4,37.6,0),.3,4.2,'ironK'),k((s*12.4,37.6,0),(s*12.4,30,0),3.2,2.2,gl),k((s*12.4,30.4,0),(s*12.4,25,0),3,.3,'ironK')]+[c((s*12.4+3.4*np.sin(q),37.6,3.4*np.cos(q)),(s*12.4+2.5*np.sin(q),30,2.5*np.cos(q)),.45,'ironK') for q in np.arange(4)*np.pi/2+.4] for s in(1,-1)],[])   # the ghostwood: a black iron fork with two long violet lights
def fence():return [b(x,9,0,3.6,20,3.6,'plank',.8,RZ((x%7)-3)) for x in(-24,0,24)]+[b(0,13,2.2,52,3.2,1.8,'plank',.6,RZ(1)),b(0,6.5,2.2,52,3.2,1.8,'plankD',.6,RZ(-1))]
def fencew():return [b(x,10,0,6,20,6,'stoneW',1) for x in(-25,25)]+[b(x,22,0,8,4,8,'gold',1) for x in(-25,25)]+[b(0,8,0,48,12,3,'stoneW',.8),b(0,15,0,50,3,5,'marble',.8)]
def sign():return [b(0,16,0,3.6,34,3.6,'plankD',.7),b(2,28,2.4,26,10,2.4,'plank',.9,RZ(3)),k((18,28.6,2.4),(13,28.4,2.4),.4,6,'plank'),b(1,28,3.8,15,1.2,.6,'plankD',.2,RZ(3)),b(1,25.6,3.8,11,1.2,.6,'plankD',.2,RZ(3))]
def well(top=True):
    P_=[]
    for r_,y in((21,4),(20.4,11),(20.8,18)):
        for j in range(11):q=(j+(y%2)*.5)*360/11;s,co=np.sin(np.radians(q)),np.cos(np.radians(q));P_.append(b(r_*s,y,r_*co,11.6,6.8,7,'stoneA' if (j+y)%3 else 'stoneB',1.4,RY(q)))
    P_+=[k((0,15,0),(0,14,0),17.5,17.5,'waterD'),k((0,14,0),(0,1,0),18,18,'stoneK')]
    if top:P_+=[b(s*20,34,0,4,38,4,'plank',.8) for s in(1,-1)]+[c((-20,42,0),(20,42,0),2.2,'plankD'),c((0,42,0),(0,24,0),.5,'ropeC'),k((0,26,0),(0,18,0),4.6,3.8,'plank')]+roof(44,26,50,16,'thatch',6,4,'plankD')
    return P_
def barrel():return [k((0,20,0),(0,10,0),7,8.6,'plank'),k((0,10,0),(0,0,0),8.6,7,'plank'),torus(V(0,15,0),8.2,.8,'ironK'),torus(V(0,5,0),8.2,.8,'ironK'),k((0,20.6,0),(0,19.6,0),6.4,6.4,'plankD')]
def crate():return [b(0,8,0,16,16,16,'plank',.8)]+[b(x,8,8.2,2.6,16,1,'plankD',.3) for x in(-7,7)]+[b(0,y,8.2,16,2.6,1,'plankD',.3) for y in(1.6,14.4)]+[b(0,8,8.0,2.4,17,1,'plankD',.3,RZ(42)),b(0,16.2,0,17,1.4,17,'plankD',.4)]
def pots():return [k((0,9,0),(0,0,0),5.5,4,'clay'),k((0,10.5,0),(0,8.5,0),6.4,6.2,'clay')]+[e(x,13+y,z,2.6,q) for x,y,z,q in((-3,0,1,'leaf'),(3,0,-1,'leaf'),(0,2.4,2,'rose'),(-2.4,4,-1.4,'white'),(3,3.4,1.4,'rose'))]
def stall(i=1):
    from props23 import surf;from canopy import canopy
    cl=['red','teal','sky','purple','must','navy'][i-1];P_=[c((x,0,z),(x,42 if z>0 else 53,z),1.8,'plankD') for x in(-28,28) for z in(-14,18)]+[b(0,14,9,58,3,16,'plank',.8),b(0,7,16,56,12,2,'plankD',.6)]
    P_+=canopy(surf,c,e,cl,'linen','lean',seed=i)
    g=G(i)
    for j,q in enumerate(('apple','cabbage','carrot','clay')):
        x=-20+j*13.4;P_+=[b(x,16.6,9,11,3.4,10,'straw',.8)]+[e(x+g.uniform(-3,3),19.4,9+g.uniform(-3,3),2.3,q) for _ in range(5)]
    return P_
def table_work():   # the work table: a sturdy bench with a vice, hammer, small anvil and a lit bowl
    return [b(0,18,0,60,4,24,'plank',1)]+[b(x,8,z,4.4,17,4.4,'plankD',.8) for x in(-26,26) for z in(-8,8)]+[b(0,6,0,54,2.4,16,'plankD',.6),b(0,34,-11,60,2.4,2.4,'plankD',.5),b(-28,27,-11,2.8,18,2.8,'plankD',.5),b(28,27,-11,2.8,18,2.8,'plankD',.5),
     b(-17,23,0,9,6,7,'ironK',1),b(-17,27.4,0,15,3.6,8,'ironK',1.2),k((-28,27.6,0),(-24,27.6,0),.4,2.4,'ironK'),c((4,21.4,5),(14,21.4,1),.9,'plank'),b(15,22,0.6,5,4,8,'steel',.7,RY(25)),k((20,25,2),(20,20,2),5.6,3.6,'brass')]+flame(20,24,2,.9,'g_aeth','g_lamp2')+[b(-6,21,6,9,.8,7,'page',.3,RY(-12)),c((-12,33,-10),(-12,24,-9),.8,'steel'),c((-4,33,-10),(-4,25,-9),.9,'copper'),c((8,33,-10),(8,26,-9),.8,'steel')]
def forge():   # tempering: a stone fire with a hood, bellows, an anvil on a log and a bucket to cool the steel
    P_=[b(4,8,-4,40,16,20,'stoneB',1.8),b(4,17.4,-4,43,4,23,'stoneA',1.4),b(4,19.6,-4,30,1.6,14,'stoneK',.6),e(4,20,-4,(13,2.6,6),'g_em')]+[rock(V(x,20.6,z),2.4,'stoneK',int(x+30)) for x,z in((-6,-2),(0,-7),(6,0),(12,-5),(9,-8))]+flame(1,20,-4,1.1)+flame(7,20,-5,.85)
    P_+=[b(4,34,-13,40,34,4,'stoneA',1.4),b(-14.4,29,-6,4,22,16,'stoneB',1.2),b(22.4,29,-6,4,22,16,'stoneB',1.2),k((4,58,-6),(4,40,-6),9,24,'stoneA',curve=.8),b(4,68,-7,15,26,13,'stoneB',1.4),b(4,82,-7,19,4,17,'stoneA',1),b(4,40,3.4,43,3,3,'plankD',.8)]
    P_+=[k((-20,14,13),(-20,0,13),6.4,7.2,'bark'),k((-20,14.4,13),(-20,13.4,13),5.6,5.6,'wood'),b(-20,16,13,8,3.4,6,'ironK',1),b(-20,20.4,13,16,4.4,7.4,'steel' if 'steel' in ID else 'ironK',1.2),k((-32,21,13),(-28,21,13),.4,2.4,'ironK'),c((-24,23.6,14),(-13,23.6,11),.8,'plank'),b(-25,24.2,14.3,4.4,3.4,6,'ironK',.6,RY(15))]
    P_+=[k((22,11,13),(22,0,13),6,4.6,'plank'),torus(V(22,8.4,13),5.8,.7,'ironK'),k((22,10.4,13),(22,9.4,13),5.2,5.2,'waterD'),c((20,10,13),(26,22,11),.7,'steel' if 'steel' in ID else 'ironK')]
    return P_+[c((-12,34,-9.6),(-12,24,-9.4),.7,'ironK'),c((-7,34,-9.6),(-7,25,-9.4),.7,'copper'),b(-7,24,-9.2,4,3,1.6,'ironK',.4)]
def ench():   # enchantments, sockets and elements: a round table under a starry cloth, with a book, a ball of light and four small stones
    P_=[k((0,22,0),(0,2,0),21,24,'purple',folds=11,amp=1.6),k((0,23.4,0),(0,20.6,0),22,22,'purpleD'),torus(V(0,21,0),22,.9,'gold'),k((0,2.4,0),(0,0,0),20,22,'plankD')]
    P_+=[plate(V(23.0*np.sin(q),12,23.0*np.cos(q)),RY(np.degrees(q)),star_poly(5,3.6,1.6),.8,'gold') for q in(-1.05,-.35,.35,1.05)]
    P_+=[b(-6.4,24.6,6,9.4,1.8,11,'page',.5,RZ(6)),b(3.0,24.6,6,9.4,1.8,11,'page',.5,RZ(-6)),b(-1.7,23.8,6,20,1,12.6,'red',.3)]+[b(x,25.8,z,6,.4,.7,'ink',.1) for x in(-6.4,3) for z in(2.6,5,7.4,9.6)]
    P_+=[torus(V(2,25.6,-7),5,1.3,'gold'),e(2,32.4,-7,7,'g_vio'),e(.4,34.4,-3.0,2.2,'g_vio2'),c((-14,23,-6),(-14,32,-6),1.8,'page'),c((16,23,-2),(16,29,-2),1.8,'page')]+flame(-14,33,-6,.75,'g_aeth','g_lamp2')+flame(16,30,-2,.7,'g_aeth','g_lamp2')
    return P_+[shard(V(x,23,z),V(.05,1,.1),6,2.,q) for x,z,q in((14,6,'crystal'),(17,3.4,'gem'),(11.6,9.6,'g_em'),(-15,3,'g_aeth'))]
def cart():
    P_=[b(0,14,0,48,3,28,'plank',.8)]+[b(0,20,z,48,8,2,'plank',.6) for z in(-13,13)]+[b(x,20,0,2,8,26,'plankD',.6) for x in(-23,23)]
    for z in(-16.5,16.5):P_+=[torus(V(-6,9.5,z),8,1.3,'plankD',(0,0,1)),e(-6,9.5,z,(2.2,2.2,1.6),'ironK')]+[c((-6,9.5,z),(-6+7.6*np.cos(q),9.5+7.6*np.sin(q),z),.6,'plank') for q in np.arange(6)*np.pi/3]
    return P_+[c((23,14,8),(48,3,8),1.4,'plankD'),c((23,14,-8),(48,3,-8),1.4,'plankD')]
def cartfull(i):
    wd=['wood','mahog','ebony','ghostw','glowb','starb'][i-1];mt=['copper','dam','tung','vsteel','aeth','starm'][i-1]
    return cart()+[c((-20+j*0,19+4.4*r_,-8+q*5),(4,19+4.4*r_,-8+q*5),2.4,wd) for r_ in range(2) for j in range(1) for q in range(4-r_)]+[rock(V(13+x,19+y,z),4.6,mt,int(x*3+z+20)) for x,y,z in((-3,0,-6),(4,0,-5),(-2,0,3),(5,0,5),(0,5.4,-2),(3,5,2))]
def carthalf(i):
    wd=['wood','mahog','ebony','ghostw','glowb','starb'][i-1];mt=['copper','dam','tung','vsteel','aeth','starm'][i-1]
    return cart()+[c((-20,19,-6+q*6),(4,19,-6+q*6),2.4,wd) for q in range(2)]+[rock(V(13+x,18.4+y,z),4.4,mt,int(x*3+z+20)) for x,y,z in((-3,0,-4),(3,0,4))]
def win(i):   # a window seen from inside, hung on the wall: every town has its own. The middle is at 0
    gl={1:'glassb',2:'glassb',3:'g_blue2',4:'g_vio2',5:'g_lamp2',6:'g_vio2'}[i]
    if i==1:   # wood, four panes, red curtains
        return [b(0,0,0,34,38,2.4,'plankD',.8),b(0,0,1,28,32,2,gl,.4),b(0,0,2,2.2,32,2,'plank',.4),b(0,0,2,28,2.2,2,'plank',.4),b(0,-20,3,40,3,7,'plank',.8),c((-24,21,4),(24,21,4),1.1,'plank'),e(-25,21,4,2,'plank'),e(25,21,4,2,'plank')]+[k((s*(16+j*3.2),20,4),(s*(17.4+j*3.0),-15,4.4),2.0,2.7,'red') for s in(1,-1) for j in range(3)]+[b(s*20,2,6,9,2,2,'must' if 'must' in ID else 'gold',.6) for s in(1,-1)]+[e(-8,-15.6,5,3,'leaf'),e(-5,-13.6,5.4,2,'rose'),e(-11,-13.8,5.4,2,'white'),k((-8,-15,5),(-8,-19,5),3.6,2.6,'clay')]
    if i==2:   # thick stone, small and deep, a lamp chain and snow on the sill
        return [b(x,y,0,w,h,4.6,q,1.4) for x,y,w,h,q in((-17,0,8,30,'stoneA'),(17,0,8,30,'stoneA'),(-10,18,16,8,'stoneB'),(9,18.4,18,8,'stoneB'),(0,-18,42,7,'stoneB'))]+[b(0,0,.6,27,30,2,gl,.4),b(0,0,2,1.8,30,1.6,'copper',.3),b(0,5,2,27,1.8,1.6,'copper',.3),b(0,-6,2,27,1.8,1.6,'copper',.3),E(V(-3,-13.6,3.4),(12,2.0,2.4),m('white')),E(V(8,-14.2,3.4),(6,1.6,2.2),m('white'))]
    if i==3:   # round, spun with thread, silk to both sides
        return [k((0,0,1.6),(0,0,-1.2),20,20.6,'tung'),k((0,0,2.4),(0,0,.6),16.4,16.4,gl)]+[c((0,0,3),(16.6*np.cos(q),16.6*np.sin(q),3),.6,'thread') for q in np.arange(8)*np.pi/4]+[torus(V(0,0,3),r,.55,'thread',(0,0,1)) for r in(5.6,11)]+[c((-26,22,4),(26,22,4),1,'teal')]+[k((s*(20+j*3.0),21,4),(s*(23+j*2.4),-20,4.6),2.0,2.8,'silk') for s in(1,-1) for j in range(3)]
    if i==4:   # tall and pointed, dark stone, violet glass and a row of candles
        return [b(0,-3,0,28,36,4,'stoneK',1.2),plate(V(0,21,0),np.eye(3),[(-14,-7),(14,-7),(0,12)],4,'stoneK'),b(0,-4,1.4,20,32,2.4,gl,.6),plate(V(0,18,1.4),np.eye(3),[(-10,-7),(10,-7),(0,8)],2.4,gl),b(0,1,3,1.8,46,1.6,'ironK',.3)]+[b(0,y,3,20,1.6,1.6,'ironK',.3) for y in(-10,2,13)]+[b(0,-22,4,34,4,8,'stoneK',1)]+sum([[c((x,-20,5),(x,-20+h,5),1.7,'page')]+flame(x,-19+h,5,.6,'g_vio','g_vio2') for x,h in((-11,6),(-6,9),(10,7))],[])
    if i==5:   # a wide arch in white stone and gold, a half sun on top
        return [b(0,-7,0,44,26,3.4,'stoneW',1),k((0,5,1.5),(0,5,-1.7),22,22,'stoneW'),b(0,-8,1.2,36,22,2.4,gl,.6),k((0,4,2.4),(0,4,.4),18,18,gl)]+[c((0,3,3),(18*np.cos(q),3+18*np.sin(q),3),.9,'gold') for q in np.arange(1,6)*np.pi/6]+[b(x,-8,3,1.8,22,1.6,'gold',.3) for x in(-9,9)]+[c((-19,3,3),(19,3,3),1.1,'gold'),e(0,3,3.4,3.4,'gold'),b(0,-21,3.4,48,3.4,7,'marble',.8)]+[k((x,-16,5),(x,-19,5),3,2.2,'gold') for x in(-15,15)]+[e(x+d,-14+abs(d),5,2.2,q) for x in(-15,15) for d,q in((-2,'sun'),(2,'ember'),(0,'sun'))]
    return [plate(V(0,0,0),np.eye(3),star_poly(8,24,18.5),3,'stoneK'),k((0,0,2.2),(0,0,.2),16.6,16.6,gl),torus(V(0,0,2.4),17,1.3,'gold',(0,0,1)),plate(V(0,0,3.0),np.eye(3),star_poly(5,9,3.8),1.4,'g_star')]+[c((9.4*np.cos(q),9.4*np.sin(q),2.8),(16.6*np.cos(q),16.6*np.sin(q),2.8),.7,'gold') for q in np.arange(5)*2*np.pi/5+np.pi/2]+[e(x,y,3,1,'g_star') for x,y in((-11,6),(11,-5),(4,-12))]
def board():return [b(x,22,0,4,46,4,'plankD',.8) for x in(-21,21)]+[b(0,28,1,42,26,2.6,'plank',.8)]+roof(42,8,44,9,'thatch',5,3,'plankD')+[b(-11,31,2.8,12,14,.8,'page',.2,RZ(3)),b(4,28,2.8,11,13,.8,'linen',.2,RZ(-4)),b(14,33,2.8,8,10,.8,'page',.2,RZ(5))]+[b(x,y,3.5,7,.9,.4,'ink',.1) for x,y in((-11,34),(-11,31),(-11,28),(4,31),(4,28),(14,34))]+[e(-11,37,3.6,1,'red'),e(4,34,3.6,1,'red'),e(14,37.4,3.6,1,'red')]
def poster():return [b(0,18,0,4,38,4,'plankD',.8),b(0,28,2.4,20,24,1.6,'plank',.6),b(0,28.6,3.6,16,20,.7,'page',.2),e(0,31,4.2,(4,4.6,.8),'faceT'),E(V(0,34.4,4.2),(4.4,2.4,1),m('hairB')),b(0,22.6,4.2,11,1.4,.5,'red',.2),b(0,20.4,4.2,8,1,.5,'ink',.2)]
def bed(i=1):cl=['teal','red','sky','purple','must','navy'][i-1];return [b(0,8,0,26,4,56,'plank',1),b(0,14,-28,28,26,3,'plank',1),b(0,10,28,28,14,3,'plank',1),b(0,11.4,0,24,5,52,'linen',2),b(0,14.6,-18,18,4.4,11,'white',2),b(0,14.4,8,25.4,4.4,34,cl,2),b(0,15.4,-7,25.6,3.4,5,'linen',1.2)]
def tablec(set_=False):
    P_=[k((0,17,0),(0,14.6,0),16,16,'plank'),c((0,14,0),(0,2,0),2.2,'plankD'),b(0,1.4,0,16,2.6,4,'plankD',.8),b(0,1.4,0,4,2.6,16,'plankD',.8)]
    for x in(-24,24):P_+=[k((x,10,0),(x,8.4,0),6.4,6.4,'plank')]+[c((x+a_,9,z),(x+a_*1.2,0,z*1.2),.9,'plankD') for a_ in(-4,4) for z in(-4,4)]
    if set_:P_+=[k((x,18,0),(x,17.2,0),4.4,3.2,'white') for x in(-8,8)]+[k((0,21,-4),(0,17,-4),2.6,3.4,'clay'),c((4,17.6,6),(9,17.6,7),.4,'steel')]
    return P_+[c((0,17,0),(0,21,0),1,'page')]+flame(0,21,0,.45)
def rug():return []
def grave(n=0):return [b(0,11,0,17,22,5,'stoneB' if n%2 else 'pale',2.2,RZ([0,4,-5][n%3])),C(V(-3,20,0),V(3,20,0),6.2,6.2,m('stoneB' if n%2 else 'pale')),b(0,1.4,3,24,3,12,'dirtC',1.2),b(0,14,2.8,9,1.2,.6,'stoneK',.2),b(0,11,2.8,7,1.2,.6,'stoneK',.2)]
def shrooms():return sum([[c((x,0,z),(x*1.05,h,z),r*.32,'stem' if 'stem' in ID else 'white',r*.24),k((x*1.05,h+r*.9,z),(x*1.05,h-r*.1,z),r*.3,r,'g_blue2',curve=.5),E(V(x*1.05-r*.3,h+r*.55,z+r*.55),(r*.2,r*.2,r*.14),m('white'))] for x,z,h,r in((0,0,17,8),(-9,4,10,5.4),(9,3,8,4.6),(3,8,5,3.2))],[])
def crystals(mat='crystal',s=1.):return [shard(V(x*s,-1,z*s),V(dx,1,dz),l*s,w*s,mat) for x,z,dx,dz,l,w in((0,0,.02,0,34,6),(-6,2,-.35,.1,22,4.6),(7,1,.38,.06,25,4.8),(3,6,.15,.35,14,3.4),(-4,-4,-.2,-.3,18,4),(12,4,.6,.2,12,3))]
def cocoon():return [c((0,120,0),(0,34,0),.5,'thread'),E(V(0,22,0),(9,15,9),m('silk'))]+[torus(V(0,22+q,0),9.2*np.sqrt(max(0.05,1-(q/15)**2)),.7,'thread') for q in(-10,-5,0,5,10)]
def pillar(i=5,h=64,broken=False):
    a,b2=('stoneW','gold') if i==5 else ('stoneK','starm') if i==6 else ('stoneA','stoneB') if i<4 else ('stoneK','purpleD')
    if broken:return [b(0,4,0,28,8,28,a,1.2),k((0,24,0),(0,8,0),8.6,9.4,a,folds=10,amp=.5),shard(V(-3,22,2),V(-.1,1,0),12,6,a),rock(V(18,5,12),7,a,3),rock(V(-19,4,9),5.6,a,5),rock(V(12,3,-16),5,a,7)]
    return [b(0,4,0,28,8,28,a,1.2),b(0,9.6,0,23,4,23,b2,1),k((0,h-10,0),(0,11,0),8.2,9.4,a,folds=10,amp=.6),b(0,h-8,0,22,4,22,b2,1),b(0,h-3,0,27,7,27,a,1.2)]
def chest(open_=False,i=1):
    P_=[b(0,7,0,30,14,18,'plank',1)]+[b(x,7,0,3.4,14.6,18.8,'ironK' if i!=5 else 'gold',.5) for x in(-12,12)]+[b(0,1.6,0,31,3,19,'plankD',.6)]
    if not open_:P_+=[C(V(-14,14,0),V(14,14,0),8.6,8.6,m('plank'))]+[torus(V(x,14,0),8.8,1.1,'gold',(1,0,0)) for x in(-12,12)]+[b(0,13,9.4,6,8,2,'gold',.8),e(0,12.4,10.6,1,'ink')]
    else:P_+=[b(0,22,-11,30,16,4,'plank',2,RX(-14)),b(0,14,0,26,2,14,'dark_v',.4)]+[e(x,15,z,2.4,q) for x,z,q in((-7,2,'gold'),(0,3,'g_aeth'),(7,1,'gold'),(-3,-3,'copper'),(4,-3,'gem'))]
    return P_
k_=lambda *a:k(*a)
def fire(lit=True):return [rock(V(13*np.sin(q),2.4,13*np.cos(q)),4.2,'stoneA' if j%2 else 'stoneB',j) for j,q in enumerate(np.arange(9)*2*np.pi/9)]+[c((-8,2,-4),(7,5,3),2,'bark'),c((8,2,-4),(-6,5,4),2,'bark'),c((0,2,8),(0,6,-6),2,'barkD')]+([e(0,2.6,0,(6,1.4,5),'g_em')] if lit else [e(0,3,0,(5,2,5),'dark')])
def flame1(k=0):return flame(0,0,0,1.,*[('g_em','g_em2'),('g_em','g_em2')][k])   # one flame on its own; the game moves it
def bookcase(k=0):
    g=G(11+k);P_=[b(0,1.6,0,36,3.2,15,'plankD',.8),b(0,69,0,38,3.4,16,'plankD',1),b(0,35,-6,33,66,2.4,'plankD',.5)]+[b(x,35,0,2.8,67,14,'plankD',.8) for x in(-16.4,16.4)]+[b(0,y,.6,31,1.8,12.6,'plank',.4) for y in(3.6,19.4,35.2,51.0)]
    cl=['red','teal','must','purple','navy','sky','greenD','wine','clay'];top=[y+.9 for y in(3.6,19.4,35.2,51.0)]
    for i,y in enumerate(top):
        x=-14.4;gap=g.uniform(-9,7) if (i+k)%2 else 99;put=False
        while x<13.2:
            if x>gap and not put:
                put=True;q=(i+k)%4
                if q==0:P_+=[k_((x+3.4,y+5,3),(x+3.4,y,3),2.6,2.0,'clay'),e(x+3.4,y+7,3,3.2,'leaf'),e(x+1.8,y+8.4,3.6,2,'leaf')];x+=7.4
                elif q==1:P_+=[b(x+4.2,y+1.3,2.6,8,2.6,8,'must',.5),b(x+4.4,y+3.7,2.6,7.4,2.2,7.6,'navy',.5),b(x+4.,y+5.8,2.8,6.8,2,7.,'red',.5)];x+=9
                elif q==2:P_+=[E(V(x+3.4,y+3.2,3.2),(2.9,3.2,2.9),m('glassY')),k_((x+3.4,y+8.2,3.2),(x+3.4,y+5.8,3.2),1.2,1.3,'plank')];x+=7.2
                else:P_+=[c((x+2.2,y,3.4),(x+2.2,y+5,3.4),1.3,'page')]+flame(x+2.2,y+6,3.4,.42);x+=5.2
                continue
            w=g.uniform(2.6,4.4);h=g.uniform(9,12.6);tl=RZ(-13) if g.rand()<.10 and x<9 else None;P_.append(b(x+w/2+(1.1 if tl is not None else 0),y+h/2,2.6,w-.35,h,8,cl[g.randint(9)],.6,tl) if tl is not None else b(x+w/2,y+h/2,2.6,w-.35,h,8,cl[g.randint(9)],.6))
            if w>3.4 and tl is None:P_.append(b(x+w/2,y+h*.72,6.7,w-.7,.9,.5,'gold',.1))
            x+=w+(1.6 if tl is not None else 0)
    return P_+[b(-9,72,1,8,3,9,'red',.6),b(-9,74.6,1,7,2.4,8,'teal',.6)] if k else P_+[k_((8,77,0),(8,71,0),4,3,'clay'),e(8,79,0,4.6,'leaf'),e(5,81,1,2.6,'leaf'),e(11,81,.6,2.6,'leaf')]
def cover(i=1):   # the blanket over somebody in bed
    cl=['teal','red','sky','purple','must','navy'][i-1];R=RX(15);return [b(0,7.6,9.5,27,20,36,cl,7.6,R),E(V(-4.2,10.5,24),(4.2,4.6,4.),m(cl)),E(V(4.2,10.5,24),(4.2,4.6,4.),m(cl)),b(0,20.6,-6.6,26,4.6,5.4,'linen',2.2,R),b(0,8.5,-20.5,21,8,12,'white',3.4,RX(40))]
def chair():return [b(0,11,0,15,2.4,15,'plank',.8)]+[c((x,11,z),(x*1.12,0,z*1.12),1.3,'plankD') for x in(-6,6) for z in(-6,6)]+[c((x,11,-6.4),(x*1.05,31,-8.4),1.3,'plankD') for x in(-6,6)]+[b(0,y,-7.2-(y-20)*.1,13,3.4,1.8,'plank',.6) for y in(20,28)]
def torch(i=1):
    a,b_={3:('g_blue','g_blue2'),4:('g_vio','g_vio2'),6:('g_star','g_lamp2'),2:('g_em','g_em2')}.get(i,('g_em','g_em2'));s='stoneB' if i<4 else 'stoneK' if i!=5 else 'stoneW'
    return [k((0,20,0),(0,2,0),3,4.4,s),b(0,1.8,0,13,3.6,13,s,1),k((0,27,0),(0,20,0),7.4,3.4,s),torus(V(0,26.6,0),7,.9,'ironK' if i!=5 else 'gold')]+flame(0,25,0,1.5,a,b_)
def seal():return [k((0,3,0),(0,0,0),50,53,'stoneK'),torus(V(0,3.2,0),47,1.6,'ironK'),torus(V(0,3.2,0),33,1.2,'g_vio'),k((0,3.6,0),(0,3,0),14,14,'g_vio')]+[b(24*np.sin(q),3.4,24*np.cos(q),2.4,1.2,15,'g_vio2',.4,RY(np.degrees(q))) for q in np.arange(8)*np.pi/4]+sum([[shard(V(47*np.sin(q),2,47*np.cos(q)),V(np.sin(q)*.2,1,np.cos(q)*.2),20,5,'vsteel')] for q in np.arange(8)*np.pi/4+.39],[])
def shrine(mended=True):
    P_=[b(0,3,0,40,6,30,'stoneB',1.4),b(0,8,0,32,5,24,'stoneA',1.2)]
    if mended:return P_+[b(0,28,0,22,36,10,'stoneA',2.4),C(V(-6,46,0),V(6,46,0),6,6,m('stoneA')),E(V(0,32,5.4),(6,7.4,1.4),m('g_fog')),b(0,20,5.4,14,1.6,.8,'g_fog',.2)]+[torus(V(0,32,5.4),9,.9,'stoneB',(0,0,1))]
    return P_+[b(-3,17,0,20,14,10,'stoneA',2.4,RZ(-4)),rock(V(22,4,14),6,'stoneA',2),rock(V(-23,4,13),5,'stoneB',4)]
def stoneh():return [b(0,9,0,18,17,9,'stoneA',2.6,RZ(6)),E(V(0,10,4.8),(4,5,1),m('g_fog')),b(0,4,4.8,9,1.4,.6,'g_fog',.2)]
def jar(full=True,big=False):
    s=1.7 if big else 1.;return [k((0,14*s,0),(0,1,0),7*s,6*s,'glassb' if not full else 'g_aeth'),k((0,18*s,0),(0,14*s,0),4.4*s,7*s,'glassb'),k((0,21*s,0),(0,17.6*s,0),4.6*s,4.8*s,'gold'),torus(V(0,3*s,0),6.6*s,.9*s,'gold'),torus(V(0,14*s,0),7*s,.8*s,'gold')]+([E(V(-2*s,9*s,6*s),(2*s,3.6*s,1*s),m('g_lamp2'))] if full else [])
def mirror():return [k((0,6,0),(0,0,0),7,11,'gold'),c((0,5,0),(0,26,0),1.6,'gold'),torus(V(0,40,0),13,1.8,'gold',(0,0,1)),E(V(0,40,0),(12.4,12.4,1.2),m('glassb')),E(V(-4,44,1),(3,5,.8),m('white'),RZ(-30))]
def raw(p,v,n,f,mat,shade):   # a shape given by its own corners, for things that come by the hundred
    P=E(p,(1,1,1),m(mat));P.rad=float(np.linalg.norm(v,axis=1).max());P.f=lambda X:np.full(len(X),9.);P.f.kind=('T',v,n,f,shade);P.nocast=True;return P
def prick(p,d,l,r,mat,lo=.62):   # a leaf point or a thorn: three sides and a tip, open where it grows out
    d=nrm(np.asarray(d,float));x=nrm(np.cross(d,V(.31,.9,.2)));z=np.cross(d,x);an=np.arange(3)/3*2*np.pi;ring=x*np.cos(an)[:,None]+z*np.sin(an)[:,None]
    return raw(p,np.concatenate([ring*r,(d*l)[None]]),np.concatenate([ring,d[None]]),np.array([[0,1,3],[1,2,3],[2,0,3]]),mat,np.r_[np.full(3,lo),1.])
def cane(L_,r,mat,sd=4):   # a bent stick with four sides
    q=np.array(L_);c0=q.mean(0);tn=np.gradient(q,axis=0);v=[];n=[]
    for a,t in zip(q,tn):
        t=nrm(t);x=nrm(np.cross(t,V(.3,.2,.9)));z=np.cross(t,x)
        for k_ in range(sd):o=x*np.cos(k_*2*np.pi/sd)+z*np.sin(k_*2*np.pi/sd);v.append(a-c0+o*r);n.append(o)
    f=[]
    for i in range(len(q)-1):
        for k_ in range(sd):a,b_=i*sd+k_,i*sd+(k_+1)%sd;f+=[[a,b_,a+sd],[b_,b_+sd,a+sd]]
    return raw(c0,np.array(v),np.array(n),np.array(f),mat,np.full(len(v),.95))
def hedge(s=0):   # a wall of briar: leaves in clumps, twisted canes, long thorns and a few roses
    g=G(70+s*7);P_=[b(0,23,0,46,45,46,'leafD',8)]
    def out(face,a_,h_,o=0.):   # a point on one of the five sides, and the way out of the hedge
        return {0:(V(a_,h_,24.5+o),V(0,.12,1)),1:(V(24.5+o,h_,a_),V(1,.12,0)),2:(V(-24.5-o,h_,a_),V(-1,.12,0)),3:(V(a_,46.5+o,h_),V(0,1,.1)),4:(V(a_,h_,-24.5-o),V(0,.12,-1))}[face]
    F_=[0]*5+[3]*5+[1]*2+[2]*2+[3]
    for j in range(90):   # clumps of leaves, dark ones deep, light ones on top
        f_=F_[j%15];a_=g.uniform(-24,24);h_=g.uniform(3,46) if f_!=3 else g.uniform(-23,23);q,n=out(f_,a_,h_,g.uniform(-2.2,.6));up=(h_/46 if f_!=3 else 1.)
        r=g.uniform(3.2,4.6);mt='leaf' if g.rand()<.25+.55*up else 'moss' if g.rand()<.35 else 'leafD';P_.append(E(q,(r,r*.86,r),m(mt)))
        for k_ in range(3):   # pointed leaves sticking out of the clump
            d=nrm(n+V(*g.uniform(-.9,.9,3))+V(0,.25,0));P_.append(prick(q+d*r*.62,d,g.uniform(3.6,6.),1.7,mt if g.rand()<.6 else 'leaf'))
    canes=[]
    for j in range(7):   # canes that wind over the hedge
        f_=[0,3,0,1,3,2,0][j];x0=g.uniform(-24,-8);x1=g.uniform(8,24);h0,h1=(g.uniform(6,40),g.uniform(6,40)) if f_!=3 else (g.uniform(-18,18),g.uniform(-18,18));am=g.uniform(3,7);ph=g.uniform(0,6);n_=9;L_=[]
        for i in range(n_+1):
            u=i/n_;q,n=out(f_,x0+(x1-x0)*u,h0+(h1-h0)*u+am*np.sin(ph+u*7),1.6+1.3*np.sin(ph*2+u*9));L_.append((q,n))
        P_.append(cane([a for a,_ in L_],1.35,'bark'))
        for i,(q,n) in enumerate(L_[1:-1]):
            for k_ in range(2):d=nrm(n*1.0+V(*g.uniform(-.75,.75,3)));P_.append(prick(q+d*.7,d,g.uniform(5.,7.6),1.2,'hide',.8))
        canes.append(L_)
    for j in range(4):   # roses sit on the canes
        q,n=canes[[0,1,2,6][j]][int(g.randint(2,8))];q=q+n*2.2;P_+=[E(q,(2.5,2.3,2.5),m('rose')),E(q+n*1.2,(1.6,1.5,1.6),m('bloom')),E(q+n*2.1,(.8,.8,.8),m('rose'))]
    return P_
def shelf():
    g=G(4);P_=[b(0,34,0,54,68,14,'plankD',1)]+[b(0,y,2,48,1.8,13,'plank',.4) for y in(4,19,34,49,64)]
    for y in(5,20,35,50):
        x=-22
        while x<20:w=g.uniform(2.4,4.6);h=g.uniform(8,12);P_.append(b(x+w/2,y+h/2,5.4,w-.3,h,7,['red','teal','must','purple','navy','sky','greenD'][g.randint(7)],.5));x+=w
    return P_
def bars():return [c((x,0,0),(x,58,0),1.2,'ironK') for x in range(-24,25,8)]+[b(0,y,0,54,3,3,'ironK',.8) for y in(3,30,57)]
def throne():return [b(0,4,0,54,8,44,'stoneK',1.4),b(0,18,2,30,22,26,'stoneK',1.4),b(0,48,-12,32,66,7,'stoneK',1.6),shard(V(-14,78,-12),V(-.1,1,0),26,5,'vsteel'),shard(V(14,78,-12),V(.1,1,0),26,5,'vsteel'),shard(V(0,80,-12),V(0,1,0),36,6,'vsteel'),b(-17,30,2,6,5,26,'vsteel',1.4),b(17,30,2,6,5,26,'vsteel',1.4),b(0,30,2,25,3,22,'purple',1),b(0,54,-7.6,18,34,1.6,'purple',1),E(V(0,56,-6.4),(4,6,1),m('g_vio'))]
def tent(col='red'):
    P_=[];
    for s in(1,-1):P_.append(b(s*17,21,0,2,52,52,col,.8,RZ(s*40)))
    return P_+[c((0,42,28),(0,42,-28),1.4,'plankD'),b(0,20,-25,34,40,1.4,'linen',.4)]+[c((s*2,44,26),(-s*34,0,26),1.2,'plankD') for s in(1,-1)]+[k((0,54,28),(0,42,28),.8,.8,'gold'),b(6,50,28,11,7,.8,col,.2)]
def logp():return [c((-26,6,0),(26,6,4),6.4,'bark',5.4),k((-33.5,6,-.6),(-32,6,-.5),4.4,4.4,'wood'),c((6,10,2),(12,20,6),1.6,'bark'),E(V(-8,11.6,2),(9,2.4,5),m('moss')),E(V(16,10.4,4),(6,2,4),m('moss'))]
def snag():return [c((0,-1,0),(2,26,0),7,'bark',5.4),shard(V(1,24,0),V(.1,1,0),16,4.6,'wood'),shard(V(4,24,1),V(.3,1,.1),11,3,'wood')]+[c((0,2,0),(x,-.6,z),3,'bark',1.4) for x,z in((13,6),(-12,8),(-9,-10),(11,-8))]+[E(V(-3,14,5),(3.6,6,2),m('moss'))]
def arch():return [tube([V(-44,-2,0),V(-42,26,0),V(-26,56,2),V(0,68,0)],[8,7,6,5.4],m('bark')) if True else 0,tube([V(44,-2,0),V(42,28,0),V(24,58,-2),V(0,67,0)],[8,7,6,5.4],m('barkD'))]+[E(V(x,y,3),(11,5,8),m(q)) for x,y,q in((-10,70,'moss'),(8,71,'leaf'),(24,60,'moss'),(-28,56,'leaf'))]+[c((x,62,4),(x+1,44,5),.8,'moss') for x in(-12,4,18)]
def web():return [c((x1,y1,0),(x2,y2,0),.5,'thread') for x1,y1,x2,y2 in((0,34,0,66),(0,34,28,50),(0,34,32,30),(0,34,26,8),(0,34,0,2),(0,34,-26,8),(0,34,-32,30),(0,34,-28,50))]+sum([[c((r*32*np.sin(q),34+r*30*np.cos(q),0),(r*32*np.sin(q+np.pi/4),34+r*30*np.cos(q+np.pi/4),0),.4,'thread') for q in np.arange(8)*np.pi/4] for r in(.3,.55,.82)],[])
def bridge():   # one piece, 7.2 m long and wide enough for two: beams, boards, a rail on both sides
    g=G(5);P_=[b(0,-1.6,z,182,5,5,'plankD',.8) for z in(-38,38)]
    for i in range(20):x=-85.5+i*9;P_.append(b(x,1.7+g.uniform(-.2,.2),0,8.5,2.6,84+g.uniform(-1.6,1.6),'plank' if g.uniform()<.62 else 'wood' if g.uniform()<.5 else 'plankD',.6))
    for z in(-40,40):
        for x in(-86,-43,0,43,86):
            big=abs(x)>80;P_+=[b(x,13 if big else 11.5,z,6.4 if big else 4.6,27 if big else 23,6.4 if big else 4.6,'plankD',.8),b(x,27.4 if big else 23.8,z,8.4 if big else 6,2.4,8.4 if big else 6,'plank',.7)]
        P_+=[b(0,19.4,z,172,3,3.2,'plank',.8),b(0,10.6,z,172,2.4,2.4,'plank',.7)]
    return P_
def rope_post():return [c((0,0,0),(0,30,0),2.6,'plankD',2.2),torus(V(0,24,0),3.4,1.1,'ropeC'),torus(V(0,21.6,0),3.4,1.1,'ropeC'),e(0,31,0,3,'plank')]
def bell():return [b(sx*22,64,sz*22,7,128,7,'plankD',1) for sx in(1,-1) for sz in(1,-1)]+[b(0,34,0,48,68,48,'stoneA',1.4),b(0,70,0,56,5,56,'plankD',1)]+[b(x,30+y,24.6,12,8,1.6,'stoneB',.6) for x,y in((-12,20),(10,6),(-4,-12),(14,-22))]+[b(0,20,25,20,38,3,'plankD',.8),k((0,112,0),(0,92,0),5,13,'gold',curve=.7),torus(V(0,92,0),13,1.6,'gold'),e(0,90,0,3.4,'ironK'),c((0,120,0),(0,110,0),1.2,'ironK'),k((0,164,0),(0,128,0),1,38,'roofR'),b(0,127,0,58,4,58,'plankD',1)]
def pod():return cocoon()
def bookp():return [b(0,1.4,0,12,2,9,'page',.5,RY(12)),b(0,2.6,0,11,.8,8,'white',.2,RY(12))]
def bucket():return [k((0,11,0),(0,0,0),6,4.6,'plank'),torus(V(0,8.4,0),5.8,.7,'ironK'),k((0,10.4,0),(0,9.4,0),5.2,5.2,'waterD'),torus(V(0,12,0),5.6,.5,'ironK',(0,0,1))]
def rack():return [b(x,22,0,3.4,44,5,'plankD',.8) for x in(-20,20)]+[b(0,y,0,42,2.6,4,'plank',.6) for y in(14,34)]
def wmirror():return [b(0,30,0,28,56,4,'gold',2),b(0,30,1.6,22,50,3,'glassb',1),b(-4,36,3,3,24,1,'white',.4,RZ(-20)),b(0,2,3,30,4,12,'plankD',1)]
def closet():return [b(0,30,0,40,60,20,'plank',1),b(-9.6,30,10.2,17.6,54,1.6,'plankD',.6),b(9.6,30,10.2,17.6,54,1.6,'plankD',.6),e(-2,30,11.6,1.2,'gold'),e(2,30,11.6,1.2,'gold'),b(0,61,0,44,4,23,'plankD',1)]
def hearth():return [b(-20,22,0,12,44,20,'stoneA',1.6),b(20,22,0,12,44,20,'stoneB',1.6),b(0,48,0,54,8,24,'plank',1),b(0,22,-8,30,44,4,'stoneK',1),b(0,78,-4,34,54,14,'stoneA',1.6),c((-8,4,2),(8,5,4),2.4,'bark'),c((8,4,1),(-7,7,3),2.2,'barkD'),e(0,4,3,(8,1.6,4),'g_em')]
def fountain():return [k((0,9,0),(0,0,0),34,36,'stoneW'),k((0,9.6,0),(0,8,0),30,30,'waterD'),k((0,26,0),(0,8,0),4,7,'stoneW'),k((0,30,0),(0,25,0),14,5,'stoneW'),k((0,30.6,0),(0,29.6,0),12,12,'waterD'),e(0,36,0,5,'g_aeth')]
def beacon(lit=False):return [b(0,5,0,46,10,46,'stoneK',2),b(0,22,0,30,26,30,'stoneB',2),k((0,46,0),(0,34,0),21,13,'ironK')]+[c((x,42,z),(x*.3,56,z*.3),2,'bark') for x,z in((10,0),(-10,2),(2,10),(0,-10))]+(flame(0,46,0,4.6,'g_star','g_lamp2') if lit else [])
def stairs():return [b(0,3+j*5,18-j*9,70,6+j*0,12,'stoneB',.8) for j in range(6)]+[b(0,8+j*5,18-j*9-3,70,6,14,'stoneA',.6) for j in range(0)]
def cage():return [k((0,5,0),(0,0,0),24,26,'gold'),k((0,72,0),(0,56,0),2,24,'gold')]+[c((22*np.sin(q),4,22*np.cos(q)),(22*np.sin(q),58,22*np.cos(q)),1,'gold') for q in np.arange(12)*np.pi/6]+[e(0,76,0,4,'gold')]
def spool():return [k((0,3,0),(0,0,0),18,18,'plank'),k((0,33,0),(0,30,0),18,18,'plank'),k((0,30,0),(0,3,0),13,13,'silk')]+[torus(V(0,y,0),13,1,'thread') for y in range(5,30,4)]
def loom():return [b(x,30,0,5,60,8,'plankD',1) for x in(-30,30)]+[b(0,y,0,60,4,5,'plank',1) for y in(6,56)]+[c((x,7,1),(x,55,1),.5,'thread') for x in range(-24,25,4)]+[b(0,20,2,50,24,1.6,'teal',.4),b(0,20,3,40,3,1,'gold',.3),b(0,14,3,40,2,1,'silk',.3),b(0,26,3,40,2,1,'silk',.3)]
def candles(i=4):a,b_=('g_vio','g_vio2') if i==4 else ('g_em','g_em2');return sum([[c((x,0,z),(x,h,z),2.4,'page')]+flame(x,h+1,z,.62,a,b_) for x,z,h in((0,0,13),(-6,3,8),(6,2,6),(1,7,4))],[])
def orevein():return [rock(V(0,14,0),20,'stoneB',3),rock(V(-18,9,6),13,'stoneA',5),rock(V(17,8,5),12,'stoneB',9)]
def boulder(i=2):a=['stoneA','stoneA','stoneK','stoneK','stoneW','stoneK'][i-1];return [rock(V(0,13,0),18,a,3,(1.1,.9,1)),rock(V(-15,7,7),10,a,5),rock(V(14,5,9),8,a,8)]+([E(V(-2,27,-1),(11,3,8),m('moss'))] if i==1 else [E(V(-2,27,-1),(11,3,8),m('white'))] if i==2 else [])
def flowerpot():return [k((0,16,0),(0,2,0),12,9,'stoneW'),b(0,2,0,22,4,22,'stoneW',1),torus(V(0,16,0),12,1.4,'gold')]+[e(x,20+y,z,3.4,q) for x,y,z,q in((-6,0,3,'moss'),(6,0,2,'moss'),(0,1,6,'moss'),(-5,5,0,'ember'),(4,6,3,'sun'),(0,8,-2,'ember'),(8,5,-2,'sun'),(-9,5,3,'sun'))]
def lantern3():return [c((0,0,0),(0,52,0),3,'plankD',2.4),b(0,2,0,16,4,16,'stoneB',1.4),b(0,58,0,20,3,20,'ironK',1),k((0,78,0),(0,72,0),2,13,'ironK')]+[b(sx*8,65,sz*8,2,14,2,'ironK',.4) for sx in(1,-1) for sz in(1,-1)]+[k((0,62,0),(0,59.6,0),5,6,'brass')]
def lantern3l():return lantern3()+flame(0,61,0,1.4)
def houselong(i):return house(i,150,88,54,50,3)
def shop(i):return house(i,96,80,50,44,2)
def keepw():   # a piece of dark castle wall with a tower
    return [b(0,60,0,150,120,40,'stoneK',2)]+[b(x,126,8,20,14,22,'stoneK',1.4) for x in range(-65,66,26)]+[b(x,70,20.6,12,26,2,'g_vio2',1) for x in(-46,46)]+[b(0,32,20,44,64,4,'vsteel',2),b(0,31,22,36,60,3,'dark_v',1)]
def tower(i=4):a='stoneK' if i!=5 else 'stoneW';r='roofV' if i==4 else 'roofS' if i==5 else 'roofR';return [k((0,140,0),(0,0,0),26,30,a),k((0,146,0),(0,138,0),33,29,a),k((0,206,0),(0,146,0),1,35,r),e(0,208,0,4,'gold')]+[b(0,y,28,10,18,4,'g_vio2' if i==4 else 'glassY',1.4) for y in(40,86,122)]
def wbig():return []
def arrowp(L=26,shaft='wood',head='steel' if 'steel' in ID else 'stoneB',fl='white',r=.9):return [c((0,0,-L/2),(0,0,L/2-3),r,shaft),k((0,0,L/2+3),(0,0,L/2-3),.2,r*2.6,head)]+[b(sx*1.8,sy*1.8,-L/2+3,3.4 if sx else .7,3.4 if sy else .7,6,fl,.3) for sx,sy in((1,0),(-1,0),(0,1),(0,-1))]
def fallrock():return [rock(V(0,14,0),15,'stoneB',3,(1,1.1,1)),rock(V(7,8,5),8,'stoneB',6)]
def fallstar():return [E(V(0,12,0),(6,6,6),m('g_star')),E(V(0,12,0),(1.6,13,1.6),m('g_star')),E(V(0,12,0),(13,1.6,1.6),m('g_star'))]

# ---- version 2.1: things for your house
def rugr():return [k((0,.3,0),(0,0,0),44,44,'must'),k((0,.45,0),(0,.1,0),41,41,'teal'),k((0,.6,0),(0,.2,0),33,33,'linen'),k((0,.75,0),(0,.3,0),30.6,30.6,'red'),plate(V(0,.7,0),RX(-90),star_poly(8,19,10.5),.4,'must'),k((0,1.05,0),(0,.4,0),6,6,'teal')]
def rugl():return [b(0,.15,0,100,.4,66,'must',.1),b(0,.25,0,95,.5,61,'navy',.1),b(0,.35,0,84,.6,50,'linen',.1),b(0,.45,0,80,.7,46,'teal',.1)]+[b(s*51.6,.15,z,3.4,.4,2.6,'linen',.1) for s in(1,-1) for z in np.linspace(-30,30,11)]
def armchair(cl='red'):return [b(0,8,1,27,9,24,cl,3),b(0,13.6,3,19,5,19,cl,2.4),b(0,22,-10,27,30,7,cl,3.4,RX(-6))]+[b(s*12.6,14.6,1,6.4,11,24,cl,3) for s in(1,-1)]+[c((x,4,z),(x*1.05,0,z*1.05),1.6,'plankD') for x in(-10,10) for z in(-9,10)]+[E(V(2,18,-3),(6.4,5.4,2.8),m('must'),RX(-24))]
def nightst():return [b(0,9,0,16,16,13,'plank',1),b(0,18,0,18.4,2,15,'plankD',.8),b(0,11.6,6.8,11.6,6.4,1.2,'plankD',.5),e(0,11.6,7.8,1.1,'brass')]+[b(x,1,z,2.6,3,2.6,'plankD',.5) for x in(-6.4,6.4) for z in(-5,5)]+[b(-3.6,20.2,1.6,8,2,6.4,'navy',.5,RY(14)),b(-3.4,22,1.4,7,1.6,5.8,'red',.4,RY(-6)),k((4.8,20.2,-1),(4.8,19,-1),3,3.4,'brass'),c((4.8,20,-1),(4.8,25,-1),1.3,'page')]+flame(4.8,26,-1,.5)
def easel():return [c((-13,0,7),(-2,52,-5),1.4,'plankD'),c((13,0,7),(2,52,-5),1.4,'plankD'),c((0,0,-15),(0,50,-6),1.4,'plankD'),b(0,17.6,5.4,36,2.4,5,'plank',.6),b(0,32,1,38,29,2,'plank',.6,RX(-14)),b(0,32.2,2.4,34,25,1,'page',.3,RX(-14))]+[c((x0,y0,2.9+(32-y0)*.25),(x1,y1,2.9+(32-y1)*.25),.55,q) for x0,y0,x1,y1,q in((-10,24,-10,33,'navy'),(-10,24,8,24,'navy'),(8,24,8,33,'navy'),(-12,32.6,-1,41,'red'),(-1,41,10,32.6,'red'),(-10,33,8,33,'navy'),(-3,24,-3,30,'navy'),(-3,30,1,30,'navy'),(1,30,1,24,'navy'))]
def stand_(q):   # your gear on a wooden stand, one for each class
    P_=[k((0,3,0),(0,0,0),8,10,'plankD'),c((0,2,0),(0,44,0),1.8,'plank'),c((-10,37,0),(10,37,0),1.6,'plank')]
    if q==0:P_+=[k((0,39,0),(0,22,0),10,7.6,'steel',sq=.8),k((0,24,0),(0,14,0),8,10.4,'navy',folds=9,amp=.7),b(0,23,0,16.4,2.8,13,'gold',1)]+[e(s*11,37,0,(5,4.4,5.2),'steel') for s in(1,-1)]+[e(0,48,0,(6.2,7,6.4),'steel'),b(0,47.4,5.6,8.4,2,2,'ink',.5),b(0,55,-1.6,2.4,6,10,'red',1),b(0,31,8.4,3,8,1.4,'gold',.6)]
    if q==1:P_+=[k((0,39,0),(0,18,0),9.4,9.6,'greenD' if 'greenD' in ID else 'leaf',sq=.8),b(0,24,0,18.4,3,15,'plankD',1),k((0,41,0),(0,33,0),6,12,'plank',folds=8,amp=.8),k((0,56,-3),(0,42,.6),2.4,7.6,'greenD' if 'greenD' in ID else 'leaf',curve=.6),e(0,46.6,4.4,(4.6,5,3.2),'ink')]+[tube([V(15,8,3),V(21,22,3),V(21,34,3),V(15,48,3)],[.8,1.3,1.3,.8],m('wood')),c((15,8,3),(15,48,3),.4,'thread')]
    if q==2:P_+=[k((0,41,0),(0,5,0),6.4,13.4,'purple',folds=9,amp=1.1),b(0,27,0,17,2.6,15,'gold',1),k((0,48.6,0),(0,47,0),13.6,13.6,'purpleD' if 'purpleD' in ID else 'purple'),k((3,70,-3),(0,48,0),.8,7.6,'purple'),torus(V(0,49.6,0),7.4,1.1,'gold'),c((16,0,3),(16,46,3),1.2,'wood'),e(16,49,3,3.6,'g_aeth')]+[k((s*13,28,2),(s*7,38,0),4.6,3.4,'purple') for s in(1,-1)]
    return P_
def wstand():return [k((0,2.2,0),(0,0,0),11,12.6,'plankD'),k((0,2.8,0),(0,1.4,0),9.6,10.6,'plank'),c((0,2,-1),(0,34,-.6),1.5,'plank'),e(0,38.6,.2,(5.5,6.6,5.9),'plank'),k((0,33.6,-.2),(0,31,-.4),2.6,3.4,'plankD')]   # what an armor stand is made of: a foot, a pole, and a wooden head for the helmet
def planterw():return [b(0,6,0,56,11,20,'plank',.9),b(0,11.6,0,58,2,22,'plankD',.7),b(0,12.2,0,53,1.8,17,'bark',.5)]+[b(x,6,10.4,2.4,11,1.4,'plankD',.4) for x in(-26,-9,9,26)]+[c((x,12,z),(x+dx,12+h,z+1),.8,'leaf',.3) for x,z,dx,h in((-22,2,-2,8),(-20,-3,1,11),(-12,3,2,7),(-6,-3,-1,12),(-3,3,1,6),(4,-2,2,10),(9,3,-2,7),(15,-3,1,12),(18,2,2,8),(23,-1,-1,9))]+[e(x,13.4,z,(3.4,2.4,3),'moss' if j%2 else 'leaf') for j,(x,z) in enumerate(((-24,-1),(-15,1),(-9,2),(0,0),(7,-1),(13,2),(21,3)))]+[e(-20,24,-3,1.7,'rose'),e(-6.6,25,-3,1.7,'white'),e(16,25,-3,1.7,'rose'),k((0,24,-6),(0,12,-6),4.4,4.8,'stoneB'),k((0,30,-6),(0,24,-6),1,7,'clay'),e(0,19,-1.6,1.4,'g_lamp')]
def trophyw():   # a cabinet with a wide board above it, with room for something from every boss
    return [b(0,10,0,66,18,17,'plank',1),b(0,20,0,69,2.6,19,'plankD',.8)]+[b(x,10.4,8.8,18.6,12.4,1.4,'plankD',.5) for x in(-21,0,21)]+[e(x,10.4,10,1.2,'brass') for x in(-21,0,21)]+[b(0,48,-7,70,44,2.6,'plankD',1),b(0,48,-5.6,65,39.4,1.2,'navy',.5)]+[b(0,y,-5.4,72,3,4,'plank',.8) for y in(70,26)]+[c((-28,21,2),(-28,27,2),1.5,'page'),c((-23,21,4),(-23,25,4),1.5,'page')]+flame(-28,28,2,.5)+flame(-23,26,4,.45)+[k((26,29,2),(26,21.4,2),4,2.6,'clay'),e(26,31,2,4,'leaf'),e(23.6,33,3,2.2,'rose'),e(28.6,33.4,2.6,2,'white')]
def plaque(i):
    P_=[plate(V(0,0,0),np.eye(3),[(-8,8),(8,8),(8,-2),(0,-10),(-8,-2)],2.2,'gold'),plate(V(0,.2,.8),np.eye(3),[(-6.6,6.6),(6.6,6.6),(6.6,-1.6),(0,-8.2),(-6.6,-1.6)],1.8,'plank')]
    if i==1:P_+=[e(0,-1,3,(2.6,3.4,2.4),'moss')]+[tube([V(s*1.2,1,3),V(s*4.6,4,3.4),V(s*5,9,3.4),V(s*3.6,12,3.4)],[.8,.75,.6,.3],m('wood')) for s in(1,-1)]+[c((s*4.8,6,3.4),(s*8,9,3.6),.55,'wood',.25) for s in(1,-1)]
    if i==2:P_+=[k((0,2.6,3),(0,-2.6,3),4.8,4.2,'gold')]+[k((x,7.6,3+z),(x,2,3+z),.2,1.5,'gold') for x,z in((-4,0),(0,1.6),(4,0))]+[e(0,.2,7,1.2,'g_em')]
    if i==3:P_+=[shard(V(-2.4,-5,3),V(-.35,1,.1),14,2.6,'crystal'),shard(V(2.4,-5,3),V(.35,1,.1),14,2.6,'crystal'),e(0,-2.4,3.4,(3,2.6,2),'teal')]
    if i==4:P_+=[k((0,.6,3),(0,-4,3),5,4.4,'vsteel')]+[shard(V(x,0,3+z),V(x*.05,1,0),h,1.4,'vsteel') for x,z,h in((-4,0,7),(-1.6,1.6,9),(1.6,1.6,9),(4,0,7))]+[e(0,-1.6,7.2,1.7,'g_vio')]
    if i==5:P_+=[k((0,0,4),(0,0,1.8),4.6,4.6,'gold'),e(0,0,3.8,(2.8,2.8,1.6),'g_aeth')]+[b(6.6*np.cos(q),6.6*np.sin(q),2.6,3.4,1.5,1.2,'gold',.4,RZ(np.degrees(q))) for q in np.arange(8)*np.pi/4]
    if i==6:P_+=[plate(V(0,0,3),np.eye(3),star_poly(5,8,3.6),2,'g_star')]
    return P_
def starwin():   # a wide round window with the night in it
    return [k((0,0,1.8),(0,0,-1.4),30,31,'plankD'),k((0,0,2.6),(0,0,.4),25.6,25.6,'g_nite' if 'g_nite' in ID else 'navy'),torus(V(0,0,2.6),27.6,1.8,'gold',(0,0,1))]+[c((25.6*np.cos(q),25.6*np.sin(q),3),(-25.6*np.cos(q),-25.6*np.sin(q),3),.7,'gold') for q in(np.pi/6,np.pi/2,np.pi*5/6)]+[e(x,y,2.8,r_,'g_star') for x,y,r_ in((-13,9,1.3),(-6,17,.9),(5,14,1.1),(14,10,.8),(18,-2,1.2),(10,-6,.8),(12,-15,1.1),(-3,-18,.9),(-9,-8,1.2),(-19,-3,.8),(-15,-13,.8),(4,3,.7),(-5,2,.8))]+[plate(V(8,6,3.2),np.eye(3),star_poly(4,5.4,1.5),.8,'g_star')]
# ---- version 2.1: things for the towns
CLT=['red','teal','sky','purple','must','navy']
def smithy(i):   # an open workshop: a roof on six posts and a back wall, wide enough for the work table, the forge and the enchanting table
    st=ST[i];w=274;P_=[b(0,43,0,w,86,4,st[0] if i!=3 else 'tung',.8),b(0,5,1,w+4,10,7,st[3],1)]+[b(x,46,2.4,5.6,92,5,st[1],.6) for x in(-135,-46,46,135)]+[b(0,64,2.4,w,4,4,st[1],.5)]
    P_+=[b(x,42,56,6,84,6,st[1],.7) for x in(-135,-46,46,135)]+[b(x,2.4,56,12,5,12,st[3],1) for x in(-135,-46,46,135)]+[b(0,84,56,w+8,5,5,st[1],.6)]+[b(x+s*8,76,56,16,3,3,st[1],.5,RZ(s*42)) for x in(-135,-46,46,135) for s in((1,) if x<-100 else (-1,) if x>100 else (1,-1))]
    n=16;g=G(i);R=RX(17)   # one slope, a little lower in front
    for r_ in range(5):
        u=(r_+.5)/5
        for j in range(n):P_.append(b(-w/2-6+(w+12)*(j+.5)/n,109-u*23+g.uniform(-.25,.25),-9+u*76,(w+12)/n-.5,2.8,19,st[2] if i!=5 else 'roofS',.8,R))
    P_+=[b(0,110,-9,w+14,4,5,st[1],.8),b(4,108,24,22,40,18,'stoneB' if i not in(4,5,6) else st[3],1.4),b(4,128,24,26,4,22,'stoneA' if i not in(4,5,6) else st[1],1)]   # the chimney of the forge
    P_+=[c((-120+j*9,64,4),(-120+j*9,52-(j%3)*3,5),.8,q) for j,q in enumerate(('steel','copper','steel','ironK','plankD'))]+[b(-92,46,5,34,2.4,8,st[1],.5)]+[k((x,53,5),(x,47,5),2.6,2.2,q) for x,q in((-104,'clay'),(-97,'glassY'),(-88,'brass'),(-81,'clay'))]
    P_+=[b(94,44,4.6,40,30,1.4,CLT[i-1],.5),plate(V(94,45,6),np.eye(3),star_poly(5,9,4),1,'gold')]   # a banner behind the enchanting table
    return P_
def rail(i):   # a low fence 2.4 m long, in the way of each town
    st=ST[i];X=(-30,0,30)
    if i==1:return [b(x,9,0,4,20,4,'plank',.8,RZ((x%7)-3)) for x in X]+[b(0,14,2.4,62,3.4,2,'plank',.6,RZ(1)),b(0,7,2.4,62,3.4,2,'plankD',.6,RZ(-1))]+[e(-18,3,3,(5,4,4),'leaf'),e(-16,6.4,4.4,1.7,'rose'),e(-21,5.6,4.6,1.5,'white')]
    if i==2:return [b(-22+j*14.6+(r_%2)*4-2,4+r_*7.4,0,13.6,7,10-r_,'stoneA' if (j+r_)%3 else 'stoneB',1.6,RZ((j*7+r_)%5-2)) for r_ in range(2) for j in range(4)]+[E(V(-14,15.4,0),(13,1.6,4.6),m('white')),E(V(17,15.2,0),(9,1.4,4.2),m('white'))]
    if i==3:return [c((x,0,0),(x,22,0),2,'tung',1.5) for x in X]+[e(x,23,0,2.8,'g_blue' if x==0 else 'silk') for x in X]+[tube([V(a,y,0),V(a+15,y-4,0),V(a+30,y,0)],[.8,.8,.8],m('thread')) for a in(-30,0) for y in(18,10)]
    if i==4:return [b(0,3,0,64,2.4,3,'ironK',.5),b(0,17,0,64,2,2.4,'ironK',.5)]+[c((x,1,0),(x,22 if j%2 else 25,0),.9,'ironK') for j,x in enumerate(np.linspace(-29,29,11))]+[k((x,28 if not j%2 else 25,0),(x,24 if not j%2 else 21,0),.2,1.7,'ironK') for j,x in enumerate(np.linspace(-29,29,11))]
    if i==5:return [b(0,1.6,0,64,3.2,8,'stoneW',.8),b(0,18.4,0,65,3.4,8,'marble',.9)]+[k((x,17,0),(x,3,0),2.2,3,'stoneW') for x in np.linspace(-22,22,6)]+[b(x,10,0,6.4,20,8.6,'stoneW',.8) for x in(-30,30)]+[e(x,23,0,3,'gold') for x in(-30,30)]
    return [b(x,10,0,5,20,5,'stoneK',.8) for x in(-30,30)]+[plate(V(x,25,0),np.eye(3),star_poly(5,5.4,2.4),1.8,'g_star') for x in(-30,30)]+[torus(V(x,17-6*np.sin(np.pi*(j+.5)/9),0),2.6,.7,'starm',(0,0,1) if j%2 else (0,1,0)) for j,x in enumerate(np.linspace(-25,25,9))]
def planter(i):   # a flower box
    st=ST[i];g=G(i+3);w_={1:'plank',2:'stoneB',3:'tung',4:'stoneK',5:'marble',6:'stoneK'}[i];fl={1:('rose','white','must'),2:('white','sky','lich' if 'lich' in ID else 'white'),3:('crystal','g_blue2','teal'),4:('purple','g_vio2','white'),5:('sun','ember','white'),6:('g_star','purple','white')}[i];lf='leaf' if i in(1,2,5) else 'greenD' if 'greenD' in ID else 'leaf'
    return [b(0,5,0,44,9,15,w_,.9),b(0,9.8,0,46,1.8,17,st[1],.6),b(0,10.4,0,41,1.4,12,'bark',.4)]+[e(-17+j*6.8,13+g.uniform(0,2),g.uniform(-2.4,2.4),(4.4,3.8,4.2),lf) for j in range(6)]+[e(-19+j*3.6+g.uniform(-1,1),16.4+g.uniform(0,2.6),g.uniform(-3,4.4),1.7,fl[j%3]) for j in range(11)]
def bench(i=1):w_,l_=('plank','plankD') if i<5 and i!=4 else ('stoneK','ironK') if i in(4,6) else ('marble','stoneW');return [b(0,10,1,42,2.8,13,w_,.8),b(0,20,-6.4,42,7,2.2,w_,.8,RX(-9))]+[b(s*16,5,1,4,10,11,l_,.7) for s in(1,-1)]+[b(s*16,14,-6.2,3,14,2.4,l_,.5,RX(-9)) for s in(1,-1)]
def banner(i):
    st=ST[i];cl=CLT[i-1];return [b(0,2.4,0,12,5,12,st[3],1),c((0,3,0),(0,88,0),1.9,st[1] if i!=3 else 'tung',1.5),e(0,90,0,3,'gold'),c((-1,80,1),(23,80,1),1.3,st[1] if i!=3 else 'tung'),b(12,59,1.4,20,40,1.6,cl,.4),b(12,40,1.4,20,3,2,'gold',.4)]+[plate(V(12+s*6.6,35,1.4),np.eye(3),[(-3.4,4),(3.4,4),(0,-5)],1.4,cl) for s in(-1,0,1)]+[plate(V(12,61,2.8),np.eye(3),star_poly(5,6.4,2.8) if i!=5 else star_poly(8,7,4.4),1.,'gold')]
def garden(i):   # a vegetable bed with a low border
    g=G(i+20);w_='plankD' if i<3 else 'stoneK' if i in(4,6,3) else 'stoneW';P_=[b(0,3,z,84,6,3.4,w_,.8) for z in(-25,25)]+[b(x,3,0,3.4,6,50,w_,.8) for x in(-41,41)]+[b(0,2,0,80,4,48,'bark',1)]+[E(V(0,4,z),(38,2.4,4.6),m('bark')) for z in(-16,0,16)]
    A={1:('cabbage','carrot','leaf'),2:('cabbage','leaf','apple'),3:('teal','crystal','teal'),4:('purple','greenD' if 'greenD' in ID else 'leaf','purple'),5:('must','carrot','leaf'),6:('purple','g_star','navy')}[i]
    for r_,z in enumerate((-16,0,16)):
        for j in range(8):
            x=-34+j*9.7+g.uniform(-.8,.8)
            if r_==1:P_+=[e(x,7,z,1.8,A[1])]+[c((x,8,z),(x+d*3.4,15+abs(d)*-1.4,z+d2*2),.8,'leaf' if i in(1,2,5) else 'teal',.3) for d,d2 in((-1,0),(0,1),(1,-.6))]
            else:P_+=[e(x,8,z,(3.8,3.2,3.8),A[r_]),e(x,10,z+.6,(2.4,2.2,2.4),'leaf' if i in(1,2,5) else A[2])]
    return P_
def laundry(i=1):
    P_=[c((x,0,0),(x,46,0),1.8,'plankD',1.4) for x in(-46,46)]+[tube([V(-46,44,0),V(0,39,0),V(46,44,0)],[.6,.6,.6],m('ropeC'))]
    for j,(x,w_,h,q) in enumerate(((-31,15,17,'linen'),(-12,17,21,CLT[i-1]),(7,13,15,'white'),(27,18,19,'must'))):y=39.6+abs(x)*.07;P_+=[b(x,y-h/2,0,w_,h,1.6,q,.6,RX(4-j*3)),b(x-w_*.32,y+.8,0,1.4,3,2.4,'plank',.3),b(x+w_*.32,y+.8,0,1.4,3,2.4,'plank',.3)]
    return P_+[k((-34,8,9),(-34,0,9),8,6,'straw'),e(-34,8,9,(6.6,3,6.6),'white')]
def woodpile():
    g=G(5);P_=[b(x,17,0,3.4,36,16,'plankD',.6) for x in(-33,33)]+[b(0,1.4,0,66,3,16,'plankD',.6)]
    for r_ in range(4):
        for j in range(9-r_%2):x=-27+j*6.8+(r_%2)*3.4;y=6+r_*6;P_+=[c((x,y,-9),(x,y,8),3.3,'bark'),k((x,y,9.6),(x,y,8),2.8,2.8,'wood')]
    return P_+roof(66,14,35,8,'thatch',5,3,'plankD')
def housec(i):   # two floors, narrow, with a small porch roof between them
    st=ST[i]
    if i==3:   # two silk rooms, one above the other
        return [k((0,52,0),(0,6,0),42,35,'silk',folds=12,amp=2.0),k((0,7,0),(0,1,0),37,39,'stoneK'),k((0,66,0),(0,50,0),34,50,'roofB',folds=10,amp=2.6),k((0,98,0),(0,62,0),36,31,'silk',folds=12,amp=1.8),k((0,150,0),(0,96,0),2,47,'roofB',folds=10,amp=3.2,curve=1.35),c((0,148,0),(0,158,0),2,'teal'),e(0,160,0,4,'g_blue'),b(0,22,35,26,44,6,'tung',2.4),b(0,21,37,20,40,5,'teal',2),e(6,20,40,1.5,'gold')]+ring(V(0,30,0),39.5,1.1,'thread',n=22)+ring(V(0,80,0),34,1.1,'thread',n=20)+sum([[E(V(33.4*np.sin(np.radians(q)),80,33.4*np.cos(np.radians(q))),(6.6,9,3),m('tung'),RY(q)),E(V(34.4*np.sin(np.radians(q)),80,34.4*np.cos(np.radians(q))),(5,7.2,3.2),m('glassY'),RY(q))] for q in(-34,34)],[])
    w,d,h=92,78,92;P_=[b(0,4,0,w+5,8,d+5,st[3],1),b(0,h/2,0,w,h,d,st[0],.8)]+[b(x,h/2,z,5.5,h,5.5,st[1],.6) for x in(-w/2+2,w/2-2) for z in(-d/2+2,d/2-2)]+[b(0,y,d/2,w,4.5,3,st[1],.5) for y in(48,h-2)]
    P_+=door(-20,d/2+.6,st,42,24)+window(20,30,d/2+1,st)+window(-20,68,d/2+1,st)+window(20,68,d/2+1,st)
    P_+=[b(-34+j*9.8,52-.2*(j%2),d/2+9,9.4,2.6,21,st[2] if i!=5 else 'roofS',.7,RX(18)) for j in range(8)]
    for s in(1,-1):P_+=[b(s*(w/2+1),y,0,2.6,17,15,st[1],.5) for y in(31,69)]+[b(s*(w/2+1.6),y,0,2.4,13,11,st[5],.3) for y in(31,69)]
    if i==5:P_+=[b(0,h+3,0,w+8,6,d+8,'stoneW',1),b(0,h+12,0,w-10,12,d-10,'stoneW',1)]+[k((0,h+16+28*np.cos(np.radians(q)),0),(0,h+16+28*np.cos(np.radians(q+10)),0),32*np.sin(np.radians(max(q,.5))),32*np.sin(np.radians(q+10)),'roofS') for q in range(0,90,10)]+[c((0,h+42,0),(0,h+54,0),1.4,'gold'),e(0,h+55,0,3,'gold')]
    elif i==6:P_+=roof(w,d,h,34,'roofB',7,6,'gold',4)+[plate(V(0,h+46,0),np.eye(3),star_poly(5,10,4.4),1.6,'g_star')]
    else:P_+=roof(w,d,h,42,st[2],9,7,st[1],4)+[b(w*.26,h+30,-d*.12,13,36,13,'stoneA',1.5),b(w*.26,h+49,-d*.12,17,5,17,'stoneB',1)]
    return P_

J={}
for i in range(1,7):J.update({f'house{i}':(house,(i,),(58,44)),f'houseb{i}':(houselong,(i,),(78,46)),f'shop{i}':(shop,(i,),(50,42)),f'lamp{i}':(lamp,(i,),5),f'stall{i}':(stall,(i,),(31,17)),f'cart{i}':(cartfull,(i,),(26,17)),f'carth{i}':(carthalf,(i,),(26,17)),f'win{i}':(win,(i,),0),f'torch{i}':(torch,(i,),6),f'bed{i}':(bed,(i,),(14,30)),f'pillar{i}':(pillar,(i,),14),f'boulder{i}':(boulder,(i,),20),f'chest{i}':(chest,(False,i),(16,10)),f'chesto{i}':(chest,(True,i),(16,10))})
J.update(forge=(forge,(),(29,16)),ench=(ench,(),23),myhouse=(myhouse,(),(60,46)),healing=(healing,(),(90,50)),fence=(fence,(),(26,3)),fencew=(fencew,(),(27,4)),sign=(sign,(),4),well=(well,(),22),wellb=(well,(False,),22),barrel=(barrel,(),9),crate=(crate,(),(9,9)),pots=(pots,(),6),work=(table_work,(),(31,13)),cart0=(cart,(),(26,17)),board=(board,(),(24,4)),poster=(poster,(),4),table=(tablec,(),17),tableset=(tablec,(True,),17),grave0=(grave,(0,),8),grave1=(grave,(1,),8),grave2=(grave,(2,),8),shrooms=(shrooms,(),8),crystals=(crystals,(),12),crystalv=(crystals,('vshard' if 'vshard' in ID else 'purple',),12),crystalp=(crystals,('gem',),12),crystalg=(crystals,('mint',),12),crystalw=(crystals,('icew',),12),cocoon=(cocoon,(),9),pillarb=(pillar,(5,64,True),15),fire=(fire,(),15),fire0=(fire,(False,),15),seal=(seal,(),0),shrine=(shrine,(),(20,14)),shrineb=(shrine,(False,),(20,14)),stoneh=(stoneh,(),0),jar=(jar,(),7),jarbig=(jar,(True,True),12),jar0=(jar,(False,),7),mirror=(mirror,(),10),hedge0=(hedge,(0,),0),hedge1=(hedge,(1,),0),hedge2=(hedge,(2,),0),shelf=(shelf,(),(27,8)),bars=(bars,(),(27,3)),throne=(throne,(),(27,22)),tentr=(tent,('red',),(30,27)),tentp=(tent,('purple',),(30,27)),log=(logp,(),(30,7)),snag=(snag,(),9),arch=(arch,(),0),web=(web,(),0),bridge=(bridge,(),0),post=(rope_post,(),4),bell=(bell,(),28),page=(bookp,(),0),bucket=(bucket,(),6),rack=(rack,(),(21,4)),wmirror=(wmirror,(),(15,6)),closet=(closet,(),(21,12)),hearth=(hearth,(),(27,12)),fountain=(fountain,(),36),beacon=(beacon,(),23),beaconl=(beacon,(True,),23),stairs=(stairs,(),0),cage=(cage,(),0),spool=(spool,(),18),loom=(loom,(),(33,6)),candles=(candles,(),6),candlesy=(candles,(1,),6),flowerpot=(flowerpot,(),12),lantern=(lantern3,(),8),lanternl=(lantern3l,(),8),keepw=(keepw,(),(76,22)),tower4=(tower,(4,),31),tower5=(tower,(5,),31))
J.update(bookp=(bookp,(),0),flame1=(flame1,(),0),bookcase0=(bookcase,(0,),(18,9)),bookcase1=(bookcase,(1,),(18,9)),chair=(chair,(),(8,8)))
J.update(rugr=(rugr,(),0),rugl=(rugl,(),0),armchair=(armchair,(),(14,13)),armchairb=(armchair,('teal',),(14,13)),nightst=(nightst,(),(9,8)),easel=(easel,(),(14,9)),planterw=(planterw,(),(29,11)),trophyw=(trophyw,(),(35,10)),starwin=(starwin,(),0),woodpile=(woodpile,(),(35,10)))
for i in range(3):J['stand%d'%i]=(stand_,(i,),10)
J['wstand']=(wstand,(),8)
for i in range(1,7):J.update({f'plaque{i}':(plaque,(i,),0),f'smithy{i}':(smithy,(i,),(138,5)),f'rail{i}':(rail,(i,),(33,4)),f'planter{i}':(planter,(i,),(23,9)),f'bench{i}':(bench,(i,),(21,8)),f'banner{i}':(banner,(i,),6),f'garden{i}':(garden,(i,),(43,27)),f'laundry{i}':(laundry,(i,),(47,3)),f'housec{i}':(housec,(i,),(48,42) if i!=3 else 44)})
for i in range(1,7):J['cover%d'%i]=(cover,(i,),0)
J.update(p_arrow=(arrowp,(),0),p_dart=(arrowp,(13,'plank','ironK','rose',.7),0),p_bolt=(arrowp,(18,'plankD','stoneW','red',1.2),0),p_thorn=(lambda:[k((0,0,9),(0,0,-6),.2,3,'moss'),k((0,0,-9),(0,0,-6),.6,3,'moss')],(),0),p_quill=(lambda:[k((0,0,13),(0,0,-8),.2,1.7,'white'),k((0,0,-13),(0,0,-8),.4,1.7,'ironK')],(),0),p_nugget=(lambda:[rock(V(0,0,0),4.4,'copper',2)],(),0),p_stone=(lambda:[rock(V(0,0,0),3.6,'stoneA',2)],(),0),p_rock=(lambda:[rock(V(0,0,0),7,'stoneB',4)],(),0),fallrock=(fallrock,(),14),fallstar=(fallstar,(),0),flask=(lambda:[E(V(0,6,0),(5.4,6,5.4),m('glassY')),k((0,17,0),(0,11,0),1.8,2,'white'),k((0,19,0),(0,16.6,0),1.6,2,'plank'),E(V(0,5,1.6),(3.8,4,3.8),m('rose'))],(),0))
NMS={**NAMES} if isinstance(NAMES,dict) else NAMES
def job(n):
    t0=time.time();CO[0]=1.6;LITE[0]=True
    try:
        fn,a,col=J[n];ps=[p for p in fn(*a) if p];fl=[]
        def fz(x):
            for y in x:
                if isinstance(y,(list,tuple)):fz(y)
                else:fl.append(y)
        fz(ps);M=Model(NMS);M.add('a',fl,rigid(0),cull=True,det=4.2 if n.startswith('hedge') else 1.9);v=np.concatenate([x[0] for x in M.parts['a']]);M.bones={'names':['w'],'pos':[[0,0,0]]}
        r=M.save('prop/'+n,PAL,{'lo':v.min(0).round(1).tolist(),'hi':v.max(0).round(1).tolist(),'col':list(col) if isinstance(col,tuple) else col});return n,*r,round(time.time()-t0,1)
    except Exception:
        import traceback;return 'ERROR',n,traceback.format_exc()[-600:]
if __name__=='__main__':
    w=what or list(J);w=[n for n in J if any(n==q or (q.endswith('*') and n.startswith(q[:-1])) for q in w)]
    with Pool(4) as p:
        for r in p.imap_unordered(job,w,chunksize=1):print(*r,flush=True)
