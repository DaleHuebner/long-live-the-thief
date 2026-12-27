# the six towns: a square, a main street with the houses side by side, side streets and yards. Meters, x right, z toward the viewer.
# North row: the back of the houses is away from the viewer, so every door and every shop window faces the street.
from maps import *
HD={'house':44,'houseb':46,'shop':42,'housec':42,'healing':50,'myhouse':46}   # half depth in model units
HW={'house':58,'houseb':78,'shop':50,'housec':48,'healing':90}
OFF={'house':-1.,'houseb':-1.3,'shop':.85,'housec':-.8,'healing':0.}   # where the door is
FLOW={'house':1.05,'houseb':2.,'shop':-.9,'housec':1.0}   # where the window is: flowers go under it
LC={1:'ffd070',2:'ffd890',3:'70d8ff',4:'b880ff',5:'ffe08a',6:'fff0b0'}
class Town:
    def busy(t,x,z,r,street=False):   # is there something here already, or a street?
        from maps import PROPJ
        for n,a,b,y,sc in t.m.props:
            c=PROPJ().get(n,{}).get('col',0);c=c if isinstance(c,(list,tuple)) else (c,c);w,h=(c[0],c[1]) if abs(math.sin(math.radians(y)))<.7 else (c[1],c[0])
            if w>0 and abs(x-a)<w*.04*sc+r and abs(z-b)<h*.04*sc+r:return True
        if any(math.hypot(x-q[1],z-q[2])<r+.8 for q in t.m.npcs) or any(math.hypot(x-q[0],z-q[1])<r+1.1 for q in t.m.spots.values()) or any(math.hypot(x-q[1],z-q[2])<r+1.3 for q in t.m.gather):return True
        if street:
            for L,hw in t.m.streets:
                if any(float(seg(np.array(x),np.array(z),a,b))<hw+r for a,b in zip(L,L[1:])):return True
            if any(math.hypot(x-a,z-b)<c+r for a,b,c in t.m.discs):return True
            q=t.m.square
            if (math.hypot(x-q[0],z-q[1])<q[2]+r) if len(q)==3 else (abs(x-q[0])<q[2]+r and abs(z-q[1])<q[3]+r):return True
            if any(abs(x-a[0])<a[2]*2+r and False for a in ()):return True
        return False
    def own(t,*L):   # things only this town has: each goes to the nearest free place
        for q in L:
            n,x,z,r=q[:4];yaw=q[4] if len(q)>4 else 0;best=None
            for k in range(400):
                a=k*2.4;d=.32*math.sqrt(k)*1.6;px,pz=x+math.cos(a)*d,z+math.sin(a)*d
                if t.busy(px,pz,r,True) or t.m.water and any(float(seg(np.array(px),np.array(pz),a_,b_))<w+r for l,w in t.m.water for a_,b_ in zip(l,l[1:])) and n!='rowboat':continue
                best=(px,pz);break
            if best:t.m.prop(n,best[0],best[1],yaw)
            else:print('no room',t.m.id,n)
        return t
    def __init__(t,id,a,name,exits,square,rings,w=100,h=74):
        t.a=a;t.m=m=Map(id,a,name,w,h,'town');m.exit(exits);m.noise=1.1;m.dens=.95;m.deco=False;m.blocks=[];m.streets=[];m.discs=[];m.square=square;m.rings=rings;t.r3=a==3
    def block(t,*q):t.m.blocks.append(q);return t
    def street(t,hw,*p):t.m.streets.append((list(p),hw));return t
    def disc(t,x,z,r):t.m.discs.append((x,z,r));return t
    def road(t,*p):t.m.paths.append(list(p));t.m.ways.append((list(p),3.2));return t   # the country road outside
    def put(t,n,x,z,yaw=0,sc=1.):t.m.prop(f'stallb{t.a}' if n==f'stall{t.a}' else n,x,z,yaw,sc);return t
    def P(t,n,*L,yaw=0,sc=1.):   # the same thing at several places
        for q in L:t.m.prop(f'{n}{t.a}',q[0],q[1],q[2] if len(q)>2 else yaw,sc)
        return t
    def H(t,n,x,z,door=None,flowers=True):   # a house; door: the name of the place in front of its door
        k=n;f=n if n=='healing' else f'{n}{t.a}';t.m.prop(f,x,z);h=HD[k]*.04
        if t.a==3:h=1.76
        if door:t.m.spots[door]=[round(x+(0 if t.a==3 else OFF[k]),2),round(z+h+1.2,2)]
        q=int(abs(x*7.3+z*3.1)*10)%97   # every house has its own things at the door
        if t.a!=3:
            t.m.prop(f'lampwall{t.a}',x+OFF[k]+(.98 if OFF[k]<0 else -.98),z+h+.02,0,1.15);t.m.lit(x+OFF[k]+(.98 if OFF[k]<0 else -.98),z+h+.7,2.4,LC[t.a])
            if k!='healing':t.m.prop(f'doorbit{q%6}',x+OFF[k]+(-1.35 if OFF[k]<0 else 1.35),z+h+.42)
        if flowers and k in FLOW:
            if t.a!=3:t.m.prop(f'planter{t.a}'+('','b','c','d')[(q//3+len(t.m.props))%4],x+FLOW[k],z+h+.42,0,.86)
            else:t.m.prop(f'planter{t.a}'+('','b','c','d')[(q//3+len(t.m.props))%4],x+1.75,z+h-.05,0,.6)
        return t
    def row(t,z,*L):
        for q in L:t.H(q[0],q[1],z+(q[3] if len(q)>3 else 0),q[2] if len(q)>2 else None)
        return t
    def work(t,x,z):   # the open workshop: z is its back wall. Work table, forge, enchanting table
        m=t.m;m.prop(f'sfloor{t.a}',x,z+1.75);m.prop(f'smithy{t.a}',x,z);m.prop('work',x-3.62,z+1.4);m.spots.update(work=[x-3.62,z+2.95],forge=[x,z+2.95],ench=[x+3.62,z+2.95])
        m.prop('barrel',x+3.0,z+1.5);m.prop('crate',x+4.2,z+1.3,8);m.lit(x-3.6,z+2.2,3.2,'ffd890');return t
    def lamps(t,*L):   # x, z, 1 leans right, -1 leans left
        done=[];n=0
        for x,z,s in L:
            if t.a!=3 and -9.4<z<-7.4 and abs(x)<33:   # the row in front of the houses: every second one goes to the other side of the street
                n+=1
                if n%2==0:z=-2.3 if t.a!=4 else z+5.6
            if any(math.hypot(x-a,z-b)<7.6 for a,b in done) or t.busy(x,z,.5):continue   # the houses have their own lanterns
            done.append((x,z))
            if not s:continue   # 0: Dale wants no lamp here
            low=t.a!=3 and abs(x)<13 and -3.2<z<12
            t.m.prop(f'lamplow{t.a}' if low else f'lamp{t.a}',x,z,0 if s>0 else 180);t.m.lit(x+(0 if low else .42*s),z+.2,4.8,LC[t.a])
        return t
    def trees(t,*L):
        for x,z in L:t.m.trees.append([int(t.m.g.randint(3)),x,z,int(t.m.g.randint(2))])
        return t
    def cut(t,*L):
        for x,z in L:t.m.gather.append(['tree',x,z])
        return t
    def mine(t,*L):
        for x,z in L:t.m.gather.append(['rock',x,z])
        return t
    def fire(t,x,z):t.m.prop('fire',x,z);t.m.spots['fire']=[x,z+1.6];t.m.lit(x,z,5,'ff9a40');return t
    def shared(t,bx,bz,cx,cz,sx,sz):   # notice board, town cart, market stall
        a=t.a;m=t.m;m.prop('board',bx,bz);m.spots['board']=[bx,bz+1.6];m.prop(f'cart{a}',cx,cz);m.spots['cart']=[cx,cz+1.8];m.prop(f'stall{a}',sx,sz);m.spots['stall']=[sx,sz+1.4];return t
    def gates(t,*L):   # a pair of banners where the paving begins; along x (yaw 0) or along z
        for x,z,w in L:
            if w>0:t.P('banner',(x-w,z),(x+w,z))
            else:t.P('banner',(x,z+w),(x,z-w))
        return t
    def fence(t,x0,x1,z):   # along x, in pieces of 2.4 m
        n=max(1,round(abs(x1-x0)/2.4))
        for i in range(n):t.m.prop(f'rail{t.a}',x0+(i+.5)*(x1-x0)/n,z)
        return t
    def fencez(t,x,z0,z1):
        n=max(1,round(abs(z1-z0)/2.4))
        for i in range(n):t.m.prop(f'rail{t.a}',x,z0+(i+.5)*(z1-z0)/n,90)
        return t
    def at(t,**k):
        for q,v in k.items():t.m.spots[q]=[float(v[0]),float(v[1])]
        return t
    def who(t,*L):
        for q in L:t.m.npcs.append(list(q))
        return t
Z0=-12.;S0=13.6   # the back row and the front row of houses
# ================= Starbrook: thatched roofs along the brook, the healing house on its own side
t=Town('starbrook',1,'Starbrook','south_woods s 2;broken_trees w -5;brook_road e -5',(2,3.5,11,7.5),5.4)
t.block(9.5,1,70,52,9).block(-35,3,29,42,9);m=t.m
m.water=[([(-14,-52),(-15,-30),(-16.6,-16),(-16.4,-5),(-16.4,4),(-15,16),(-18,30),(-20,54)],2.5)];m.bridges=[(-16.4,-5,0,8.0)];m.prop('bridge',-16.4,-5)
t.street(2.,(-41,-5),(-20.2,-5)).street(2.2,(-12.6,-5),(39,-5)).street(1.9,(2,9),(2,24)).street(1.6,(-8,18.6),(40,18.6)).street(1.5,(27.4,-5),(27.4,18.6)).street(1.2,(-31,-5),(-31,-8.6))
t.road((-60,-5),(-41,-5)).road((39,-5),(60,-5)).road((2,24),(2,46)).road((-31,-3.4),(-32.4,4),(-33.6,11),(-40.6,17.6))
t.H('healing',-31,-11.4,'door_heal').put('planter1',-33.4,-9.0,0,.86).put('planter1',-28.6,-9.0,0,.86)
t.row(Z0,('housec',-9.4),('house',-3.6,'door_home'),('shop',15.6,'door_shop'),('house',21.6),('houseb',29.),('housec',35.4)).work(6.3,-12.8)
t.row(S0,('house',18.),('housec',23.2),('houseb',33.),('house',39.4))
t.put('well',2,3.5).shared(-6.8,0.8,-6.9,6.0,10.6,.4).put('stall1',10.6,6.2).put('barrel',13.0,.2).put('crate',13.1,6.0,8).fire(-2.7,8.0).put('bench1',-1.6,-1.7).put('bench1',5.6,-1.7).put('bench1',6.2,9.6,180)
t.put('poster',12.6,10.4)
t.put('garden1',-5.2,14.2).put('garden1',-9.4,14.2).put('laundry1',-6.6,23.4).put('woodpile',10.8,-15.6).put('garden1',33.4,1.4).put('garden1',33.4,6.4).put('garden1',38.0,1.4).put('bench1',20.2,1.2).put('woodpile',16.2,22.8).put('laundry1',35.,23.)
t.put('garden1',-40.4,-11.2).put('bench1',-25.6,-8.6).put('house1',-40.,14.6).put('fence',-36.4,16).put('barrel',-43.2,16.8).put('garden1',-38.2,-.6).put('garden1',-24.4,-.4).put('garden1',-24.4,14.4).put('bench1',-36.2,9.6)
t.lamps((-12.0,-7.9,1),(-.6,-7.9,1),(11.6,-7.9,-1),(25.2,-7.9,1),(-23.1,-8.5,1),(-37.4,-7.7,1),(-8.2,-2.0,1),(12.2,-2.0,-1),(-.8,13.4,1),(4.8,20.8,-1),(25.2,5.0,1),(29.4,16.4,-1),(-22.,4.,-1)).gates((38.6,-5,-2.9),(2,24.2,2.6),(-41.,-5,-2.7))
t.trees((-13.4,-19),(-8,-19.6),(-2,-20.4),(3.6,-20),(10,-20.6),(16.4,-19.4),(22.6,-20),(29,-20),(35,-19),(40.6,-14),(17.4,4.2),(-10.8,23),(8.6,23.6),(24.4,24.2),(29.6,23.8),(-22.6,-15.),(-38.6,-17.4),(-46.4,10)).cut((40.6,-9.4),(-45.4,-9.6)).mine((41.2,6.4))
t.at(plaza=(2,6.2),north=(-6.6,-8.6),south=(2,21),west=(-31,1),east=(31,-4.6),nw=(-32,-3.4),ne=(24,-4.4),sw=(-28,12),se=(24.6,6),poster=(12.6,11.8),list=(23.6,-7.6),guard=(-31,-4.4),w1=(-44,2),w2=(-32,18.6),w3=(-21.6,9),ram1=(24,2),ram2=(18.6,8.4),ram3=(8,15),well=(2,3.5),roof=(-31,-3.4),hide1=(13.6,16),hide2=(-6.5,-9.4))
t.own(('beehives',24.,1.6,1.3),('rowboat',-19.6,-1.2,1.),('beehives',36,14,1.3),('rugroll',-44,16,1.) if 0 else ('orecart',44,2.,1.4) if 0 else ('beehives',-41.,4.,1.3))
t.who(('singer',-1.4,4.4,20,'carol'),('young',8,7.8,-10,'tam'),('miner',21,-1.6,-60,'bram'),('weaver',-24,5.6,10,'nell'),('chandler',13.0,-8.8,0,'odo'),('lookout',4.8,13,200,'finn'),('weaver',31.8,-8.7,-20,'marta'))
# ================= Bellridge: grey stone on the edge of a cliff, a bell court in the west
t=Town('bellridge',2,'Bellridge','north_road s 0;wolf_slope n -15;camps e -5',(0,3.5,11,7.5),5.6);m=t.m
t.block(0,0,86,55,9)
t.street(2.2,(-34,-5),(39,-5)).street(1.9,(0,9),(0,25)).street(1.8,(-15,-24.5),(-15,18.6)).street(1.6,(-32,18.6),(33,18.6)).street(1.5,(15,-5),(15,18.6)).disc(-28.6,-4.4,4.8)
t.road((-15,-24.5),(-15,-44)).road((39,-5),(60,-5)).road((0,25),(0,46))
t.put('bell',-28.6,-7.6).row(Z0,('house',-36.2),('house',-21.0,'door_c'),('houseb',-9.0,'door_a'),('housec',-3.1),('shop',14.6,'door_b'),('house',20.6),('houseb',27.4),('housec',33.4)).work(5.8,-12.8)
t.row(S0,('housec',-19.6),('house',-25.),('house',-31.2),('house',20.),('houseb',26.8))
t.put('fountain',0,3.5,0,.8).shared(-8.4,.8,-8.4,6.,8.4,.4).put('stall2',8.4,6.2).put('barrel',10.6,.2).put('crate',10.4,8.,8).fire(-4.6,8.4).put('bench2',-3.4,-1.7).put('bench2',3.4,-1.7).put('bench2',5.4,9.7,180)
t.put('garden2',-20.6,1.2).put('garden2',-25.4,3.6).put('woodpile',-30.4,4.).put('garden2',21.,1.6).put('garden2',21.,6.4).put('laundry2',29.6,2.).put('woodpile',32.4,6.6).put('laundry2',-8.6,23.2).put('garden2',8.4,14.4).put('garden2',-7.6,14.4).put('boulder2',36.2,14.6,20,1.2).put('boulder2',-36.6,1.8,0,1.1).put('bench2',25.,22.6)
t.fence(-30,-11,25.4).fence(6,27,25.4).fencez(41.2,2,12)
t.lamps((-12.6,-7.9,1),(.6,-7.9,-1),(11.2,-7.9,1),(23.2,-7.9,1),(-33.6,-7.9,1),(-24.2,-8.4,-1),(-11.6,-2.2,1),(11.6,-2.2,-1),(-2.6,13.4,1),(2.6,20.8,-1),(-17.4,8.4,1),(17.4,8.2,-1),(-22.4,16.4,1),(23.4,16.4,1)).gates((38.8,-5,-2.9),(0,25.2,2.6),(-15,-24.6,2.6))
t.trees((-36,-19.4),(-28,-20.4),(-21,-19.6),(-9.6,-20),(-3,-20.8),(4,-20.6),(10.6,-19.8),(18,-19.6),(24,-21),(33,-19.8),(39,-13.4),(-39,-8),(35.6,2.8),(-26.8,23.8),(12.4,23.4)).cut((36.6,8.6),(-37.8,7.4)).mine((36.6,-2.0))
t.at(plaza=(0,6.2),north=(-15,-9),south=(0,22),west=(-28,-1.6),east=(30,-4.8),nw=(-30,-3),ne=(26,-4.6),sw=(-25,17.6),se=(25,17.6),bell=(-28.6,-4.6),p1=(35,20.4),p2=(-35.6,-22),p3=(-37,20),p4=(37.4,-18.4),p5=(4.6,23.6))
t.own(('orecart',-20.,3.6,1.4),('orecart',34.,-1.2,1.4,30),('bells3',22.4,-2.,1.),('bells3',-11.4,14.8,1.),('orecart',11.4,22.2,1.4,-20))
t.who(('miner',-25.4,-3.6,30,'claire'),('young',8.6,3.6,-30,'pike'),('miner',-7,9.6,10,'stone'),('weaver',24.6,-8.7,-20,'greta'),('chandler',12.9,-8.6,-20,'hob'),('lookout',-20.6,16.7,40,'joss'),('miner',-1.5,-8.4,0,'dell'))
# ================= Threadwell: a round web of streets, silk houses around it
t=Town('threadwell',3,'Threadwell','camps n -18;rockfall w 4;deep_shaft s 0',(0,4,9.2),9.);m=t.m
t.block(0,1,86,54,17)
RG=lambda r,a0,a1,n=20,sx=1.12,sz=.92:[(r*sx*math.cos(math.radians(q)),4+r*sz*math.sin(math.radians(q))) for q in np.linspace(a0,a1,n)]
t.street(1.8,*RG(16.4,0,360,33)).street(1.7,(-38,4),(38,4)).street(1.7,(0,-11),(0,25)).street(1.8,(-12.6,-7.),(-18,-24.6)).street(1.3,(12.4,14.6),(20,20)).street(1.3,(-12.4,14.6),(-20,20))
t.road((-18,-24.6),(-18,-44)).road((-38,4),(-60,4)).road((0,25),(0,46))
t.work(6.2,-17.6)
t.row(0,('house',-6.4,'door_a',-15.4),('shop',17.2,'door_b',-12.2),('house',-23.6,'door_c',-6.2),('housec',-29.6,None,-4.),('house',-36,None,-1.4),('housec',24.2,None,-8.),('house',29.6,None,-3.6),('housec',35.6,None,-1.),('house',-26.4,None,14.),('housec',-32.2,None,11.4),('house',26.4,None,14.),('house',32.4,None,11.2))
t.put('spool',0,4).shared(-5.6,-1.,-6.2,7.6,5.8,-1.).put('barrel',8.2,-.6).put('stall3',12.6,8.2).put('spool',-12.4,8.,0,.7).put('spool',-13.6,-.6,0,.6).fire(-4.4,10.0).put('bench3',5.2,10.4,180).put('bench3',-12.2,0.6,0).put('bench3',12.4,-.4)
t.put('loom',-22.6,8.).put('loom',22.6,8.4).put('web',-22.8,-17.4).put('web',14.4,-18.).put('laundry3',-9.6,22.6).put('laundry3',9.8,22.4).put('garden3',-20.4,-12.4).put('garden3',32.,18.6).put('garden3',-27.6,20.4).put('crystals',37,8.6).put('crystals',-2.4,-13.8).put('shrooms',-36.8,9.4).put('shrooms',21.4,-15.8).put('cocoon',14.6,21.6)
t.lamps((-9.7,-11.3,1),(9.2,-11.4,-1),(20.6,-1.,-1),(-20.,-.8,1),(-19.8,11.,1),(20.2,11.6,-1),(-2.4,21.6,1),(-7.2,13.4,-1),(7.2,13.4,1),(-30.4,6.6,1),(30.8,6.6,-1),(-18.6,-17.6,1)).gates((-37.6,4,-2.4),(0,25.2,2.4),(-18,-24.6,2.4))
t.trees((-28.6,-13.),(-34.4,-9.),(-3.,-21.4),(26.4,-15.),(33.6,-9.6),(37,15.4),(-37.2,15.6),(-14.8,-21.6)).cut((38.6,-6.6),(-11.6,-16.2)).mine((25.6,20.8))
t.at(plaza=(0,6.8),north=(-15.6,-16.4),south=(0,22),west=(-30,4.2),east=(31,4.2),nw=(-19,-4),ne=(20.6,-5),sw=(-20.6,18.6),se=(20.6,18.6),c1=(-26.2,.8),c2=(27.6,1.2),c3=(-17.6,16.8),c4=(16.6,16.6),c5=(-1.6,15.6),c6=(11.6,-10.4))
t.own(('yarnrack',-24.,1.6,1.1),('yarnrack',22.8,2.,1.1),('dyepots',-9.,20.,1.4),('dyepots',28.,8.6,1.4),('yarnrack',14.,18.6,1.1))
t.who(('weaver',-20.6,9.8,20,'polly'),('young',8.6,3.6,-40,'silas'),('weaver',-6.6,17,10,'thea'),('chandler',13.6,-8.6,-30,'moss'),('miner',26,5.4,-60,'orin'),('weaver',-24.6,4.6,40,'lace'),('singer',2.4,-9.6,0,'hem'))
# ================= Dimwick: crooked streets, a graveyard behind an iron fence
t=Town('dimwick',4,'Dimwick','warden_halls s 0;west_path w -4;keep n 17;east_trap e -5',(0,4,9.4),6.);m=t.m
t.block(0,0,86,55,10)
hs=[(-40,-4),(-24,-6.2),(-8,-5.2),(8,-4.6),(24,-5.6),(40,-5)]
t.street(2.1,*hs).street(1.8,(0,11),(1.4,17),(0,25)).street(1.8,(17,-5),(16.2,-14),(17,-24.6)).street(1.6,(1,19),(12,18.2),(24,19.6),(34,18.4)).street(1.5,(17.4,-5),(18.4,6),(16.6,18.4)).street(1.5,(-14,-5.8),(-15.4,6),(-13.6,12)).street(1.3,(-13.6,12),(-9,16),(0,17.4))
t.road((-60,-4),(-40,-4)).road((40,-5),(60,-5)).road((0,25),(0,46)).road((17,-24.6),(17,-44))
t.row(-12.4,('house',-36.4,None,.6),('housec',-30.8,None,-.1),('house',-24.8,'door_c',-1.),('houseb',-17.6,'door_a',-.8),('housec',1.4,None,.4),('shop',6.8,'door_b',.6),('house',12.0,None,.2),('housec',22.2,None,-.4),('house',27.6,None,-.8),('houseb',34.4,None,-.4)).work(-7.4,-13.4)
t.row(14.,('house',12.4,None,-.6),('housec',22.4,None,.4),('house',27.8,None,.8),('house',34.,None,.2))
t.put('wellb',0,4).shared(-7.6,1.2,-7.4,6.2,7.4,1.).put('barrel',9.6,.8).put('stall4',7.2,6.8).fire(-3.8,8.6).put('bench4',-2.8,-1.6).put('bench4',3.2,-1.4).put('bench4',4.8,9.9,180).put('candles',2.2,5.2).put('candles',-2.3,3.0)
for j,(x,z) in enumerate([(x,z) for z in(8.4,12.4,16.4) for x in(-35,-31.4,-27.8,-24.2)]):t.put('grave%d'%(j%3),x+(j*7%5-2)*.12,z)
t.fence(-37.6,-31.,5.4).fence(-28.,-21.4,5.4).fence(-37.6,-21.4,19.6).fencez(-38.6,6,19.2).fencez(-20.4,6,19.2).put('candles',-33.2,14.6).put('candles',-26,10.6).put('candles',-29.6,18.).put('snag',-36.8,18.)
t.put('garden4',26.8,1.).put('garden4',26.8,6.2).put('laundry4',34.6,3.).put('garden4',-8.4,22.4).put('woodpile',8.6,22.6).put('bench4',-22.8,1.4).put('crystalv',37.,9.).put('crystalv',-38,-15.6).put('candles',22.2,-1.6).put('candles',-32.4,-8.7).put('candles',14.2,-8.4)
t.lamps((-28.,-9.2,1),(-15.4,-8.2,0),(4.2,-7.8,1),(9.4,-7.6,-1),(19.4,-8.6,1),(31,-8.4,1),(-36.,-7.8,1),(-10.2,-1.6,1),(10.4,-1.,-1),(-2.9,14.6,1),(3.,21.6,-1),(20.8,8.,-1),(-12.9,8.6,1),(24.9,17.,1),(-29.6,4.2,1)).gates((-39.6,-4,-2.7),(39.6,-5,-2.7),(0,25.2,2.6),(17,-24.6,2.6))
t.trees((-34,-20),(-27.6,-20.8),(-20,-21.4),(-13,-20.4),(-5,-21),(2.4,-20.2),(9.4,-20.8),(24,-20.4),(31,-20.8),(38,-18.6),(-18.4,22.6),(-36.6,23.2),(20.8,24.),(32.6,24.2)).cut((39.4,-9.6),(-19.8,2.4)).mine((32.6,8.8))
t.at(plaza=(0,6.8),north=(16.6,-10),south=(0,22),west=(-31,-4.8),east=(32,-5),nw=(-25,-5.6),ne=(26,-5.4),sw=(-15,8),se=(17.6,10),m1=(-31,-.4),m2=(31,-1.6),m3=(-5.4,14.4),m4=(12.6,-8.6),m5=(-20,-8.6),m6=(14.8,4.4),wellb=(0,4))
t.own(('candleshelf',-10.6,-1.,1.),('candleshelf',11.4,-1.4,1.),('candleshelf',-22.,-2.6,1.),('candleshelf',29.,.6,1.))
t.who(('chandler',-13.6,-9.0,10,'wick'),('weaver',9.,3.8,-30,'ida'),('miner',-26.2,3.4,30,'grim'),('young',22.6,-8.8,-20,'pip'),('singer',4.2,13.,200,'lark'),('lookout',30,-2.2,-60,'sage'),('weaver',-16.6,-9.4,20,'hazel'))
# ================= Afterglow: white and gold, everything the same on both sides of one long axis
t=Town('afterglow',5,'Afterglow','east_trap w -5;library n 0',(0,4,9.92),9.);m=t.m
t.block(0,0,86,55,10);m.dens=.0;m.sand=True
t.street(2.4,(-39,-5),(37,-5)).street(2.3,(0,-24.4),(0,-3)).street(2.2,(0,12),(0,20)).street(1.7,(-32,17.8),(32,17.8)).street(1.6,(-17.4,-5),(-17.4,17.8)).street(1.6,(17.4,-5),(17.4,17.8))
t.road((-60,-5),(-39,-5)).road((0,-24.4),(0,-44))
t.row(Z0,('houseb',-6.6,'door_a'),('housec',-12.6),('house',-18.2,'door_c'),('houseb',-25.2),('house',-32.4),('shop',17.8,'door_b'),('house',23.6),('houseb',30.6)).work(9.2,-12.8)
t.row(S0-.6,('house',-22.6),('houseb',-29.4),('house',22.6),('houseb',29.4))
t.put('fountain',0,4,0,.8).shared(-7.4,.2,-8.,7.2,7.4,-.2).put('stall5',7.8,6.6).put('barrel',9.6,.0).fire(-3.8,9.6).put('bench5',4.2,10.6,180).put('bench5',-5,-1.7).put('bench5',5,-1.7)
t.put('poolrim',0,22.6,0,.72);m.alt=[(-1.5,22.5,1.5),(0,22.5,1.75),(1.5,22.5,1.5)];m.boxes+=[[0,22.5,3.2,2.0]]
for s in(-1,1):t.put('jars50',s*9.2,14.6).put('palm%d'%(s+1),s*5.2,23.6).put('rugroll',s*9.4,22.4).put('flowerpot',s*4.6,16.2,0,.9).put('flowerpot',s*3.6,-8.4,0,.9).put('jars51',s*24.4,1.6).put('rugroll',s*25.4,6.2).put('palm1',s*5.6,18.6,0,.9).put('bench5',s*13.6,15.2).put('flowerpot',s*13.4,21.6)
t.lamps((-3.4,-14.4,1),(3.3,-16.2,-1),(-9.8,-8.1,-1),(-15.6,-8.1,1),(-21.7,-8.1,1),(-29,-8.1,1),(14.9,-8.1,1),(20.8,-8.1,1),(27,-8.1,-1),(-14.8,3.,-1),(14.8,3.,1),(-19.8,10.,1),(19.8,10.,-1),(-6.4,15.8,1),(6.4,15.8,-1),(-25.8,15.8,1),(26.,15.8,-1),(-11.2,-1.8,1),(11.2,-1.8,-1)).gates((-38.4,-5,-3.),(0,-24.4,3.))
for i,(x,z) in enumerate(((-34,-20),(-27,-20.6),(-20,-20),(-12.6,-20.6),(-6,-20),(6,-20),(13,-20.6),(20,-20),(27,-20.6),(34,-20),(36.8,2.6),(-36.6,2.6),(30.2,3.6),(-30.2,3.6),(-36.4,20.4),(36.4,20.4),(-33,24.6),(-17,25),(18,24.6),(33,25),(-12.4,1.) if 0 else (39,16))):t.put(('palm0','cactus0','palm1','shrubd0','palm2','cactus1','shrubd1')[i%7],x,z,(i*77)%360,1.+.3*((i*5)%4)/4)
for i in range(46):   # the desert around the town: dunes, and now and then something that grows
    a=i*2*math.pi/46;x,z=(47+(i*7)%9)*math.cos(a),(31+(i*5)%7)*math.sin(a)
    if abs(z+5)<5 and x<0 or abs(x)<6 and z<0:continue
    t.put(('dune0','cactus1','dune1','palm0','dune0','shrubd1')[i%6],x,z,(i*41)%50-25 if i%2==0 else (i*77)%360,1.1+.5*((i*3)%5)/5)
t.cut((37.6,-9.4),(-36.8,10.6)).mine((36.6,9.8))
t.at(plaza=(0,7.2),north=(0,-13),south=(0,16.4),west=(-31,-4.8),east=(31,-4.8),nw=(-25,-4.8),ne=(25,-4.8),sw=(-24,17.6),se=(24,17.6),j1=(-26,-2.),j2=(27,-2.),j3=(-5.4,13.6),j4=(14.4,-1.8))
t.own(('jars50',-12.,-1.4,1.),('jars51',12.4,14.2,1.),('rugroll',30.6,6.8,1.2),('jars51',-29.4,8.,1.),('rugroll',-14.,8.,1.2))
t.who(('glassmaker',-2.6,-9.8,20,'phil'),('weaver',9.8,3.4,-30,'dawn'),('miner',-24.2,-7.8,30,'cole'),('young',17.6,8,-20,'ray'),('chandler',-12.,-8.6,10,'ember'),('lookout',30,-7.8,-30,'vesper'),('singer',4.6,14.8,200,'aria'))
# ================= Longshot: the last town, on the edge of the pit
t=Town('longshot',6,'Longshot','light_wall n -15;name_wall w -5;signal_fire e -5',(0,3.2,9.6),5.6);m=t.m
t.block(0,-1,86,53,9).block(0,18,34,20,8)
t.street(2.2,(-38,-5),(38,-5)).street(1.9,(0,11),(0,19)).street(1.8,(-15,-24.4),(-15,-5)).street(1.6,(-17,-5),(-17,8),(-13,11),(0,14)).street(1.6,(17,-5),(17,8),(13,11),(0,14)).disc(0,19.4,6.2)
t.road((-60,-5),(-38,-5)).road((38,-5),(60,-5)).road((-15,-24.4),(-15,-44))
t.row(Z0,('housec',-34.6),('houseb',-28),('house',-21,'door_c'),('houseb',-9,'door_a'),('housec',-3.1),('shop',14.6,'door_b'),('house',20.6),('housec',26.2),('house',32.)).work(5.8,-12.8)
t.row(15.,('house',-13.,None,1.4),('house',13.,None,1.4),('houseb',-24.6,None,-1.4),('housec',24.4,None,-1.4))
t.put('beacon',0,3.2,0,.8).shared(-7.4,.0,-7.8,6.4,7.4,.0).put('stall6',7.6,6.2).put('barrel',9.6,.2).fire(-3.6,8.4).put('bench6',4.4,9.8,180).put('bench6',-4.4,-1.8).put('bench6',4.4,-1.8)
t.put('garden6',-24.,1.4).put('garden6',-24.,6.2).put('garden6',24.,1.4).put('laundry6',24.,6.).put('laundry6',-30.8,8.6).put('woodpile',31.4,4.).put('starbit_0',36.6,9.4).put('starbit_1',-33.4,11.6).put('bench6',-5.4,22.6).put('bench6',5.4,22.6)
t.fence(-8.4,8.4,26.4).fence(-36,-20,19.4).fence(20,36,19.4)
t.lamps((-12.6,-7.9,1),(-.2,-7.9,-1),(11.9,-7.9,1),(23.4,-7.9,-1),(-31.4,-7.9,1),(-24.4,-7.9,1),(-10.6,-2.,1),(10.6,-2.,-1),(-7.8,19.4,1),(7.8,19.4,-1),(-19.4,3.,1),(19.4,3.,-1),(29.2,-7.9,1)).gates((-37.6,-5,-2.9),(37.6,-5,-2.9),(-15,-24.4,2.6))
t.trees((-36,-19.6),(-29,-20.6),(-21.6,-20),(-9,-20.4),(-2,-20.8),(5,-20.4),(12,-20.6),(19,-20),(26,-20.8),(33,-19.8),(38.4,-12),(-30.4,1.4),(31,10.2),(-37.,12.4)).cut((37.2,1.8),(-37.4,1.6)).mine((30.6,16.))
t.at(plaza=(0,6.4),north=(-15,-12),south=(0,16.6),west=(-31,-4.8),east=(31,-4.8),nw=(-22,-4.8),ne=(23,-4.8),sw=(-17,7),se=(17,7),col=(0,19.6),h1=(-13,18.6),h2=(13,18.6),h3=(-24.6,15.6))
t.own(('scope',-10.4,20.,1.),('scope',11.,20.4,1.),('charts',-12.2,-1.6,1.),('charts',20.4,-1.2,1.),('ropesl',-20.,10.,1.1),('ropesl',28.,1.,1.1))
t.who(('lookout',-6,4.,10,'seymour'),('miner',9.4,3.4,-30,'comet'),('weaver',-22.4,-8.6,30,'nova'),('young',17.4,-8.8,-20,'dot'),('chandler',-6.6,-8.6,10,'gale'),('singer',3.8,13.6,200,'luna'),('glassmaker',28.4,-8.6,-30,'rook'))
