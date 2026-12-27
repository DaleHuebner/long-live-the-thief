# puts every building, tree, rock and creature on the land, with light, fog, the great web and the wall of light
import numpy as np,json,sys
from PIL import Image,ImageDraw
from land_map_util import *
a=np.array(Image.open('out/base.png'));M=np.load('out/masks.npz');land,cave,pit,void,up,P1,P2,K1,S1,cl,wt,road,shaft,area=(M[k] for k in('land','cave','pit','void','up','P1','P2','K1','S1','cl','wt','road','shaft','area'))
FT=json.load(open('out/foot.json'));FT.update(json.load(open('out/foot_foes.json')));IM={}
def spr(n):
    if n not in IM:IM[n]=np.array(Image.open(f'out/{n}.png').convert('RGBA'))
    return IM[n]
items=[];lights=[];occ=np.zeros((H,W),bool)
def put(n,x,y,flip=False,sh=1.,r=None,light=None,z=0,alpha=1.,tint=None,clear=1.):   # x,y = where it touches the ground
    A=spr(n);fx,fy=FT[n]
    if flip:A=A[:,::-1];fx=A.shape[1]-fx
    items.append((y+z,A,int(round(x-fx)),int(round(y-fy)),x,y,sh,alpha,tint));w=A.shape[1]
    if clear:
        rx=max(9,w*.5*clear)+5;ry=max(7,rx*.62);y0,y1,x0,x1=int(max(0,y-ry*1.25)),int(min(H,y+ry*.9)),int(max(0,x-rx)),int(min(W,x+rx));yy,xx=np.mgrid[y0:y1,x0:x1];occ[y0:y1,x0:x1]|=((xx-x)/rx)**2+((yy-y+ry*.15)/ry)**2<1
    if light:
        for l in(light if isinstance(light,list) else [light]):lights.append((x+l[0],y+l[1],l[2],l[3],l[4] if len(l)>4 else .5))
WARM='#ffd070';HB=(0,-10,30,WARM,.42)
def group(L,light=HB):
    for n,x,y in L:put(n,x,y,light=light)
# 1 the Briarwood
put('bw_healing',292,1158,light=[(-18,-18,30,WARM),(30,-18,30,WARM),(4,-14,44,WARM,.4)]);put('bw_board',428,1222);put('bw_well',484,1152);put('foe_mossback-toad',516,1172,sh=.7)
def lair(k,boss,x,y,seal='lair_seal',light='#a050ff',lz=0):   # the walled ring, the seal, the boss and the locked gate
    occ[max(0,y-64):y+46,x-104:x+104]=True
    if seal:put(seal,x,y+4,sh=0,z=-20,light=(0,-2,46,light,.5))
    put(f'lair{k}_b',x,y,sh=0,z=-36);put('boss_'+boss,x+lz,y+2,z=4,sh=.6);put(f'lair{k}_f',x,y,sh=0,z=48,light=[(-27,20,18,'#b060ff',.5),(27,20,18,'#b060ff',.5)])
group([('bw_house',232,1166),('bw_house2',330,1252),('bw_house3',452,1132),('bw_house',528,1228),('bw_house2',462,1262),('bw_house3',262,1232),('bw_house',398,1292),('bw_house2',556,1140)])
for x,y in((345,1206),(410,1180),(436,1172)):put('lamp_on',x,y,light=(0,-24,24,WARM,.55))
put('bw_bridge',376,1204,sh=0,z=2)
for i,(x,y) in enumerate(((598,1330),(660,1376),(704,1322))):put('foe_candle-wisp',x,y,flip=i==1,light=(0,-22,34,'#ffe890',.65),clear=1.6)
put('bw_den',158,985);put('boss_old-briarback',222,1030);put('bw_logs',238,1072);put('bw_logs',176,1062,flip=True);put('stump1_1',262,1034);put('stump1_1',134,1040);put('stump1_1',216,962)
put('foe_briar-boar',560,1290,flip=True);put('foe_briar-boar',588,1262);put('foe_goldhorn-ram',500,1100)
put('bw_maze',702,1165,clear=1.12);put('boss_thistle-queen',722,1146,sh=0,z=30,clear=0)
lair(1,'hollow-stag',498,872)
# 2 Greyfog Ridge
put('rg_bell',318,626,light=(0,-60,34,WARM,.5));group([('rg_house',362,596),('rg_house2',402,664),('rg_house',256,628),('rg_house2',378,556),('rg_house',430,600),('rg_house2',286,668),('rg_house',222,590)]);put('rg_mine',262,522,light=(14,-10,22,WARM))
for x,y in((598,592),(560,612),(622,628)):put('rg_tentC',x,y)
put('rg_fire',588,626,light=(0,-8,36,'#ffa040',.6))
for x,y in((728,552),(768,546),(738,612)):put('rg_tentV',x,y)
put('rg_fire',752,584,light=(0,-8,36,'#c070ff',.5))
put('ld_arch',150,428,flip=True);put('foe_bloodmane-wolf',196,452)
put('rg_spire_L',300,346);put('boss_cragjaw',356,372)
for x,y in((500,470),(560,452),(588,492),(518,508)):put('rg_ruin',x,y)
for x,y in((455,452),(492,402),(640,478)):put('rg_lantern',x,y,light=(0,-22,36,WARM,.6))
put('boss_mist-widow',546,492,light=(0,-28,36,'#dff0ff',.35))
put('rg_gate_L',650,276,light=[(-22,-16,26,WARM),(30,-26,26,WARM)]);lair(2,'gravelmane',648,330)
for n,x,y in(('rg_peak2_L',190,240),('rg_peak1_L',330,210),('rg_peak4_L',455,190),('rg_peak2_L',560,188),('rg_peak3_L',735,206),('rg_peak1_L',842,300),('rg_peak4_L',108,320),('rg_peak3_L',430,268),('rg_peak4',880,392),('rg_peak1',868,520),('rg_peak3',892,460)):put(n,x,y,clear=.85)
for x,y in((436,392),(700,430),(224,512),(700,650),(486,566)):put('rg_shrine',x,y,light=(0,-14,18,'#8fe8ff',.4))
put('foe_fog-caller',420,716,light=(0,-20,30,'#dff0ff',.3));put('foe_fog-caller',246,716,flip=True,light=(0,-20,30,'#dff0ff',.3))
# 3 the Loomdeep
put('ld_arch',838,735,light=[(-20,-14,24,'#8fe8ff'),(16,-22,24,'#8fe8ff')])
for n,x,y,l in(('ld_lan3',1112,1036,'#8fe8ff'),('ld_lan3',1268,1036,'#8fe8ff'),('ld_lan1',1150,1062,'#8fe8ff'),('ld_lan1',1232,1064,'#8fe8ff'),('ld_lan3',1192,1024,'#8fe8ff')):put(n,x,y,sh=0,light=(0,-8,34,l,.5),clear=0)
put('ld_lan2',1191,1088,sh=0,light=(0,-14,48,WARM,.55),clear=0)
put('ld_golem',1032,1108);put('foe_boulderback',1064,1140);put('ld_rock3',1020,1160);put('ld_rock1',1078,1100);put('ld_rock2',992,1096)
put('ld_cell',934,1242,light=(-22,-14,24,WARM));put('foe_silkweaver',1098,1160)
put('ld_loom_L',1110,1352);put('boss_loom-mother',1172,1372,light=(0,-26,44,'#8fe8ff',.3))
put('ld_doors_L',1392,1262);put('boss_tungsten-warden',1300,1268);put('ld_beds',1420,1304)
lair(3,'skyrend',1400,1050);put('foe_cave-wyvern',1290,1010)
for n,x,y in(('ld_spike3',920,1010),('ld_spike1',905,1110),('ld_spike2',1260,1230),('ld_spike3',1478,1180),('ld_spike1',1290,1390),('ld_spike2',1010,1370),('ld_spike1',1130,1000),('ld_spike3',1462,970),('ld_spike2',1060,960),('ld_spike3',960,1330),('ld_spike1',1200,1420),('ld_spike2',1400,1390)):put(n,x,y)
for i,(x,y) in enumerate(((1040,1210),(1290,1000),(1330,1160),(1470,1100),(1220,1210),(900,1180),(1070,1400),(1350,1400),(1250,1300),(1140,1230))):put('ld_cryst' if i%2 else 'ld_shroom',x,y,light=(0,-8,24,'#60d0ff',.45))
# 4 the Ghostwood
group([('gw_house',1262,664),('gw_house2',1330,664),('gw_house3',1212,730),('gw_house',1396,700),('gw_house2',1260,740),('gw_house3',1354,738),('gw_house2',1206,650),('gw_house',1404,650)])
for x,y in((1278,700),(1312,690),(1238,672)):put('lamp_on',x,y,light=(0,-24,24,WARM,.55))
put('foe_blinkshade',1346,626)
for i,(x,y) in enumerate(((1112,652),(1070,628),(1034,566),(1032,496))):put('gw_ghost',x,y,light=(0,-12,40 if i==2 else 26,'#c8e8ff',.5),alpha=.85)
put('gw_hut',990,344,light=(2,-20,30,WARM));put('gw_circle',1036,398,light=(0,-6,50,'#d080ff',.45));put('foe_ghostwood-witch',1006,384,flip=True)
put('gw_keep_L',1235,372,clear=.95,light=[(-48,-12,34,WARM),(48,-12,34,WARM),(0,-90,50,'#b070ff',.25)]);lair(4,'void-regent',1475,206,None);put('boss_captain-nullblade',1236,452);put('foe_voidsteel-knight',1160,410);put('foe_voidsteel-knight',1312,410,flip=True)
put('gw_trap',1478,566,light=(0,-2,26,'#b060ff',.5));put('boss_pale-hunter',1520,552)
put('foe_soul-leech',1412,366);put('foe_soul-leech',1478,344,flip=True)
for x,y in((1436,346),(1458,362),(1426,384),(1500,372),(1470,322),(1402,340)):put('gw_page',x,y,sh=.3,clear=.3)
g=np.random.default_rng(12)
for x,y in((1120,440),(1140,470),(1100,480),(1340,460),(1368,476),(1346,500),(1186,560),(1150,590),(1420,470),(1080,300),(1060,340),(1390,250),(1420,230)):put('gw_grave' if g.random()<.55 else 'gw_grave2',x,y)
# 5 the Sunhold
group([('ag_house',1632,690),('ag_house2',1690,706),('ag_house',1722,676),('ag_house2',1636,740),('ag_house',1694,752),('ag_house2',1602,656)],light=(0,-8,26,WARM,.35))
for i,(x,y) in enumerate(((1664,676),(1664,722),(1748,644),(1612,712),(1728,726))):put('lamp_on' if i<2 else 'lamp_off',x,y,light=(0,-24,28,WARM,.6) if i<2 else None)
put('foe_aether-sentinel',1756,716);put('ag_jars',1782,724,light=(0,-6,26,'#8fe8ff',.5))
put('sh_gate',1772,590,clear=.8);put('sh_library',1782,418);put('sh_sunspear_L',1812,256);put('boss_sunspear',1852,262);put('sh_yard',1886,558);put('foe_sunscale-drake',1880,540,z=20,sh=.6,clear=0)
put('sh_palace_L',1990,352,clear=.95);put('sh_fount',1990,424,light=(0,-10,30,'#8fe8ff',.3));lair(5,'solmarch',2240,700,None);put('sh_tower_L',2222,292);put('foe_dawn-phoenix',2170,232,sh=0,light=(0,-40,50,'#ffb040',.45),clear=.7)
put('foe_glowbark-titan',2168,520,light=(0,-60,60,'#ffe070',.35),clear=1.1);put('sh_loom',2266,428,light=(0,-10,44,'#ffa040',.45));put('boss_emberweaver',2234,458);put('sh_stair',2050,612)
for n,x,y in(('sh_house',1870,330),('sh_house2',1906,300),('sh_house3',1888,372),('sh_house2',1850,376),('sh_house',2090,360),('sh_house2',2122,330),('sh_house3',2098,300),('sh_house',2070,480),('sh_house2',2102,496),('sh_house3',1960,500),('sh_house',1986,536),('sh_house2',1948,556),('sh_house',2084,546),('sh_house3',2140,300),('sh_house',1920,212),('sh_house2',2060,210),('sh_house3',2020,560),('sh_house2',2224,372),('sh_house',1762,470),('sh_house3',1740,440),('sh_house2',2236,540),('sh_house',2130,586)):put(n,x,y)
for x,y in((1920,424),(1932,396),(2050,396),(2062,424),(2036,452),(1944,452),(2150,440),(2196,486),(2120,520),(1822,440),(2212,518),(2130,480),(2205,455),(2140,540)):put('sh_pot',x,y)
# 6 the Starfall
put('foe_starmetal-colossus',1944,800,clear=.8)
group([('sf_house',2000,748),('sf_house2',2076,744),('sf_house2',1990,790),('sf_house',2046,808),('sf_house2',2128,712)],light=(0,-8,28,'#ffe08a',.45));put('sf_winch',2070,832)
put('sf_isle4_L',1945,1318,sh=0,z=-40,clear=0);put('sf_isle4_L',1802,1196,sh=0,z=-40,clear=0);put('sf_isle4_L',2090,1196,flip=True,sh=0,z=-40,clear=0)
for n,x,y,f in(('sf_isle2_L',1786,1090,0),('sf_isle1_L',1850,1072,1),('sf_isle1',1748,1140,0),('sf_isle1',1880,1130,0),('sf_isle3',1935,1080,1),('sf_isle2',2010,1100,0),('sf_isle3',1874,1258,1),('sf_isle1',2030,1262,0),('sf_isle3',2140,1262,1),('sf_isle2',1836,1296,1),('sf_isle3',2062,1322,0)):put(n,x,y,flip=bool(f),sh=0,z=-30,clear=0)
put('boss_star-eater',1802,1180,light=(0,-26,46,'#a050ff',.35),sh=.6,clear=0);put('sf_arena',2090,1180,clear=0,sh=0);put('boss_fallen-titan',2070,1174,z=8,sh=.6,clear=0)
put('lair6_b',1945,1302,sh=0,z=-20,clear=0);put('boss_himothy',1945,1304,light=(0,-66,90,'#ffd070',.5),sh=.6,clear=0);put('lair6_f',1945,1302,sh=0,z=40,clear=0)
put('sf_fire',2234,1010,light=(0,-36,60,'#ffa040',.65));put('foe_starscale-wyrm',2226,1096);put('foe_supernova-hawk',2168,960,sh=.4,clear=.6);put('foe_starmetal-colossus',1722,1068)
g=np.random.default_rng(77)
for x,y in((1660,900),(1690,820),(1800,800),(2210,850),(2262,940),(1650,1040),(1665,1200),(1700,1330),(1820,1420),(2060,1440),(2200,1380),(2280,1240),(1850,960),(2010,940),(2270,1130),(1880,760)):
    if land[y,x] and not cl[y,x] and not void[y,x]:put('sf_cryst',x,y,light=(0,-10,24,'#c080ff',.4))
# ore rocks of each area, near its road
RK={1:[(120,1120),(300,1010),(480,1010),(640,1060),(620,1270),(770,1290),(330,1350),(640,960)],2:[(500,610),(150,600),(270,430),(610,520),(820,470),(690,520),(390,500),(770,680)],3:[(930,1080),(1040,1310),(1460,1240),(1330,1070),(1180,1190),(1010,1000)],4:[(960,560),(1120,560),(1420,620),(1530,470),(1090,240),(1390,330),(1170,740),(960,260)],5:[(1750,330),(1930,480),(2110,560),(2250,480),(2000,180),(1880,180)],6:[(1880,840),(1640,960),(2160,830),(2262,1180),(1720,1400),(2120,1430),(1960,930)]}
OK=land&~wt&~cl&~void&~shaft
for k,L in RK.items():
    for x,y in L:
        if OK[y,x] and not road[y-6:y+4,x-12:x+12].any():put(f'rock{k}_1',x,y)
# trees, spread out evenly but in loose groups, never on a road, a cliff, water or a building
from scipy.ndimage import distance_transform_edt as edt,binary_dilation as dil
rd=edt(~road);wd_=edt(~wt);cd=edt(~cl);ed=edt(land&~cave&~pit|cave|(pit&~void));dn=noise(400,120);g=np.random.default_rng(9)
fl=np.zeros((H,W),np.int8);fl[up]=area[up];fl[S1]=5;fl[(area==5)&up&~S1]=0;fl[cave]=30;fl[up&(area==3)]=31;fl[pit&~void]=60;fl[P1|P2]=2
CFG={1:('tree1',470,19,.47,.95),2:('tree2',105,34,.50,.75),30:('tree3',46,38,.45,.8),31:('tree3',85,32,.50,.8),4:('tree4',210,27,.48,.85),5:('tree5',62,34,.44,.7),6:('tree6',95,33,.48,.8),60:('tree6',24,40,.40,.7),0:('tree4',42,34,.50,.6)}
occ|=((X-1191)/200)**2+((Y-965)/74)**2<1;occ|=dil(shaft,np.ones((19,31),bool))
_b=dil(occ|road|(wt&(area<=2)),np.ones((1,25),bool));_y=np.maximum.accumulate(np.where(_b,Y,-1e6),0);shade_=(Y-_y)<47   # a tree here would hide a road or a place behind it
T=[]
for k,(nm,n,mind,thr,pr) in CFG.items():
    ys,xs=np.where((fl==k)&~occ&(rd>13)&(wd_>9)&(cd>7)&(ed>13)&~shaft&~void&~shade_)
    if not len(ys):continue
    cell={};c=0
    for i in g.permutation(len(ys))[:n*60]:
        x,y=int(xs[i]),int(ys[i])
        if dn[y,x]<thr and g.random()>.02:continue
        q=(x//mind,y//mind)
        if any((x-X_)**2+((y-Y_)*1.35)**2<mind*mind for a_ in(-1,0,1) for b_ in(-1,0,1) for X_,Y_ in cell.get((q[0]+a_,q[1]+b_),())):continue
        cell.setdefault(q,[]).append((x,y));T.append((nm,x,y,k));c+=1
        if c>=n:break
    print(nm,k,c,end='; ')
_n=len(items)
for nm,x,y,k in T:put(f'{nm}_{1+int(g.integers(0,3))}',x,y,flip=g.random()<.5,clear=0,sh=.8,tint=.72 if k==0 else None)
# places changed after the trees were planted, so every other tree on the map stays where it was
def swap(old,new,room=30):
    global items
    for x,y in old:items[:]=[t for t in items if (t[4],t[5])!=(x,y)];lights[:]=[l for l in lights if not(abs(l[0]-x)<1 and 0<=y-l[1]<30)]
    for n,x,y,l in new:items[:]=[t for i,t in enumerate(items) if i<_n-len(old) or (t[4]-x)**2+((t[5]-y)*1.25)**2>room**2 or t[1].shape[0]<30];put(n,x,y,light=l)
_sl=(0,-9,22,'#8fe8ff',.55);swap([(492,402),(436,392)],[('rg_broken',396,344,_sl),('rg_broken',445,336,_sl),('rg_broken',424,374,_sl),('rg_lantern',508,430,(0,-22,36,WARM,.6)),('rg_shrine',398,448,(0,-14,18,'#8fe8ff',.4))])
# ---------------- paint
def over(A,x,y,alpha=1.,tint=None):
    y0,x0=max(0,y),max(0,x);y1,x1=min(H,y+A.shape[0]),min(W,x+A.shape[1])
    if y1<=y0 or x1<=x0:return
    S=A[y0-y:y1-y,x0-x:x1-x];q=S[...,3]>127;c=S[...,:3].astype(np.float32)
    if tint:c=c*tint
    if alpha<1:c=c*alpha+a[y0:y1,x0:x1]*(1-alpha)
    a[y0:y1,x0:x1][q]=c.astype(np.uint8)[q]
def shadow(x,y,w,k):
    rx=w*.46;ry=max(3,rx*.36);x0,x1,y0,y1=int(max(0,x-rx-2)),int(min(W,x+rx*1.5)),int(max(0,y-ry-1)),int(min(H,y+ry+3))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];e=((xx-x-rx*.14)/rx)**2+((yy-y)/ry)**2;q=e<1;a[y0:y1,x0:x1][q]=(a[y0:y1,x0:x1][q]*(1-.40*k)).astype(np.uint8)
def blend(q,c,k):   # k: strength per pixel, stepped with a fine pattern
    s=np.clip(np.floor(k*8+BY*.95)/8,0,1)[...,None];z=a[q].astype(np.float32);a[q]=(z*(1-s[q])+np.array(hx(c),np.float32)*s[q]).astype(np.uint8)
def halo(x,y,r,c,k):
    x0,x1,y0,y1=int(max(0,x-r)),int(min(W,x+r)),int(max(0,y-r)),int(min(H,y+r))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];v=np.clip(1-np.hypot(xx-x,(yy-y)/.86)/r,0,1)**1.35*k;s=np.clip(np.floor(v*9+BY[y0:y1,x0:x1]*.95)/9,0,1)[...,None];z=a[y0:y1,x0:x1].astype(np.float32);C_=np.array(hx(c),np.float32);a[y0:y1,x0:x1]=np.clip(z*(1-s*.55)+C_*s*.75,0,255).astype(np.uint8)
def img(fn,box):   # draw lines on a small clear layer
    x0,y0,x1,y1=box;im=Image.new('RGBA',(x1-x0,y1-y0),(0,0,0,0));fn(ImageDraw.Draw(im),lambda x,y:(x-x0,y-y0));return np.array(im),x0,y0
def pasteA(L):
    A,x0,y0=L;h,w=A.shape[:2];k=A[...,3:]/255.;z=a[y0:y0+h,x0:x0+w];a[y0:y0+h,x0:x0+w]=(z*(1-k)+A[...,:3]*k).astype(np.uint8)
# the edge of the city, for the wall of light
ce=np.array((1985.,375.));EDGE=[]
for t in np.linspace(0,2*np.pi,720,endpoint=False):
    d=np.array((np.cos(t),np.sin(t)));rr=np.arange(120,460);p=ce+d*rr[:,None];q=S1[np.clip(p[:,1].astype(int),0,H-1),np.clip(p[:,0].astype(int),0,W-1)];e=p[len(q)-1-np.argmax(q[::-1])];EDGE.append((float(e[0]),float(e[1])))
from scipy.ndimage import uniform_filter1d
EDGE=np.array(EDGE);EDGE=np.stack([uniform_filter1d(EDGE[:,i],15,mode='wrap') for i in(0,1)],1);EDGE=ce+(EDGE-ce)*.985;HC=50
def curtain(front):
    k=np.zeros((H,W),np.float32);P=np.concatenate([EDGE,EDGE[:1]])
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        if ((y0+y1)/2>375)!=front:continue
        n=int(max(abs(x1-x0),abs(y1-y0)))+1
        for i in range(n):
            x=int(x0+(x1-x0)*i/n);y=int(y0+(y1-y0)*i/n)
            if front and 1742<x<1802 and y>520:continue
            ln=k[max(0,y-HC):y+1,x];t_=np.linspace(1,0,HC+1)[-len(ln):];np.maximum(ln,(.10+.42*(1-t_)**1.4)*(.72+.28*np.sin(x*.55)+.16*np.sin(x*1.9)),out=ln)
    q=k>0;blend(q,'#fff2b8',np.clip(k*1.25,0,.8));
E1=EDGE[::int(720/26)]
for x,y in E1:
    if not(1735<x<1808 and y>520):put('sh_pylon',x,y,clear=0,sh=.5,light=(0,-34,30,'#fff0a0',.5))
def web():
    cx,cy=1191,962;g=np.random.default_rng(4);an=np.linspace(0,2*np.pi,15)[:-1]+g.uniform(-.1,.1,14);R=[(cx+np.cos(t)*(185+g.uniform(-16,22)),cy+np.sin(t)*(66+g.uniform(-6,8))) for t in an]
    def f(d,o):
        for p in R:d.line([o(cx,cy),o(*p)],fill=(150,220,250,215))
        for k in(.16,.32,.5,.68,.86):
            q=[(cx+(x-cx)*k,cy+(y-cy)*k) for x,y in R]
            for (x0,y0),(x1,y1) in zip(q,q[1:]+q[:1]):mx,my=(x0+x1)/2,(y0+y1)/2;mx+=(cx-mx)*.10;my+=(cy-my)*.10+2;d.line([o(x0,y0),o(mx,my),o(x1,y1)],fill=(190,238,255,200))
        for p in R:d.ellipse([*(v-1 for v in o(*p)),*(v+1 for v in o(*p))],fill=(255,255,255,255))
        for x0,y0,x1,y1 in((1096,1042,1150,1062),(1150,1062,1191,1070),(1191,1070,1232,1064)):
            n=int(np.hypot(x1-x0,y1-y0)/3)
            q=[(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n+np.sin(np.pi*i/n)*6) for i in range(n+1)]
            d.polygon([o(x,y-3) for x,y in q]+[o(x,y+3) for x,y in q[::-1]],fill=(150,186,216,255))
            for x,y in q:d.line([o(x,y-3),o(x,y+3)],fill=(84,116,160,255))
            for e_,c_ in((-9,(214,242,255,255)),(-3,(36,58,100,255)),(4,(36,58,100,255)),(-2,(230,248,255,255))):d.line([o(x,y+e_) for x,y in q],fill=c_)
            for x,y in q[::3]:d.line([o(x,y-9),o(x,y-3)],fill=(214,242,255,255))
        for x,l in((1150,60),(1172,78),(1212,74),(1236,58)):d.line([o(x,1064),o(x+2,1064+l*.5)],fill=(188,152,96,255))
    pasteA(img(f,(960,880,1430,1130)))
def rings():
    def f(d,o):
        for rx,ry,c,gaps in((118,40,(180,150,240,230),((200,250),(320,350))),(96,31,(255,226,140,230),((20,60),(150,190)))):
            for t in range(0,360,2):
                if any(p<=t<q for p,q in gaps):continue
                x,y=1945+rx*np.cos(np.radians(t)),1236+ry*np.sin(np.radians(t));d.ellipse([*(v-1 for v in o(x,y)),*(v+1 for v in o(x,y))],fill=c)
    pasteA(img(f,(1800,1170,2090,1300)))
curtain(False);items.sort(key=lambda q:q[0]);done=dict(web=0,cur=0)
for y_,A,x0,y0,x,y,sh,al,ti in items:
    if y_>1010 and not done['web']:web();rings();done['web']=1
    if y_>634 and not done['cur']:curtain(True);done['cur']=1
    if sh>0:shadow(x,y,A.shape[1],sh)
    over(A,x0,y0,al,ti)
# night outside the wall
nt=(area==5)&up&~S1;
for x,y,r,c,k in lights:halo(x,y,r,c,k)
# fog on the ridge
f1=noise(500,170,40);k=np.zeros((H,W),np.float32)
for cx,cy,rx,ry,s_ in((545,478,120,52,.85),(300,712,260,26,.55),(610,715,220,24,.5),(180,520,130,30,.45),(760,470,110,30,.4),(420,330,240,24,.4)):
    e=np.clip(1-((X-cx)/rx)**2-((Y-cy)/ry)**2,0,1);k=np.maximum(k,e**.7*s_*np.clip((f1-.28)*2.3,0,1))
blend(k>.02,'#e8f0f6',np.clip(k*.8,0,.72))
f2=noise(510,150,34);k=np.zeros((H,W),np.float32)
for cx,cy,rx,ry,s_ in((1130,520,150,34,.4),(1420,400,130,30,.4),(1010,650,130,26,.35),(1300,760,160,20,.35)):e=np.clip(1-((X-cx)/rx)**2-((Y-cy)/ry)**2,0,1);k=np.maximum(k,e**.7*s_*np.clip((f2-.3)*2.2,0,1))
blend(k>.02,'#b49cf0',np.clip(k,0,.5))
Image.fromarray(a).save('out/map.png');print(len(items),'things')
