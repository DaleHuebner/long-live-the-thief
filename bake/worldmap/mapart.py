# mapart.py: paints the map of every place in the style of the world map, from the same trees, houses and brushes
# python3 mapart.py [k n]   (part k of n) writes art/maps/<id>.webp, 12 points a meter
import numpy as np,json,sys,glob,os,struct,subprocess
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter,zoom,binary_dilation
import land_map_util as LU
from land_map_util import hx,_vn
G='/home/user/game/';D=G+'data/maps/';OUT=G+'art/maps/';S=6;os.makedirs(OUT,exist_ok=True)
FT=json.load(open('out/foot.json'));FT.update(json.load(open('out/foot_foes.json')));IM={}
def blue(im):   # the three wisps you have to catch burn blue
    a=np.array(im).astype(float);k=im.size[0]/1600
    for x,y,u in((399,872,14),(439,902,20),(469,866,20)):
        s=(slice(int((y-24)*k),int((y+u)*k)),slice(int((x-16)*k),int((x+16)*k)));q=a[s];r,g,b=q[...,0],q[...,1],q[...,2];m=np.clip((np.minimum(r-g*.80,(g-b*.85)*1.)+ (r-120)*.25)/22,0,1)*(r>105)*(g>95);l=(r*.5+g*.5)[...,None]
        a[s]=q*(1-m[...,None])+m[...,None]*np.clip(l*np.array([.42,.86,1.25])+np.array([-10,0,20]),0,255)
    return Image.fromarray(a.clip(0,255).astype(np.uint8))
def spr(n):
    if n not in IM:IM[n]=np.array(Image.open(f'out/{n}.png').convert('RGBA'))
    return IM[n]
RM={1:['#234c2a','#336532','#4a803c','#6a9c48'],2:['#586670','#6c7a80','#82908e','#9aa6a0','#c4d0d2'],3:['#18264c','#20325e','#2c4274','#3c5488'],4:['#2c2052','#3b2c68','#4d3b80','#614d98'],5:['#87934a','#a2aa56','#bcbc68','#d2cc80'],6:['#16173f','#212356','#2d2f6c','#3f4186']}
RC={1:(['#7c5834','#a07848','#c49c64','#dcbc84'],'#4a3a24'),2:(['#8c8a80','#a8a698','#c4c2b0','#dcdac8'],'#4c5460'),3:(['#5a6e96','#748ab0','#92a8c8','#b4c8dc'],'#141e3c'),4:(['#6c5c94','#8876b0','#a694cc','#c4b4e4'],'#1a1238'),5:(['#d8c8a4','#ece0c0','#f8f0d8','#fffcee'],'#a08848'),6:(['#6a56b0','#8c74d0','#b49cec','#dcccff'],'#0c0a24')}
OUTC={2:['#7c94a8','#93abbd','#aac0ce','#c2d4de'],3:['#070b18','#0a1022','#0f172e'],4:['#120c26','#1a1236','#231a46'],5:['#c8b49a','#d8c8a8','#e8dcc0'],6:['#04040f','#080820','#0f0f34','#1c1a50'],1:['#121c18','#18261e','#1f3024']}
CLF={1:['#1c2018','#2e3426','#465038','#62704a'],2:['#1c2130','#2e3646','#465160','#626e7a','#838f96','#a8b2b4'],3:['#080c1c','#101830','#1b2644','#2a385c','#3e5078'],4:['#120c26','#1f163c','#2f2354','#43346e','#5a4888'],5:['#7a5c50','#a08672','#c8b49a','#e8dcc4','#fffaf0'],6:['#06061a','#0e0e2c','#181942','#25275a','#363a74']}
RIM={1:'#92b85c',2:'#eef4f8',3:'#8a98b8',4:'#9a84cc',5:'#fff8d8',6:'#c08ae8'};WT={4:['#0e0a26','#1a1240','#2a1c5c','#46307c','#8a72c0'],0:['#123a5c','#1c5678','#2c7a98','#4ca2b4','#8cd0d0']}
WARM='#ffd070';TORCH={1:'dg_torch_y',2:'dg_torch_y',3:'dg_torch_b',4:'dg_torch_p',5:'dg_torch_y',6:'dg_torch_p'}
HS={1:('bw_house','bw_house2','bw_house3'),2:('rg_house','rg_house2','rg_house'),3:('ld_rock3',)*3,4:('gw_house','gw_house2','gw_house3'),5:('ag_house','ag_house2','ag_house'),6:('sf_house','sf_house2','sf_house')}
def pic(n,a,i):   # prop of the game -> picture on the map, light, extra scale
    b=n.rstrip('0123456789')
    if b in('house','shop','houseb'):return({3:('ld_lan2','ld_lan1','ld_lan3')}.get(a,HS[a])[i%3 if b=='house' else 0 if b=='shop' else 1],(0,-10,30,WARM,.42),1.25 if a!=3 else 1.1)
    if b=='lamp':return('lamp_on',(0,-24,24,{3:'#70d8ff',4:'#b880ff'}.get(a,WARM),.5),1)
    if b=='boulder':return('ld_rock%d'%(1+i%3) if a in(3,4,6) else 'dg_boulder' if i%3==0 else 'rock%d_1'%a if a in(1,2) else 'dg_boulder',None,.8)
    if b=='torch':return(TORCH[a],(0,-14,24,{3:'#8fe8ff',4:'#d080ff',6:'#b080ff'}.get(a,WARM),.5),1)
    if b=='gate':return('dg_gate%d'%a,(0,-10,30,'#b060ff',.4),1.3)
    if b=='snag':return('stump%d_1'%(1 if a==1 else 2),None,1)
    if b=='pillar':return({5:'dg_col5',6:'dg_col6'}.get(a,'dg_col4'),None,1)
    if b=='bed':return('dg_bed',None,1)
    if b=='stall':return('stall',None,1)
    return{'healing':('bw_healing',(0,-14,44,WARM,.4),1.2),'log':('bw_logs',None,.8),'bridge':('bw_bridge',None,1),'board':('bw_board',None,1),'well':('bw_well',None,1),'wellb':('bw_well',None,1),'arch':('ld_arch',None,1),'fire':('rg_fire',(0,-8,36,'#ffa040',.6),1),'seal':('dg_seal',(0,-2,40,'#a050ff',.45),1.5),'stoneh':('ld_spike2' if a!=2 else 'rock2_1',None,1),'tentr':('rg_tentC',None,1),'tentp':('rg_tentV',None,1),'shrineb':('rg_shrine',(0,-14,18,'#8fe8ff',.5),1),'lanternl':('rg_lantern',(0,-22,36,WARM,.6),1),'lantern':('rg_lantern',(0,-22,36,WARM,.6),1),'bell':('rg_bell',(0,-60,34,WARM,.5),1),'fountain':('sh_fount',None,1),'crystals':('ld_cryst',(0,-8,24,'#60d0ff',.45),.9),'crystalv':('sf_cryst',(0,-8,22,'#c070ff',.4),.8),'crystalp':('sf_cryst',(0,-8,22,'#c070ff',.4),.9),'shrooms':('ld_shroom',(0,-8,22,'#60d0ff',.4),1),'loom':('ld_loom',(0,-20,30,'#8fe8ff',.3),1),'grave':('gw_grave' if n[-1]!='1' else 'gw_grave2',None,1),'throne':('dg_seat',None,1),'tower':('sh_tower' if a==5 else 'rg_spire',None,1),'shelf':('shelf',None,1),'jar':('dg_jar',(0,-8,18,WARM,.5),1),'mirror':('dg_mirror',(0,-14,26,WARM,.4),1),'stairs':('sh_stair',None,1),'beacon':('sf_fire',(0,-20,40,'#ffa040',.6),1),'flowerpot':('sh_pot',None,.8),'cage':('sh_loom',None,1),'cart':('cart',None,1),'work':('dg_desk',None,1),'sign':('bw_board',None,.8),'poster':('bw_board',None,.8)}.get(b,(None,None,1))
def small(kind,a):   # what the world map has no picture of
    im=Image.new('RGBA',(26,24),(0,0,0,0));d=ImageDraw.Draw(im);O=(24,18,34,255)
    if kind=='stall':
        c={1:'#d2483e',2:'#48b0a4',3:'#5a9ee0',4:'#9a5ce0',5:'#f0b43c',6:'#8a80e0'}[a];d.rectangle((3,9,22,21),fill=O);d.rectangle((4,14,21,20),fill=hx('#8a5a34'));d.rectangle((1,3,24,11),fill=O)
        for i in range(5):d.rectangle((2+i*4.5,4,5+i*4.5,10),fill=hx(c) if i%2==0 else hx('#fff4e0'))
    elif kind=='shelf':
        d.rectangle((3,2,22,21),fill=O);d.rectangle((4,3,21,20),fill=hx('#6a4226'))
        for r_ in(5,10,15):
            for i in range(8):d.line((5+i*2,r_,5+i*2,r_+3),fill=hx(('#c84a3e','#4a90c0','#e0b04a','#5aa060','#a06cc8')[(i*3+r_)%5]))
    elif kind=='forge':d.rectangle((6,6,20,21),fill=O);d.rectangle((7,9,19,20),fill=hx('#8a8e98'));d.rectangle((10,0,16,8),fill=O);d.rectangle((11,1,15,8),fill=hx('#6a6e78'));d.rectangle((9,13,17,18),fill=O);d.rectangle((10,14,16,18),fill=hx('#ff9a40'));d.rectangle((12,15,14,18),fill=hx('#ffe08a'))
    elif kind=='ench':d.ellipse((3,11,22,21),fill=O);d.ellipse((4,12,21,20),fill=hx('#6a3cae'));d.ellipse((4,12,21,17),fill=hx('#8c5cd8'));d.ellipse((9,4,16,13),fill=O);d.ellipse((10,5,15,11),fill=hx('#d8a8ff'))
    elif kind=='cart':d.rectangle((3,8,20,16),fill=O);d.rectangle((4,9,19,15),fill=hx('#a8703c'));d.line((4,12,19,12),fill=hx('#7a4c28'));d.line((20,14,25,18),fill=O);d.ellipse((6,13,14,21),fill=O);d.ellipse((8,15,12,19),fill=hx('#c89458'))
    return np.array(im)
def ramp(cols,v,BY,dz=.35):n=len(cols)-1;i=np.clip(np.floor(v*n+BY*dz+(1-dz)*.5),0,n).astype(int);return np.array([hx(c) for c in cols],np.uint8)[i]
def paint(id):
    j=json.load(open(D+id+'.json'));ar=j['area'];gw,gh=j['gw'],j['gh'];W,H=int(gw*S),int(gh*S);Y,X=np.mgrid[0:H,0:W].astype(np.float32);B4=LU.B4;BY=np.tile(B4,(H//4+1,W//4+1))[:H,:W];sd0=sum(map(ord,id))%900
    vn=lambda s,fx,fy:_vn(np.random.default_rng(s).random((97,97)).astype(np.float32),np.asarray(fx,np.float32),np.asarray(fy,np.float32))
    noise=lambda s,sx,sy=None:.55*vn(s,X/sx,Y/(sy or sx))+.29*vn(s+1,X/sx*2.3,Y/(sy or sx)*2.3)+.16*vn(s+2,X/sx*5.1,Y/(sy or sx)*5.1)
    g=np.random.default_rng(sd0);R=lambda c,v,dz=.3:ramp(c,v,BY,dz)
    mk=Image.open(D+id+'_mask.png').resize((W,H),Image.BILINEAR);mk=np.array(mk).astype(np.float32);ins=mk[...,3]>128+(noise(sd0+9,9)-.5)*10*(j['kind']!='inside');a=np.zeros((H,W,3),np.uint8);wob=(noise(sd0+20,13)-.5)
    items=[];lights=[];px=lambda x,z:(int(round((x+gw/2)*S)),int(round((z+gh/2)*S)))
    def put(n,x,y,flip=False,sh=1.,light=None,k=1.,tint=None,A=None,z=0):
        if A is None:A=spr(n);fx,fy=FT.get(n,(A.shape[1]//2,A.shape[0]-3))
        else:fx,fy=A.shape[1]//2,A.shape[0]-3
        if k!=1:
            w,h=max(4,int(A.shape[1]*k)),max(4,int(A.shape[0]*k));A=np.array(Image.fromarray(A).resize((w,h),0));fx*=k;fy*=k
        if flip:A=A[:,::-1];fx=A.shape[1]-fx
        items.append((y+z,A,int(x-fx),int(y-fy),x,y,sh,tint))
        if light:lights.append((x+light[0]*k,y+light[1]*k,*light[2:]))
    n2=noise(50+sd0,95);n3=noise(53,22);n4=noise(56,6);v=np.clip((n2*.55+n3*.32+n4*.13-.5)*2.0+.46,0,1)
    if j['kind']=='inside':
        a[:]=hx('#17121e');fl={1:['#6a4426','#8a5c34','#a87444'],2:['#5c4630','#7c6040','#9a7a52'],3:['#26345e','#34467a','#465c98'],4:['#3a2a50','#4e3a6a','#664e86'],5:['#8a6636','#b0864a','#d0a860'],6:['#2a2c60','#3a3c7c','#505298']}[ar]
        a[ins]=R(fl,np.clip(.55+(vn(3,X/16,Y//5*1.7)-.5)*.9,0,1))[ins];q=ins&(Y%5<1);a[q]=(a[q]*.78).astype(np.uint8);b=np.roll(ins,8,0)&~ins
        up=np.zeros_like(ins)
        for k in range(1,13):up|=np.roll(ins,-k,0)
        up&=~ins;wl={1:'#e8d4ac',2:'#98a4aa',3:'#7c98cc',4:'#7a689c',5:'#f0e2c0',6:'#5a58a0'}[ar];a[up]=(np.array(hx(wl))*(.80+.2*np.clip(noise(4,9),0,1))[...,None]).astype(np.uint8)[up];ed=binary_dilation(ins|up,iterations=2)&~(ins|up);a[ed]=hx('#4a3020' if ar in(1,2,5) else '#2a2048')
        for p in j['props']:
            n=p[0];x,y=px(p[1],p[2]);b=n.rstrip('0123456789');q=ImageDraw.Draw(im:=Image.fromarray(a));O=hx('#1a1220')
            if b=='bed':A=Image.new('RGBA',(9,15),O);d=ImageDraw.Draw(A);d.rectangle((1,1,7,4),fill=hx('#fff4e4'));d.rectangle((1,5,7,13),fill=hx({1:'#38a078',2:'#cc4440',3:'#4c8cd8',4:'#8c54d0',5:'#eeb038',6:'#8a90e0'}[ar]))
            elif b in('table','tableset'):A=Image.new('RGBA',(15,11),(0,0,0,0));d=ImageDraw.Draw(A);d.ellipse((0,0,14,10),fill=O);d.ellipse((1,1,13,8),fill=hx('#b87c48'))
            elif b=='bookcase':
                A=Image.new('RGBA',(13,14),O);d=ImageDraw.Draw(A);d.rectangle((1,1,11,12),fill=hx('#6a4226'))
                for r in(2,6,10):
                    for i in range(5):d.line((2+i*2,r,2+i*2,r+1),fill=hx(('#c84a3e','#4a90c0','#e0b04a','#5aa060','#a06cc8')[(i+r)%5]))
            elif b=='hearth':A=Image.new('RGBA',(16,16),O);d=ImageDraw.Draw(A);d.rectangle((1,1,14,14),fill=hx('#8a8e98'));d.rectangle((4,6,11,14),fill=O);d.polygon([(5,14),(8,7),(10,14)],fill=hx('#ffa040'));lights.append((x,y+4,34,'#ffa040',.45))
            elif b=='stall':A=Image.fromarray(small('stall',ar))
            elif b in('barrel','crate','candles','pots'):A=Image.new('RGBA',(7,8),O);ImageDraw.Draw(A).rectangle((1,1,5,6),fill=hx('#a06c3c'))
            elif b in('forge',):A=Image.new('RGBA',(14,14),O);d=ImageDraw.Draw(A);d.rectangle((1,1,12,12),fill=hx('#8a8e98'));d.rectangle((4,6,9,11),fill=hx('#ff9a40'))
            elif b=='wmirror':A=Image.new('RGBA',(8,13),hx('#c89458'));ImageDraw.Draw(A).rectangle((2,2,5,10),fill=hx('#bfe6f2'))
            elif b=='closet':A=Image.new('RGBA',(14,16),O);d=ImageDraw.Draw(A);d.rectangle((1,1,12,3),fill=hx('#b07a48'));d.rectangle((1,4,6,14),fill=hx('#8a5a34'));d.rectangle((7,4,12,14),fill=hx('#8a5a34'));d.line((6,4,6,14),fill=O);d.point((5,9),fill=hx('#ffd070'));d.point((8,9),fill=hx('#ffd070'))
            elif b=='ench':A=Image.fromarray(small('ench',ar))
            elif b=='loom':A=Image.new('RGBA',(18,13),O);d=ImageDraw.Draw(A);d.rectangle((1,1,16,11),fill=hx('#8a5a34'));d.rectangle((3,3,14,9),fill=hx('#48b0a4'));[d.line((3,q_,14,q_),fill=hx('#e8f4f0')) for q_ in(4,7)]
            elif b in('chair','stool'):A=Image.new('RGBA',(6,6),O);ImageDraw.Draw(A).rectangle((1,1,4,4),fill=hx('#a06c3c'))
            else:A=Image.new('RGBA',(17,11),O);d=ImageDraw.Draw(A);d.rectangle((1,1,15,6),fill=hx('#c08a54'));d.rectangle((1,7,15,9),fill=hx('#7a4c28'));d.rectangle((3,2,5,4),fill=hx('#e8d8b0'));d.line((8,4,12,3),fill=hx('#9aa6b4'));d.point((13,2),fill=hx('#ffd070'))
            im.paste(A,(x-A.width//2,y-A.height+4),A);a=np.array(im)
    else:
        water=(mk[...,1]+wob*50>128)&(mk[...,3]>70);road=(mk[...,0]+wob*70>118)&ins&~water;tex=noise(223,16);out=~ins&~water
        a[:]=R(RM[ar],v)
        if ar==2:q=noise(60+sd0,60)>.56;a[q]=R(['#9db4c6','#b8cad8','#d2dfe8','#e8f0f4','#f8fbfc'],np.clip(v*.8+.25,0,1))[q]
        if ar==6:n=noise(84,60);e=np.abs(n-.5);a[e<.008]=hx('#6a4ab4')
        # little tufts and flowers, so that open ground is not empty
        for _ in range(int(gw*gh*.10)):
            x,y=g.integers(2,W-3),g.integers(3,H-2)
            if ins[y,x] and not road[y,x] and not water[y,x]:
                if g.random()<.7:a[y-1:y+1,x]=(a[y,x]*.72).astype(np.uint8);a[y-1,x+1]=(a[y,x]*.8).astype(np.uint8)
                else:c=hx({1:('#f0e08a','#e88aa0'),2:('#f8fbfc','#8fe8ff'),3:('#8fe8ff','#60d0ff'),4:('#d080ff','#c8b8f0'),5:('#fff8d8','#f0a03c'),6:('#ffffff','#e0a0f0')}[ar][_%2]);a[y,x]=c
        RD,re=RC[ar];e=binary_dilation(road,iterations=2)&~road&ins&~water;a[e]=hx(re);rv=np.clip((tex-.5)*2.2+.5,0,1)
        if ar==5 or j['kind']=='dungeon':rv=np.where(((X+(Y//7%2)*5)%10<1)|(Y%7<1),.2,rv*.5+.5)
        a[road]=R(RD,rv)[road]
        wv=.45+.35*np.sin(Y*.55+3*noise(212,20,8)*3)+(noise(214,12,4)-.5)*.6;bk=binary_dilation(water,iterations=3)&~water;a[bk]=hx({1:'#c8b078',4:'#8a72c0',5:'#fff4d0'}.get(ar,'#8a98b8'));a[water]=R(WT.get(ar if ar==4 else 0),np.clip(wv,0,1))[water]
        if j['border']!='trees':
            m=ins|water;far=edt(~m).astype(np.float32);oc=OUTC[ar] if j['border']=='drop' else CLF[ar][:3]
            q=~m;a[q]=R(oc,np.clip(v*.8+.1,0,1),.8)[q]
            if ar==6 and j['border']=='drop':
                for _ in range(int(gw*gh*.05)):
                    x,y=g.integers(2,W-3),g.integers(2,H-3)
                    if not m[y,x] and far[y,x]>8:a[y,x]=hx(('#ffffff','#cfd8ff','#ffe9a8')[_%3])
            if j['border']=='drop':   # the ground ends and falls away
                yy=np.where(m,Y,-1e6);b=np.where(m,0,Y-np.maximum.accumulate(yy,0));d=26.;dd=d+(vn(80,X/9,Y*0)-.5)*12;q=~m&(b>0)&(b<=dd);t=b/d
            else:   # rock stands behind the ground: its face is seen at the upper edge
                yy=np.where(m,Y,1e6);b=np.where(m,0,np.minimum.accumulate(yy[::-1],0)[::-1]-Y);d=20.;dd=d+(vn(80,X/9,Y*0)-.5)*10;q=~m&(b>0)&(b<=dd);t=1-b/d
            c=.5*vn(81,X/7,Y/26)+.3*vn(82,X/2.6,Y/12)+.2*vn(83,X/22,Y/5);a[q]=R(CLF[ar],np.clip(.95-t*.75+(c-.5)*1.1,0,1))[q]
            e=m&(far==0)&(edt(m)<=1.5);a[e]=hx(RIM[ar])
            if j['border']=='wall':top=~m&~q;e=top&np.roll(q,-1,0);a[e]=hx(RIM[ar])
        T=np.fromfile(D+id+'.trees',np.float32).reshape(-1,4)
        for k,x,z,f in T:
            x_,y_=px(x,z);k=int(k)
            if k<3:
                y1,x1=min(max(y_,0),H-1),min(max(x_,0),W-1);hid=j['border']=='trees' and ins[max(0,y1-26):max(1,y1-5),max(0,x1-7):x1+8].mean()
                put(f'tree{ar}_{1+k%3}',x_,y_,flip=f>0,sh=.8,k=.5 if hid>.5 else .62 if hid>.2 else .85 if j['border']=='trees' else .95,tint=None if ins[y1,x1] else .84)
            elif k<20:
                if 0<=x_<W and 0<=y_<H:lights.append(('bush',x_,y_,ar))
        if j['border']=='trees':   # the woods go on
            fr=edt(~(ins|water))
            for y_ in range(4,H+20,11):
                for x_ in range(0,W+8,13):
                    x1,y1=int(x_+g.integers(-5,6)),int(y_+g.integers(-4,5))
                    if fr[min(max(y1,0),H-1),min(max(x1,0),W-1)]>11.5*S:put(f'tree{ar}_{1+int(g.integers(3))}',x1,y1,flip=g.random()<.5,sh=.6,k=.85,tint=.74)
        if j['kind']=='town':
            put('forge',*px(11.3,-8.6),A=small('forge',ar),light=(0,-6,20,'#ffa040',.5));put('ench',*px(16.2,-8.4),A=small('ench',ar),light=(0,-9,18,'#c070ff',.5))
        # hedges, fences, walls: drawn as lines of small blocks
        for i,p in enumerate(j['props']):
            n=p[0];b=n.rstrip('0123456789');x,y=px(p[1],p[2]);yaw=p[3] if len(p)>3 and isinstance(p[3],(int,float)) else 0.
            if b in('hedge','fence','fencew','bars','keepw'):items.append((y,b,yaw,p,x,y,0,None));continue
            nm,l,k=pic(n,ar,i)
            if nm in('stall','cart','shelf'):put(nm,x,y+6,A=small(nm,ar));continue
            if nm=='dg_boulder' and ar==1:nm='ld_rock%d'%(1+i%3)
            if nm:put(nm,x,y+(4 if b not in('bridge','seal','arch') else 8 if b!='arch' else 4),light=l,k=k,flip=b in('boulder','log') and i%2==1,z=-30 if b in('bridge','seal') else 0,sh=0 if b in('bridge','seal') else 1.)
        if id=='keep':
            q=[p for p in j['props'] if p[0]=='keepw'];x,y=px(np.mean([p[1] for p in q]),min(p[2] for p in q));put('gw_keep_L',x,y+4,light=(0,-14,60,WARM,.3),k=1.4)
        # the fields to gather
        for q in j['gather']:
            k_=q[0] if isinstance(q[0],str) else q[-1]
    def shadow(x,y,w,k):
        rx=w*.46;ry=max(3,rx*.36);x0,x1,y0,y1=int(max(0,x-rx-2)),int(min(W,x+rx*1.5)),int(max(0,y-ry-1)),int(min(H,y+ry+3))
        if x1<=x0 or y1<=y0:return
        yy,xx=np.mgrid[y0:y1,x0:x1];e=((xx-x-rx*.14)/rx)**2+((yy-y)/ry)**2;q=e<1;a[y0:y1,x0:x1][q]=(a[y0:y1,x0:x1][q]*(1-.40*k)).astype(np.uint8)
    def over(A,x,y,tint=None):
        y0,x0=max(0,y),max(0,x);y1,x1=min(H,y+A.shape[0]),min(W,x+A.shape[1])
        if y1<=y0 or x1<=x0:return
        Q=A[y0-y:y1-y,x0-x:x1-x];q=Q[...,3]>127;c=Q[...,:3].astype(np.float32)*(tint or 1);a[y0:y1,x0:x1][q]=c.astype(np.uint8)[q]
    BU={1:('#2c5a2e','#4c8a3c','#7cb450'),2:('#8a4a34','#b86444','#e09060'),3:('#1c4470','#2c6ca0','#58b0dc'),4:('#5a4488','#8068b4','#b8a0e0'),5:('#a86c1c','#d8982c','#f8cc58'),6:('#4a2c84','#8044a8','#d070c8')}[ar]
    for l in[l for l in lights if l[0]=='bush']:
        _,x,y,_a=l;d=ImageDraw.Draw(im:=Image.fromarray(a[max(0,y-9):y+4,max(0,x-9):x+10]));ox,oy=min(9,x),min(9,y);d.ellipse((ox-7,oy-7,ox+7,oy+2),fill=hx('#141020'));d.ellipse((ox-6,oy-6,ox+6,oy+1),fill=hx(BU[0]));d.ellipse((ox-5,oy-6,ox+3,oy-1),fill=hx(BU[1]));d.ellipse((ox-4,oy-6,ox,oy-4),fill=hx(BU[2]));a[max(0,y-9):y+4,max(0,x-9):x+10]=np.array(im)
    PJ={'hedge':(('#1c4226','#2f6a34','#5c9a48'),12,7),'fence':(('#6a4426','#9a6a3c','#c89458'),3,5),'fencew':(('#a88c50','#f0e2c0','#fffaea'),3,6),'bars':(('#2a2a3c','#5a5c78','#8a8cac'),3,8),'keepw':(('#2a2050','#4a3a78','#7862ac'),9,14)}
    items.sort(key=lambda q:q[0])
    for y_,A,x0,y0,x,y,sh,ti in items:
        if isinstance(A,str):
            C_,th,hh=PJ[A];p=y0;L=LEN.get(p[0],2.)*(p[4] if len(p)>4 and isinstance(p[4],(int,float)) else 1.)*S*.5;dx,dy=np.cos(x0)*L,-np.sin(x0)*L;x0_,y0_=int(max(0,x-abs(dx)-th-2)),int(max(0,y-abs(dy)-hh-th));x1_,y1_=int(min(W,x+abs(dx)+th+3)),int(min(H,y+abs(dy)+th+3))
            if x1_<=x0_ or y1_<=y0_:continue
            d=ImageDraw.Draw(im:=Image.fromarray(a[y0_:y1_,x0_:x1_]));P=(x-dx-x0_,y-dy-y0_,x+dx-x0_,y+dy-y0_);d.line(P,fill=hx('#141020'),width=th+2)
            for k in range(hh):d.line([q-(k if i%2 else 0) for i,q in enumerate(P)],fill=hx(C_[0] if k<hh-1 else C_[1]),width=th)
            d.line([q-(hh if i%2 else 0) for i,q in enumerate(P)],fill=hx(C_[2]),width=max(1,th//3));a[y0_:y1_,x0_:x1_]=np.array(im);continue
        if sh>0:shadow(x,y,A.shape[1],sh)
        over(A,x0,y0,ti)
    for x,y,r,c,k in[l for l in lights if l[0]!='bush']:
        x0,x1,y0,y1=int(max(0,x-r)),int(min(W,x+r)),int(max(0,y-r)),int(min(H,y+r))
        if x1<=x0 or y1<=y0:continue
        yy,xx=np.mgrid[y0:y1,x0:x1];v_=np.clip(1-np.hypot(xx-x,(yy-y)/.86)/r,0,1)**1.35*k;s=np.clip(np.floor(v_*9+BY[y0:y1,x0:x1]*.95)/9,0,1)[...,None];z=a[y0:y1,x0:x1].astype(np.float32);a[y0:y1,x0:x1]=np.clip(z*(1-s*.55)+np.array(hx(c),np.float32)*s*.75,0,255).astype(np.uint8)
    return a
LEN={}
for f in glob.glob(G+'data/mesh/prop/*.msh'):
    n=os.path.basename(f)[:-4]
    if n.rstrip('0123456789') in('hedge','fence','fencew','bars','keepw'):
        b=open(f,'rb').read(200000);k=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+k]);LEN[n]=2.
        if 'lo' in h:LEN[n]=(h['hi'][0]-h['lo'][0])/28.
        LEN['_'+n]=list(h.keys())
def big(L):
    d=struct.pack('<i',len(L))
    for a in L:d+=struct.pack('<ii',a.shape[1],a.shape[0])+a.tobytes()
    f='/tmp/w/m%d.raw'%os.getpid();os.makedirs('/tmp/w',exist_ok=True);open(f,'wb').write(d);subprocess.run(['node','/home/user/bake/xbr/run.js',f],check=True);b=np.fromfile(f+'.out',np.uint8);os.remove(f);os.remove(f+'.out');o=[];p=0
    for a in L:h,w=a.shape[0]*4,a.shape[1]*4;o.append(b[p:p+h*w*4].reshape(h,w,4));p+=h*w*4
    return o
def smooth(a,k):   # a: rgb. Rounded edges, k times as large
    q=np.dstack([a,np.full(a.shape[:2],255,np.uint8)]);b=big([q])[0][...,:3].copy();return Image.fromarray(b).resize((int(a.shape[1]*k),int(a.shape[0]*k)),Image.BOX if 4%k==0 else Image.LANCZOS)
if __name__=='__main__':
    if sys.argv[1]=='world':
        a=np.array(Image.open('/mnt/project-files/design/world-map/8-map-without-labels.png').convert('RGB'))[::2,::2];h=a.shape[0]//2;im=blue(smooth(a,1.35));im.save(OUT+'world.webp',quality=88,method=4);print(im.size,os.path.getsize(OUT+'world.webp'));sys.exit()
    if len(sys.argv)>2 and sys.argv[1].isdigit():F=sorted(os.path.basename(f)[:-5] for f in glob.glob(D+'*.json'))[int(sys.argv[1])::int(sys.argv[2])]
    else:F=sys.argv[1:]
    for id in F:
        a=paint(id)
        if os.environ.get('RAW'):Image.fromarray(a).save('/tmp/m_%s.png'%id)
        im=smooth(a,2);im.save(OUT+id+'.webp',quality=86,method=4);print(id,im.size,os.path.getsize(OUT+id+'.webp')//1024)
