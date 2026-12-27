# more landmarks: mountains, maze, the Loomdeep, the Ghostwood, the Sunhold and the Starfall
from build import *
def peak(c,h,w,sd,snow=.52,a='mtn',b='mtnD',n=8,sq=.8,cap='snow'):   # a pointed mountain with cut sides and a ragged snow line
    g=np.random.RandomState(sd);c=np.asarray(c,float);an=np.arange(n)*2*np.pi/n+g.uniform(-.3,.3,n);sl=g.uniform(.82,1.25,n)*w/h;N_=[nrm(V(np.cos(t),s,np.sin(t)/sq)) for t,s in zip(an,sl)];ap=[V(g.uniform(-.05,.05)*w,h*g.uniform(.9,1.0),g.uniform(-.05,.05)*w) for _ in an]
    cen=c+V(0,h*.42,0)
    def f(q):p=q+V(0,h*.42,0);return np.maximum(np.max([(p-o)@k for k,o in zip(N_,ap)],0)+.9*nz(p,7,sd),-p[...,1])
    def mt(q):
        p=q+V(0,h*.42,0);an_=np.arctan2(p[...,2],p[...,0]);z=h*snow+h*.10*np.sin(an_*7+sd)+h*.06*np.sin(an_*17+sd*2)+2.0*nz(p,4,sd+3);return WH(p[...,1]>z,m(cap),WH(nz(p*V(1,.6,1),7,sd+5)>.3,m(b),m(a)))
    return P(cen,None,np.hypot(w,h*.62)*1.12,f,mt,.75)
def massif(sd,h,w,**k):g=np.random.RandomState(sd);return [peak((0,0,0),h,w,sd,**k),peak((-w*.72,0,w*.3),h*g.uniform(.5,.68),w*.62,sd+1,snow=.6,**k),peak((w*.74,0,w*.26),h*g.uniform(.45,.62),w*.6,sd+2,snow=.62,**k)]
for i,(sd,h,w) in enumerate(((3,66,34),(11,78,33),(23,56,36),(31,70,30))):MODEL[f'rg_peak{i+1}']=(lambda sd,h,w:lambda:(massif(sd,h,w),O(200,170)))(sd,h,w)
@model
def bw_maze():   # the Thorn Garden, a square maze with the queen's flower bed in the middle
    G=["###########.####","#....#........##","#.##.#.######..#","#.#..#.#....##.#","#.#.##.#.QQ.#..#","#.#.#..#.QQ.#.##","#.#.##.####.#..#","#.#......#..##.#","#.########.##..#","#..........#...#","##.#############"];s=7.2;P_=[];H=len(G);W=len(G[0]);lf=lambda q:WH(nz(q,2.2,3)>.42,m('leaf'),m('hedge'))
    for j,r in enumerate(G):   # join neighbours into long hedges
        i=0
        while i<W:
            if r[i]=='#':
                k=i
                while k<W and r[k]=='#':k+=1
                P_.append(box((i-W/2)*s,(k-W/2)*s,0,8.5,(j-H/2)*s,(j+1-H/2)*s,lf,1.4));i=k
            else:i+=1
    g=np.random.RandomState(5)
    for j,r in enumerate(G):
        for i,c in enumerate(r):
            if c=='#' and g.random()<.42:P_.append(E(((i+.5-W/2)*s+g.uniform(-2,2),9.0,(j+.5-H/2)*s+g.uniform(-2,2)),(1.5,1.2,1.5),m('rose')))
    P_+=[E(((10-W/2)*s,1.2,(5-H/2)*s),(5.5,2.4,5.5),m('bloom')),E(((10-W/2)*s,3.6,(5-H/2)*s),(2.4,2.0,2.4),m('sun'))];return P_,O(150,130,yaw=0)
# ---- the Loomdeep
def lan(c,s=1.,roof='tealR',win='g_winB',wall='slate'):   # a lantern house that hangs from a thread
    c=np.asarray(c,float);return [C(c+V(0,16*s,0),c+V(0,44*s,0),.45,.45,m('thread')),cone(c+V(0,8*s,0),9.2*s,9.5*s,roof),K(c+V(0,8.4*s,0),c+V(0,-3*s,0),6.6*s,4.2*s,m(wall)),cone(c+V(0,-3*s,0),4.2*s,-5*s,roof) if False else K(c+V(0,-2.8*s,0),c+V(0,-8*s,0),4.4*s,.4,m(roof))]+[E(c+V(np.cos(t)*5.6*s,3.*s,np.sin(t)*5.6*s),(1.5*s,2.3*s,1.5*s),m(win)) for t in np.radians((20,62,104,150))]
@model
def ld_lan1():return lan((0,10,0)),O(70,120)
@model
def ld_lan2():return lan((0,10,0),1.45,'dimR','g_win'),O(80,150)
@model
def ld_lan3():return lan((0,10,0),.8,'longR','g_winB'),O(70,110)
@model
def ld_loom():   # the Loom Mother's giant loom, with the picture of the thief and the star
    w='wood2';P_=[box(k*19-1.8,k*19+1.8,0,44,-2,2,w) for k in(-1,1)]+[box(-23,23,42,46,-2.6,2.6,w),box(-20,20,6,9,-2,2,w)]+[box(k*19-4,k*19+4,0,3,-8,8,w) for k in(-1,1)]
    P_+=[box(-15.5,15.5,10,41,-.5,.5,lambda q:WH(np.abs(np.abs(q[...,0])-14.2)<1.1,m('brass'),WH(np.abs(np.abs(q[...,1])-14.2)<1.1,m('brass'),m('night'))))]+[plate((5,31,.9),np.eye(3),star_poly(4,6,2.),.4,m('g_ring')),E((-5,19,.9),(3.0,5.5,.5),m('dimR')),E((-5,26,.9),(2.2,2.4,.5),m('pale')),C(V(-3.5,22,1),V(2.5,28,1),.9,.7,m('pale'))]
    P_+=[C(V(x,41,.0),V(x*1.7,58,-3),.35,.35,m('thread')) for x in(-14,-7,0,7,14)];return P_,O(150,150)
@model
def ld_cell():   # the Crown's cells: a stone block with bars, and a tea table outside
    P_=[box(-17,17,0,15,-9,9,pebblemat('tstone','tstoneD'))]+[box(-18.4,18.4,14.4,17,-10.4,10.4,'tstoneD')]+[box(x-4,x+4,2,12,8.8,9.4,'g_dark') for x in(-10,0,10)]+[box(x+k*2-.5,x+k*2+.5,2,12,9.2,10.2,'iron') for x in(-10,0,10) for k in(-1.5,-.5,.5,1.5)]
    P_+=[C(V(14,16,7),V(14,30,7),.6,.6,m('wood2')),box(14,22,24.5,30,6.7,7.3,'cap')]+[cyl((24,0,14),4.2,4.4,'wood2'),E((24,5.2,14),(1.6,1.3,1.6),m('white'))]+post((-20,0,12),12);return P_,O(150,110)
@model
def ld_doors():   # the Warden's three locked doors
    P_=[stone((0,14,-9),30,two('tstone','tstoneD',8,4,.4),63,(1.7,.8,.7))]
    for i,x in enumerate((-24,0,24)):P_+=[box(x-9,x+9,0,22,1,9,'tstoneD'),box(x-6.6,x+6.6,0,18.5,8.4,10.4,'tung'),torus((x,10,10.6),3.4,.9,'g_ring',(0,0,1)),box(x-.6,x+.6,0,18.5,10.0,10.9,'iron')]
    return P_,O(190,130,yaw=0)
@model
def ld_beds():
    P_=[]
    for i in range(4):P_+=[box(i*11-20,i*11-13,1,4,-7,7,'wood2'),box(i*11-19.6,i*11-13.4,4,5.2,-7,7,'page'),box(i*11-19.8,i*11-13.2,4.4,5.8,-2,7,'tealR'),E((i*11-16.5,5.8,-5),(2.4,1.2,1.6),m('white'))]
    return P_,O(110,70)
@model
def ld_seal():   # Skyrend's seal, held by great chains
    P_=seal(19,stones=6,smat='tstone')[0:];
    for a in(35,145,215,325):
        t=np.radians(a);P_+=chain([V(np.cos(t)*34,16,np.sin(t)*30),V(np.cos(t)*25,7,np.sin(t)*22),V(np.cos(t)*15,3,np.sin(t)*13)],'iron',2.6,1.0)+[stone((np.cos(t)*36,8,np.sin(t)*32),8,'tstone',int(a),(1,1.4,1))]
    return P_,O(190,130)
@model
def ld_golem():   # Button, the Tungsten Golem, with its scarf
    P_=[stone((0,15,0),9.5,'tcube',3,(1.1,1,.9)),box(-4,4,21,28,-3.4,3.4,'tcube',.8),box(-3,3,24,26,3.2,3.9,'g_winB'),torus((0,21.4,0),5,1.5,'cap')]+[box(k*4.4-2.6,k*4.4+2.6,0,8,-3,3,'tcube',.6) for k in(-1,1)]+[box(k*12.6-2.8,k*12.6+2.8,5,19,-3,3,'tcube',.8) for k in(-1,1)];return P_,O()
for i,(sd,r) in enumerate(((5,12),(9,9),(14,15))):
    MODEL[f'ld_rock{i+1}']=(lambda sd,r:lambda:([stone((0,r*.4,0),r,two('tstone','tstoneD',6,sd,.4),sd,(1.2,.85,1)),stone((r*.9,r*.2,r*.4),r*.5,'tstoneD',sd+1)],O(80,60)))(sd,r)
    MODEL[f'ld_spike{i+1}']=(lambda sd,r:lambda:([K(V(0,r*3,0),V(0,0,0),.3,r*.62,two('tstone','tstoneD',5,sd,.3)),K(V(r*.7,r*1.7,r*.3),V(r*.7,0,r*.3),.3,r*.42,m('tstoneD')),K(V(-r*.7,r*1.3,r*.3),V(-r*.7,0,r*.3),.3,r*.36,m('tstone'))],O(70,90)))(sd,r)
@model
def ld_cryst():return [prism(p,d,l,w,'thread') for p,d,l,w in((V(0,0,0),V(0,1,0),22,3.4),(V(-4,0,1),V(-.5,1,.1),14,2.6),(V(4,0,1),V(.5,1,.2),12,2.4))],O()
@model
def ld_shroom():return [K(V(0,11,0),V(0,0,0),1.2,1.9,m('stem')),E((0,12,0),(7,4,7),m('thread')),K(V(7,6,3),V(7,0,3),.8,1.2,m('stem')),E((7,6.6,3),(4,2.4,4),m('thread'))],O()
@model
def ld_arch():return [stone((0,20,-10),32,two('mtn','mtnD',8,6,.4),71,(1.25,.95,.6)),E((0,9,8),(12,17,7),m('hole'))]+post((-16,0,16),12,glow='g_winB')+post((16,0,16),12,glow='g_winB'),O(180,140)
# ---- the Ghostwood
@model
def gw_house():return house(wall='dimW',roof='dimR',beam='keepW',chim='keepW'),O()
@model
def gw_house2():return house(13,16,12,12,wall='dimW',roof='longR',beam='keepW',chim='keepW'),O(yaw=-34)
@model
def gw_house3():return house(12,12,16,14,wall='dimW',roof='dimR',beam='keepW',chim=None),O(yaw=58)
@model
def gw_keep():   # Alden's keep with every door open and lit
    w,r='keepW','keepR';P_=[box(-40,40,0,20,16,22,w)]+[box(x-2,x+2,20,23.5,16,22,w) for x in range(-36,40,8)]
    P_+=[box(-40,-34,0,20,-30,22,w),box(34,40,0,20,-30,22,w)]
    for x,z in((-37,19),(37,19),(-37,-28),(37,-28)):P_+=tower((x,0,z),8.5,30,w,r,17,win='g_win')
    P_+=[box(-20,20,0,40,-28,2,w),gable((0,39,-13),23,16,17,r)]+tower((-20,0,2),8,52,w,r,20,win='g_win')+tower((20,0,2),8,52,w,r,20,win='g_win')+tower((0,0,-16),12,72,w,r,30,win='g_win',cren=True)
    for x,h,k in((0,14,6.5),(-22,10,4.2),(22,10,4.2)):P_+=[box(x-k,x+k,0,h,21.6,22.6,'g_win'),E((x,h,22),(k,k*.9,.7),m('g_win'))]
    P_+=[box(-5,5,0,16,1.6,2.6,'g_win'),E((0,16,2),(5,4.6,.7),m('g_win'))]+[E((x,28,2.2),(2.2,3.6,.6),m('g_win')) for x in(-11,0,11)];return P_,O(170,200,yaw=0)
@model
def gw_circle():   # the witch's circle: candles, three cursed stones and a cauldron
    P_=[torus((0,.6,0),19,.8,'g_winP'),torus((0,.6,0),12,.6,'g_winP')]
    for i in range(6):a=i*np.pi/3+.3;P_+=candle((np.cos(a)*19,0,np.sin(a)*19),4,1.3)
    for i in range(3):a=i*2*np.pi/3+1.2;P_+=[shard(V(np.cos(a)*12,0,np.sin(a)*12),V(0,1,0),11,3.0,'vshard')]
    P_+=[E((0,5,0),(6,5.4,6),m('iron')),cyl((0,8.6,0),4.6,.8,'g_seal'),torus((0,9.4,0),5.2,.9,'iron')];return P_,O(110,90)
@model
def gw_hut():return [cyl((0,5,0),9,10,'gbarkD'),cone((0,14,0),14,22,'dimR'),box(-2.4,2.4,5,12,8.2,9.4,'g_win')]+[C(V(np.cos(a)*7,6,np.sin(a)*7),V(np.cos(a)*11,0,np.sin(a)*11),1.2,.8,m('gbarkD')) for a in np.arange(6)*np.pi/3+.4],O(90,110,yaw=10)
@model
def gw_grave():return [box(-3.4,3.4,0,7,-1.1,1.1,'mtn'),E((0,7,0),(3.4,3,1.1),m('mtn')),E((0,.4,4),(4,1.2,5),m('dimW'))],O()
@model
def gw_grave2():return [box(-1.1,1.1,0,11,-1,1,'mtn'),box(-3.8,3.8,6,8.2,-1,1,'mtn'),E((0,.4,4),(4,1.2,5),m('dimW'))],O()
@model
def gw_trap():   # the marked bait: a glowing mark on the ground with a snare round it
    P_=[torus((0,.6,0),10,.9,'rope'),plate((0,.7,0),frame((0,0,-1),(0,1,0)),star_poly(4,7.5,2.6),.5,m('g_seal')),E((0,1.4,0),(2,.6,1.4),m('white')),E((0,1.9,0),(.9,.5,.9),m('dark'))]+[C(V(np.cos(a)*10,0,np.sin(a)*10),V(np.cos(a)*12,6,np.sin(a)*12),.7,.5,m('wood2')) for a in np.arange(5)*2*np.pi/5];return P_,O()
@model
def gw_ghost():return [blob([E((0,12,0),(4.2,4.4,4),0),C(V(0,11,0),V(0,3,0),4.0,3.4,0),C(V(0,4,0),V(3,-1,0),2.8,.8,0),C(V(0,4,0),V(-3,0,0),2.6,.7,0)],2,'ghost') if 'ghost' in blib.ID else E((0,8,0),4,m('white')),E((-1.5,12.6,3.7),(.8,1.2,.5),m('dark')),E((1.7,12.6,3.6),(.8,1.2,.5),m('dark'))],O(yaw=18)
@model
def gw_page():return [box(-2.6,2.6,.4,1.,-3.4,3.4,'page')]+[box(-1.8,1.8,.9,1.15,z-.3,z+.3,'dark') for z in(-2,-.7,.6)],O()
