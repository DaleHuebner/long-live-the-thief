from maps import *
from maps import build as _build
FILL={}   # extra work after a map is laid out
def cellroom(m,x,z,k,i,qid):   # one of the Regent's rooms: x, z the place in front of its door, k which one. Bars, a frame, and a door that swings
    c=(x,z-3.9);s=1.5;f=c[1]+2.62;m.prop(f'cellk{k}',*c,0,1.35);m.prop('framek',x-2.45,f,0,s);m.prop('barsw',x+1.5,f,0,s);m.leafs.append([f'cell{i}','doorbar',x-2.45,f+.05,0,s,qid,-105])
    m.boxes+=[[x-3.25,c[1],.35,2.9],[x+3.25,c[1],.35,2.9],[x,c[1]-2.75,3.5,.35],[x+1.55,f,1.6,.16],[x-3.0,f,.3,.3]];m.pads.append((x,z-3.6,5.2));m.fixed=getattr(m,'fixed',[])+[(x,z-3.6,3.8,4.2)];m.spots[f'kd{i}']=[x-1.3,f+1.0];m.spots[f'k{i}']=[x-.9,c[1]+.9]
    m.notree=getattr(m,'notree',[])+[(x,z-3,4.6,6.)];m.clear=getattr(m,'clear',[])+[(x+q,z+2,3.) for q in(-2,1,3)]
def bld(k):
    try:
        r=_build(MS[k]);return r
    except Exception:
        import traceback;return 'ERROR',k,traceback.format_exc()[-900:]
import towns   # the six towns
def people(m,L):   # who, x, z, facing, id
    for q in L:m.npcs.append(list(q))
def lair(m,x,z,back=26,l=13.,r=13.):   # a boss door: the ground ends at it, the road runs up to it
    i=m.area;m.prop(f'gate{i}',x,z);m.spots['door']=[x,z+2.3];m.walls+=[(x-l,x+r,z-back,z+.1)] if i!=3 else [(x-l,x-4.5,z-back,z+.1),(x+4.5,x+r,z-back,z+.1),(x-l,x+r,z-back,z-3.)];m.notree=getattr(m,'notree',[])+[(x,z-1.6,8.2,2.6)]
    m.clear=[(x+q,z+4,4.4) for q in(-4,0,4)]   # nothing stands in front of it
    LAIRS[m.id]=(x,z)
    for s in(-1,1):m.prop(f'torch{i}',x+s*6.9,z+3.4);m.lit(x+s*6.9,z+3.4,4,{1:'ff9a40',2:'ff9a40',3:'60c8ff',4:'b070ff',5:'ffe08a',6:'e0b0ff'}[i])
# ================= The Briarwood

m=Map('south_woods',1,'The South Woods',112,96);m.exit('starbrook n -6').node('start -6 -34 7;w1 -34 -14 8;w2 30 -10 8;w3 -4 26 9;mid 2 2 9');m.way('starbrook-start start-mid mid-w3');m.water=[([(-60,-40),(-48,-20),(-50,4),(-44,26),(-48,60)],3.)]
m=Map('broken_trees',1,'The Broken Trees',118,92);m.exit('starbrook e 6').node('start 44 6 7;boss -32 -12 14;t1 14 -14 7;t2 6 20 8');m.way('starbrook-start start-t1 t1-boss')
for x,z,y in((-14,-6,20),(-18,4,-30),(24,-.4,10),(8,-16,35),(-22,-24,-12),(-46,-8,60),(-40,1,-20)):m.prop('log',x,z,y)
for x,z in((-12,-12),(-24,2),(20,-9),(-45,-16),(2,-8)):m.prop('snag',x,z)
m=Map('brook_road',1,'The Brook Road',130,96);m.exit('starbrook w 4;thorn_garden e 14;north_road n 18').node('start -52 4 7;cross 10 4 10;b1 -18 -22 8;b2 -26 28 8;b3 38 -22 8;b4 34 30 8');m.way('starbrook-start start-cross cross-north_road cross-thorn_garden',3.2);m.wob=0;m.water=[([(-30,-60),(-34,-38),(-32,-14),(-36,4),(-40,24),(-36,60)],2.8)]
m.bridges=[(-35.6,4.0,0,9)];m.prop('bridge',-35.6,4.);m.prop('sign',13,0.6)
# the thorn garden: a hedge maze around the Thistle Queen
m=Map('thorn_garden',1,'The Thorn Garden',124,92);m.exit('brook_road w 12').node('start -50 12 8;gate_in -38 12 5');m.way('brook_road-start start-gate_in');m.noise=.6
def maze(m,cx,cz,nx,nz,seed,entry,boss=(2,2)):
    g=G(seed);S6=6.;X0=cx-(nx-1)*S6/2;Z0=cz-(nz-1)*S6/2;P=lambda i,j:(X0+i*S6,Z0+j*S6);bi=[(i,j) for i in range(nx//2-boss[0]//2-0,nx//2+boss[0]//2+1) for j in range(nz//2-boss[1]//2,nz//2+boss[1]//2+1)]
    vis=set(bi);st=[entry];vis.add(entry);op=[]
    while st:
        c_=st[-1];nb=[(c_[0]+a,c_[1]+b) for a,b in((1,0),(-1,0),(0,1),(0,-1)) if 0<=c_[0]+a<nx and 0<=c_[1]+b<nz and (c_[0]+a,c_[1]+b) not in vis]
        if not nb:st.pop();continue
        q=nb[g.randint(len(nb))];op.append((c_,q));vis.add(q);st.append(q)
    for i in range(nx):   # a few loops so there is more than one way
        for j in range(nz):
            for a,b in((1,0),(0,1)):
                q=(i+a,j+b)
                if q[0]<nx and q[1]<nz and (i,j) not in bi and q not in bi and g.rand()<.10:op.append(((i,j),q))
    doorc=(nx//2+boss[0]//2+1,nz//2);op.append((doorc,(nx//2+boss[0]//2,nz//2)))
    for i,j in vis:
        x,z=P(i,j);m.rects.append((x,z,4,4))
    for a,b in op:
        (x1,z1),(x2,z2)=P(*a),P(*b);m.rects.append(((x1+x2)/2,(z1+z2)/2,abs(x1-x2)+4,abs(z1-z2)+4))
    bx=[P(*q) for q in bi];x0,x1=min(p[0] for p in bx),max(p[0] for p in bx);z0,z1=min(p[1] for p in bx),max(p[1] for p in bx);m.rects.append(((x0+x1)/2,(z0+z1)/2,x1-x0+4,z1-z0+4))
    m.notree=[(cx,cz,(nx*S6)/2+1.5,(nz*S6)/2+1.5)];m.spots['boss']=[(x0+x1)/2,(z0+z1)/2];m.spots['maze_in']=list(P(*entry));m.arena=(x1-x0+4,z1-z0+4)
    inr=lambda x,z:any(abs(x-r[0])<r[2]/2-.01 and abs(z-r[1])<r[3]/2-.01 for r in m.rects)
    n=0;gx=np.arange(X0-3,X0+(nx-1)*S6+3.1,2);gz=np.arange(Z0-3,Z0+(nz-1)*S6+3.1,2)
    for z in gz:
        for x in gx:
            if not inr(x,z) and not (abs(x-(X0-3))<.1 and abs(z-P(*entry)[1])<2.1):m.props.append([f'hedge{g.randint(3)}',round(float(x),2),round(float(z),2),int(g.randint(4))*0,1.]);n+=1
    m.dead=[P(i,j) for i,j in vis if sum((i,j) in o for o in op)==1 and (i,j) not in bi and (i,j)!=entry]
    m.lanes=[[*P(0,j),*P(nx-1,j)] for j in range(nz)]
    return n
maze(m,8,0,12,9,5,(0,6),(4,2));m.nodes['maze_link']=(-31,12,3.2)
x,z=m.spots['maze_in'];m.ways.append(([(-38,12),(x-4,z),(x,z)],1.9));m.paths.append(m.ways[-1][0])
for i,q in enumerate(m.dead[:4]):m.spots[f'm{i+1}']=list(q)
m.groups=[[m.spots['m1'][0],m.spots['m1'][1],['thorn-slinger']],[m.spots['m2'][0],m.spots['m2'][1],['thorn-slinger','candle-wisp']],[-48,-14,['goldhorn-ram']],[-47,32,['briar-boar','candle-wisp']]];m.node('g8 -48 -14 8;g9 -47 32 8')
m=Map('north_road',1,'The North Road',116,104);m.exit('brook_road s -14;bellridge n 26').node('start -14 40 7;gate -20 -26 9;mid 4 6 8;up 26 -38 7;b1 -36 10 8;b2 34 -4 8');m.way('brook_road-start start-mid mid-up up-bellridge mid-gate',3.2)
lair(m,-20,-32);m.prop('arch',-14.1,46);m.prop('arch',-15.1,-13.2)
# ================= Greyfog Ridge
m=Map('camps',2,'Between Two Fires',128,92);m.exit('bellridge w 4;widow_village n -10;threadwell e 18').node('start -50 4 7;red -18 14 13;mid 8 -6 7;purple 34 -10 13;b1 -30 -26 8;b2 20 32 8');m.way('bellridge-start start-red red-mid mid-purple purple-threadwell mid-widow_village',3)
for x,z in((-25,8),(-20.6,4.6),(-10,10)):m.prop('tentc%d'%(x<-24 or x>-12),x,z,{-25:12,-20.6:0,-10:-14}[x],1.05)
for x,z in((30,-18),(39,-17),(44,-9)):m.prop('tentv%d'%(x>43),x,z,{30:10,39:-6,44:-24}[x],1.05)
m.prop('fire',-18.4,18.6);m.lit(-18.4,18.6,6,'ff9a40');m.prop('fire',35,-14.2);m.lit(35,-14.2,6,'ff9a40')
for x,z in((-22,18),(-13,18.6),(30,-5),(40,-4)):m.prop('crate',x,z,15)
m.spots.update(badge=[-10,13.4],drop=[40,-13],r1=[-26,14],r2=[-12,21],v1=[28,-10],v2=[40,-2]);m.groups=[[-30,-26,['bloodmane-wolf']],[20,32,['ridge-bear','crag-spitter']],[-44,30,['fog-caller','crag-spitter']]];m.node('g8 -44 30 7')
m=Map('wolf_slope',2,"The Wolf's Slope",112,100);m.exit('bellridge s -10;cliff_nest n 20').node('start -10 38 7;wolf -30 -12 10;mid 6 6 8;up 20 -34 7;b1 34 -8 8;b2 36 28 8');m.way('bellridge-start start-mid mid-up up-cliff_nest mid-wolf',3);m.prop('boulder2',-37,-20,0,1.8);m.prop('boulder2',-24,-21,20,1.8);m.prop('arch',8.9,-3.9)
m=Map('cliff_nest',2,"Cragjaw's Cliff",86,136);m.exit('wolf_slope s 0;shrine_snow e -46').node('start 0 56 8;c1 -14 38 7;c2 12 22 7;c3 -12 6 7;c4 10 -12 7;boss 0 -40 14');m.way('start-c1 c1-c2 c2-c3 c3-c4 c4-boss boss-shrine_snow',4.)
m.groups=[[-14,38,['crag-spitter']],[12,22,['crag-spitter','fog-caller']],[-12,6,['quillback']],[10,-12,['crag-spitter','ridge-bear']]]
for x,z in((6,-51),(-8,-50),(-13,-44)):m.prop('stonehb',x,z,int(x*3)) if x==-13 else 0
m.prop('nest',0,-49.8);m.pads.append((0,-48.5,7.));m.clear=[(q,-47.,3.) for q in(-4,0,4)];m.fixed=[(0,-49,5,4)]
for i,(x,z,y) in enumerate(((-1.35,-49.5,8),(.1,-49.9,-3),(1.5,-49.4,-9))):m.prop(f'holdst{i}',x,z,y)
m=Map('shrine_snow',2,'The Snow Above',134,90);m.exit('cliff_nest w -20;widow_village s 6').node('start -52 -20 7;sh1 -28 -18 8;sh2 4 -24 8;sh3 -10 16 8;gate 42 -10 11;mid 14 4 8');m.way('cliff_nest-start start-sh1 sh1-sh2 sh2-mid mid-widow_village mid-gate sh3-mid',3)
m.pads.append((-26,-22.6,3.4))
for i,(x,z) in enumerate(((-26,-23),(4,-27),(-10,13))):m.prop('shrineb',x,z);
lair(m,44,-17.2,20,8.6,20)
m=Map('widow_village',2,"The Mist Widow's Village",124,96);m.exit('shrine_snow n -4;camps s 12').node('start 12 38 7;boss 0 -4 15;l1 -36 10 8;l2 34 18 8;l3 30 -26 8;up -4 -36 7');m.way('camps-start start-boss boss-up up-shrine_snow l1-boss l2-boss l3-boss',3)
for x,z,n in((-15,-16,'house2'),(20,-27.5,'house2'),(-46,.5,'house2'),(41,8.5,'house2'),(-25.5,18,'shop2')):m.home(n,x,z)
for x,z in((-19,10.6),(18,12),(-41,16)):m.prop('tableset',x,z);m.pads.append((x,z,3.))
for n in('l1','l2','l3'):x,z,_=m.nodes[n];m.prop('lantern',x,z-2);m.spots[n]=[x,z-.6]
# ================= The Loomdeep
m=Map('rockfall',3,'The Rockfall',118,96);m.exit('threadwell e 0;crown_cell s -20').node('start 46 0 7;golem 4 0 9;p1 -34 -24 8;p2 30 -28 8;p3 28 28 8;wall -24 12 9;low -22 34 7');m.way('threadwell-start start-golem golem-wall wall-low low-crown_cell',3.2)
m.walls+=[(-44,-27.2,17.6,21.6),(-21.,-13,17.6,21.6)];m.spots['rockw']=[-24.1,19.6];m.fixed=[(-24.1,19.6,4,5)];m.notree=[(-24.1,19.6,6,7)];m.clear=[(-24.1,16.6,3.4),(-24.1,23,3.4)]
for x,z in((-29,4),(-15,10)):m.prop('boulder3',x,z,int(x*7),1.6)
m=Map('crown_cell',3,'The Crown Cells',112,88);m.exit('rockfall n -18;great_loom e 14').node('cell -40 18.6 3.2;out -39 25.4 4.6;hall -20 14 8;gear 12 -18 8;corvin 24 18 9;up -18 -30 7;mid -8 -8 7');m.loose=('cell',);m.way('rockfall-up up-mid mid-gear gear-corvin corvin-great_loom mid-hall hall-out',3)
# the prison: one cell with real walls, bars and a door, and a paved hall in front of it
m.pk=4;m.rects+=[(-40,18.6,8.6,6.6),(-37.5,25.,17,6.4)];m.floors+=[(-40,18.6,9.,7.6),(-37.5,25.,17,6.6)];m.streets=[([(-30,25),(-24,20.5),(-20,14)],2.)]
m.prop('cellwallw',-40,15.3);m.prop('sidewall',-44.3,18.2);m.prop('sidewall',-35.7,18.2);m.prop('barsw',-42.95,21.3);m.prop('barsw',-40.95,21.3);m.prop('frame',-39.52,21.3);m.prop('barsw',-36.75,21.3);m.leafs.append(['cell','doorbar',-39.52,21.34,0,1.,'l4',-105])
m.prop('cot',-43.2,17.5);m.prop('bucketp',-36.4,16.5);m.prop('tablep',-38.2,16.3);m.prop('torch3',-33.4,22.4);m.lit(-33.4,22.4,4.4,'ffb060');m.prop('torch3',-45.0,22.7);m.lit(-45.0,22.7,4.4,'ffb060');m.lit(-40,18.6,5,'9fb4e8');m.boxes+=[[-39.9,15.,4.6,.5]]
m.spots.update(cell=[-40.4,19.],bed=[-42.3,18.2],wall=[-40.3,16.5],cdoor=[-38.7,20.4]);m.fixed=[(-40,20,6.4,6.2)];m.notree=[(-39,20,9,9)];m.clear=[(-39+q,29.5,2.6) for q in(-6,-3,0,3,6)]
m.prop('chestp',14,-20.6);m.spots['chestp']=[14,-19.2];m.prop('crate',17,-21,10);m.prop('barrel',9.8,-20.8);m.prop('tentk',31.4,13.4,-10,1.2);m.prop('tabletea',26.6,15.6);m.fixed.append((29,13,8,7));m.pads.append((29.5,13.4,8.4));m.notree=getattr(m,'notree',[])+[(29,14,8,8)]
m.groups=[[-18,-30,['cave-wyvern']],[36,-24,['twinfang-serpent','silkweaver']],[-40,-14,['tungsten-golem','silkweaver']],[4,34,['silkweaver','cave-wyvern']]];m.node('g7 36 -24 8;g8 -40 -14 8;g9 4 34 7')
m=Map('deep_shaft',3,'The Deep Shaft',90,130);m.exit('threadwell n 0;great_loom s 4').node('top 0 -54 7;r1 -16 -36 6;r2 10 -20 6;r3 -12 -4 6;r4 14 12 6;r5 -10 28 6;bottom 4 48 9');m.way('threadwell-top top-r1 r1-r2 r2-r3 r3-r4 r4-r5 r5-bottom bottom-great_loom',2.9);m.wob=0
m.groups=[[-12,-4,['silkweaver']],[14,12,['silkweaver','cave-wyvern']],[-10,28,['twinfang-serpent']]]
# two holes where the ropes go down, and the places where they come out below
m.pads+=[(6.4,-51.5,6.6),(-20.6,-3.6,6.4),(9.8,49.,5.6)];m.prop('shafthole',6.6,-52.4);m.prop('shafthole',-21.,-4.6);m.prop('shaftland',-13.4,-6.6);m.prop('shaftland',10.4,47.6)
m.spots.update(hole1=[6.6,-50.2],hole2=[-21.,-2.4],land1=[-13.4,-4.8],land2=[10.4,49.4]);m.fixed=[(6.6,-52.4,4.4,3.6),(-21,-4.6,4.4,3.6),(-13.4,-6.4,3,2.4),(10.4,47.8,3,2.4)];m.notree=[(6.6,-50,5,6),(-21,-2,5,6),(-13.4,-4,3.4,5),(10.4,50,3.4,5)];m.clear=[(6.6,-50,2.4),(-21,-2.4,2.4),(-13.4,-4.6,2.2),(10.4,49.4,2.2)]
for x,z in((6.6,-52.4),(-21,-4.6)):
    for s in(-1,1):m.lit(x+s*3.4,z+1.2,2.2,'60c8ff')
m=Map('great_loom',3,'The Great Loom',124,96);m.exit('crown_cell w 6;deep_shaft n 0;warden_halls e -8').node('start -50 6 7;boss 0 2 15;pic1 -30 -26 8;pic2 30 -28 8;pic3 -24 32 8;out 48 -8 7;turn 19 -27 6;g1 -29 4.3 8.3;g2 19.5 -11 7;g3 -8.3 36.8 8.1;g4 30.2 2.5 8.3;g5 -41.7 -8 7.5');m.way('crown_cell-start start-boss boss-out out-warden_halls deep_shaft-turn turn-g2 g2-boss',3.2)
LX=-3.5;m.rects.append((LX-1.,-8.9,28,9));m.walls.append((LX-17,LX+13,-23,-13.2));m.prop('greatloom',LX,-13.);m.prop('loombench',LX,-10.6);m.prop('spoolrow',LX+8.8,-12.2);m.lit(LX,-11.4,7,'60c8ff');m.lit(LX+1.,-11,4,'ffe08a');m.clear=[(LX+q,-9.6,4.6) for q in(-13,-8,-3,2,7,11)]+[(LX+q,-13.,3.) for q in(-13,-10,8,11)]
m=Map('warden_halls',3,"The Warden's Halls",134,100,border='wall');m.exit('great_loom w 0;dimwick n 20').node('start -54 0 7;h1 -34 0 9;h2 -8 0 9;h3 18 0 9;room 44 4 14;boss 50 -21 7;beds -8 -26 9;g9 20 -30 8;gate 50 -28 10');m.way('great_loom-start start-h1 h1-h2 h2-h3 h3-room room-boss boss-gate h2-beds dimwick-g9 g9-h3',3.)
m.rects.append((-8,-31.4,17,9))
for i in range(4):
    for j in range(2):m.prop('bed3',-14+i*4,-33.6+j*4.4);m.prop('letter',-14+i*4+.1,-34.35+j*4.4,8*(i-1.5))
m.fixed=[(-8,-31,9,5)];m.pk=4;m.floors+=[(-8,-31.4,17,9)];m.streets=[([(-8,-27),(-8,0)],2.),([(-34,0),(-8,0),(18,0),(44,4)],2.4),([(44,4),(50,-21),(50,-34)],2.4)];m.discs=[(-34,0,5.),(-8,0,5.),(18,0,5.),(44,4,9.)]
lair(m,50,-34.4)
m.groups=[[-8,24,['tungsten-golem','silkweaver']],[22,30,['boulderback']],[20,-30,['cave-wyvern','cave-wyvern']]];m.node('g7 -8 24 8;g8 22 30 8')
# ================= The Ghostwood
m=Map('west_path',4,'The Path of Memories',134,100);m.exit('dimwick e 6;witch_circle n -34').node('a1 52 6 7;a2 30 -10 6;a3 10 14 6;a4 -14 0 6;a5 -36 20 7;a6 -34 -24 7');m.way('dimwick-a1 a1-a2 a2-a3 a3-a4 a4-a5 a5-a6 a6-witch_circle',3)
m=Map('witch_circle',4,"The Witch's Circle",118,98);m.exit('west_path s -26;keep e -6').node('start -26 36 7;circle 0 -6 11;c1 -40 -18 8;c2 32 30 8;c3 36 -32 8');m.way('west_path-start start-circle circle-keep',3);m.home('house4',-11.5,-19.5);
for i in range(9):a=i*2*math.pi/9;m.prop('candles',8.4*math.cos(a),-6+7.4*math.sin(a))
m=Map('keep',4,"The Regent's Keep",130,104);m.exit('dimwick s 0;witch_circle w -4;black_pond e -10').node('start 0 40 8;boss 0 12 15;hall 0 -20 14;k1 -30 -22 7;k2 -42 -4 7;k3 32 -22 7;k4 40 8 7');m.way('dimwick-start start-boss boss-hall witch_circle-k2 k2-k1 k1-hall black_pond-k3 k3-hall g9-k4',3.4)
m.prop('keepwd',0,-34.4);m.prop('keepwl',-8.7,-34.4);m.prop('keepwr',8.7,-34.4);m.prop('tower4',-14.1,-34.2);m.prop('tower4',14.1,-34.2);m.walls+=[(-16,16,-60,-33.6)];m.notree=[(0,-33,17.5,5)]
for i,n in enumerate(('k1','k2','k3','k4')):x,z,_=m.nodes[n];cellroom(m,x,z,i,i+1,'g4')
for k_,n,dx,dz,*r in(('k1','armchair',1.6,-2.),('k1','nightst',2.7,-2.2),('k2','cot',2.6,-1.9),('k3','checkers',1.5,-1.4),('k3','stool',.4,-1.5),('k3','stool',2.6,-1.5),('k4','cot',2.6,-1.9)):m.prop(n,m.spots[k_][0]+dx,m.spots[k_][1]+dz,*r)
m.prop('letter',m.spots['k4'][0]+2.6,m.spots['k4'][1]-2.6)
m.pk=4;m.square=(0,-21.5,14.5,12.);m.streets=[([(0,30),(0,12)],2.6),([(0,12),(0,-14)],4.),([(-30,-21),(-12,-20)],2.),([(32,-21),(12,-20)],2.)];m.discs=[(0,12,11.)]+[(m.nodes[k][0],m.nodes[k][1]-.4,3.6) for k in('k1','k2','k3','k4')]
m.spots.update(door_keep=[0,-32.3],hall=[0,-20])
for x,z in((-11,3),(11,3),(-12,20),(12,20),(-3.4,-32.2),(3.4,-32.2),(-13,-12),(13,-12)):m.prop('torch4',x,z);m.lit(x,z,4,'b070ff')
m.groups=[[-42,-6,['voidsteel-knight','voidsteel-knight']],[40,8,['voidsteel-knight']],[-34,34,['shadow-stalker','ghostwood-witch']],[34,36,['soul-leech']]];m.node('g8 -34 34 8;g9 34 36 8')
m=Map('black_pond',4,'The Black Pond',132,94);m.exit('keep w 4;east_trap s 20').node('start -52 4 7;pg1 -26 -22 7;pg2 0 -32 7;pg3 -20 26 7;pg4 12 30 7;pg5 -34 6 6;shore 24 4 9;gate 46 -20 11');m.way('keep-start start-pg5 pg5-pg1 pg1-pg2 pg2-gate pg5-pg3 pg3-pg4 pg4-shore shore-east_trap shore+gate',3);m.holes=[(-4,-3,17)];m.alt=[(-4,-3,16.4)]
lair(m,46,-27.4)
m=Map('east_trap',4,'The Footprint Glade',122,92);m.exit('dimwick w 6;black_pond n 10;afterglow e 10').node('start -48 6 7;trap -20 -14 8;boss 14 4 15;out 48 10 7;b1 -20 28 8;b2 40 -24 8');m.way('dimwick-start start-boss boss-out out-afterglow boss-black_pond start-trap',3)
# ================= The Sunhold
m=Map('library',5,"The Queen's Library",128,102);m.exit('afterglow s -8;drake_yard e 6;towers n 26').node('start -8 40 8;plaza 0 14 13;lib -4 -24 15;b1 -40 10 8;b2 38 -14 8;b3 40 32 8;up 26 -38 6');m.way('afterglow-start start-plaza plaza-lib plaza-drake_yard b2-up up-towers',3.4);m.prop('fountain',0,14);m.fill.append((0,14,4.4))
m.prop('libfront',-4,-32.6);m.walls+=[(-12.4,4.4,-60,-31.2)];m.notree=[(-4,-30,12,8)];m.clear=[(-4+q,-27,4.) for q in(-6,0,6)];m.spots['door_lib']=[-4,-29.2]
m.square=(0,14,8.4);m.rings=5.6;m.streets=[([(-8,40),(0,14)],2.4),([(0,14),(-4,-22)],2.6),([(-11,-26),(3,-26)],3.4)]
for x,z in((-9.5,-22),(1.5,-22),(-8,8),(8,8)):m.prop('brazier',x,z);m.lit(x,z,4,'ffd070')
m.groups=[[-40,10,['aether-sentinel','ember-oracle']],[38,-14,['dawn-phoenix']],[40,32,['sunscale-drake','aether-sentinel']]]
m=Map('drake_yard',5,'The Drake Yard',132,92);m.exit('library w -4;garden n 34').node('start -48 -4 8;dk1 -22 -4 11;dk2 2 2 11;dk3 24 -4 11;goal 48 0 8;up 34 -34 6;b1 -30 30 8;b2 26 32 8');m.way('library-start start-dk1 dk1-dk2 dk2-dk3 dk3-goal goal-up up-garden',4)
for x,z in((-34,-8),(-10,3.6),(-9,-9),(13,-4),(13,8),(36,-5)):m.prop('pillar5',x,z)
m.prop('jartable',-44,-7.4);m.prop('jartable',48,-3.6);m.spots.update(t_a=[-44,-6.1],t_b=[48,-2.3])
m.groups=[[-30,30,['ember-oracle','aether-sentinel']],[26,32,['glowbark-titan']]]
m=Map('garden',5,'The Sleeping Garden',122,98);m.exit('drake_yard s 20;towers w -20;light_wall e -10').node('start 20 38 7;titan -4 -2 13;j1 -30 10 7;j2 22 -22 7;j3 -20 -28 7;j4 24 10 7;b1 -34 34 8');m.way('drake_yard-start start-titan titan-j3 j3-towers titan-j2 j2-light_wall titan-j1 titan-j4',3)
for x,z in((-18,10),(10,12),(-18,-14),(12,-15)):m.prop('flowerpot',x,z)
m=Map('towers',5,'The Bright Towers',134,102);m.exit('library s -20;garden e 14').node('start -20 40 7;healers 38 -20 9;m1 -44 24 7;m2 -46 0 7;m3 -30 -20 7;boss -2 -14 15;b1 20 28 8;b2 -4 18 7');m.way('library-start start-b2 b2-garden b2-healers start-m1 m1-m2 m2-m3 m3-boss',3.2);m.prop('tower5',38,-28.6);m.spots['door_tower']=[38,-24.6];m.streets=[([(38,-25),(38,-14)],2.)];m.discs=[(38,-20,5.5)];m.prop('bannersun',34.2,-24.4);m.prop('bannersun',41.8,-24.4);m.prop('brazier',35.4,-17);m.prop('brazier',40.6,-17);m.prop('tower5',-16,-31);m.prop('tower5',12,-31)
for n in('m1','m2','m3'):x,z,_=m.nodes[n];m.prop('mirror',x,z-2.4);m.spots[n]=[x,z-1.]
for x,z in((-11,-6),(4.8,-3.8),(-11,-22),(8,-22)):m.prop('pillar5',x,z)
m=Map('light_wall',5,'The Wall of Light',134,96);m.exit('garden w -6;longshot s 30').node('start -52 -6 7;t1 -28 -24 8;t2 -24 20 8;t3 6 30 8;boss 4 -8 15;gate 44 -8 11;low 32 34 7');m.way('garden-start start-boss boss-gate gate-low low-longshot t1-boss t2-boss t3-boss',3.2)
lair(m,44,-15.4,13)
for n,dx,dz in(('t1',0,-2.6),('t2',-4,-2.6),('t3',4.2,.4)):x,z,_=m.nodes[n];m.prop('spool',x+dx,z+dz,0,1.);m.spots[n]=[x+dx*.8,z+dz+1.6]
# ================= The Starfall
m=Map('name_wall',6,'The Wall of Names',134,92);m.exit('longshot e -4;broken_pit s -30').node('start 52 -4 7;n1 34 -22 7;n2 14 -26 7;n3 -8 -24 7;n4 -30 -22 7;n5 -46 -4 7;mid 0 4 8;low -30 32 7');m.way('longshot-start start-n1 n1-n2 n2-n3 n3-n4 n4-n5 n5-low low-broken_pit',3.2)
for n in('n1','n2','n3','n4','n5'):x,z,_=m.nodes[n];i=int(n[1])-1;m.prop(f'namewall{i}',x,z-4.6,0,1.05);m.spots[n]=[x,z-2.2];m.lit(x,z-3,4.6,'c8b8ff');m.clear=getattr(m,'clear',[])+[(x+q,z-1,3.4) for q in(-3,0,3)];m.notree=getattr(m,'notree',[])+[(x,z-3,5.4,4)]
for i,(x,z) in enumerate(((24,-29),(4,-30.6),(-19,-29),(-38,-13),(44,-17))):m.prop(f'gravest{i%4}',x,z,(i*23)%40-20,1.15)
m=Map('broken_pit',6,'The Broken Pit',96,134);m.exit('name_wall n -10;dark_island s 6').node('i0 -10 -54 8;i1 12 -30 7.5;i2 -12 -8 7.5;i3 14 16 7.5;i4 3 50 9.5');m.way('name_wall-i0 i4-dark_island',2.6,True,0.);m.islands=True;m.wob=0
m.groups=[[12,-30,['starmetal-colossus']],[-12,-8,['comet-archer','nebula-seer']],[14,16,['starmetal-colossus']]]
m=Map('dark_island',6,'The Dark Island',110,92);m.exit('broken_pit n -8;arena_island e 8').node('start -8 -34 7;boss 0 6 16;b1 -38 -14 8;b2 -36 26 8;b3 38 -20 8');m.way('broken_pit-start start-boss boss-arena_island',3.2)
m=Map('arena_island',6,'The Lonely Arena',122,96);m.exit('dark_island w 4;signal_fire n 24').node('start -46 4 7;boss 0 4 16;gate 40 10 11;up 24 -36 7;b1 -30 -26 8;b2 -10 38 8');m.way('dark_island-start start-boss boss-up up-signal_fire boss-gate',3.2);lair(m,41,2.,30,14,20);m.node('g1 -45.2 -21.7 7.7;g2 22.9 -21.2 7.8;g3 -10.4 -16.8 8.2;g4 34.6 34.8 7.1;g5 13 30 7.4')
for i in range(8):a=i*math.pi/4+.39;m.prop('pillar6',14*math.cos(a),4+12.6*math.sin(a),0,.8)
m=Map('signal_fire',6,'The Signal Fire',124,98);m.exit('longshot w -6;arena_island s 10').node('start -48 -6 7;mid -14 4 8;fire 30 -22 10;wyrm 34 24 12;b1 -14 -30 8;b2 -20 34 8;low 8 38 6');m.way('longshot-start start-mid mid-low low-arena_island mid-fire mid-wyrm',3.2);m.prop('beacon',30,-26);m.spots['fire']=[30,-23.6]
# ================= The six dungeons
def dng(i,name,rooms,links,start,border='wall',rects=()):
    m=Map(f'd{i}',i,name,128,112,'dungeon',border);m.dens=0;m.noise=1.1 if i in(1,2,3,6) else .0;m.node(rooms);
    m.exits.append({'to':['north_road','shrine_snow','warden_halls','black_pond','light_wall','arena_island'][i-1],'x':start[0],'z':start[1],'dx':0,'dz':start[2],'spawn':'door'});a=m.nodes['A'];m.ways.append(([(a[0],a[1]),(start[0],start[1])],2.4));m.paths.append(m.ways[-1][0]);m.way(links,3.5 if i in(1,2,3,6) else 2.4,True,.10 if i in(1,2,3,6) else 0)
    m.prop('fire',m.nodes['F'][0],m.nodes['F'][1]-1);m.spots['fire']=[m.nodes['F'][0],m.nodes['F'][1]+1.];m.lit(m.nodes['F'][0],m.nodes['F'][1]-1,7,'ff9a40');x,z,r=m.nodes['D'];m.spots['chest']=[x+r*.45,z-r*.2]
    for n in 'ABCDEZ':
        x,z,r=m.nodes[n]
        for s in(-1,1) if n!='Z' or i!=6 else ():m.prop(f'torch{i}',x+s*r*.74,z-r*.56);m.lit(x+s*r*.74,z-r*.56,4.4,{1:'ffa040',2:'ffc070',3:'60c8ff',4:'b070ff',5:'ffe08a',6:'e0b0ff'}[i])
    x,z,r=m.nodes['Z']
    if i<4:m.prop('seal',x,z-r*.25,0,1.);
    return m
m=dng(1,"The Stag's Hollow",'A 0 40 8;B -38 28 10;C -38 -4 11;D 36 34 9;E 12 4 10;F 40 -24 7.5;Z -4 -33 16','A-B A-D B-C C-E E-F F-Z',(0,52,1))
for x,z in((-15,-39),(-9.4,-43.6),(1.4,-43.6),(7,-39)):m.prop('arch',x,z,0,.8)
m.groups=[[0,38,['briar-boar','briar-boar']],[-38,28,['briar-boar']],[-38,-4,['thorn-slinger','thorn-slinger']],[36,32,['mossback-toad','goldhorn-ram']],[12,4,['thorn-slinger','briar-boar']]]
m=dng(2,"The King's Den",'A 42 40 8;B -2 34 10;C -32 2 11;D -46 36 8;E 10 -1 11;F 42 -24 7.5;Z -4 -36 16','A-B B-D B-C C-E E-F F-Z',(42,52,1))
m.groups=[[42,39,['bloodmane-wolf']],[-2,34,['crag-spitter','crag-spitter']],[-32,2,['fog-caller','fog-caller']],[-46,35,['quillback']],[10,-1,['ridge-bear','fog-caller']]]
for x,z in((-25,-4),(-35,-6),(-40.5,6)):m.prop('lanternl',x,z);m.lit(x,z,6,'ffd890')
for x,z in((-50,31),(-45,29.5),(-41,31.5)):m.prop('stonehb',x,z)
m=dng(3,"Skyrend's Roost",'A -44 -30 8;B -6 -34 11;C 34 -20 11;D 44 -44 7;E 0 2 10;F -40 26 7.5;Z 8 36 16','A-B B-C C-D C-E E-F F-Z',(-44,-52,-1))
m.groups=[[-44,-28,['cave-wyvern','cave-wyvern']],[-6,-34,['silkweaver','silkweaver']],[34,-20,['tungsten-golem','boulderback']],[44,-44,['twinfang-serpent']],[2,0,['silkweaver','tungsten-golem']]]
m=dng(4,"The Regent's Throne",'A 0 38 7;B -42 38 7;C 42 38 7;D -42 6 7;E 0 8 8;F 42 6 6;Z 0 -28 13','A-B A-C B-D D-E C-E E-F E-Z',(0,53,1))
m.rects=[(0,38,28,18),(-42,38,24,18),(42,38,24,18),(-42,6,22,16),(0,8,32,18),(42,6,18,14),(0,-28,46,30)];m.prop('thronewall',0,-42.7);m.prop('throne',0,-36.4);m.spots['chest']=[-50.4,2.];m.prop('shelf',-46,-.8);m.prop('shelf',-43.2,-.8);m.prop('tableset',-40,5);m.prop('candles',-37,1)
for x in(-19,19):
    for z in(-38,-28,-18):m.prop('pillar4',x,z)
m.groups=[[0,38,['voidsteel-knight','voidsteel-knight']],[-42,38,['blinkshade']],[42,38,['voidsteel-knight','voidsteel-knight']],[-42,8,['soul-leech']],[0,8,['shadow-stalker','ghostwood-witch']]]
m=dng(5,'The Last Vault','A -44 38 8;B -44 8 9;C -36 -24 11;D -36 -47 7.5;E 36 -24 11;F 44 8 7;Z 0 0 17;G 0 40 8','A-B B-C C-D C-E E-F F-Z Z-G',(-44,52,1));m.rects=[(-44,8,18,24)]
for x,z in((-49,2),(-39,7),(-49,13),(30,-28),(42,-22),(-9,-7),(9,-7),(-10,8),(10,8)):m.prop('pillar5',x,z)
for k_ in range(5):m.prop('jar',-40.8+k_*2.4,-52.4)
m.walls+=[(-12,12,44.6,60)];m.prop('stairs5',0,47.);m.spots['down']=[0,42.4];m.exits.append({'to':'longshot','x':0,'z':44.6,'dx':0,'dz':1,'flat':1});m.prop('brazier',-5,42.4);m.prop('brazier',5,42.4);m.lit(-5,42.4,4,'ffd070');m.lit(5,42.4,4,'ffd070')
m.groups=[[-44,37,['aether-sentinel','aether-sentinel']],[-44,8,['sunscale-drake']],[-36,-24,['ember-oracle','ember-oracle']],[36,-24,['ember-oracle','sunscale-drake']]]
m=dng(6,"The Star's Cage",'A 4 42 8;B -36 34 10;C -44 2 11;D 6 16 8;E -34 -30 11;F 2 -42 7;Z 38 -10 17','A-B A-D B-C C-E E-F F-Z',(4,53,1),'drop')
for x,z in((-42,30),(-30,30),(-40,40),(-31,39),(-41,-25),(-28,-35)):m.prop('post',x,z)
for k_ in range(5):m.prop('throne',1.6+k_*2.2,11.4+(.5 if k_ in(1,3) else .8 if k_==2 else 0)*-1,0,.6)   # five empty chairs in the side room
m.prop('heartfloor',38,-10,0,1.18)
for i,a in enumerate((150,182,250,275,302,328,0,30)):x,z=38+math.cos(math.radians(a))*13.6,-10+math.sin(math.radians(a))*13.6;m.prop(f'cagebar{i%4}',x,z,90-a,1.);m.lit(x,z,3.,'c8b0ff')
for x,z in((27.6,-3),(48.6,-3.4),(38,-22.4)):m.prop('sealbroke',x,z,int(x*9)%60,.9)
m.fixed=[(38,-10,18,18)]
m.groups=[[-36,34,['nebula-seer']],[-44,2,['starmetal-colossus','comet-archer']],[-34,-30,['starmetal-colossus','nebula-seer']]]
def crystal_rooms(k,mat,col):
    m=MS[k]
    for n in 'ABCDEFZ':
        x,z,r=m.nodes[n]
        for i,a in enumerate((205,238,302,335,20,160) if n!='Z' else (200,222,247,293,318,340,15,165)):
            a=math.radians(a+(ord(n)*7)%14-7);px,pz=x+math.cos(a)*r*.9,z+math.sin(a)*r*.9
            if any(q[0].startswith(('torch','arch','stone')) and math.hypot(q[1]-px,q[2]-pz)<2.2 for q in m.props):continue
            m.prop(mat,px,pz,(i*53)%60-30,.75+.5*((i*37+ord(n))%10)/10);m.lit(px,pz+.3,3.4,col)
crystal_rooms('d1','crystalg','70f0a0');crystal_rooms('d2','crystalw','e8f4ff')
# ================= rooms you can walk into
def room(id,a,name,to,door,w,h,L,lts=((0,-2),),who=()):
    m=Map(id,a,name,w,h,'inside','wall');m.noise=0;m.dens=0;m.rects=[(0,0,w-1,h-1),(0,h/2,2.4,2)];m.exits.append({'to':to,'x':0,'z':h/2+.6,'dx':0,'dz':1,'spawn':door})
    for q in L:m.prop(*q)
    for x,z in lts:m.lit(x,z,5,'ffd890')
    m.spots['in']=[0,h/2-1.6];people(m,who);return m
m=room('in_heal',1,"Remy's Healing House",'starbrook','door_heal',19,12,[('bed1',-7,-3),('bed1',-4.4,-3),('bed1',-1.8,-3),('bed1',4.4,-3),('bed1',7,-3),('bed2',-7,2.6),('bed2',-4.4,2.6),('hearth',1.4,-4.7),('bookcase0',-5.7,-4.72),('bookcase1',-3.1,-4.72),('bookcase1',3.15,-4.72),('bookcase0',5.7,-4.72),('chair',5,3.5,180),('table',4,2.2),('pots',-8.4,.4),('barrel',8.3,.6),('candlesy',1.4,2.6)],((1.4,-3.4),(-5,0),(5,0)))
m.spots.update(b1=[-5.7,-2],b2=[-3.1,-2],b3=[5.7,-2],b4=[-5.7,3.4],win=[3,-2.6],lamp=[0,1])
m=room('in_home',1,'Your House','starbrook','door_home',25,12,[('bed1',-10.7,-3.2),('nightst',-9.45,-4.9),('wmirror',-8.2,-4.9),('closet',-6.62,-4.7),('bookcase0',-2.22,-4.72),('hearth',0,-4.7),('work',5.9,-4.35),
 ('rugr',0,-1.1),('armchair',-1.75,-1.5,52),('armchairb',1.75,-1.5,-52),('rugl',5.6,1.9,0,1.15),('tableset',5.6,1.9),('easel',10.6,3.4,-14),('pots',11.5,.9),('flowerpot',-3.2,4.7,0,.8),('flowerpot',3.2,4.7,0,.8),('barrel',11.5,-1.6),('crate',11.4,-.6,8)],((0,-3.2),(-8,0),(8,0)))
m.spots.update(mirror=[-8.2,-3.8],bed=[-9.3,-2.6],work=[5.9,-2.9],forge=[8.6,-2.9],ench=[10.9,-2.7],t1=[-4,3],t2=[0,3.4],t3=[2.6,3],garden=[7.2,3.3],trophy=[9.4,3.6],window=[-4.5,-3.9],lampn=[-1.8,-3.3])
m=room('in_shop1',1,"Odo's Shop",'starbrook','door_shop',13,10,[('stall1',-2.6,-1.6),('shelf',3.4,-3.8),('barrel',5,-1),('crate',4.8,1.4,10),('pots',-5,2),('candlesy',-5.2,-3.6)],((-2,-1),),[('chandler',-2.6,-3.0,0,'odo2')])
for a,t in((2,'bellridge'),(3,'threadwell'),(4,'dimwick'),(5,'afterglow'),(6,'longshot')):
    nm={2:('The Long Hall','The Pick and Kettle',"Dell's Rest"),3:('The Weaving Hall','The Loose Thread','The Quiet Cocoon'),4:('The Candle Hall','The Last Wick','The Drowsy House'),5:('The Lamp Hall','The Bright Side','The House Outside'),6:('The Star Hall','The Long Look','The Edge House')}[a]
    room(f'in{a}_a',a,nm[0],t,'door_a',18,11,[('tableset',-4.6,-.6),('tableset',4.6,-.6),('hearth',0,-4.2),(f'bed{a}',-7.4,-2.6),(f'bed{a}',7.4,-2.6),('shelf',-3.6,-4.4),('barrel',7.8,3),('crate',-7.8,3,12)]+([('loom',4,-4)] if a==3 else []),((0,-3),(-5,0),(5,0)),[('weaver',-2,1,30,f'w{a}a')])
    room(f'in{a}_b',a,nm[1],t,'door_b',13,10,[(f'stall{a}',-2.6,-1.6),('shelf',3.4,-3.8),('barrel',5,-1),('crate',4.8,1.4,10),('pots',-5,2),('candles' if a==4 else 'candlesy',-5.2,-3.6)],((-2,-1),),[('chandler',-2.6,-3.0,0,f'w{a}b')])
    room(f'in{a}_c',a,nm[2],t,'door_c',13,10,[(f'bed{a}',-4.4,-2),(f'bed{a}',4.4,-2),('hearth',0,-3.8),('table',0,1.4),('closet',-1.0 if 0 else 2.9,-3.9),('pots',-5.2,2.4)],((0,-2.6),),[('singer',2.6,1.6,-40,f'w{a}c')])
# ================= new rooms of 2.3
def hall(id,a,name,to,door,w,h,rects,L,lts=(),who=(),z1=None):
    m=Map(id,a,name,w,h,'inside','wall');m.noise=0;m.dens=0;z1=h/2 if z1 is None else z1;m.rects=list(rects)+[(0,z1,2.6,2)];m.exits.append({'to':to,'x':0,'z':z1+.6,'dx':0,'dz':1,'spawn':door})
    for q in L:m.prop(*q)
    for x,z,*c in lts:m.lit(x,z,5,c[0] if c else 'ffd890')
    m.spots['in']=[0,z1-1.8];people(m,who);return m
m=hall('in_keep',4,'The Kitchen of the Keep','keep','door_keep',20,13,[(0,0,19,12)],[('hearthk',-4.6,-4.9),('shelfk',-.6,-5.5),('shelfk',2.4,-5.5),('shelfk',5.4,-5.5),('tablelong',2.2,-.4,0,1.15),('benchlong',2.2,-2.1,0,1.1),('benchlong',2.2,1.4,0,1.1),('stool',5.9,-.4),('barrel',-8.4,-4.6),('barrel',-7.6,-4.0),('crate',-8.3,-2.6,12),('pots',-8.4,1.),('cot',8.3,-3.8),('stool',6.6,-3.6),('candlesy',-8.2,4.2),('candlesy',8.2,3.8)],((-4.6,-3.4,'ff9a40'),(2.2,-.4),(7,3)))
m.pk=4;m.floors=[(0,0,24,17)];m.spots.update(pot=[-4.6,-3.2],table=[2.2,-.4],s1=[.6,-2.1],s2=[2.6,-2.1],s3=[4.2,1.4],you=[.8,1.4],empty=[5.9,-.4])
S_=['shelftall','shelftalll','sunwin','shelftallb','shelftall']
m=hall('in_library',5,"The Queen's Library",'library','door_lib',26,42,[(0,8.4,12.4,25.2),(0,-11.6,24,15.4)],[(n,-8.8+i*4.4,-18.4) for i,n in enumerate(S_)]+[('shelftall',-11.2,-14.6,90),('shelftallb',-11.2,-10.2,90),('shelftall',11.2,-14.6,-90),('shelftalll',11.2,-10.2,-90),('carpetl',0,-11,0,1.),('tablebig',0,-12.4),('globe',-6.6,-13.6),('deskl',-6.8,-8.4),('deskl',6.8,-8.4),('globe',6.6,-13.8,0,.8),('col5',-5.4,-4.6),('col5',5.4,-4.6),('col5',-5.6,2),('col5',5.6,2),('col5',-5.6,8.6),('col5',5.6,8.6),('col5',-5.6,15.2),('col5',5.6,15.2),('brazier',-4.6,18.6),('brazier',4.6,18.6)],((0,-12),(-7,-12),(7,-12),(0,4),(0,16),(-4.6,18.6),(4.6,18.6)))
m.floors=[(0,8.4,15,32),(0,-11.6,27,18)];m.spots.update(plaza=[0,18],rings=[0,14.6],page=[0,-10.6],libin=[0,-7.4],table=[0,-12.4]);m.lit(0,-12.4,7,'fff0b0')
m=Map('in_tower',5,"The Healers' Tower",36,34,'inside','drop');m.noise=0;m.dens=0;m.node('top 0 0 10.6');m.rects=[(0,11.4,3.4,4)];m.exits.append({'to':'towers','x':0,'z':12.6,'dx':0,'dz':1,'spawn':'door_tower'});m.spots.update({'in':[0,9.6],'cage':[0,-4.6],'bird':[-5,2.4]})
m.prop('sunfloor',0,0,0,1.06)
for i in range(13):
    a=math.radians(90+26+i*25.67);m.prop('railw',10.1*math.cos(a),10.1*math.sin(a),90-math.degrees(a),1.03)
m.prop('cagebig',0,-4.6);m.leafs.append(['cage','cagebdoor',-.86,-2.02,0,1.,'h5',-110]);m.boxes+=[[2.5*math.cos(b),-4.6+2.5*math.sin(b),.75,.75] for b in [math.radians(v) for v in(150,190,230,270,310,350,30)]]
for x,z in((-7.8,-3.6),(7.8,-3.6),(-7,5.4),(7,5.4)):m.prop('brazier',x,z);m.lit(x,z,4,'ffd070')
for x,z in((-5.2,-7.6),(5.2,-7.6)):m.prop('bannersun',x,z)
