# the Sunhold and the Starfall
from build2 import *
@model
def sh_house():return house(wall='whiteW',roof='goldR',beam='whiteW',win='g_winB',chim=None),O()
@model
def sh_house2():return [box(-7,7,0,13,-6,6,'whiteW')]+dome((0,13,0),6.6,'goldR',.9)+[box(k*3.6-1.3,k*3.6+1.3,6,10,5.9,6.5,'g_winB') for k in(-1,1)]+[box(6.9,7.5,6,10,k*3-1.2,k*3+1.2,'g_winB') for k in(-1,1)]+[box(-1.7,1.7,0,4.6,5.9,6.6,'wood2')],O()
@model
def sh_house3():return tower((0,0,0),6,24,'whiteW','goldR',11,band='goldR',win='g_winB'),O(70,100)
@model
def ag_house():return house(wall='sandW',roof='tealR',beam='wood2',chim=None),O()
@model
def ag_house2():return house(13,16,9,8,wall='sandW',roof='roofR',beam='wood2',win='g_dark',chim='sandW'),O(yaw=-34)   # its lamps have gone out
@model
def ag_jars():
    P_=[]
    for i,(x,z,s) in enumerate(((-7,0,1.),(0,4,1.2),(7,-1,.9),(-2,-6,1.))):P_+=[E((x,4*s,z),(3.2*s,4*s,3.2*s),m('g_winB' if i%2 else 'thread')),cyl((x,7.4*s,z),1.9*s,1.8*s,'goldR'),torus((x,2.*s,z),2.9*s,.6*s,'goldR')]
    return P_,O()
@model
def lamp_on():return post((0,0,0),15,'iron','g_win',.9),O(50,60)
@model
def lamp_off():return post((0,0,0),15,'iron',None,.9),O(50,60)
@model
def sh_palace():
    w='whiteW';P_=[box(-34,34,0,24,-14,12,w),box(-35.4,35.4,23.4,25.6,-15.4,13.4,'goldR')]
    for x,z in((-34,12),(34,12),(-34,-14),(34,-14)):P_+=tower((x,0,z),7.4,40,w,None,win='g_winB')[:1]+[E((x+np.cos(t)*7,y,z+np.sin(t)*7),(1.2,2.2,1.2),m('g_winB')) for t,y in((1.1,18),(1.7,30),(.5,27))]+dome((x,40,z),8.4,'goldR',1.05)
    P_+=[cyl((0,24,-3),17,20,w),torus((0,43.4,-3),17.2,1.5,'goldR')]+dome((0,43,-3),18,'goldR',1.0)+[E((np.cos(t)*16.6,34,-3+np.sin(t)*16.6),(2.,4.2,2.),m('g_winB')) for t in np.radians((25,58,90,122,155))]
    P_+=[box(-8,8,0,17,11.8,14.4,w),gable((0,17,13),9.4,6,1.8,'goldR'),box(-4.4,4.4,0,11,14.2,15.,'g_ring'),E((0,11,14.6),(4.4,3.6,.6),m('g_ring'))]+[cyl((k*7,0,15.4),1.3,17,w) for k in(-1,1)]+[box(x-1.6,x+1.6,9,16,11.8,12.6,'g_winB') for x in(-26,-18,-12,12,18,26)]
    P_+=[box(-10-i*2,10+i*2,0,2.4-i*.8,14,18+i*3,w) for i in range(3)];return P_,O(170,170,40,yaw=0)
@model
def sh_library():
    w='whiteW';P_=[box(-19,19,0,3,-12,14,w),box(-16,16,3,18,-10,8,'marble')]+[cyl((x,3,11),1.6,15,w) for x in(-15,-9,-3,3,9,15)]+[box(-18,18,17.6,20,-11,13,'goldR'),gable((0,20,1),18.6,8,12.4,w)]+dome((0,24,-4),9,'aether',.95)+[box(-3,3,3,12,7.8,8.6,'wood2'),box(-7,7,21,25.4,13.,13.7,'g_ring') if False else E((0,22.8,13.4),(3.2,1.8,.6),m('g_ring'))];return P_,O(120,110,yaw=18)
@model
def sh_yard():   # the drake yard: a paved square with jars and two sleeping-drake perches
    P_=[box(-28,28,0,1.6,-20,20,lambda q:WH((np.sin(q[...,0]*.78)>.93)|(np.sin(q[...,2]*.78)>.93),m('dune'),m('whiteW')))]
    for x,z in((-27,-19),(27,-19),(-27,19),(27,19)):P_+=[cyl((x,0,z),3.2,17,'whiteW'),cyl((x,16.6,z),4.2,1.8,'goldR'),E((x,20.6,z),2.6,m('g_ring'))]
    P_+=[box(-26,26,1.4,7,-21,-18.6,'whiteW')]+[E((x,5,z),(2.6,3.2,2.6),m('thread')) for x,z in((-14,2),(2,-6),(12,9))]+[cyl((x,7.4,z),1.5,1.4,'goldR') for x,z in((-14,2),(2,-6),(12,9))];return P_,O(130,90,45)
@model
def sh_tower():   # the healers' tower
    w='whiteW';P_=[cyl((0,0,0),14,5,w)]+tower((0,4,0),9,56,w,'goldR',18,band='goldR',over=1.35)+[torus((0,y,0),9.2,1.1,'goldR') for y in(24,)]
    for t,y in((55,15),(95,30),(30,34),(70,48),(110,50),(20,52)):
        a=np.radians(t);p=V(np.cos(a)*8.8,y,np.sin(a)*8.8);P_+=[E(p,(1.9,3.0,1.9),m('g_win'))]+[C(p+V(np.cos(a)*1.4+k*np.sin(a)*.9,-2.8,np.sin(a)*1.4-k*np.cos(a)*.9),p+V(np.cos(a)*1.4+k*np.sin(a)*.9,2.8,np.sin(a)*1.4-k*np.cos(a)*.9),.35,.35,m('iron')) for k in(-1,1)]
    return P_,O(90,160)
@model
def sh_sunspear():   # Sunspear's tower, with mirrors on every ledge
    w='sandW';P_=[box(-12,12,0,22,-12,12,w),box(-13.4,13.4,21,23.4,-13.4,13.4,'goldR'),box(-9,9,23,44,-9,9,w),box(-10.4,10.4,43,45.4,-10.4,10.4,'goldR'),box(-6,6,45,62,-6,6,w),box(-7.4,7.4,61,63.4,-7.4,7.4,'goldR'),cone((0,63,0),5,16,'goldR'),E((0,80,0),2.6,m('g_ring'))]
    for x,y,z,r in((8,27,13.6,4.6),(13,28,-4,4.),(-7,49,10.6,3.8),(10,49.6,3,3.6)):P_+=[C(V(x,y-5,z),V(x,y,z),.7,.7,m('wood2')),P(V(x,y,z),frame(nrm(V(x,2,z+4)),(0,1,0)),r+1,lambda q,r=r:np.maximum(np.hypot(q[...,0],q[...,2])-r,np.abs(q[...,1])-.6),lambda q,r=r:WH(np.hypot(q[...,0],q[...,2])>r-1.1,m('goldR'),m('g_winB')),.8)]
    P_+=[box(-3,3,0,9,11.8,12.6,'wood2'),box(-1.6,1.6,30,37,8.8,9.6,'g_win')];return P_,O(100,170)
@model
def sh_pylon():return [cyl((0,0,0),4.2,3,'whiteW'),cyl((0,2.6,0),2.4,24,'whiteW',1.8),cyl((0,26,0),3.4,1.8,'goldR'),E((0,30.4,0),(3.,3.4,3.),m('g_ring'))],O(50,80)
@model
def sh_gate():
    w='whiteW';P_=[]
    for k in(-1,1):P_+=tower((k*15,0,0),7,34,w,None,win=None)+dome((k*15,35,0),6.4,'goldR',1.)
    return P_+[box(-12,12,18,27,-3,3,w),box(-13,13,26.4,28.6,-3.6,3.6,'goldR'),box(-9,9,0,18,-1.6,1.6,'g_dark'),box(-8,8,0,15,1.2,2.,'goldR'),box(-.5,.5,0,15,1.8,2.4,'wood2')],O(100,110,yaw=0)
@model
def sh_loom():   # the Emberweaver's three threads that hold up the wall of light
    P_=[torus((0,.8,0),18,1.1,'g_ring'),torus((0,.8,0),11,.9,'ember' if 'ember' in blib.ID else 'g_em')]
    for i in range(3):a=i*2*np.pi/3+.5;p=V(np.cos(a)*17,0,np.sin(a)*17);P_+=[cyl(p,2.8,12,'whiteW'),cyl(p+V(0,12,0),3.6,1.6,'goldR'),C(p+V(0,14,0),p*.3+V(0,44,0),.9,.9,m('g_em'))]
    return P_,O(100,120)
@model
def sh_pot():return [K(V(0,6,0),V(0,0,0),4,2.6,m('whiteW')),E((0,8,0),(5,4,5),m('gl') if 'gl' in blib.ID else m('leaf'))]+[E((x,10.6,z),1.3,m('g_em')) for x,z in((-2.5,1),(2,2),(0,-2))],O()
@model
def sh_stair():   # the secret stair the Queen kept locked
    w='whiteW';return [box(-9,9,0,16,-5,3,w),box(-10.4,10.4,15.4,18,-6.2,4.2,'goldR'),box(-6,6,0,13,2.6,3.6,'g_dark'),E((0,13,3),(6,3.6,.6),m('g_dark')),plate((0,20.4,3),np.eye(3),star_poly(4,5,1.7),.8,m('g_ring'))]+[box(-6,6,-1-i*2,.6-i*2,3.6+i*3,6.6+i*3,'marbleD') for i in range(4)],O(70,80,yaw=0)
# ---- the Starfall
@model
def sf_house():return house(wall='longW',roof='longR',beam='starm',win='g_ring',chim=None),O()
@model
def sf_house2():return house(13,16,10,10,wall='longW',roof='slateR',beam='starm',win='g_ring',chim='longW'),O(yaw=-34)
@model
def sf_fall():return xf(house(wall='longW',roof='longR',beam='starm',win='g_dark',chim=None),(0,6,0),rot(20,0,34))+[C(V(-9,14,6),V(-34,30,0),.8,.8,m('rope'))],O(110,90)   # a house the pull has tipped over the edge
@model
def sf_winch():return [C(V(-6,0,0),V(0,24,0),1.2,1.,m('wood2')),C(V(6,0,0),V(0,24,0),1.2,1.,m('wood2')),C(V(0,24,-2),V(10,20,8),1.,.8,m('wood2')),C(V(10,20,8),V(10,2,8),.5,.5,m('rope')),box(6,14,-1,4,4,12,'wood2'),cyl((0,5,0),3.2,4,'wood2')],O(70,80)
def isle(sd,r,rock2=0):
    return [stone((0,-r*.05,0),r,lambda q:WH(q[...,1]>-r*.02,m('nstone'),WH(np.abs(np.sin(q[...,0]*.3+q[...,1]*.5))<.12,m('nedge'),m('nstoneD'))),sd,(1.3,.32,1),16,ylo=-99),K(V(0,-r*.1,0),V(r*.1,-r*1.15,0),r*.92,.4,two('nstoneD','nstone',6,sd,.4),5,.8,1.,0,.8)]
for i,(sd,r) in enumerate(((3,13),(7,17),(12,10),(16,22))):MODEL[f'sf_isle{i+1}']=(lambda sd,r:lambda:(isle(sd,r),O(100,70,50)))(sd,r)
@model
def sf_fire():   # the signal fire for your allies
    P_=[stone((0,5,0),13,two('nstone','nstoneD',6,5,.4),44,(1.2,.8,1)),cyl((0,10,0),6.5,10,'longW'),cyl((0,19.6,0),10,2.6,'starm')]
    P_+=[C(V(np.cos(a)*8,21,np.sin(a)*8),V(-np.cos(a)*4,25,-np.sin(a)*4),1.3,1.3,m('wood2')) for a in(.2,1.3,2.4,3.5,4.6,5.7)]
    P_+=flame((-5.6,23,1),13,3.3,lean=(-3.4,0,0))+flame((5.8,23,1),15,3.2,lean=(3.2,0,0))+flame((0,23,0),26,4.6,lean=(2.2,0,0))+flame((-.4,23,3.8),13,2.8,('g_em2',),(1,0,0));return P_,O(90,110)
@model
def sf_arena():   # where the one who went alone fell: broken shield pieces and old swords
    P_=[torus((0,.4,0),24,1.1,'g_winB'),cyl((0,-.6,0),23,1.2,'nstone')]
    for a,l in((20,13),(75,9),(140,15),(200,11),(260,14),(320,10)):t=np.radians(a);P_+=[shard(V(np.cos(t)*24,0,np.sin(t)*24),V(np.cos(t)*.3,1,np.sin(t)*.3),l,3.2,'starm')]
    for x,z,b in((-8,4,.3),(9,-6,-.25),(3,9,.12)):P_+=[C(V(x,0,z),V(x+b*14,15,z),.9,1.0,m('starm')),C(V(x+b*11-3,11.6,z),V(x+b*11+3,12.4,z),.7,.7,m('goldR'))]
    return P_,O(120,70,50)
@model
def sf_cryst():return [prism(p,d,l,w,'nedge') for p,d,l,w in((V(0,0,0),V(0,1,0),20,3.2),(V(-4,0,1),V(-.5,1,.1),13,2.5),(V(4,0,1),V(.5,1,.2),11,2.3))],O()
