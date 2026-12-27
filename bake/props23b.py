"""the second half of the props of 2.3: rooms and buildings"""
import sys
from props23 import *
from props23 import J3
def bricks(x0,x1,y0,y1,z,d,a,b_,bw=15,bh=8,seed=1,gap=.9,jit=.5):
    """a wall of cut stones, its front at z"""
    g=G(seed);P_=[b((x0+x1)/2,(y0+y1)/2,z-d/2-1,x1-x0,y1-y0,d,b_,.4)];r_=0;y=y0
    while y<y1-1:
        h=min(bh,y1-y);x=x0-(bw*.5 if r_%2 else 0)
        while x<x1-1:
            w=bw*g.uniform(.8,1.25);xa,xb=max(x,x0),min(x+w,x1)
            if xb-xa>2.4:P_.append(b((xa+xb)/2,y+h/2,z-1+g.uniform(-jit,jit)*.6,xb-xa-gap,h-gap,2.6,a if g.rand()<.78 else b_,.7))
            x+=w
        y+=h;r_+=1
    return P_
def flag(x,y,z,w,h,mat,trim,sign='star',torn=False,seed=0):
    P_=surf(lambda u,v:(x+(u-.5)*w*(1-.04*v),y-v*(h-(5*abs(u-.5)*2 if not torn else -3*np.sin(u*17+seed))),z+.9*np.sin(u*6+v*3+seed)*v),13,9,mat,lambda u,v:.9+.16*np.sin(u*6+v*3+seed));P_+=[c((x-w/2-1.5,y+.6,z),(x+w/2+1.5,y+.6,z),.9,trim)]
    if sign:P_+=[plate(V(x,y-h*.42,z+1.3),np.eye(3),star_poly(4,w*.34,w*.11) if sign=='pale' else star_poly(8,w*.34,w*.2),.6,'chalk' if sign=='pale' else 'gold')]
    return P_
def torchw(x,y,z,gl=('g_em','g_em2')):return [b(x,y-3,z+.6,3.4,8,1.4,'ironK',.5),c((x,y-4,z+1),(x,y,z+5),.8,'ironK'),k((x,y+4,z+5),(x,y,z+5),2.6,1.6,'ironK')]+flame(x,y+4,z+5,1.,*gl)
# ---- swinging doors. The hinge is at x 0, the leaf goes to the right, 1.6 m wide
def doorbar(w=42,h=56,mt='ironK'):   # iron bars, with a lock
    P_=[b(w/2,y,0,w,3,2.6,mt,.6) for y in(3,h*.36,h*.62,h-1.6)]+[c((x,2,0),(x,h-1,0),1.15,mt) for x in np.linspace(1.6,w-1.6,7)]
    return P_+[b(w-6.5,h*.45,1.2,9,9,3.4,'brass' if mt!='gold' else 'steel',.8),e(w-6.5,h*.46,3.2,1.3,'ink'),b(w-6.5,h*.42,3.1,.9,3,.6,'ink',.1),c((0,0,0),(0,h+1,0),1.5,mt)]
def doorwood(w=42,h=60,a='plank',b_='plankD',ir='ironK'):
    return [b((i+.5)*w/6,h/2,0,w/6-.6,h,3.4,a if i%2 else b_,.5) for i in range(6)]+[b(w/2,y,2.1,w-2,3.6,1.2,ir,.4) for y in(9,h/2,h-9)]+[e(x,y,3,.9,ir) for x in(5,w/2,w-5) for y in(9,h/2,h-9)]+[torus(V(w-6,h*.5-5,3.4),2.6,.6,'brass',(0,0,1)),e(w-6,h*.5-2,3,1.2,'brass')]
def frame23(w=46,h=62,a='stoneK',b_='stoneB'):   # the frame around such a door; the hinge is at x 0, the opening goes to w
    P_=[]
    for x in(-5,w-1.5):
        for y in range(int(h/9)+1):P_.append(b(x+(.7 if y%2 else -.4),4.5+y*9,0,8,8.2,9-(y%2),a if y%2 else b_,1.))
    n=7
    for j in range(n):q=np.pi*(j+.5)/n;P_.append(b(w/2-3.2-np.cos(q)*(w/2+2),h+5+np.sin(q)*7,0,10,8.6,9.4 if j==3 else 8.6,b_ if j%2 else a,1.,RZ(-(q-np.pi/2)*-28 if False else np.degrees(np.pi/2-q)*.42)))
    return P_
J3.update(doorbar=(doorbar,(),0),doorgold=(doorbar,(42,56,'gold'),0),doorwood=(doorwood,(),0),doorblack=(doorwood,(42,62,'stoneK','vsteelD','vsteel'),0),frame=(frame23,(),0),framek=(frame23,(46,64,'stoneK','vsteelD'),0),framew=(frame23,(46,62,'stoneW','marble'),0))
def barsw():return [c((x,0,0),(x,57,0),1.15,'ironK') for x in np.linspace(-23,23,7)]+[b(0,y,0,50,3,2.8,'ironK',.6) for y in(2.4,21,36,56)]
J3['barsw']=(barsw,(),(25,3))
# ---- the prison under the city
def cellwall(kind=0,w=210):   # the wall behind Corvin's cells. kind 1 with writing scratched in
    P_=bricks(-w/2,w/2,0,88,0,8,'stoneK','stoneB',17,9,3+kind);P_+=[b(0,89.5,-3,w+4,4,12,'stoneB',1)]
    for x in(-w/2+10,w/2-10):P_+=torchw(x,46,1.)+[torus(V(x*.72,40,1.6),3,.7,'ironK',(0,0,1)),*chain([(x*.72,38,2.4),(x*.72,20,3)],'ironK',3.4,.9)]
    if kind:   # tally marks and the words behind the bed
        L=[('THE LOCK IS OLD.',150,28,30,2,FT),('USE THE SPOON.',150,66,32,-2,FT)];im=words(L,300,100,2,1.2,.03);P_.append(ink(im,(0,46,1.0),66,22,'chalk'))
        P_.append(ink(lines([[(10+j*9+(q-2)*1.7,8+r_*18),(9+j*9+(q-2)*1.7,20+r_*18)] for r_ in range(2) for j in range(6) for q in range(4)]+[[(4+j*9,19+r_*18),(14+j*9,9+r_*18)] for r_ in range(2) for j in range(6)],70,40,1),(48,52,1.),28,16,'chalk'))
    return P_
J3.update(cellwall=(cellwall,(0,),(105,6)),cellwallw=(cellwall,(1,),(105,6)))
def sidewall(l=130,h=60,a='stoneK',b_='stoneB'):   # along z, low at the front so you can look in
    P_=[];n=int(l/16)
    for j in range(n):
        z=-l/2+(j+.5)*l/n;hh=h if j<n*.45 else max(12,h*(1-(j/n-.45)*1.5))
        for y in range(int(hh/9)):P_.append(b((y%2-.5)*.5,4.5+y*9,z+(4 if y%2 else 0)*(0<j<n-1),9-(y%2)*.7,8.4,l/n-.9,a if (j*3+y)%4 else b_,.9))
    return P_
J3.update(sidewall=(sidewall,(),(6,65)),sidewalls=(sidewall,(88,60),(6,44)))
def cot():return [b(0,9,0,24,3,54,'plankD',.8)]+[b(x,5,z,3,11,3,'plank',.6) for x in(-10,10) for z in(-24,24)]+[b(0,11.6,1,21,3.4,50,'straw',1.4),b(0,13.6,8,22,2.4,34,'stoneB',1.1),b(0,14,-18,14,3.6,9,'linenD',1.6)]
def bucketp():return [k((0,12,0),(0,0,0),6.4,4.8,'plankD'),torus(V(0,9,0),6.,.6,'ironK'),torus(V(0,3,0),5.2,.6,'ironK'),k((0,12.3,0),(0,11,0),5.6,5.6,'waterD')]
def tablet():return [b(0,18,0,40,2.6,24,'plank',.7)]+[b(x,9,z,2.8,18,2.8,'plankD',.5) for x in(-17,17) for z in(-9,9)]
def tableprison():return tablet()+[k((-8,24,0),(-8,19.4,0),3.4,2.4,'clay'),k((6,20.6,2),(6,19.6,2),5.6,4.2,'stoneB'),e(6,21,2,(3.2,1.2,3.2),'must')]
def tableteas():   # Corvin's tea
    P_=surf(lambda u,v:(np.cos(u*6.2832)*(24*min(v*2,1)),21.4-max(0,v-.5)*22*(1+.08*np.cos(u*50)),np.sin(u*6.2832)*17*min(v*2,1)*(1+max(0,v-.5)*.1*np.cos(u*50))),49,9,'linen',lambda u,v:.98+.09*np.cos(u*50)*(v>.5),wrap=True);P_+=[c((0,0,0),(0,20,0),3,'plankD'),b(0,1,0,22,2,14,'plankD',.8)]
    P_+=[E(V(-4,26.6,-2),(5,4.4,5),m('white')),k((-4,32,-2),(-4,30.4,-2),1.,3.2,'white'),e(-4,32.6,-2,1,'gold'),tube([V(.4,26,-2),V(4,28,-2),V(5.4,31,-2)],[1.3,1.,.7],'white',6),torus(V(-9.4,27,-2),2.6,.6,'white',(0,0,1)),torus(V(-4,26.6,-2),5.1,.4,'gold')]
    for x,z in((8,6),(-11,7)):P_+=[k((x,22.6,z),(x,21.8,z),3.8,3.,'white'),k((x,26,z),(x,22.6,z),2.4,1.7,'white'),k((x,25.6,z),(x,25.2,z),2.,2.,'mahog'),torus(V(x+2.8,24.4,z),1.,.35,'white',(0,0,1))]
    return P_+[k((12,24,-5),(12,21.6,-5),4,4.6,'white')]+[e(12+x,25,-5+z,1.3,'must') for x,z in((0,0),(2,1),(-2,.6),(.6,-2))]
J3.update(cot=(cot,(),(13,28)),bucketp=(bucketp,(),7),tablep=(tableprison,(),(21,13)),tabletea=(tableteas,(),(24,17)))
def chestp(open_=False):   # the crate with your things: wine red, gold bands, a tidy label
    P_=[b(0,9,0,46,18,26,'canR',1.2)]+[b(x,9,0,4,18.8,27,'gold',.6) for x in(-19,19)]+[b(0,1.6,0,47,3.2,27,'plankD',.7)]+[b(x,3,z,5,6,5,'gold',1.2) for x in(-21,21) for z in(-11,11)]
    P_+=[plate(V(0,10,13.4),np.eye(3),star_poly(8,5.6,3.4),.8,'gold')]+[b(12,9.6,14.2,11,7,.6,'page',.2,RZ(-7)),c((12,14,13.6),(12.6,12.6,14.6),.3,'red')]+[ink(words([('PROPERTY OF',55,14,17,0,FX),('THE THIEF',55,34,20,0,FX)],110,50),(12,9.6,14.62),10,4.6,'ink',RZ(-7))]
    if open_:P_+=[b(0,17.8,0,41,1,21,'dark_v',.3),b(0,17.6,0,38,3,18,'hideD',1.2),b(-6,20,0,15,4,12,'red',1.6),b(-6,21.6,2,14,1.6,4,'gold',.6),E(V(9,21,0),(6,5,6),m('steel')),c((-16,19.6,6),(15,21,-5),1.,'steel'),b(-14,19.8,5.4,1.6,1.6,7,'gold',.4,RY(20))]
    return P_
def chestplid():return [C(V(-21,0,12),V(21,0,12),12.6,12.6,m('canR'))]+[torus(V(x,0,12),12.8,1.9,'gold',(1,0,0)) for x in(-19,19)]+[b(0,0,24.6,7,8,2,'gold',.7)]
J3.update(chestp=(chestp,(False,),(24,14)),chestpo=(chestp,(True,),(24,14)),chestplid=(chestplid,(),0))
def spoon():return [c((0,0,-6),(0,.6,4),.7,'steel',.5),E(V(0,.4,-9),(2.2,.9,3.4),m('steel'))]
def keyi(mt='ironK',s=1.):return [torus(V(0,0,7*s),2.8*s,.8*s,mt,(0,1,0)),c((0,0,4.4*s),(0,0,-8*s),.8*s,mt),b(2*s,0,-7*s,3.2*s,1*s,1.6*s,mt,.2),b(2*s,0,-4.4*s,2.6*s,1*s,1.4*s,mt,.2)]
def keyring():
    P_=[torus(V(0,0,0),7,.7,'ironK',(0,1,0))]
    for j in range(7):
        a=j*.9;R=RY(np.degrees(a));o=V(np.sin(a)*7,-.6-j*.2,np.cos(a)*7);d=nrm(V(np.sin(a),-.1,np.cos(a)));P_+=[torus(V(*(o+d*2)),1.9,.5,['ironK','brass','copper'][j%3],(0,1,0)),c(o+d*3.6,o+d*(9+j%3*1.4),.55,['ironK','brass','copper'][j%3]),b(*(o+d*(8+j%3*1.4)+np.cross(d,V(0,1,0))*1.2),2.4,.8,1.6,['ironK','brass','copper'][j%3],.2,R)]
    return P_
def letter():return [b(0,.7,0,9,.8,6.4,'page',.2,RY(8)),b(0,1.2,0,8.6,.3,.4,'sandD',.1,RY(24)),b(0,1.2,0,8.6,.3,.4,'sandD',.1,RY(-8)),k((0,1.7,0),(0,1.1,0),1.2,1.3,'purple')]
def crownm():   # Queen Maren's crown, on its side
    P_=[torus(V(0,0,0),6.2,1.1,'gold'),torus(V(0,2.2,0),6.3,.5,'gold')];n=12
    for j in range(n):a=j/n*6.283;l=9 if j%2==0 else 6;d=V(np.cos(a),0,np.sin(a));P_+=[K(d*6.6+V(0,l+1,0),d*6.2+V(0,0,0),.15,1.2,m('gold')),e(*(d*6.7+V(0,l+1.4,0)),.9,'g_sun' if j%2==0 else 'white')]
    R=RZ(62);q=[]
    for p in P_:p.c=R@p.c+V(0,6.6,0);p.R=R@p.R if p.R is not None else R
    return P_
def seal3():return seal()
J3.update(spoon=(spoon,(),0),keyi=(keyi,(),0),keyring=(keyring,(),0),letter=(letter,(),0),crownm=(crownm,(),0))
# ---- the Regent's Keep: black stone, flags, soft light behind barred windows
def winb(x,y,z,w=13,h=22,gl='g_vio'):return [b(x,y,z,w+5,h+5,3,'vsteelD',1),b(x,y,z+1,w,h,2.4,'purpleD',.4),b(x,y-h*.2,z+1.4,w*.8,h*.5,2.2,gl,.8)]+[c((x+q*w*.3,y-h/2,z+3),(x+q*w*.3,y+h/2,z+3),.7,'ironK') for q in(-1,0,1)]+[c((x-w/2,y,z+3),(x+w/2,y,z+3),.6,'ironK')]
def wallk(w=230,h=112,seed=1,door=0,wins=(),flags=(),buttr=()):   # a long piece of the castle wall
    P_=[];
    if door:
        dw=54;P_+=bricks(-w/2,-dw/2,0,h,0,30,'stoneK','vsteelD',19,11,seed)+bricks(dw/2,w/2,0,h,0,30,'stoneK','vsteelD',19,11,seed+1)+bricks(-dw/2,dw/2,76,h,0,30,'stoneK','vsteelD',14,11,seed+2)+[b(0,38,-30,dw,76,4,'dark_v',.4)]
        for s in(-1,1):
            for y in range(8):P_.append(b(s*(dw/2+2),5+y*9.4,3,11-(y%2)*2,8.8,8,'vsteel' if y%2 else 'vsteelD',1.))
        for j in range(9):q=np.pi*(j+.5)/9;P_.append(b(-np.cos(q)*(dw/2+3),76+np.sin(q)*15,3,12,10,8,'vsteel' if j%2 else 'vsteelD',1.,RZ(np.degrees(np.pi/2-q)*.8)))
        P_+=[b(0,1,14,dw+16,2,26,'stoneB',.6),b(0,2.6,8,dw+8,2,14,'stoneB',.6)]
    else:P_+=bricks(-w/2,w/2,0,h,0,30,'stoneK','vsteelD',19,11,seed)
    P_+=[b(0,h+1.6,-12,w+3,5,36,'vsteelD',1)]+[b(-w/2+9+j*25.4,h+10,0,15,14,9,'stoneK',1.2) for j in range(int((w-6)/25.4)+1)]
    for x in wins:P_+=winb(x,62,1)
    for x in flags:P_+=flag(x,96,3.6,20,46,'purple','vsteel','pale',True,x)
    for x in buttr:
        for y in range(9):P_.append(b(x,5+y*10,4-y*.35,15-y*.5,9.4,16-y*1.2,'stoneK' if y%2 else 'vsteelD',1.1))
    return P_
J3.update(keepwd=(wallk,(230,112,3,1,(-62,62),(-92,92),(-113,113)),(115,16)),keepwl=(wallk,(200,112,6,0,(-58,8,64),(-25,36),(-92,)),(100,16)),keepwr=(wallk,(200,112,9,0,(-64,-8,58),(-36,25),(92,)),(100,16)))
def towerk(h=190,R=33,tip='roofV'):
    P_=[k((0,h,0),(0,0,0),R-3,R,'vsteelD')];n=11;g=G(5)
    for j in range(int(h/11)):
        r=R-3*(j*11/h)+.4
        for i in range(n):a=(i+(j%2)*.5)/n*6.283;P_.append(b(np.sin(a)*r,j*11+5.5,np.cos(a)*r,6.283*r/n-1.1,10,4,'stoneK' if g.rand()<.8 else 'vsteelD',1.,RY(np.degrees(a)))) if np.cos(a)>-.35 else 0
    P_+=[k((0,h+8,0),(0,h-4,0),R+7,R-3,'stoneK')]+[b(np.sin(a)*(R+5),h+13,np.cos(a)*(R+5),11,12,6,'stoneK',1.,RY(np.degrees(a))) for a in np.arange(10)*.628]
    P_+=surf(lambda u,v:(np.sin(u*6.2832)*(v**1.12*(R+10))*(1+.02*np.cos(u*12*6.28)),h+18+(78)*(1-v)**1.05,np.cos(u*6.2832)*(v**1.12*(R+10))*(1+.02*np.cos(u*12*6.28))),49,14,tip,lambda u,v:(.86 if int(v*13)%2 else 1.02)+.08*np.cos(u*75),wrap=True)
    P_+=[c((0,h+92,0),(0,h+118,0),1.2,'ironK')]+flag(12,h+116,0,20,13,'purple','ironK',None,True,2)
    for y in(48,104,156):
        if y<h-10:P_+=winb(0,y,R-1,10,20)
    return P_
J3['tower4']=(towerk,(),33)
def cellroom(k_,w=118,d=92):   # a small room of black stone: back wall, side walls that get lower, floor. Front open, bars are extra
    g=G(k_+4);P_=bricks(-w/2,w/2,0,70,-d/2+6,10,'stoneK','vsteelD',17,9,k_)+[b(0,71.5,-d/2,w+8,4,15,'vsteelD',1)]
    for s in(-1,1):
        for j in range(6):
            z=-d/2+8+j*(d-10)/6;hh=[62,62,48,34,22,14][j]
            for y in range(int(hh/9)+1):P_.append(b(s*(w/2+1+(y%2-.5)*.5),4.5+y*9,z+5,10,8.4,(d-10)/6-.8,'stoneK' if (j+y*3)%4 else 'vsteelD',.9))
    P_.append(b(0,-.2,2,w-2,1.4,d+2,'stoneK',.3))
    for r_ in range(6):
        x=-w/2+3
        while x<w/2-6:q=g.uniform(13,20);q=min(q,w/2-3-x);P_.append(b(x+q/2,.4,-d/2+13+r_*14,q-1,1.2,13,'stoneB' if g.rand()<.6 else 'stoneK',.4));x+=q
    P_+=winb(-30,46,-d/2+7,12,16)+torchw(32,44,-d/2+7,('g_vio','g_vio2'))
    if k_==0:P_+=[k((-8,1.6,10),(-8,1,10),27,27,'redD',sq=.7),torus(V(-8,1.6,10),0.1,.1,'gold')]+[b(40,12+y*13,-d/2+16,24,1.8,11,'plankD',.4) for y in range(3)]+[b(32+j*2.6,18.6+y*13,-d/2+16,2.1,9.6-(j%3),7.6,['redD','teal','must','navy','green'][(j+y*2)%5],.3) for y in range(3) for j in range(7 if y<2 else 4)]
    if k_==1:P_+=[k((6,1.6,14),(6,1,14),24,24,'purpleD',sq=.7),b(-40,9,-d/2+18,14,18,12,'plankD',.7),k((-40,23,-d/2+18),(-40,18,-d/2+18),3.4,2.4,'clay')]+flowers(-40,-d/2+18,.5,3,'white',3)
    if k_==2:P_+=[k((0,1.6,12),(0,1,12),30,30,'teal' if False else 'redD',sq=.7)]
    if k_==3:P_+=[k((4,1.6,14),(4,1,14),26,26,'navy',sq=.7)]
    return P_
for i in range(4):J3[f'cellk{i}']=(cellroom,(i,),0)
def checkers():   # a table for a game that has gone on for thirty years
    P_=[b(0,18,0,30,2.4,24,'plank',.7),c((0,0,0),(0,18,0),2.4,'plankD'),b(0,1,0,18,2,14,'plankD',.7),b(0,19.8,0,21,1.2,21,'plankD',.3)]+[b(-7.9+i*2.26,20.5,-7.9+j*2.26,2.2,.4,2.2,'page' if (i+j)%2 else 'mahog',.05) for i in range(8) for j in range(8)]
    P_+=[k((-7.9+i*2.26,21.6,-7.9+j*2.26),(-7.9+i*2.26,20.8,-7.9+j*2.26),.85,.85,'red' if q else 'ink') for i,j,q in((1,0,0),(3,2,0),(5,0,0),(2,3,1),(4,5,1),(6,7,1),(0,5,1),(7,2,0),(5,4,0),(3,6,1))]
    return P_
def stool():return [k((0,12,0),(0,10,0),7.4,7,'plank')]+[c((np.cos(a)*5,10,np.sin(a)*5),(np.cos(a)*6.6,0,np.sin(a)*6.6),1.,'plankD') for a in(.5,2.6,4.7)]
J3.update(checkers=(checkers,(),(15,12)),stool=(stool,(),6))
# ---- the kitchen of the Keep
def hearthk():
    P_=bricks(-58,-30,0,64,10,26,'stoneK','stoneB',13,8,2)+bricks(30,58,0,64,10,26,'stoneK','stoneB',13,8,3)+[b(0,32,-14,62,64,4,'soot',.6),b(0,1,4,64,2.4,30,'stoneB',.7),b(0,67,2,122,7,32,'plankD',1.2)]+bricks(-46,46,71,118,4,22,'stoneK','stoneB',14,8,4)
    P_+=[c((x,4,-4),(x*.4,6,6),2.8,'bark') for x in(-14,14)]+[c((-12,8,2),(12,6,-2),2.6,'barkD'),e(0,4,0,(17,2.4,8),'g_em')]+flame(-7,5,0,2.)+flame(4,5,-1,2.5)+flame(11,4,1,1.6)
    P_+=[c((-26,46,2),(26,46,2),1.3,'ironK'),c((0,46,2),(0,36,2),.7,'ironK'),torus(V(0,29,2),11,.9,'ironK',(0,0,1)),k((0,30,2),(0,18,2),12.6,9.6,'ironK'),E(V(0,18.4,2),(9.4,4,9.4),m('ironK')),torus(V(0,30,2),12.4,1.2,'ironK'),k((0,30.3,2),(0,29,2),11.6,11.6,'must')]+[e(x,30.6,2+z,1.5,q) for x,z,q in((-5,2,'carrot'),(3,4,'cabbage'),(5,-3,'carrot'),(-3,-4,'cabbage'))]
    P_+=[k((x,80,8),(x,70.6,8),3.4,4.2,q) for x,q in((-40,'copper'),(-28,'clay'),(38,'copper'))]+[c((22,71,10),(22,78,10),1.5,'page')]+flame(22,78,10,.6)
    return P_
def longtable(n=6,food=True):
    L=56;P_=[b(0,18.4,z,2*L,2.4,7.4,'plank' if i%2 else 'plankD',.5) for i,z in enumerate((-12,-4,4,12))]+[b(x,9,z,5,18,5,'plankD',.9) for x in(-L+8,L-8) for z in(-11,11)]+[b(0,5,0,2*L-18,2.6,3,'plankD',.5)]
    if food:
        for j in range(3):
            for s in(-1,1):x=-36+j*36;P_+=[k((x,22.4,s*9),(x,19.6,s*9),4.6,2.8,'clay'),k((x,22,s*9),(x,21.4,s*9),3.9,3.9,'must'),c((x+6,20.2,s*9-3),(x+6,20.2,s*9+3),.5,'steel')]
        P_+=[E(V(-18,21.4,0),(7,3,4),m('must')),b(-18,20,0,18,1,9,'plank',.4),k((18,28,0),(18,20,0),3,4,'clay'),k((0,24,1),(0,20,1),2.,2.2,'brass')]+sum([[c((x,20,z),(x,h,z),1.1,'page')]+flame(x,h,z,.5) for x,z,h in((-4,-2,26),(4,2,28),(38,0,25))],[])+[k((51,20.4,0),(51,19.8,0),4.6,4.6,'white')]
    return P_
def benchlong():return [b(0,11,0,104,2.6,11,'plank',.8)]+[b(x,5.4,0,4,11,9,'plankD',.8) for x in(-44,0,44)]
def shelfk():   # pots and jars, herbs under it
    P_=[b(0,y,0,58,2.4,13,'plankD',.6) for y in(4,24,44)]+[b(x,24,0,3,48,13,'plank',.6) for x in(-28,28)];g=G(4)
    for y in(5.4,25.4,45.4):
        x=-23
        while x<24:r=g.uniform(3,4.8);h=g.uniform(6,12);P_+=[k((x,y+h,0),(x,y,0),r*.8,r,['clay','copper','page','teal','stoneB'][g.randint(5)]),k((x,y+h+1.2,0),(x,y+h,0),r*.5,r*.7,'plankD')];x+=r*2+g.uniform(1,3)
    return P_
def herbs():   # a string of herbs and garlic under the ceiling, for the wall
    P_=[c((-34,0,0),(34,0,0),.7,'ropeC')];g=G(2)
    for j in range(9):
        x=-30+j*7.5;q=['leaf','moss','rose','must','leafD'][j%5];P_+=[c((x,0,0),(x,-3,0),.4,'ropeC')]+[prick(V(x,-3,0),nrm(V(g.uniform(-.4,.4),-1,g.uniform(-.3,.4))),g.uniform(6,10),1.3,q) for _ in range(6)]
    return P_
J3.update(hearthk=(hearthk,(),(60,18)),tablelong=(longtable,(),(56,15)),benchlong=(benchlong,(),(52,6)),shelfk=(shelfk,(),(30,8)),herbs=(herbs,(),0))
# ---- the Queen's Library
def col5(h=96):return [b(0,3,0,26,6,26,'stoneW',1),k((0,9,0),(0,6,0),11,12.4,'gold'),*shaft(0,0,9,h-12,9.6,8.4,'stoneW'),k((0,h-6,0),(0,h-12,0),13,8.6,'gold',curve=.6),b(0,h-3,0,27,6,27,'stoneW',1)]
def libfront():   # the palace library from outside
    P_=[b(0,75,-46,360,150,70,'stoneW',2),b(0,5,-2,380,10,60,'marble',1.4),b(0,2.6,34,190,5,18,'marble',1.),b(0,6,26,170,6,12,'marble',1.),b(0,152,-40,384,10,86,'marble',1.6),b(0,158,-40,372,4,78,'gold',1)]
    for x in(-168,-126,-84,-42,42,84,126,168):P_+=shift_(col5(136),(x,10,14))
    P_+=[slab((0,162,-4),[(-110,0),(110,0),(0,48)],10,'stoneW',None,3.),plate(V(0,181,3),np.eye(3),star_poly(12,15,9.6),2.4,'gold'),e(0,181,5,7,'g_sun')]
    for x in(-147,-105,-63,63,105,147):P_+=[b(x,70,-10,26,78,4,'gold',1),b(x,70,-8.6,21,73,3,'glassY',.6)]+[b(x+q,70,-6.6,1.2,73,1.4,'gold',.2) for q in(-5,5)]+[b(x,40+q*22,-6.6,21,1.2,1.4,'gold',.2) for q in range(4)]
    P_+=[b(0,56,-9,64,100,8,'gold',2),b(0,54,-6,54,94,6,'dark_v',1)]
    for s in(-1,1):P_+=[b(s*13.4,53,-2.6,25.6,92,4,'mahog',.8)]+[b(s*13.4,22+q*30,-.2,18,22,1.4,'gold',.6) for q in range(3)]+[b(s*13.4,22+q*30,.5,15,19,1.4,'mahog',.5) for q in range(3)]+[torus(V(s*4.6,50,1.6),3.4,.8,'brass',(0,0,1))]
    P_+=[C(V(0,176,-60),V(0,178,-60),1,1,m('gold'))]+dome(0,158,-62,46,44,'roofS',48,10,12)+[c((0,200,-62),(0,222,-62),1.6,'gold'),e(0,224,-62,4.4,'gold')]
    return P_
def shift_(L,d):
    for p in L:p.c=p.c+V(*d)
    return L
def shelftall(lad=False,seed=1):   # two floors of books with a gallery between them
    W=100;H=150;g=G(seed);P_=[b(0,H/2,-7,W,H,5,'mahog',.6)]+[b(s*(W/2-1.6),H/2,0,4,H,18,'mahog',.8) for s in(-1,1)]+[b(0,H/2,0,3,H,17,'mahog',.6),b(0,H+2,1,W+6,6,22,'gold',1),b(0,2.4,1,W+3,5,20,'mahog',.8)]
    for r_ in range(8):
        y=6+r_*17.6
        P_.append(b(0,y,0,W-4,2,15,'plankD',.4))
        for s in(-1,1):
            x=(2.4 if s>0 else -W/2+4)
            end=(W/2-4 if s>0 else -2.4)
            while x<end-2:
                n=g.randint(3,8);w=g.uniform(1.8,3.2);mt=['redD','navy','must','teal','greenD','purpleD','wineD','sandD'][g.randint(8)];h=g.uniform(9,13.4)
                w_=min(n*w,end-x)
                P_.append(b(x+w_/2,y+1+h/2,1.6,w_-.4,h,10,mt,.5));P_.append(b(x+w_/2,y+1+h*.74,6.8,w_-.7,.8,.5,'gold',.1))
                for q in range(1,int(w_/w)):P_.append(b(x+q*w,y+1+h/2,6.7,.35,h-.6,.5,'ink',.05))
                x+=w_+g.uniform(0,1.4)
    P_+=[b(0,78,12,W,2.4,12,'plank',.6)]+[c((x,79,17),(x,90,17),.8,'gold') for x in np.linspace(-W/2+4,W/2-4,11)]+[c((-W/2+2,90,17),(W/2-2,90,17),1.1,'gold')]
    if lad:P_+=[c((x-4,0,34),(x-4,84,16),1.4,'plank') for x in(18,34)]+[c((14,6+j*9,34-j*1.95),(30,6+j*9,34-j*1.95),1.,'plankD') for j in range(9)]
    return P_
def sunwin():   # a colored window with the sun, high on the back wall
    P_=[b(0,62,0,84,124,5,'gold',1.4)];g=G(1);P_+=[b(0,62,2,76,116,3,'glassb',.4)];cols=['sky','must','rose','teal','glassY','ember']
    n=16
    for j in range(n):
        a0,a1=j/n*6.283,(j+1)/n*6.283-.03;q=lambda a,r:(np.cos(a)*r,np.sin(a)*r)
        for r0,r1,o in((13,24,0),(25,36,1)):P_.append(slab((0,74,3.6),[q(a0,r0),q((a0+a1)/2,r0),q(a1,r0),q(a1,r1),q((a0+a1)/2,r1*1.01),q(a0,r1)],1.2,cols[(j+o*2)%4] if o else ('glassY' if j%2 else 'ember'),None,.3,False))
    P_+=[E(V(0,74,4),(12,12,1.4),m('g_sun'))]+[torus(V(0,74,4),r,.8,'gold',(0,0,1)) for r in(12.4,24.6,36.6)]
    for j in range(5):P_+=[b(-30+j*15,20,3.4,13,28,1.4,cols[(j*2)%6],.4),b(-30+j*15,117,3.4,13,5,1.4,cols[(j+1)%6],.4)]
    return P_
def globe():return [disc_(3,13,'mahog',0,20),disc_(5,9.4,'mahog',2.6,20),c((0,5,0),(0,15,0),2,'gold'),torus(V(0,28,0),14.6,.9,'gold',(0,0,1)),E(V(0,28,0),(12.6,12.6,12.6),m('sky'))]+[E(V(*(V(0,28,0)+nrm(V(x,y,z))*11.4)),(5*s_,3.6*s_,5*s_),m('moss')) for x,y,z,s_ in((-.4,.3,1,1),(.5,-.2,.9,.9),(.9,.6,.2,1),(-.9,-.3,.4,.8),(.1,.9,.4,.8),(-.2,-.8,.6,.7))]+[torus(V(0,28,0),16.4,1.,'mahog')]
def deskl():return [b(0,19,0,56,3,27,'mahog',.8)]+[b(x,9,0,13,18,23,'mahog',.8) for x in(-20,20)]+[b(x,5+y*7,12,9,5.4,1,'plankD',.4) for x in(-20,20) for y in(0,1)]+[e(x,5+y*7,13,.8,'gold') for x in(-20,20) for y in(0,1)]+[b(0,20.8,1,17,.6,12,'page',.2),b(-14,22,-4,8,3,11,'redD',.5,RY(12)),b(-14,25,-4,7,2.6,10,'navy',.5,RY(-6)),disc_(22,4.6,'gold',20.4,14,18,-4),c((18,22,-4),(18,30,-4),.8,'gold'),k((18,36,-4),(18,30,-4),2.6,6.4,'green'),e(18,30,-4,3,'g_lamp'),c((8,21,4),(12,30,2),.4,'white')]
def tablebig():   # the one large table, with the open book and the cut page
    P_=[b(0,22,0,120,4,46,'mahog',1.2),b(0,24.6,0,112,1,38,'greenD',.4)]+[torus(V(0,22,0),.1,.1,'gold')]+[b(s*46,11,z,9,22,9,'mahog',1.4) for s in(-1,1) for z in(-14,14)]+[b(s*46,1.6,0,14,3.2,44,'gold',1) for s in(-1,1)]+[b(0,19,23.4,112,2,1,'gold',.4)]
    for s in(-1,1):P_+=surf(lambda u,v,s=s:(s*u*17,26.6+3.2*np.sin(u*np.pi*.9)*(1-u*.4)+.6*(1-u),(v-.5)*23),9,3,'page',lambda u,v:1.05-.35*(1-u)**4)+[b(s*8.6,25.6,0,18,1.6,25,'redD',.5)]
    for s in(-1,1):P_+=[b(s*9,29.4,-8+j*2.6,11-(j%3),.3,.7,'ink',.05,RZ(-s*4)) for j in range(6)]
    P_+=[b(31,25.5,4,12,.5,17,'page',.1,RY(-14)),b(31,25.9,2,8,.2,.6,'ink',.05,RY(-14)),b(31,25.9,5,8,.2,.6,'ink',.05,RY(-14)),c((22,25.8,8),(27,26,14),.5,'steel')]
    for x in(-46,48):P_+=[k((x,27,0),(x,25,0),5,6,'gold'),c((x,27,0),(x,38,0),1.,'gold'),c((x,38,0),(x,46,0),1.6,'page')]+flame(x,46,0,.8)
    return P_+[b(-28,27,-6,13,4,17,'navy',.6,RY(10)),b(-28,30.4,-6,12,3,16,'must',.6,RY(-4)),b(-30,26.4,9,11,3,14,'wineD',.6,RY(24))]
def carpet(w=70,l=300,a='red',b_='gold'):return [b(0,.4,0,w,1.,l,a,.3)]+[b(s*(w/2-5),.95,0,2.6,.5,l-4,b_,.1) for s in(-1,1)]+[plate(V(0,1.0,z),RX(-90),star_poly(8,9,5),.4,b_) for z in np.arange(-l/2+30,l/2-10,60)]
J3.update(col5=(col5,(),12),libfront=(libfront,(),(190,42)),shelftall=(shelftall,(False,1),(50,12)),shelftalll=(shelftall,(True,5),(50,14)),shelftallb=(shelftall,(False,9),(50,12)),sunwin=(sunwin,(),0),globe=(globe,(),14),deskl=(deskl,(),(28,14)),tablebig=(tablebig,(),(60,23)),carpetl=(carpet,(),0),carpets=(carpet,(70,150),0))
# ---- vault and garden: something to pick the jar up from and to set it down on
def jartable(full=False):
    P_=[k((0,4,0),(0,0,0),17,18.6,'marble'),*shaft(0,0,4,18,12.6,9,'stoneW',10),k((0,22,0),(0,18,0),16.4,10,'stoneW'),torus(V(0,22,0),15.8,1.2,'gold'),k((0,23.4,0),(0,22,0),15.4,15.8,'marble'),torus(V(0,23.6,0),8,.9,'gold'),k((0,23.8,0),(0,23.2,0),7.4,7.4,'g_sun' if not full else 'red')]
    return P_+surf(lambda u,v:(np.sin(u*1.7-.85)*(15.6+2.2*max(0,v-.12)),23.9-v*15*(1-.3*abs(u-.5)*2)*(v>.12),np.cos(u*1.7-.85)*(15.6+2.2*max(0,v-.12)+.7*np.sin(u*22)*v)*(1 if v>.12 else .55+v*3.6)),25,9,'red',lambda u,v:.92+.14*np.sin(u*22))
J3.update(jartable=(jartable,(),17))
# ---- the top of the tower: the golden cage and the sun in the floor
def cagebig():   # 5.2 m wide, the door opens at the front
    R_=62;H=84;P_=[disc_(4,R_+6,'gold',0),disc_(4.8,R_-2,'mahog',3)];op=.36
    for a in np.linspace(op,6.2832-op,33):P_.append(c((np.sin(a)*R_,4,np.cos(a)*R_),(np.sin(a)*R_,H,np.cos(a)*R_),1.5,'gold'))
    for a in np.linspace(0,6.2832,25)[:-1]:   # the dome
        L=[V(np.sin(a)*R_*np.cos(t),H+46*np.sin(t),np.cos(a)*R_*np.cos(t)) for t in np.linspace(0,1.5,6)];P_+=[C(p,q,1.3,1.3,m('gold')) for p,q in zip(L,L[1:])]
    for y in(H*.5,H):
        q=[V(np.sin(a)*R_,y,np.cos(a)*R_) for a in np.linspace(op if y<H else 0,6.2832-(op if y<H else 0),41)];P_+=[C(p,w,1.8,1.8,m('gold')) for p,w in zip(q,q[1:])]
    P_+=[torus(V(0,H+30,0),R_*.76,1.5,'gold'),e(0,H+48,0,7,'gold'),c((0,H+50,0),(0,H+66,0),2,'gold'),plate(V(0,H+72,0),np.eye(3),star_poly(12,13,8),2.4,'gold')]
    for s in(-1,1):P_+=[b(s*np.sin(op)*R_,H*.5,np.cos(op)*R_,5,H,5,'gold',1)]
    return P_+[b(0,H-4,np.cos(op)*R_,46,6,4.6,'gold',1)]
def cagebdoor():
    w,h=43,74;return [c((x,0,0),(x,h,0),1.4,'gold') for x in np.linspace(1.4,w-1.4,7)]+[b(w/2,y,0,w,3.4,3,'gold',.7) for y in(1.8,h*.5,h)]+[b(w-6,h*.52,1.6,10,11,4,'brass',1),e(w-6,h*.53,3.8,1.5,'ink')]
def sunfloor(R_=250):   # a round floor of white marble with a gold sun in it
    P_=[disc_(.6,R_,'marble',-3)]+ringf(1.9,R_-5,5,'gold')+ringf(1.9,R_*.52,3.6,'gold');n=24
    for j in range(n):
        a=j/n*6.283;q=lambda r,t:(np.cos(a+t)*r,np.sin(a+t)*r)
        P_.append(slab((0,.55,0),[q(R_*.55,-.115),q(R_*.75,-.12),q(R_*.955,-.123),q(R_*.955,.123),q(R_*.75,.12),q(R_*.55,.115)],.9,'stoneW' if j%2 else 'marble',RX(-90),.3,False,sh=1.03 if j%2 else .93))
        if j%2==0:P_.append(slab((0,.7,0),[q(R_*.2,-.1),q(R_*.5,0),q(R_*.2,.1)],.9,'gold',RX(-90),.3,False))
        else:P_.append(slab((0,.7,0),[q(R_*.2,-.08),q(R_*.38,0),q(R_*.2,.08)],.9,'must',RX(-90),.3,False))
    return P_+[disc_(1.4,R_*.18,'gold',.4,40),disc_(1.8,R_*.12,'must',1.,32)]
def railw(w=100):return [b(0,3,0,w,6,12,'marble',1),b(0,31,0,w,5,13,'marble',1)]+[k((x,28,0),(x,6,0),2.4,3.8,'stoneW',curve=2.) for x in np.linspace(-w/2+7,w/2-7,int(w/10))]+[b(s*(w/2),18,0,10,36,14,'stoneW',1) for s in(-1,1)]+[e(s*w/2,40,0,5,'gold') for s in(-1,1)]
def brazier():return [k((0,4,0),(0,0,0),9,12,'gold'),c((0,4,0),(0,30,0),2.2,'gold'),k((0,40,0),(0,30,0),13,5,'gold'),e(0,40,0,(11,2.4,11),'g_em')]+flame(-3,40,0,2.4)+flame(4,40,1,2.)
def bannersun():return [c((0,0,0),(0,96,0),2,'gold'),b(0,2,0,14,4,14,'marble',1),c((-12,92,1),(12,92,1),1.3,'gold'),e(0,98,0,3.4,'gold')]+flag(0,91,2.4,22,52,'red','gold','sun')
J3.update(cagebig=(cagebig,(),0),cagebdoor=(cagebdoor,(),0),sunfloor=(sunfloor,(),0),railw=(railw,(),(52,7)),brazier=(brazier,(),12),bannersun=(bannersun,(),7))
def stairs5():   # wide white steps that go down into the dark
    P_=[b(0,.5,-52,112,1.6,24,'marble',.4)]
    for j in range(9):P_+=[b(0,-4-j*7,-34+j*11,96,8,12,'stoneW',.6),b(0,-.4-j*7,-39.4+j*11,96,1.4,1.6,'gold',.3),b(0,.2-j*7,-34+j*11,44,1,11.4,'red',.2)]
    P_+=[b(s*52,8,-2,9,16,104,'marble',1.2) for s in(-1,1)]+[b(s*52,17.4,-2,11,3,106,'gold',.8) for s in(-1,1)]+[b(s*47,-34,-2,2,68,104,'stoneK',.3) for s in(-1,1)]
    for s in(-1,1):P_+=[k((s*52,28,-50),(s*52,18,-50),7,5,'gold'),e(s*52,30,-50,5.6,'g_sun')]
    return P_
J3['stairs5']=(stairs5,(),0)
# ---- walls with writing
def thronewall():
    W,H=460,88;P_=[b(0,H/2,-3,W,H,8,'stoneK',1)];g=G(4);names=['HARL','BRITT','OLD TOBY','WREN','MAUD','SILAS I','CORA','PIKE','JONAH','EDDA','LOW TOM','BEA','ROSK','THE FOX','INA','GARETH','NO ONE','LISBET','DUNN','ARLO','SEFA','ODD','MIRA','HOLT','TILDA','JACK','RAVEN','ESME','OSRIC','NETTLE']
    iw,ih=1840,340;L=[('LONG LIVE THE THIEF',iw//2,58,92,0,FT)]
    for j,n in enumerate(names):
        r_,q=divmod(j,8);x=150+q*(iw-300)/7+g.uniform(-26,26)
        if abs(x-iw/2)<150 and r_>=2:continue
        L.append((n,x,138+r_*46+g.uniform(-8,8),int(g.uniform(26,40)),g.uniform(-7,7),FT))
    P_.append(ink(words(L[:1],iw,ih,1,2.,.02),(0,H/2+1,1.25),W-10,ih*(W-10)/iw,'g_name'))
    old=words(L[1:],iw,ih,3,2.,.16);P_.append(ink(old,(0,H/2+1,1.25),W-10,ih*(W-10)/iw,'chalk',sh=.8))
    P_.append(ink(words([('ALDEN',iw//2,215,74,-2,FT)],iw,ih,1,1.6,.01),(0,H/2+1,1.3),W-10,ih*(W-10)/iw,'g_name'))
    q=[[(x+i*5,y),(x+i*5+1,y+18)] for x,y in((60,250),(95,250),(130,250),(1620,120),(1655,120),(1690,120),(1725,120),(420,60),(455,60)) for i in range(4)]+[[(x-3,y+15),(x+20,y+3)] for x,y in((60,250),(95,250),(130,250),(1620,120),(1655,120),(1690,120),(1725,120),(420,60),(455,60))]
    q+=[[(820,268),(1022,264),(1024,318),(818,320),(820,268)]]   # the empty place under the last name
    cat=[(1600,300),(1596,276),(1590,262),(1600,270),(1610,270),(1620,260),(1616,280),(1626,300),(1650,302),(1664,284),(1672,262)];q+=[cat]
    st=lambda x,y,r:[(x+np.sin(i*2.513)*r,y-np.cos(i*2.513)*r) for i in range(6)]
    q+=[st(300,70,24),st(1500,62,20)]+[[(270+i*12,34),(270+i*12,108)] for i in range(6)]+[[(268,34),(332,34)],[(268,108),(332,108)]]   # a star in a cage
    q+=[[(x+np.cos(a)*r,y+np.sin(a)*r*.5) for a in np.linspace(0,6.283,20)] for x,y,r in((1330,70,34),(1330,70,12))]   # an eye
    P_.append(ink(lines(q,iw,ih,3),(0,H/2+1,1.25),W-10,ih*(W-10)/iw,'chalk',sh=.85))
    return P_+[b(0,H+1.6,-2,W+6,5,12,'vsteelD',1)]+[c((s*(W/2-6),4,2),(s*(W/2-6),H,2),1.2,'g_vio') for s in(-1,1)]
def namewall(i):   # a piece of the wall of names in the pit, 8 m long
    g=G(i+30);W=200;H=[96,104,92,100,96][i%5];pts=[(-W/2,0),(W/2,0),(W/2,H*.86)]+[(x,H*(.86+.14*np.sin(x*.05+i*2)+g.uniform(-.04,.04))) for x in np.linspace(W/2-20,-W/2+20,8)]+[(-W/2,H*.88)];R=RX(-3);P_=[slab((0,-2,0),pts,18,'pitR',R,3.)]
    nm=[['HARL','BRITT','COLE'],['CORA','PIKE','EDDA'],['ROSK','INA','GARETH'],['LISBET','SEFA','HOLT'],['ALDEN','','']][i];iw,ih=800,340;L=[]
    pool=['TOBY','WREN','BEA','JONAH','TOM','NELL','ASH','DUNN','ODD','MIRA','JACK','RAVEN','ESME','FINN','LARK','PIP','SAGE','IVO','UNA','BRAM','KIT','LOU','GWEN','OTTO']
    L.append((nm[0],iw//2,110,104 if i<4 else 120,-2,FT));old=[(pool[(j+i*6)%len(pool)],90+(j%4)*205+g.uniform(-22,22),(200 if j<4 else 262)+g.uniform(-9,9),int(g.uniform(30,44)),g.uniform(-6,6),FT) for j in range(8)]+[(nm[1],110,60,42,5,FT),(nm[2],690,56,42,-4,FT)]
    f=lambda q,mt,z,sh=1.:ink(q,tuple(R@V(0,H*.50,9.15+z)+V(0,-2,0)),W*.86,W*.86*ih/iw,mt,R,sh)
    P_+=[f(words(L,iw,ih,i,2.,.01),'g_name' if i==4 else 'silv',.1),f(words([q for q in old if q[0]],iw,ih,i+3,2.,.12),'silv',0,.62),f(lines([[(300+j*5,300),(301+j*5,318)] for j in range(4)]+[[(297,315),(320,303)]]+[[(x+np.sin(q*2.513)*15,300-np.cos(q*2.513)*15) for q in range(6)] for x in(520,60,740)],iw,ih,3),'silv',0,.7)]
    P_+=[gem_((s*(W/2-6),-1,12),(s*.3,1,.2),22,4,'silv',i+3) for s in(-1,1)]+pebbles(i,60,90,'pitR',6)+[c((x,3,17),(x,9,17),1.3,'page') for x in(-16,14)]+flame(-16,9,17,.6)+flame(14,9,17,.6)
    return P_
J3['thronewall']=(thronewall,(),(230,6))
for i in range(5):J3[f'namewall{i}']=(namewall,(i,),(100,12))
# ---- the last cage
def ringpts(R_,ax,n=40):
    ax=nrm(V(*ax));x=nrm(np.cross(ax,V(.3,.9,.2)));z=np.cross(ax,x);return [x*np.cos(a)*R_+z*np.sin(a)*R_ for a in np.linspace(0,6.2832,n+1)]
def starcage(R_=104):   # a round cage of star metal, its middle at the origin
    P_=[]
    for j in range(8):a=j/8*np.pi;q=ringpts(R_,(np.cos(a),0,np.sin(a)));P_+=[C(p,w,2.6,2.6,m('starm' if j%2 else 'gold')) for p,w in zip(q,q[1:])]
    for y in(-.62,0,.62):
        r=R_*np.sqrt(1-y*y);q=[V(np.cos(a)*r,y*R_,np.sin(a)*r) for a in np.linspace(0,6.2832,41)];P_+=[C(p,w,3.4 if y==0 else 2.4,3.4 if y==0 else 2.4,m('gold')) for p,w in zip(q,q[1:])]
    P_+=[e(0,R_,0,9,'gold'),torus(V(0,R_+14,0),9,2.6,'gold',(0,0,1)),e(0,-R_,0,9,'gold')]+star3((0,0,R_+5),13,'g_star')+[torus(V(0,0,R_+2),15,2.4,'gold',(0,0,1))]
    for j in range(8):a=j/8*6.283+.39;P_+=star3((np.cos(a)*R_,0,np.sin(a)*R_),6,'gold','g_star')
    return P_
def chainb(n=26):   # a heavy chain that hangs down from above, its end at the origin
    P_=[]
    for j in range(n):P_.append(torus(V(0,6+j*11,0),7,2.4,'ironK',(0,0,1) if j%2 else (1,0,0)))
    return P_
def heartfloor(R_=330):   # the heart of the pit: black star stone in rings, broken bars around it
    P_=[disc_(.4,R_,'pitD',-6),disc_(.9,R_*.93,'pitR',0)];g=G(3)
    for r0,r1,n,mt in((.22,.42,14,'pitD'),(.44,.66,22,'pitR'),(.68,.91,30,'pitD')):
        for j in range(n):
            a=j/n*6.283;w=3.1416/n*.95;q=lambda r,t:(np.cos(a+t)*r*R_,np.sin(a+t)*r*R_);P_.append(slab((0,1.0,0),[q(r0,-w),q(r0,0),q(r0,w),q(r1,w),q(r1,0),q(r1,-w)],1.,mt if g.rand()<.8 else 'pitR',RX(-90),.8,False,sh=g.uniform(.85,1.12)))
    P_+=sum([ringf(1.8,R_*q,2.6,'silv') for q in(.21,.43,.67,.925)],[])+[slab((0,1.6,0),[(p[0]*R_*.2,p[1]*R_*.2) for p in star_poly(8,1.,.45)],1.,'silv',RX(-90),.4,False)]
    return P_
def cagebar(i):   # what is left of the old cage: a broken bar as high as two people
    h=[150,96,176,60][i];l=[16,-22,30,10][i];P_=[k((0,10,0),(0,0,0),12,16,'pitD'),torus(V(0,10,0),11,2,'gold')]+[C(V(l*(a/h)**2,8+a,0),V(l*(b_/h)**2,8+b_,0),6.4,6.2,m('starmD')) for a,b_ in zip(np.linspace(0,h,8),np.linspace(0,h,8)[1:])]
    P_+=[torus(V(l*(q)**2,8+h*q,0),7.4,1.6,'gold') for q in(.3,.7)];g=G(i)
    return P_+[prick(V(l+x,6+h,z),nrm(V(x*.1+.1,1,z*.1)),g.uniform(6,14),2.6,'starmD') for x,z in((-3,0),(3,1),(0,3),(0,-3))]
def sealbroke():   # one of the three old seals, cracked across
    P_=[];R_=46
    for s in(-1,1):
        q=[(np.cos(a)*R_,np.sin(a)*R_) for a in np.linspace(-np.pi/2+.12,np.pi/2-.12,12)];mid=[(3,30),(9,12),(2,-6),(8,-22)];pts=[(x*s,y) for x,y in q+mid];P_.append(slab((s*4,2.4,0),pts,5,'stoneK',RX(-90)@RZ(s*4),1.2,sh=1.1))
        P_+=[C(V(s*4+s*np.cos(a)*36,5.2,np.sin(a)*36),V(s*4+s*np.cos(a+.24)*36,5.2,np.sin(a+.24)*36),1.2,1.2,m('g_vio')) for a in np.arange(-1.1,1.05,.27)]
    return P_+[shard(V(np.cos(a)*50,0,np.sin(a)*50),V(np.cos(a)*.3,1,np.sin(a)*.3),18,4.6,'vsteel') for a in(.4,1.5,2.7,3.9,5.2)]
J3.update(starcage=(starcage,(),0),chainb=(chainb,(),0),heartfloor=(heartfloor,(),0),sealbroke=(sealbroke,(),0))
for i in range(4):J3[f'cagebar{i}']=(cagebar,(i,),15)
def kingrock():return stone((0,8,0),26,'stoneA',411,(1.2,.5,1.),13,top='white')+stone((22,4,8),9,'stoneB',412,(1,.7,1),9)+pebbles(4,30,36,'stoneB',4)
J3['kingrock']=(kingrock,(),0)
