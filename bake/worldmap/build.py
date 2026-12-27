# buildings and landmarks for the world map, small 3D models drawn as pixel art
import sys,os,time,json
from PIL import Image,ImageDraw
from rocks import *
from flora import make,addm
from kit import xf,candle
from multiprocessing import Pool
addm({'plast':['#6a5444','#a08464','#d2b88c','#f0dfb6','#fff8de'],'plastD':['#4e3c34','#7c6450','#a68c6c','#ccb48c','#e8d8b4'],'thatch':['#4a2416','#7e4020','#b4682e','#dc9a48','#f8cc7c'],'roofR':['#4a1420','#7c2428','#b43e34','#dc6c48','#f8a870'],
'stoneW':['#2e3440','#4c5664','#747f8c','#a2acb4','#d0d6d8'],'slateR':['#1c2438','#30405c','#4c6484','#7490ac','#a8c0d0'],'snow':['#8ea4bc','#b8cad8','#dce8f0','#f4f8fc','#ffffff'],
'dimW':['#1c1630','#322850','#4e4074','#70609c','#9c8cc4'],'dimR':['#2c1040','#4c1e64','#74348c','#a058b0','#cc90d4'],'sandW':['#6e5034','#a47c4c','#d4ac70','#f2d8a0','#fff4d0'],'tealR':['#0e3038','#1a5058','#2c7c80','#54acA8','#94dcd0'],
'longW':['#141638','#252a58','#3e467e','#6470a8','#98a4d4'],'longR':['#281a50','#46307c','#6c4ea8','#9a7cd0','#ccb4f0'],'whiteW':['#a08c84','#cfc0ae','#efe6d4','#fffaee','#ffffff'],'goldR':['#7c4212','#bc741c','#eeb034','#ffe070','#fffbd0'],
'keepW':['#141028','#262042','#40386a','#625894','#9086c0'],'keepR':['#1e0e36','#361a5c','#583088','#8450b4','#b888dc'],'wood2':['#2c1812','#54301e','#84522e','#b07c48','#dcb07c'],'rope':['#5c4224','#8c6a3c','#bc9860','#e0c490','#f8e8c0'],
'tentC':['#9a7a4a','#c8a868','#ecd49a','#fff2cc','#ffffff'],'tentCs':['#6c1c24','#9c2c30','#cc4c40','#ec8060','#fcbc98'],'tentV':['#22123c','#3c205f','#60368a','#8c5cb4','#c098dc'],'tentVs':['#101024','#20203c','#34345c','#54547c','#8080a8'],
'mtn':['#242c3c','#3e4a5c','#626f80','#8c98a4','#bcc6cc'],'mtnD':['#181e2c','#2c3646','#485464','#6a7684','#929eaa'],'iron':['#12141c','#262a36','#424856','#686f7e','#9aa2ae'],'g_win':['#ffd870'],'g_winB':['#8fe8ff'],'g_winP':['#e0a8ff'],'g_dark':['#1c1626'],'g_seal':['#b060ff'],'g_ring':['#ffe08a'],
'hedge':['#0e2a1c','#1c4628','#316a34','#549048','#8cbc60'],'dune':['#5a3c20','#8c6434','#c0964c','#e8c478','#fce8ac']})
for n in('g_win','g_winB','g_winP','g_dark','g_seal','g_ring'):blib.NOL.add(m(n))
for n in('goldR',):blib.METAL.add(m(n))
def gable(c,w,h,d,mat,R=None):   # roof with two slopes; ridge runs along z; c = middle of its base
    n=nrm(V(h,w,0));c=np.asarray(c,float)
    def f(q):x=np.abs(q[...,0]);return np.maximum.reduce([x*n[0]+q[...,1]*n[1]-w*n[0],-q[...,1],np.abs(q[...,2])-d])
    return P(c,R,np.hypot(np.hypot(w,h),d)+1,f,m(mat) if not callable(mat) else mat,.8)
def box(x0,x1,y0,y1,z0,z1,mat,rd=.25):return B(V((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)/2,(y1-y0)/2,(z1-z0)/2),rd,m(mat) if not callable(mat) else mat)
def beams(mat,beam,w,h):
    return lambda q:WH((np.abs(np.abs(q[...,0])-w/2+.9)<.9)|(np.abs(np.abs(q[...,2]))<.0),m(beam),m(mat))
def rows(a,b,s):return lambda q:WH(np.sin(q[...,1]*s)>.55,m(b),m(a))   # roof tile rows
def house(w=16,d=14,h=10,rh=9,wall='plast',roof='thatch',roofD=None,beam='wood2',win='g_win',chim='stoneW',snow=False,door=True):
    P_=[box(-w/2,w/2,0,h,-d/2,d/2,beams(wall,beam,w,h)),gable((0,h-.6,0),w/2+2.2,rh,d/2+1.8,rows(roof,roofD or roof,2.2) if roofD else roof)]
    P_+=[gable((0,h-.4,d/2-.35),w/2-.4,rh*(w/2-.4)/(w/2+2.2),.6,wall)]
    z=d/2+.2
    if door:P_+=[box(-2,2,0,5.6,z-.4,z+.3,'wood2')]
    if win:P_+=[box(k*4.9-1.4,k*4.9+1.4,4.,7.,z-.4,z+.25,win) for k in(-1,1)]+[box(-1.3,1.3,h+1.,h+3.6,z-.6,z+.35,win)]+[box(w/2-.2,w/2+.25,4,7,k*d*.24-1.4,k*d*.24+1.4,win) for k in(-1,1)]
    if snow:P_+=[gable((0,h+1.2,0),w/2+1.2,rh*.92,d/2+1.4,'snow')]
    if chim:P_+=[box(w*.18,w*.18+3.2,h,h+rh+2.5,-d*.28,-d*.28+3.2,chim)]
    return P_
def cone(c,r,h,mat,fold=0,amp=0):c=np.asarray(c,float);return K(c+V(0,h,0),c,.12,r,m(mat) if not callable(mat) else mat,fold,amp)
def cyl(c,r,h,mat,r2=None):c=np.asarray(c,float);return K(c+V(0,h,0),c,r if r2 is None else r2,r,m(mat) if not callable(mat) else mat)
def tower(c,r,h,wall,roof=None,rh=12,band=None,win=None,cren=False,over=1.25):
    c=np.asarray(c,float);P_=[cyl(c,r,h,wall,r*.92)]
    if cren or roof is None:P_+=[cyl(c+V(0,h-1.5,0),r*1.18,3.2,wall)]+[box(c[0]+np.cos(a)*r*1.0-1.2,c[0]+np.cos(a)*r*1.0+1.2,h+c[1]+1,h+c[1]+4,c[2]+np.sin(a)*r-1.2,c[2]+np.sin(a)*r+1.2,wall) for a in np.arange(8)*np.pi/4]
    if roof:P_+=[cone(c+V(0,h+(1.4 if cren else -.5),0),r*over,rh,roof)]
    if band:P_+=[cyl(c+V(0,h*.62,0),r*1.03,1.5,band)]
    if win:
        for a,y in((62,.45),(100,.75),(20,.7),(150,.3)):
            t=np.radians(a);p=c+V(np.cos(t)*r*.96,h*y,np.sin(t)*r*.96);P_+=[E(p,(1.2,2.0,1.2),m(win))]
    return P_
def dome(c,r,mat,k=1.,fin='goldR'):
    c=np.asarray(c,float);return [E(c,(r,r*k,r),m(mat)),C(c+V(0,r*k*.9,0),c+V(0,r*k+r*.55,0),r*.12,.2,m(fin)),E(c+V(0,r*k+r*.28,0),r*.17,m(fin))]
def post(p,h,mat='wood2',glow='g_win',r=.7):   # lamp post
    p=np.asarray(p,float);return [C(p,p+V(0,h,0),r,r*.8,m(mat)),box(p[0]-1.5,p[0]+1.5,p[1]+h,p[1]+h+3.4,p[2]-1.5,p[2]+1.5,glow or 'g_dark'),cone(p+V(0,h+3.4,0),2.3,2.0,mat)]
def pebblemat(a,b,s=3.,k=.35,seed=2):return lambda q:WH(nz(q,s,seed)>k,m(b),m(a))
def seal(r=15,glow=True,chains=0,stones=5,smat='stoneW'):   # black disc with a glowing mark, ringed by standing stones
    P_=[cyl((0,0,0),r,1.6,'iron'),torus((0,1.7,0),r*.86,.8,'g_seal'),torus((0,1.7,0),r*.42,.7,'g_seal')]+[C(V(np.cos(a)*r*.42,1.8,np.sin(a)*r*.42),V(np.cos(a)*r*.84,1.8,np.sin(a)*r*.84),.6,.6,m('g_seal')) for a in np.arange(3)*2*np.pi/3+.5]
    for i in range(stones):
        a=2*np.pi*(i+.5)/stones+.2;P_.append(stone((np.cos(a)*r*1.35,6,np.sin(a)*r*1.35),5.2,smat,20+i,(.75,1.75,.6),12))
    return P_
MODEL={}
def model(f):MODEL[f.__name__]=f;return f
O=lambda W=120,H=120,B=26,**k:dict(W=int(W*2.72),H=int((H+B)*2.72),B=int(B*2.72),**k)
# ---- the Briarwood
@model
def bw_house():return house(),O()
@model
def bw_house2():return house(13,16,9,8,roof='roofR'),O(yaw=-32)
@model
def bw_house3():return house(18,13,9,10,chim=None),O(yaw=62)
@model
def bw_healing():   # Remy's healing house: larger, with a leaf sign and a lamp
    P_=house(24,18,13,13,roof='thatch')+[p for p in xf(house(12,12,10,8,roof='thatch',chim=None),(0,0,0),t=(16,0,2))]
    P_+=[E((0,17.6,9.9),(3.6,3.6,.6),m('white')),box(-.8,.8,15.2,20,10.2,10.9,'cap'),box(-2.4,2.4,16.8,18.4,10.2,10.9,'cap')]+post((-15,0,12),11)+post((25,0,12),11);return P_,O(150,130)
@model
def bw_well():
    P_=[cyl((0,0,0),6.6,5,pebblemat('stoneW','cstone')),cyl((0,4.9,0),5.0,.6,'g_dark')]+[C(V(k*6,0,0),V(k*6,14,0),.8,.8,m('wood2')) for k in(-1,1)]+[gable((0,13.5,0),5.5,5,9,'thatch',rot(90)),C(V(-6,11,0),V(6,11,0),.6,.6,m('wood2'))]
    P_+=[E((1.5,6.4,3),(3.8,2.6,3.2),m('moss')),E((0,9,5),(1.0,1.0,.8),m('white')),E((3.6,9,4.5),(1.0,1.0,.8),m('white'))];return P_,O()
@model
def bw_board():
    P_=[C(V(k*6,0,0),V(k*6,13,0),.8,.8,m('wood2')) for k in(-1,1)]+[box(-7,7,5,12.5,-.5,.5,'wood2'),box(-4.6,-.6,6,11.6,.4,.9,'page'),box(1,4.8,6.6,11.2,.4,.9,'page'),E((-2.6,9.2,.9),(1.2,1.4,.3),m('dark')),gable((0,12.6,0),1.8,2.2,8.4,'thatch',rot(90))];return P_,O()
@model
def bw_logs():   # trees Briarback broke
    P_=[C(V(-16,2.6,3),V(10,3.2,-2),2.6,2.0,m('pbark')),C(V(-2,2.4,10),V(18,2.6,5),2.4,1.7,m('pbark')),E((-16.4,2.6,3),(.8,2.4,2.4),m('pwood')),cyl((15,0,-6),3.4,6,'pbark'),cyl((15,5.6,-6),3.0,.9,'pwood'),cone((15,5.8,-7),1.4,5,'pwood')];return P_,O()
@model
def bw_den():   # mound with a cave mouth
    P_=[stone((0,6,-4),19,two('cstone','cstoneD',7,3,.42,'mossr',11),4,(1.25,.8,.9)),E((0,3.5,11),(7.5,8,5),m('hole')),stone((-15,3,8),6,'cstone',9),stone((14,3,9),6.5,'cstoneD',12)];return P_,O(160)
@model
def bw_seal():return seal(16,smat=two('stoneW','cstone',6,2,.3,'mossr',7)),O(140)
@model
def bw_bridge():return bridge('wood2',34,9),O(120)
def bridge(mat,L_,w,arc=4.,rail='wood2'):
    n=11;P_=[]
    for i in range(n):x=-L_/2+L_*(i+.5)/n;y=2.4+arc*(1-(2*x/L_)**2);P_.append(box(x-L_/n*.44,x+L_/n*.44,y-.7,y+.7,-w/2,w/2,mat))
    for z in(-w/2,w/2):
        pt=[V(-L_/2+L_*i/6,6.+arc*(1-(2*i/6-1)**2),z) for i in range(7)];P_+=[C(a,b,.5,.5,m(rail)) for a,b in zip(pt,pt[1:])]+[C(p-V(0,4.4,0),p+V(0,.6,0),.6,.6,m(rail)) for p in pt[::2]]
    return P_
# ---- Greyfog Ridge
@model
def rg_house():return house(wall='stoneW',roof='slateR',beam='stoneW',snow=True),O()
@model
def rg_house2():return house(14,17,9,9,wall='stoneW',roof='slateR',beam='wood2',snow=True),O(yaw=-34)
@model
def rg_bell():
    P_=[box(-7,7,0,40,-7,7,pebblemat('stoneW','stoneW')),box(-8.4,8.4,39,42,-8.4,8.4,'stoneW')]+[box(a*6.4-1.3,a*6.4+1.3,42,54,b*6.4-1.3,b*6.4+1.3,'stoneW') for a in(-1,1) for b in(-1,1)]
    P_+=[box(-8.4,8.4,53,55.5,-8.4,8.4,'stoneW'),cone((0,55,0),12,17,'roofR'),K(V(0,52,0),V(0,45,0),1.6,4.6,m('goldR'),0,0,1,0,.6),E((0,44.6,0),1.3,m('goldR'))]+[box(-1.5,1.5,y,y+4.5,6.8,7.4,'g_win') for y in(12,26)]+[box(6.8,7.4,y,y+4.5,-1.5,1.5,'g_win') for y in(19,31)]+[box(-2.6,2.6,0,7,6.8,7.6,'wood2')];return P_,O(120,190)
@model
def rg_mine():
    P_=[stone((0,9,-6),20,two('mtn','mtnD',7,3,.4,'snow',19),14,(1.2,.95,.8)),box(-7,7,0,11,8,10.5,'g_dark')]+[box(k*7-1.4,k*7+1.4,0,13,8,11.6,'wood2') for k in(-1,1)]+[box(-9.4,9.4,12,15,8,12,'wood2')]+[box(-5,5,0,.8,10,24,'iron'),box(-4,4,1.6,7,16,24,'wood2'),E((0,7,20),(3.8,2,3.8),m('dam1'))]+post((12,0,13),10);return P_,O(160)
def tent(a,b,r=11,h=16,flag=None):
    mt=lambda q:WH(np.sin(np.arctan2(q[...,2],q[...,0])*6)>.15,m(b),m(a));P_=[cone((0,3.4,0),r,h,mt),cyl((0,0,0),r*.92,3.8,mt),box(-2.2,2.2,0,8,r*.62,r*.96,'g_dark')]
    if flag:P_+=[C(V(0,h+2,0),V(0,h+12,0),.5,.5,m('wood2')),box(0,7,h+7,h+11.5,-.3,.3,flag)]
    return P_
@model
def rg_tentC():return tent('tentC','tentCs',flag='cap'),O()
@model
def rg_tentV():return tent('tentV','tentVs',flag='g_seal'),O()
@model
def rg_fire():return [C(V(np.cos(a)*5,1,np.sin(a)*5),V(-np.cos(a)*3,2.4,-np.sin(a)*3),1.1,1.1,m('wood2')) for a in(0,1.1,2.2)]+[stone((np.cos(a)*7,1,np.sin(a)*7),1.8,'stoneW',int(a*9)) for a in np.arange(8)*np.pi/4]+flame((0,2,0),11,3.4)+flame((0,2,1.5),6,2.,('g_em2',)),O()
@model
def rg_spire():   # Cragjaw's cliff, with a nest of shrine stones on top
    s=two('mtn','mtnD',7,3,.4);P_=[stone((0,14,0),21,s,5,(1.05,.95,.9)),stone((2,36,-2),16,s,8,(1,1.2,.9)),stone((-2,55,-2),11.5,s,11,(1.05,1.1,.95)),stone((-17,7,8),10,s,15),stone((17,6,9),9,s,18)]
    P_+=[torus((-1,66,-2),9,2.4,'wood2'),torus((-1,68,-2),10,1.6,'rope')]+[stone((x,70,z),3.0,'stoneW',30+i,(.8,1.7,.6)) for i,(x,z) in enumerate(((-6,-3),(-1,-6),(4,-3)))];return P_,O(140,200)
@model
def rg_shrine():return [box(-4,4,0,2.4,-3,3,'stoneW'),box(-2.8,2.8,2,13,-1.6,1.6,pebblemat('stoneW','mtnD')),gable((0,13,0),4.6,3.4,3,'stoneW')]+[box(x-.35,x+.35,6,10,1.4,2,'g_winB') for x in(-1.6,-.4,.8,1.8)],O()
@model
def rg_broken():   # a shrine snapped in two: the foot with a jagged stump, and its glowing top with the little roof lying next to it
    t=xf([box(-3.2,3.2,0,8.5,-2,2,pebblemat('stoneW','mtnD')),gable((0,8.5,0),5.2,4.2,3.6,'stoneW')]+[box(x-.45,x+.45,1.6,6.6,1.8,2.5,'g_winB') for x in(-1.7,0,1.7)],(0,0,0),rot(roll=-68),(8.6,3.6,3.5))
    return [box(-5,5,0,2.8,-3.8,3.8,'stoneW'),box(-3.2,-.6,2.6,9.5,-2,2,'stoneW'),box(-.8,1.4,2.6,6.6,-2,2,pebblemat('stoneW','mtnD')),box(1.2,3.2,2.6,4.8,-2,2,'stoneW')]+t+[stone((-7.5,1.,5),1.7,'stoneW',13)],O()
@model
def rg_lantern():return [cyl((0,0,0),5,3,'stoneW'),cyl((0,2.8,0),2.4,9,'stoneW'),cyl((0,11.6,0),5.4,2,'stoneW'),box(-3.4,3.4,13.4,19,-3.4,3.4,'g_win'),cone((0,18.6,0),7,6,'slateR'),E((0,25.4,0),1.4,m('stoneW'))]+[C(V(a*3.6,13,b*3.6),V(a*3.6,19.4,b*3.6),.8,.8,m('stoneW')) for a in(-1,1) for b in(-1,1)],O()
@model
def rg_ruin():return house(wall='mtnD',roof='slateR',beam='wood2',win='g_dark',chim='mtnD',snow=True),O()
@model
def rg_gate():   # Gravelmane's lair: a crowned cave mouth
    s=two('mtn','mtnD',8,5,.4,'snow',30);P_=[stone((0,16,-10),30,s,21,(1.35,.95,.7)),E((0,9,13),(11,14,6),m('hole')),stone((-24,9,6),13,s,25,(1,1.2,1)),stone((24,9,6),13,s,28,(1,1.2,1))]+[shard(V(x,36+(6-abs(x)*.35),-3),V(x*.02,1,0),14,3.4,'goldR') for x in(-14,-7,0,7,14)]+post((-15,0,22),11)+post((15,0,22),11);return P_,O(220,170)
for i,(sd,sq,r) in enumerate(((41,(1.15,1.25,.8),30),(47,(1,1.5,.8),30),(53,(1.35,1.05,.8),30))):
    MODEL[f'rg_peak{i+1}']=(lambda sd,sq,r:lambda:([stone((0,r*.35,0),r,two('mtn','mtnD',9,sd,.35,'snow',r*.72,),sd,sq,18,lo=.62,hi=.86),stone((-r*.8,r*.15,8),r*.55,two('mtn','mtnD',7,sd,.35,'snow',r*.45),sd+1,(1,1.3,.9)),stone((r*.85,r*.12,8),r*.5,two('mtn','mtnD',7,sd,.35,'snow',r*.4),sd+2,(1,1.2,.9))],O(200,170)))(sd,sq,r)
@model
def rg_steps():return [box(-9,9,i*3,i*3+3,18-i*5-5,18-i*5+(0),'stoneW') for i in range(12)]+[box(k*10-1.4,k*10+1.4,i*3,i*3+6,18-i*5-5,18-i*5,'mtnD') for i in range(12) for k in(-1,1)],O(120,150,yaw=0)
