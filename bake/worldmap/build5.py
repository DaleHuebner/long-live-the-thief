# props for the six dungeons
import build4
from build4 import *
def reg1(n,f,o=None):MODEL[n]=lambda:(f(),o or O())
PM={1:('pbark','goldR'),2:('mtn','goldR'),3:('mtnD','goldR'),4:('keepW','goldR'),5:('whiteW','goldR'),6:('longW','goldR')}
for k_,(p_,c_) in PM.items():
    reg1(f'dg_gate{k_}',lambda p_=p_,c_=c_,k_=k_:gate(0,p_,c_,'sandW' if k_==5 else 'iron'),O(150,110,30,yaw=0))
    reg1(f'dg_arch{k_}',lambda p_=p_,c_=c_:[box(k*13-3,k*13+3,0,26,-3,3,p_) for k in(-1,1)]+[box(-18,18,26,31,-3.6,3.6,p_),box(-18.4,18.4,30.6,32.4,-4,4,c_),box(-10,10,0,26,-2.6,-1.6,'g_dark'),E((0,28.6,3.8),(2.2,2.2,.6),m('g_seal'))],O(130,110,20,yaw=0))
reg1('dg_chest',lambda:[box(-8,8,0,7,-5,5,'wood2'),C(V(-8,7,0),V(8,7,0),5,5,m('wood2'))]+[box(x-1,x+1,0,12.4,-5.4,5.4,'goldR') for x in(-6.4,6.4)]+[box(-1.8,1.8,5,9.4,4.6,6,'goldR')],O(90,80,yaw=18))
def torch(g):return lambda:[cyl((0,0,0),4,2,'iron'),cyl((0,0,0),1.5,16,'iron'),cyl((0,15,0),4.6,3,'iron',5.4),E((0,20,0),(3.6,3,3.6),m(g)),E((.6,24,0),(2.1,4,2.1),m(g))]
for n,g in(('y','g_win'),('b','g_winB'),('p','g_winP')):reg1('dg_torch_'+n,torch(g),O(70,100))
reg1('dg_bed',lambda:[C(V(-9,2,0),V(8,2,0),3.6,3.6,m('tealR')),E((-10,3,0),(3.6,3,4.4),m('white'))],O(90,60,yaw=-24))
reg1('dg_col4',lambda:col((0,0,0),36),O(70,130));reg1('dg_col4b',lambda:col((0,0,0),13,True),O(70,90))
reg1('dg_col5',lambda:[box(-6.5,6.5,0,3,-6.5,6.5,'goldR'),cyl((0,2,0),4.8,32,'whiteW',4.4),box(-6,6,33,37,-6,6,'whiteW'),box(-6.6,6.6,36.6,38.6,-6.6,6.6,'goldR')],O(80,130))
reg1('dg_col6',lambda:[prism(V(0,0,0),V(0,1,0),36,5.4,'longW'),torus((0,13,0),5.6,1.1,'goldR'),E((0,38,0),2.8,m('g_ring'))],O(80,140))
reg1('dg_spike3',lambda:[cone((0,0,0),8,34,two('tstone','mtnD',5,2,.4)),cone((8,0,4),5,17,'tstone'),cone((-7,0,5),4.4,13,'tstone')],O(100,120))
reg1('dg_spike2',lambda:[prism(V(0,0,0),V(.05,1,0),28,4.4,'thread'),prism(V(-6,0,3),V(-.3,1,.1),16,3.2,'thread'),prism(V(6,0,2),V(.35,1,.1),19,3.2,'thread')],O(90,110))
reg1('dg_root1',lambda:[C(V(-14,0,0),V(-8,20,0),4,3.2,m('pbark')),C(V(-8,20,0),V(6,24,0),3.2,2.6,m('pbark')),C(V(6,24,0),V(14,0,2),2.6,3.4,m('pbark')),E((-2,25,0),(7,3.4,4),m('hedge')),E((9,20,2),1.8,m('g_em'))],O(110,110))
reg1('dg_winch',lambda:[box(k*17-2.4,k*17+2.4,0,22,-3,3,'wood2') for k in(-1,1)]+[C(V(-16,15,0),V(16,15,0),6.4,6.4,m('iron'))]+[torus((x,15,0),6.8,1.4,'goldR',(1,0,0)) for x in(-12,-6,0,6,12)]+chain([V(4,10,7),V(10,3,18),V(24,2,26)],'iron',2.6,1.0)+[C(V(20,15,0),V(20,27,0),1.2,1.2,m('wood2')),C(V(20,27,0),V(26,27,0),1.2,1.2,m('wood2'))],O(150,100))
reg1('dg_desk',lambda:[box(-15,15,10,12.4,-7,7,'wood2')]+[box(x-1.2,x+1.2,0,10,z-1.2,z+1.2,'wood2') for x in(-13,13) for z in(-5.4,5.4)]+[box(-9,-1,12.4,13,-4,3,'page'),box(2,8,12.4,13.6,-3,4,'page'),box(-6,6,0,17,-16,-13,'keepR'),box(-6,6,7,9,-15,-9,'keepR')]+candle((11.5,12.4,-3),5,1.3),O(120,90))
reg1('dg_jar',lambda:[cyl((0,0,0),4.6,10,'g_winB',5.2),cyl((0,10,0),3.8,2.4,'goldR'),torus((0,1,0),4.8,.9,'goldR')],O(60,60))
reg1('dg_mirror',lambda:[box(-9,9,2,32,-1.4,1.4,'goldR'),box(-7,7,4,30,1.2,1.8,'g_winB'),box(-11,11,0,3,-4,4,'goldR'),E((0,33,0),(4,3,1.6),m('goldR'))],O(80,120,yaw=16))
reg1('dg_mirror4',lambda:[box(-9,9,2,32,-1.4,1.4,'keepR'),box(-7,7,4,30,1.2,1.8,'g_winP'),box(-11,11,0,3,-4,4,'keepR'),E((0,33,0),(4,3,1.6),m('goldR'))],O(80,120,yaw=16))
reg1('dg_seat',lambda:[box(-7,7,0,8,-5,6,'longW'),box(-7,7,8,26,-6,-3,'longW'),gable((0,26,-4.5),7,6,1.5,'longW'),box(-9,-6,0,13,-5,6,'longW'),box(6,9,0,13,-5,6,'longW'),E((0,21,-2.8),(2.,2.6,.5),m('g_ring'))],O(80,110,yaw=14))
reg1('dg_orb',lambda:[E((0,20,0),11,m('dark')),torus((0,20,0),16,1.3,'g_seal',(.35,1,.2)),torus((0,20,0),13,.8,'g_winP',(.35,1,.2))],O(110,110))
reg1('dg_post',lambda:[cyl((0,0,0),4,3,'goldR'),cyl((0,2,0),2.2,18,'longW'),torus((0,16,3),3.4,1.1,'goldR',(0,0,1))],O(60,80))
reg1('dg_boulder',lambda:[stone((0,9,0),12,two('mtn','mtnD',7,3,.4,'snow',15),77,(1,1,1))],O(80,90))
reg1('dg_shadowfoot',lambda:[E((0,.4,0),(2,.8,3),m('g_winP')),E((5,.4,-7),(2,.8,3),m('g_winP'))],O(50,50))
reg1('dg_seal',lambda:seal(17,stones=0),O(120,60))
if __name__=='__main__':
    from mk import job
    import mk
    ft=json.load(open('out/foot.json'));N=[n for n in MODEL if n.startswith('dg_')]
    if sys.argv[1:]:N=[n for n in N if any(n.startswith(w) for w in sys.argv[1:])]
    with Pool(4) as p:
        for r in p.imap_unordered(job,[(n,1.35,None,30,False) for n in N],1):ft[r[0]]=r[2]
    json.dump(ft,open('out/foot.json','w'));S=Image.new('RGBA',(1200,620),(74,84,96,255));x=y=6;hh=0
    for n in N:
        i=Image.open(f'out/{n}.png');i=i.resize((i.width*2,i.height*2),0)
        if x+i.width>1190:x=6;y+=hh+16;hh=0
        S.alpha_composite(i,(x,y));ImageDraw.Draw(S).text((x,y+i.height),n[3:],fill='white');x+=i.width+12;hh=max(hh,i.height)
    S.convert('RGB').save('/tmp/d.png')
