# the land under the world map: sea, coast, six areas, cliffs, the two cut-away caverns, water and roads
import numpy as np,json
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter
W,H=2400,1560;hx=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5));Y,X=np.mgrid[0:H,0:W].astype(np.float32)
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]],np.float32)/16.;BY=np.tile(B4,(H//4+1,W//4+1))[:H,:W]
import numba as nb
@nb.njit(parallel=True,fastmath=True,cache=True)
def _vn(g,fx,fy):
    h,w=fx.shape;o=np.empty((h,w),np.float32)
    for y in nb.prange(h):
        for x in range(w):
            a,b=fx[y,x],fy[y,x];ix=int(np.floor(a));iy=int(np.floor(b));tx=a-ix;ty=b-iy;tx=tx*tx*(3-2*tx);ty=ty*ty*(3-2*ty);i0=iy%97;i1=(iy+1)%97;j0=ix%97;j1=(ix+1)%97
            o[y,x]=(g[i0,j0]*(1-tx)+g[i0,j1]*tx)*(1-ty)+(g[i1,j0]*(1-tx)+g[i1,j1]*tx)*ty
    return o
def vn(seed,fx,fy):return _vn(np.random.default_rng(seed).random((97,97)).astype(np.float32),np.asarray(fx,np.float32),np.asarray(fy,np.float32))
def noise(seed,sx,sy=None):sy=sy or sx;return .55*vn(seed,X/sx,Y/sy)+.29*vn(seed+1,X/sx*2.3,Y/sy*2.3)+.16*vn(seed+2,X/sx*5.1,Y/sy*5.1)
def ramp(cols,v,dz=.35):n=len(cols)-1;i=np.clip(np.floor(v*n+BY*dz+(1-dz)*.5),0,n).astype(int);return np.array([hx(c) for c in cols],np.uint8)[i]
wx=(noise(1,150)-.5)*120+(noise(4,38)-.5)*34;wy=(noise(7,150)-.5)*120+(noise(10,38)-.5)*34;XX,YY=X+wx,Y+wy;sx_=X+(noise(13,46)-.5)*46;sy_=Y+(noise(16,46)-.5)*40
el=lambda cx,cy,rx,ry,p=2,x=None,y=None:np.abs(((XX if x is None else x)-cx)/rx)**p+np.abs(((YY if y is None else y)-cy)/ry)**p
s_=lambda cx,cy,rx,ry,p=2:el(cx,cy,rx,ry,p,sx_,sy_)
wx2=wx+(noise(300,260)-.5)*150;wy2=wy+(noise(303,260)-.5)*130;XX,YY=X+wx2,Y+wy2
land=el(1205,775,1140,705,4.4)<1
for a in((815,1530,60,135),(1545,1540,62,120),(890,40,70,110),(1590,40,60,110),(40,765,120,58),(400,1545,90,55),(1190,1550,110,60),(2370,725,130,60),(1230,20,90,40),(2030,1560,130,55),(2360,300,60,90),(40,330,60,80),(-25,985,88,250),(2425,800,85,150)):land&=el(*a)>1
for a in((120,1500,46,20),(2330,1500,40,20),(1545,1500,34,14),(890,72,30,13),(812,1492,28,12)):land|=s_(*a)<1
land|=s_(2246,694,122,82,2.6)<1;land|=s_(2205,800,120,80)<1
cave=s_(1190,1135,322,292,2.4)<1;pit=s_(1945,1122,322,306,2.4)<1;void=s_(1945,1180,250,190,2.2)<1
from scipy.ndimage import binary_opening,binary_closing
sm=lambda M:binary_closing(binary_opening(M,np.ones((7,7),bool)),np.ones((7,7),bool))
cave,pit,void=sm(cave)&land,sm(pit)&land,sm(void)&land;up=land&~cave&~pit
# areas: 1 Briarwood, 2 Ridge, 3 Loomdeep, 4 Ghostwood, 5 Sunhold, 6 Starfall
jx=vn(350,X/1.7,Y/1.7)-.5;jy=vn(351,X/1.7,Y/1.7)-.5;bx=X+(noise(20,120)-.5)*150+(noise(360,14)-.5)*34+jx*22;by=Y+(noise(23,120)-.5)*150+(noise(363,14)-.5)*34+jy*22
AN={1:[(430,1130),(250,1010),(700,1200),(600,935),(420,960)],2:[(450,350),(690,585),(180,540),(800,300),(420,610)],3:[(1190,1135),(1000,960),(1400,1300),(960,1350),(1400,960)],4:[(1230,350),(1100,600),(1340,650),(1010,230),(1480,300),(985,400),(960,520)],5:[(1990,370),(1700,640),(2230,600),(1750,150),(2200,150)],6:[(1945,1150),(1750,1010),(2200,1000),(1720,1350),(2200,1350),(2040,860)]}
area=(1+np.argmin([np.min([np.hypot(bx-p,by-q) for p,q in L],0)-(22 if k==2 else 0) for k,L in AN.items()],0)).astype(np.int8)
P1=(s_(470,395,398,330,3)<1)&land;P2=(s_(520,215,372,165,3)<1)&P1;K1=(s_(1235,300,190,165,2.6)<1)&land;S1=(s_(1985,375,335,258,3.2)<1)&land
P1,P2,K1,S1=(sm(q)&land for q in(P1,P2,K1,S1))
def below(M):   # how far each pixel lies under the lower edge of M
    y=np.where(M,Y,-1e6);y=np.maximum.accumulate(y,0);return np.where(M,0,Y-y)
RM={1:['#173522','#234c2a','#336532','#4a803c','#6a9c48','#92b85c'],2:['#46535f','#586670','#6c7a80','#82908e','#9aa6a0','#b4beb4'],3:['#262c42','#333b56','#434d6c','#566284','#6c799c'],4:['#1f163e','#2c2052','#3b2c68','#4d3b80','#614d98','#7862ac'],5:['#2c2848','#3a3560','#4c4676','#5e588a'],6:['#0d0d2a','#16173f','#212356','#2f326e','#424689']}
SNOW=['#9db4c6','#b8cad8','#d2dfe8','#e8f0f4','#f8fbfc'];SUN=['#87934a','#a2aa56','#bcbc68','#d2cc80','#e6dc9a','#f6eeb8'];LF=['#0c1330','#121d42','#1a2a56','#24386c','#304a84'];PF=['#0b0b26','#14143a','#1e1f50','#2b2d68','#3c3f82']
a=np.zeros((H,W,3),np.uint8)
# sea
ds=edt(~land).astype(np.float32);n1=noise(30,70,34);a[:]=ramp(['#5cb8b4','#3a96a6','#2a7596','#205a84','#1a4470','#15345c','#112a4e'],np.clip((ds/120)**.55*.95+(n1-.5)*.35,0,1),.8)
wv=np.sin(Y*.42+3.2*noise(33,60,20)*6)+.8*(noise(36,24,6)-.5);q=(wv>1.12)&(ds>18);a[q]=(a[q]*.80+np.array(hx('#7cc4d0'))*.20).astype(np.uint8)
f1=ds+(noise(39,14)-.5)*7;a[(~land)&(f1<3.2)]=hx('#eaf6ee');a[(~land)&(f1>7)&(f1<8.6)&(noise(42,26)>.45)]=hx('#a8dcd8')
# ground
n2=noise(50,95);n3=noise(53,22);n4=noise(56,6);v=np.clip((n2*.55+n3*.32+n4*.13-.5)*2.0+.46,0,1)
for k in(1,2,3,4,5,6):
    q=up&(area==k);a[q]=ramp(RM[k],v,.30)[q]
q=P2|(P1&(noise(60,60)>.60));a[q]=ramp(SNOW,np.clip(v*.8+.25,0,1),.3)[q]
q=S1;a[q]=ramp(SUN,np.clip(v+.05,0,1),.3)[q]
q=cave;a[q]=ramp(LF,v,.3)[q]
q=pit&~void;a[q]=ramp(PF,v,.3)[q]
# sand along the coast of the green land
q=up&(edt(land)<9+6*n3)&(area==1);a[q]=ramp(['#b89a5c','#d4b872','#ecd690'],n3)[q]
# glowing veins in the black glass
def veins(M,col,sd,s=60,w=.012):
    n=noise(sd,s);e=np.abs(n-.5);q=M&(e<w);a[q]=(a[q]*.45+np.array(hx(col))*.55).astype(np.uint8);q=M&(e<w*.45);a[q]=hx(col)
veins(((pit&~void)|(up&(area==6))),'#6a4ab4',84,.009)
# the void: stars and a glow round the Last Star
r_=np.hypot(X-1945,(Y-1210)/.78);g=np.clip(1-r_/250,0,1);vv=ramp(['#04040f','#080820','#0f0f34','#1c1a50','#34286e','#5c3c8c','#9a62a4','#e0a0a8','#ffe0a8'],np.clip(g**1.5*.80+(noise(73,60)-.5)*.35*(.4+g),0,1),.9);a[void]=vv[void]
r=np.random.default_rng(3)
for _ in range(420):
    x,y=int(r.integers(1690,2222)),int(r.integers(985,1385))
    if void[y-2:y+3,x-2:x+3].all():
        c=hx(('#ffffff','#cfd8ff','#ffe9a8')[_%3]);a[y,x]=c
        if r.random()<.14:a[y-1:y+2,x]=c;a[y,x-1:x+2]=c
def cliff(M,L,d,cols,rim,sd,sh=9,ragged=5,strata=0.,mark=None):   # a rock wall under the lower edge of M, painted on L
    b=below(M);dd=d+(vn(sd,X/9,Y*0)-.5)*ragged*2;q=L&(b>0)&(b<=dd);t=b/d;c=.5*vn(sd+1,X/7,Y/26)+.3*vn(sd+2,X/2.6,Y/12)+.2*vn(sd+3,X/22,Y/5);a[q]=ramp(cols,np.clip(.95-t*.75+(c-.5)*1.1+strata*np.sin(Y*.9),0,1),.3)[q]
    s=L&(b>dd)&(b<dd+sh);a[s]=(a[s]*.55).astype(np.uint8);e=M&(np.roll(b,-1,0)==1);
    for k in(0,1,2):z=np.roll(e,-k,0)&M;a[z]=hx(rim[min(k,len(rim)-1)])
    return q
ROCK=['#1c2130','#2e3646','#465160','#626e7a','#838f96','#a8b2b4']
cl=np.zeros((H,W),bool)
cl|=cliff(P2,land&~P2,30,ROCK,['#ffffff','#f0f6fa'],80)
cl|=cliff(P1,land&~P1,40,ROCK,['#c4cec8','#a4b0aa'],84)
cl|=cliff(K1,land&~K1,26,['#120c26','#1f163c','#2f2354','#43346e','#5a4888'],['#9a84cc','#7862ac'],88)
cl|=cliff(S1,land&~S1,34,['#7a5c50','#a08672','#c8b49a','#e8dcc4','#fffaf0'],['#fff8d8','#f0dc8c'],92,strata=.05)
cl|=cliff(up|~land,cave,50,['#080c1c','#101830','#1b2644','#2a385c','#3e5078'],['#8a98b8','#66749a'],96)
names=cliff(up|~land,pit,64,['#06061a','#0e0e2c','#181942','#25275a','#363a74'],['#7a7ec0','#5a5ea4'],100);cl|=names
cl|=cliff(~void,void,34,['#04040e','#0a0a20','#121232','#1e1f4a','#2c2e64'],['#c08ae8','#5a4a9c'],104,sh=0)
cl|=cliff(land,~land,13,['#4a4238','#6a5c48','#8c7a5c','#b09c74'],['#e4d29c','#c8b480'],108,sh=0,ragged=2)
# names of the thieves, scratched into the wall of the pit
b=below(up|~land)
for _ in range(5200):
    x,y=int(r.integers(1640,2270)),int(r.integers(790,1010));L=int(r.integers(4,13))
    if names[y,x:x+L].all() and 6<b[y,x]<56 and int(b[y,x])%6==0:
        for i in range(L):
            if r.random()<.78:a[y,x+i]=hx('#8f94dc' if _%9 else '#ffe08a')
# the deep shaft under Threadwell
SHX,SHY=1190,1090;sh=((X-SHX)/98)**2+((Y-SHY)/50)**2;q=(sh<1)&cave;wall=q&((((X-SHX)/98)**2+((Y-46-SHY)/50)**2)>1);a[q]=ramp(['#02030a','#050816','#0a1024'],np.clip(1.3-sh*.6-(Y-SHY)/80,0,1)*.6)[q];dp=np.clip((Y-(SHY-50*np.sqrt(np.clip(1-((X-SHX)/98)**2,0,1))))/46,0,1);a[wall]=ramp(['#04060f','#0c1530','#1a2a50','#2e4474','#4a669c'],np.clip(.95-dp*.95+(vn(200,X/6,Y/20)-.5)*.6,0,1))[wall]
q=(sh>=1)&(sh<1.10)&cave;a[q]=hx('#6a86b8')
shaft=(sh<1.1)&cave
def curve(pts,n=14):
    P=[np.array(p,float) for p in pts];Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];o=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=Q[i:i+4]
        for u in np.linspace(0,1,n,endpoint=False):o.append(tuple(.5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3)))
    return o+[tuple(P[-1])]
def dline(paths):
    im=Image.new('1',(W,H),1);d=ImageDraw.Draw(im)
    for p in paths:d.line(curve(p),fill=0)
    return edt(np.array(im)).astype(np.float32)
# the brook that starts on the ridge, falls down the cliff and mirrors the stars at Starbrook
BROOK=[(470,650),(438,700),(425,770),(395,850),(330,925),(372,1010),(420,1085),(376,1165),(384,1235),(320,1310),(215,1365),(120,1420),(20,1450)]
db=dline([BROOK])+(noise(210,16)-.5)*5;wd=5.5+np.clip((Y-700)/750,0,1)*8;wt=(db<wd)&(land|(ds<16))&~(cl&(area==1)&(Y<790)&False);bk=(db>=wd)&(db<wd+3)&land&(Y>655);a[bk]=hx('#c8b078');lake=s_(468,640,40,17)<1;wt|=lake&P1
wv=.45+.35*np.sin(Y*.55+3*noise(212,20,8)*3)+(noise(214,12,4)-.5)*.6;a[wt]=ramp(['#123a5c','#1c5678','#2c7a98','#4ca2b4','#8cd0d0'],np.clip(wv,0,1),.3)[wt]
fall=wt&cl;a[fall]=ramp(['#5ca8c4','#a4d8e4','#e4f6fa','#ffffff'],np.clip(vn(216,X/1.8,Y/9)*1.1,0,1))[fall]
for _ in range(170):
    ys=r.integers(790,1450);xs=np.where(wt[ys,60:620])[0]
    if len(xs):x=60+int(xs[r.integers(0,len(xs))]);a[ys,max(0,x-1):x+2]=hx('#d8f0f4');a[ys,x]=hx('#fff6c8')
# leech pond and mist pools
pond=s_(1448,352,52,25)<1;rim=(s_(1448,352,57,29)<1)&~pond;a[rim]=hx('#8a72c0');a[pond]=ramp(['#0e0a26','#1a1240','#2a1c5c','#46307c'],np.clip(.35+.3*np.sin(Y*.6+2*n3*6)+(n4-.5)*.8,0,1))[pond]
wt|=pond
# roads
ROADS=dict(
 b=[[(372,1200),(455,1185),(560,1175),(600,1222),(640,1222),(650,1196)],[(372,1200),(300,1195),(245,1130),(200,1040)],[(455,1185),(500,1080),(540,1000),(585,930),(625,860),(652,790),(652,740)],[(540,1000),(505,960),(498,915)],[(372,1200),(420,1270),(520,1320),(620,1345)]],
 r=[[(652,740),(640,690),(560,650),(440,625),(330,640)],[(640,690),(672,610),(716,585)],[(560,650),(545,560),(540,480)],[(330,640),(230,560),(180,455)],[(180,455),(235,390),(300,350)],[(540,480),(590,410),(648,372)],[(648,372),(735,392),(790,480),(800,600),(822,700)]],
 l=[[(822,700),(868,800),(905,850),(975,900),(1000,960)],[(1000,960),(1075,985),(1095,1040)],[(1000,960),(985,1060),(960,1150),(975,1235)],[(975,1235),(1060,1290),(1130,1355)],[(1130,1355),(1260,1350),(1385,1300)],[(1385,1300),(1330,1200),(1335,1130),(1400,1092)],[(1400,1010),(1420,960),(1405,905),(1372,830),(1330,760)]],
 g=[[(1330,760),(1290,690),(1180,680),(1090,660),(1040,590),(1036,500),(1034,412)],[(1290,690),(1250,600),(1235,520),(1235,420),(1235,350)],[(1250,600),(1370,580),(1465,555)],[(1465,555),(1492,470),(1450,392)],[(1492,470),(1545,390),(1535,300),(1478,248)],[(1465,555),(1560,600),(1640,665)]],
 s=[[(1640,665),(1720,640),(1762,600),(1772,560)]],
 h=[[(1772,560),(1800,500),(1900,440),(1990,420),(1990,350)],[(1900,440),(1840,410),(1790,400)],[(1840,410),(1815,320),(1812,240)],[(1900,440),(1890,520)],[(1990,420),(2080,430),(2160,480)],[(2080,430),(2170,340),(2215,290)],[(2080,430),(2200,420),(2272,410)],[(1990,420),(2030,510),(2050,590)]],
 s2=[[(2050,634),(2075,690),(2150,740),(2240,744)]],f=[[(2240,744),(2196,772),(2120,790),(2140,868),(2150,930)],[(2120,790),(2040,776)],[(2150,930),(2230,990)],[(1960,790),(1880,850),(1800,905),(1745,965),(1735,1010)]])
RC=dict(s2=(['#9a8a7c','#b8a892','#d4c6aa','#ece0c4'],'#3a3454',5.5),b=(['#7c5834','#a07848','#c49c64','#dcbc84'],'#4a3a24',6),r=(['#8c8a80','#a8a698','#c4c2b0','#dcdac8'],'#4c5460',5.5),l=(['#5a6e96','#748ab0','#92a8c8','#b4c8dc'],'#141e3c',5),g=(['#6c5c94','#8876b0','#a694cc','#c4b4e4'],'#1a1238',5.5),s=(['#9a8a7c','#b8a892','#d4c6aa','#ece0c4'],'#3a3454',5.5),h=(['#d8c8a4','#ece0c0','#f8f0d8','#fffcee'],'#a08848',7),f=(['#6a56b0','#8c74d0','#b49cec','#dcccff'],'#0c0a24',5))
road=np.zeros((H,W),bool);rn=(noise(220,13)-.5)*5;tex=noise(223,16);stair=np.zeros((H,W),bool)
for k,L in ROADS.items():
    c,e,w=RC[k];d=dline(L)+rn;q=(d<w)&land&~void&~wt&~shaft;z=(d>=w)&(d<w+1.8)&land&~void&~wt&~shaft&~road;a[z]=hx(e);v_=np.clip((tex-.5)*2.2+.5,0,1)
    if k=='h':v_=np.where(((X+(Y//7%2)*5)%10<1)|(Y%7<1),.2,v_*.5+.5)
    a[q]=ramp(c,v_,.3)[q];s=q&cl;v_=np.where(Y%5<1.5,.05,.55+.35*(tex-.3));a[s]=ramp(c,np.clip(v_,0,1),0)[s];stair|=s;road|=q
# plaza tiles in the city and flat courts
def court(cx,cy,rx,ry,cols,edge,tile=9):
    e=((X-cx)/rx)**2+((Y-cy)/ry)**2;q=e<1;ring=(e>.80)&q;v_=np.where((np.hypot((X-cx)/rx*ry,Y-cy)%tile<1.3)|(np.abs((np.arctan2(Y-cy,(X-cx)/rx*ry)*6/np.pi*2)%1-.0)<.05),.1,.55+.4*(tex-.3));a[q]=ramp(cols,np.clip(v_,0,1),.2)[q];a[ring&(e>.93)]=hx(edge);road[q]=True
court(1990,412,74,34,['#c8b48c','#e4d4ac','#f6ecd0','#fffdf0'],'#d09a30');court(1236,440,58,28,['#4a3c74','#64549a','#8270b8','#a090d4'],'#2a1e50')
for cx,cy,cs,ed in((498,872,['#1c2c1c','#28402a','#38543a','#4c6a44'],'#182418'),(648,330,['#5c6874','#788490','#98a4ac','#b8c2c6'],'#46525e'),(1400,1050,['#1a2038','#28304e','#3a4468','#4e5a80'],'#141a30'),(1475,206,['#2c2050','#40306c','#584488','#7460a4'],'#1c1238'),(2240,700,['#c8b48c','#e4d4ac','#f6ecd0','#fffdf0'],'#d09a30')):court(cx,cy,78,35,cs,ed)
np.savez_compressed('out/masks.npz',land=land,cave=cave,pit=pit,void=void,up=up,P1=P1,P2=P2,K1=K1,S1=S1,cl=cl,wt=wt,road=road,shaft=shaft,area=area,stair=stair)
Image.fromarray(a).save('out/base.png')
