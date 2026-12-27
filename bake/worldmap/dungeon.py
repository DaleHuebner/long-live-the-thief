# the six dungeons that lead to the bosses. usage: python3 dungeon.py 1 2 3 ...  -> out/dungeon<n>.png (900x820)
import sys,json,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt,binary_opening
import land_map_util as U
W,H=900,820;Y,X=np.mgrid[0:H,0:W].astype(np.float32);hx=U.hx;BY=np.tile(U.B4,(H//4+1,W//4+1))[:H,:W]
vn=U.vn;noise=lambda sd,sx,sy=None:.55*vn(sd,X/sx,Y/(sy or sx))+.29*vn(sd+1,X/sx*2.3,Y/(sy or sx)*2.3)+.16*vn(sd+2,X/sx*5.1,Y/(sy or sx)*5.1)
def ramp(c,v,dz=.35):n=len(c)-1;i=np.clip(np.floor(v*n+BY*dz+(1-dz)*.5),0,n).astype(int);return np.array([hx(q) for q in c],np.uint8)[i]
TH={1:dict(wob=16,bg=['#0a120e','#101c14','#16261a'],wall=['#2a1c14','#3e2a1c','#573b26','#74512f'],rim=['#1e3a22','#2e5630','#457a3e'],fl=['#2c3a22','#3a4c2a','#4a5e34','#5c7440'],torch='y',tl='#ffd070'),
2:dict(wob=15,bg=['#10151e','#18202c','#202a38'],wall=['#2c3644','#3e4a5a','#566474','#748292'],rim=['#a8bccc','#cadae6','#eef6fa'],fl=['#4a5866','#5c6c7a','#72828e','#8e9ea8'],torch='y',tl='#ffd070'),
3:dict(wob=15,bg=['#060a18','#0a1022','#10182e'],wall=['#141c36','#1e2a4c','#2c3c66','#3e5282'],rim=['#2c4a72','#3e6694','#5c8cba'],fl=['#1c2a4c','#263860','#324874','#425c8a'],torch='b',tl='#70c8ff'),
4:dict(wob=0,bg=['#0c0818','#120d22','#19122e'],wall=['#241a3e','#32265a','#443674','#5a4a90'],rim=['#54407e','#6e56a0','#907ac4'],fl=['#33284f','#403364','#4f407a','#625294'],torch='p',tl='#d090ff'),
5:dict(wob=0,bg=['#171420','#1f1b2c','#282338'],wall=['#a08c74','#c8b494','#e6d6b4','#fbf0d6'],rim=['#b8801e','#e8b034','#ffe070'],fl=['#c0ae88','#d4c4a0','#e6dabc','#f6eed8'],torch='y',tl='#ffe080'),
6:dict(wob=5,bg=['#05040f','#090818','#0e0d26'],wall=['#141638','#1e2250','#2c326c','#404a8c'],rim=['#6a56b0','#8c74d0','#b49cec'],fl=['#2a2c58','#363a6c','#444a82','#565e9a'],torch='p',tl='#c090ff')}
E_=lambda cx,cy,rx,ry:('e',cx,cy,rx,ry)
R_=lambda x0,y0,x1,y1:('r',x0,y0,x1,y1)
D={
1:dict(rooms=dict(A=E_(450,706,110,46),B=E_(172,618,128,60),C=E_(182,418,142,44),D=E_(736,632,124,58),E=E_(476,440,118,58),F=E_(764,424,84,40),Z=E_(500,196,232,104)),
 path=[[(450,740),(450,800)],[(450,706),(300,690),(172,630)],[(150,600),(120,500),(150,420)],[(450,706),(600,690),(736,640)],[(180,418),(476,440)],[(476,440),(764,430)],[(764,424),(800,330),(720,240),(600,200)]],gate=(450,790)),
2:dict(rooms=dict(A=E_(744,694,112,48),B=E_(470,650,132,64),C=E_(196,430,150,74),D=E_(160,682,112,52),E=E_(540,436,132,62),F=E_(806,430,72,40),Z=E_(450,186,236,102)),
 path=[[(744,720),(752,800)],[(744,694),(470,660)],[(470,660),(160,690)],[(440,640),(330,560),(220,450)],[(196,440),(540,440)],[(540,440),(806,436)],[(806,430),(826,320),(760,230),(600,196)]],gate=(752,790)),
3:dict(rooms=dict(A=E_(150,176,118,50),B=E_(470,170,142,58),C=E_(762,310,112,74),D=E_(776,120,96,44),E=E_(450,390,196,64),F=E_(116,430,82,40),Z=E_(440,648,264,112)),
 path=[[(150,176),(150,90)],[(150,186),(470,180)],[(470,180),(660,240),(762,310)],[(762,310),(790,210),(776,130)],[(762,320),(620,390),(450,392)],[(450,392),(260,400),(116,436)],[(116,430),(104,530),(190,610),(300,640)]],gate=(150,104),pits=[E_(450,346,170,22),E_(450,440,170,20)]),
4:dict(rooms=dict(A=R_(330,650,570,756),B=R_(48,612,268,742),C=R_(632,612,852,742),D=R_(48,400,232,520),E=R_(310,420,590,558),F=R_(668,392,840,482),Z=R_(212,120,688,322)),
 path=[[(450,740),(450,806)],[(330,700),(260,700)],[(570,700),(640,700)],[(158,620),(158,520),(158,500)],[(712,640),(712,536),(560,536)],[(200,470),(320,470)],[(560,462),(700,462)],[(450,430),(450,300)]],gate=(450,796)),
5:dict(rooms=dict(A=E_(152,716,112,46),B=R_(44,410,216,610),C=E_(196,216,150,72),D=E_(464,142,86,38),E=E_(742,206,132,70),F=E_(790,424,72,38),Z=E_(478,430,196,104),G=E_(478,692,104,44)),
 path=[[(152,740),(152,806)],[(140,700),(140,590)],[(130,430),(150,240)],[(196,206),(464,150)],[(330,230),(742,226)],[(760,210),(790,424)],[(790,424),(600,428)],[(478,430),(478,692)]],gate=(152,796)),
6:dict(rooms=dict(A=E_(450,716,106,44),B=E_(160,642,126,60),C=E_(150,412,124,60),D=E_(446,560,98,42),E=E_(230,176,148,64),F=E_(520,150,78,36),Z=E_(612,372,224,116)),
 path=[[(450,730),(450,800)],[(450,716),(160,650)],[(150,640),(130,540),(150,420)],[(450,716),(446,560)],[(150,412),(190,290),(230,190)],[(230,176),(520,156)],[(520,150),(600,230),(612,330)]],gate=(450,790))}
FT=json.load(open('out/foot.json'));FT.update(json.load(open('out/foot_foes.json')));IM={}
def spr(n):
    if n not in IM:IM[n]=np.array(Image.open(f'out/{n}.png').convert('RGBA'))
    return IM[n]
HW=30
def build(k):
    T=TH[k];S=D[k];g=np.random.default_rng(100+k);w=T['wob'];sm=30 if k<4 else 26
    XX=X+(noise(1+k,46)-.5)*w*2+(noise(5+k,13)-.5)*w*.55;YY=Y+(noise(9+k,46)-.5)*w*2+(noise(13+k,13)-.5)*w*.55
    def shape(s,p=0,A=XX,B=YY):
        if s[0]=='e':return ((A-s[1])/(s[3]+p))**2+((B-s[2])/(s[4]+p))**2<1
        return (A>=s[1]-p)&(A<s[3]+p)&(B>=s[2]-p)&(B<s[4]+p)
    def seg(L,A=XX,B=YY):
        d=np.full((H,W),1e9,np.float32)
        for (x0,y0),(x1,y1) in zip(L,L[1:]):
            dx,dy=x1-x0,y1-y0;t=np.clip(((A-x0)*dx+(B-y0)*dy)/(dx*dx+dy*dy+1e-6),0,1);d=np.minimum(d,np.hypot(A-x0-t*dx,(B-y0-t*dy)*1.15))
        return d
    room=np.zeros((H,W),bool);cor=np.zeros((H,W),bool)
    for s in S['rooms'].values():room|=shape(s)
    for L in S['path']:cor|=seg(L)<(13 if k!=6 else 11)
    fl=room|cor;fl[:6]=fl[-4:]=False;fl[:,:4]=fl[:,-4:]=False;fl=binary_opening(fl,np.ones((5,5),bool))
    pit=np.zeros((H,W),bool)
    for s in S.get('pits',[]):pit|=shape(s)
    pit&=fl
    a=np.zeros((H,W,3),np.uint8);void=k==6
    n1=noise(30,90);n2=noise(33,22);n3=noise(36,6)
    if void:
        r=np.hypot(X-612,(Y-330)/.8);v=np.clip(1-r/430,0,1);a[:]=ramp(['#04040f','#080820','#100f36','#201a56','#3a2a74','#603c90','#8e58a2'],np.clip(v**1.5*.85+(n1-.5)*.3*(.4+v),0,1),.9)
        for _ in range(520):x,y=int(g.integers(4,W-4)),int(g.integers(4,H-4));a[y,x]=hx('#d8d0ff' if _%6 else '#ffe08a')
        for _ in range(26):x,y=int(g.integers(6,W-6)),int(g.integers(6,H-6));a[y-1:y+2,x]=hx('#c8b8ff');a[y,x-1:x+2]=hx('#c8b8ff')
    else:a[:]=ramp(T['bg'],np.clip((n1*.6+n2*.4-.5)*2+.5,0,1),.8)
    fl0=fl&~pit
    # height of the wall above each floor edge (or the cliff under a floating platform)
    dn=np.full((H,W),999,np.int32)
    if void:
        c=np.full(W,999)
        for y in range(H):c=np.where(fl[y],0,c+1);dn[y]=c
        face=(~fl)&(dn<=26);v=1-dn/26.;tx=np.clip(.15+.75*v+(noise(60,7,40)-.5)*.6,0,1)
    else:
        c=np.full(W,999)
        for y in range(H-1,-1,-1):c=np.where(fl[y],0,c+1);dn[y]=c
        face=(~fl)&(dn<=HW);v=dn/HW
        if k in(4,5):  # cut blocks
            row=(dn//8);bx=(X+row*9)%18;tx=np.where((dn%8==0)|(bx<1),.05,.5+(vn(77,np.floor((X+row*9)/18)+.5,row+.5)-.5)*.35+.15*v)
        else:tx=np.clip(.12+.5*v+(noise(60,9,34)-.5)*1.0,0,1)
    a[face]=ramp(T['wall'],np.clip(tx,0,1),.35)[face]
    if not void:
        solid=~(fl|face);d2=edt(solid);q=solid&(d2<=7);a[q]=ramp(T['rim'],np.clip(1-(d2-1)/7+(n3-.5)*.5,0,1),.4)[q];q=solid&(d2<=1);a[q]=hx(T['bg'][0]);q=solid&(d2>7)&(d2<=8.4);a[q]=hx(T['bg'][0])
        q=face&(dn>=HW-1);a[q]=hx('#7a5210' if k==5 else T['bg'][0])
        q=solid&(d2>9);a[q]=(a[q]*np.clip(1.25-d2[q,None]/170,.55,1.2)).clip(0,255).astype(np.uint8)
        if k==5:q=face&(dn>=22)&(dn<=25);a[q]=ramp(T['rim'],np.clip(n3,0,1))[q]
    else:
        ed=edt(fl)
    # floor
    v=np.clip((n1*.45+n2*.35+n3*.2-.5)*1.9+.48,0,1)
    if k in(4,5):
        s=20;chk=((X//s+Y//(s*.6))%2);v=.30+.34*chk+(vn(80,X//s+.5,Y//(s*.6)+.5)-.5)*.3;v=np.where((X%s<1)|(Y%(s*.6)<1),.02,v)
        if k==4:v=np.where(noise(90,40)>.68,v*.6,v)
    a[fl]=ramp(T['fl'],np.clip(v,0,1),.35)[fl]
    if k==1:q=fl&(noise(95,30)>.60);a[q]=ramp(['#2e5a2c','#467c36','#649a44'],n2,.4)[q]
    if k==2:q=fl&(noise(95,44)>.60);a[q]=ramp(['#a8bccc','#c8d8e4','#e8f2f8'],n2,.4)[q]
    if k==3:q=fl&(noise(95,34)>.66);a[q]=ramp(['#16223e','#1e2c50','#283a62'],n2,.4)[q]
    if k==6:q=fl&(vn(96,X/1.0,Y/1.0)>.985);a[q]=hx('#9a8af0')
    if k==4:   # purple carpet up to the throne and along the hall
        for x0,y0,x1,y1 in((436,128,464,322),(436,424,464,556),(436,652,464,770)):
            q=fl&(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1);a[q]=ramp(['#4a1c70','#5e2890','#7438a8'],n3)[q];q&=(X<x0+2)|(X>=x1-2);a[q]=hx('#e8b034')
    if k==5:
        cx,cy,rx,ry=S['rooms']['Z'][1:];e=np.sqrt(((X-cx)/rx)**2+((Y-cy)/ry)**2);q=fl&(np.abs(e-.9)<.018)|fl&(np.abs(e-.55)<.014);a[q]=hx('#d89a2c')
    # soft shade under the walls and round the edge
    if not void:
        up=np.full((H,W),999);c=np.full(W,999)
        for y in range(H):c=np.where(fl[y],c+1,0);up[y]=c
        d3=edt(fl);k_=np.clip((10-up)/10.,0,1)*.42+np.clip((6-d3)/6,0,1)*.22;q=fl;s_=np.clip(np.floor(k_*7+BY*.9)/7,0,.7)[...,None];a[q]=(a[q]*(1-s_[q])).astype(np.uint8)
    else:
        q=fl&(ed<=2);a[q]=hx(T['rim'][2]);q=fl&(ed>2)&(ed<=4);a[q]=hx(T['rim'][0])
    # deep holes
    if pit.any():
        c=np.full(W,999);pu=np.zeros((H,W),int)
        for y in range(H):c=np.where(pit[y],c+1,0);pu[y]=c
        a[pit]=hx('#04060f');q=pit&(pu<=12);a[q]=ramp(T['wall'][:3],np.clip(.75-pu/14+(n3-.5)*.4,0,1),.4)[q];e=edt(~pit);q=(e>0)&(e<=1.5)&fl;a[q]=hx(T['rim'][1])
    items=[];lights=[];after=[]
    def put(n,x,y,flip=False,sh=1.,light=None,z=0,alpha=1.,tint=None,up_=0):
        A=spr(n);fx,fy=FT[n] if n in FT else(A.shape[1]//2,A.shape[0]-4)
        if flip:A=A[:,::-1];fx=A.shape[1]-fx
        items.append((y+z,A,int(round(x-fx)),int(round(y-fy-up_)),x,y,sh,alpha,tint))
        if light:
            for l in(light if isinstance(light,list) else [light]):lights.append((x+l[0],y+l[1],l[2],l[3],l[4] if len(l)>4 else .5))
    def torch(x,y,c=None):c=c or T['torch'];put('dg_torch_'+c,x,y,light=(0,-28,54,{'y':'#ffc860','b':'#70c8ff','p':'#c880ff'}[c],.6))
    def boss(n,x,y,**o):put('boss_'+n,x,y,**o)
    def foe(n,x,y,flip=False,**o):put('foe_'+n,x,y,flip=flip,**o)
    RED='#ff4838'
    def danger(q,edge=True,k_=.42):   # red marks: where an attack lands
        q=q&fl&~pit;st=((X+Y)%8<4);c=np.array(hx(RED),np.float32);kk=np.where(st,k_,k_*.55)[...,None];a[q]=(a[q]*(1-kk[q])+c*kk[q]).astype(np.uint8)
        if edge:e=q&(edt(np.pad(q,1))[1:-1,1:-1]<=1.6);a[e]=hx('#ff8068')
    ell=lambda cx,cy,rx,ry:((X-cx)/rx)**2+((Y-cy)/ry)**2
    def line_(x0,y0,x1,y1,w):return seg([(x0,y0),(x1,y1)],X,Y)<w
    def star(cx,cy,r,sq=.55,rot=-90):
        im=Image.new('L',(W,H));p=[]
        for i in range(10):t=np.radians(rot+i*36);q=r if i%2==0 else r*.45;p.append((cx+np.cos(t)*q,cy+np.sin(t)*q*sq))
        ImageDraw.Draw(im).polygon(p,fill=255);return np.array(im)>0
    def layer(fn):im=Image.new('RGBA',(W,H),(0,0,0,0));fn(ImageDraw.Draw(im));after.append(np.array(im))
    def ground(fn):im=Image.new('RGBA',(W,H),(0,0,0,0));fn(ImageDraw.Draw(im));A=np.array(im);q=(A[...,3]>0)&fl;kk=A[...,3:]/255.;a[q]=(a[q]*(1-kk[q])+A[...,:3][q]*kk[q]).astype(np.uint8)
    def thorns(x0,y0,x1,y1,n):   # a row of roots breaking out of the floor
        for i in range(n):
            t=(i+.5)/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;hh=9+int(g.integers(0,6))
            def f(d,x=x,y=y,hh=hh):
                d.polygon([(x-4,y+1),(x+4,y+1),(x+int(g.integers(-3,4)),y-hh)],fill=(40,24,16,255));d.polygon([(x-2,y),(x+2,y),(x,y-hh+3)],fill=(150,104,56,255));d.line([(x-1,y-1),(x-1,y-hh+5)],fill=(206,160,96,255))
            im=Image.new('RGBA',(W,H),(0,0,0,0));f(ImageDraw.Draw(im));b=im.getbbox();c=np.array(im.crop(b));items.append((y,c,b[0],b[1],x,y,0,1.,None))
    def rock(x,y,u):   # a boulder on its way down, with its mark on the floor
        if u:
            for dx,l in((-7,16),(0,24),(7,14)):layer(lambda d,dx=dx,l=l:d.line([(x+dx,y-u-30),(x+dx,y-u-30-l)],fill=(235,245,255,200)))
        danger(ell(x,y,21,10)<1);put('dg_boulder',x,y,up_=u,sh=0)
    def ringroots(cx,cy,rx,ry,n):
        for i in range(n):t=2*np.pi*i/n;x,y=cx+np.cos(t)*rx,cy+np.sin(t)*ry;thorns(x,y,x+.1,y,1)
    ns=dict(locals());ns.update(np=np,ImageDraw=ImageDraw,noise=noise,X=X,Y=Y,hx=hx);LAY[k](ns)
    put(f'dg_gate{k}',*S['gate'],light=[(-27,-34,20,'#b060ff',.5),(27,-34,20,'#b060ff',.5)],z=2)
    # paint
    def shadow(x,y,w_,s):
        rx=w_*.44;ry=max(3,rx*.36);q=((X-x-rx*.12)/rx)**2+((Y-y)/ry)**2<1;q&=fl;a[q]=(a[q]*(1-.40*s)).astype(np.uint8)
    def halo(x,y,r,c,kk):
        x0,x1,y0,y1=int(max(0,x-r)),int(min(W,x+r)),int(max(0,y-r)),int(min(H,y+r))
        if x1<=x0 or y1<=y0:return
        v=np.clip(1-np.hypot(X[y0:y1,x0:x1]-x,(Y[y0:y1,x0:x1]-y)/.86)/r,0,1)**1.35*kk;s=np.clip(np.floor(v*9+BY[y0:y1,x0:x1]*.95)/9,0,1)[...,None];z=a[y0:y1,x0:x1].astype(np.float32);a[y0:y1,x0:x1]=np.clip(z*(1-s*.5)+np.array(hx(c),np.float32)*s*.62,0,255).astype(np.uint8)
    for i in items:
        if i[6]>0:shadow(i[4],i[5],i[1].shape[1],i[6])
    for y_,A,x0,y0,x,y,sh,al,ti in sorted(items,key=lambda q:q[0]):
        yy0,xx0=max(0,y0),max(0,x0);y1,x1=min(H,y0+A.shape[0]),min(W,x0+A.shape[1])
        if y1<=yy0 or x1<=xx0:continue
        Q=A[yy0-y0:y1-y0,xx0-x0:x1-x0];q=Q[...,3]>127;c=Q[...,:3].astype(np.float32)
        if ti is not None:c=c*(1-ti[1])+np.array(hx(ti[0]),np.float32)*ti[1]
        if al<1:c=c*al+a[yy0:y1,xx0:x1]*(1-al)
        a[yy0:y1,xx0:x1][q]=c.astype(np.uint8)[q]
    for A in after:kk=A[...,3:]/255.;a=(a*(1-kk)+A[...,:3]*kk).astype(np.uint8)
    for l in lights:halo(*l)
    for q,c,s in ns.get('fog',[]):
        kk=(np.clip(np.floor(q*s*8+BY*.95)/8,0,.80)*(fl|face))[...,None];a=(a*(1-kk)+np.array(hx(c),np.float32)*kk).astype(np.uint8)
    Image.fromarray(a).save(f'out/dungeon{k}.png')
from types import SimpleNamespace as NS
LAY={}
def lay(k):
    def f(fn):LAY[k]=lambda d:(fn(NS(**d),d));return fn
    return f
@lay(1)
def d1(o,d):
    p,foe,ell=o.put,o.foe,o.ell
    for x,y in((372,690),(528,690)):o.torch(x,y)
    foe('briar-boar',402,722);foe('briar-boar',498,716,True)
    # B: rings that close
    for cx,cy,r in((130,622,38),(214,640,34)):o.danger((ell(cx,cy,r,r*.52)<1)&(ell(cx,cy,r*.52,r*.27)>1));o.ringroots(cx,cy,r,r*.52,14)
    foe('briar-boar',216,598,True);o.torch(92,588)
    # C: lines of thorns down the hall
    for y in(404,432):o.danger((abs(o.Y-y)<7)&(o.X>58)&(o.X<300))
    o.thorns(76,404,286,404,16);o.thorns(76,434,286,434,16);foe('thorn-slinger',70,420);foe('thorn-slinger',66,444);p('dg_root1',318,420,z=-6)
    # D: the sleeping den
    p('dg_chest',806,622);foe('goldhorn-ram',700,626);foe('goldhorn-ram',752,664,True);foe('candle-wisp',738,602,light=(0,-22,44,'#ffe890',.65));foe('mossback-toad',666,662,sh=.8);p('rock1_1',832,654)
    # E: ring, then a line where you step
    o.danger((ell(456,446,46,24)<1)&(ell(456,446,24,12)>1));o.ringroots(456,446,46,24,16);o.danger(o.line_(420,476,570,424,7)&(ell(456,446,48,25)>1));o.thorns(506,447,566,426,6);foe('thorn-slinger',402,470);foe('briar-boar',540,470,True)
    # F: rest
    p('rg_fire',764,432,light=(0,-10,60,'#ffa040',.7));p('dg_bed',724,436);p('dg_bed',806,444,flip=True)
    # boss
    p('dg_seal',500,196,sh=0,light=(0,-2,70,'#a050ff',.5));o.boss('hollow-stag',500,196,z=6)
    o.danger((ell(500,204,150,70)<1)&(ell(500,204,112,52)>1));o.ringroots(500,204,150,70,34);o.danger(o.line_(640,248,708,268,8));o.thorns(646,250,704,267,6)
    for x,y in((330,150),(420,122),(590,122),(676,156)):p('stone1' if 0 else 'dg_root1',x,y)
    for x,y in((300,200),(712,212)):o.torch(x,y)
@lay(2)
def d2(o,d):
    p,foe,ell=o.put,o.foe,o.ell
    for x,y in((676,690),(812,690)):o.torch(x,y)
    foe('bloodmane-wolf',716,712);foe('bloodmane-wolf',790,724,True)
    for x,y,u in((420,650,24),(488,676,14),(530,652,30),(446,690,0)):o.rock(x,y,u)
    foe('crag-spitter',564,664,True);foe('crag-spitter',382,660)
    for i,x in enumerate((90,126,162,198)):p('rg_shrine',x,678+(i%2)*4,light=(0,-14,18,'#8fe8ff',.25))
    p('dg_chest',226,712);foe('quillback',112,716)
    for x,y in((92,424),(196,404),(300,430)):p('rg_lantern',x,y,light=(0,-22,34,'#ffd070',.75))
    foe('fog-caller',150,470);foe('fog-caller',250,480,True)
    for x,y,u in((500,436,20),(566,466,14),(604,440,28)):o.rock(x,y,u)
    foe('ridge-bear',462,466);p('dg_spike2',640,440)
    p('rg_fire',806,438,light=(0,-10,60,'#ffa040',.7));p('dg_bed',768,440);p('dg_bed',842,448,flip=True)
    p('dg_seal',450,190,sh=0,light=(0,-2,70,'#a050ff',.5));o.boss('gravelmane',450,190,z=6)
    for x,y,u in((330,206,22),(380,244,12),(548,232,34),(600,180,14),(322,162,0)):o.rock(x,y,u)
    for x,y in((262,176),(640,206),(500,124),(396,124)):p('dg_spike2',x,y)
    for x,y in((280,220),(652,170)):o.torch(x,y)
    f1=o.noise(500,90,36);e=lambda cx,cy,rx,ry:np.clip(1-ell(cx,cy,rx,ry),0,1)**.6;mk=lambda q:q*np.clip((f1-.2)*2.2,0,1)
    hole=lambda cx,cy,r:np.clip((ell(cx,cy,r,r*.62)-.7)*1.6,0,1)
    d['fog']=[(mk(e(196,424,190,100))*hole(92,410,30)*hole(196,392,30)*hole(300,416,30),'#e8f0f6',1.1),(mk(e(540,436,160,84))*hole(462,446,34),'#e8f0f6',.8),(mk(e(300,216,110,60)),'#e8f0f6',.8),(mk(e(620,216,110,60)),'#e8f0f6',.8)]
@lay(3)
def d3(o,d):
    p,foe,ell=o.put,o.foe,o.ell
    for x,y in((96,170),(208,170)):o.torch(x,y)
    foe('cave-wyvern',112,204);foe('cave-wyvern',204,208,True)
    # B silk ties
    def thr(L):
        def f(dr):
            for (x0,y0),(x1,y1) in L:
                dr.line([(x0,y0),((x0+x1)/2,(y0+y1)/2+5),(x1,y1)],fill=(190,238,255,255),width=2)
                for t in range(0,360,40):dr.line([(x1,y1),(x1+np.cos(np.radians(t))*13,y1+np.sin(np.radians(t))*6)],fill=(220,246,255,255))
        o.layer(f)
    for x,y in((436,196),(520,206)):o.danger(ell(x,y,17,8)<1)
    foe('silkweaver',392,176);foe('silkweaver',562,176,True);thr([((400,160),(436,196)),((552,160),(520,206))]);p('ld_shroom',470,142,light=(0,-10,40,'#70d8ff',.5))
    # C waves on the floor
    for r in(44,68,92):o.danger((ell(716,300,r,r*.52)<1)&(ell(716,300,r-9,(r-9)*.52)>1)&(o.X>716))
    foe('tungsten-golem',704,310);foe('boulderback',818,340,True);foe('boulderback',792,284,True);p('dg_spike3',846,302)
    p('dg_winch',762,126);p('dg_chest',826,142);foe('twinfang-serpent',716,146)
    # E tied bridge
    o.danger(ell(430,396,18,8)<1);
    for r in(34,56):o.danger((ell(566,394,r,r*.5)<1)&(ell(566,394,r-9,(r-9)*.5)>1)&(o.X<566))
    foe('silkweaver',352,398);foe('tungsten-golem',576,404,True);thr([((366,382),(430,396))])
    p('rg_fire',116,436,light=(0,-10,60,'#ffa040',.7));p('dg_bed',74,440);p('dg_bed',156,448,flip=True)
    p('dg_seal',440,650,sh=0,light=(0,-2,80,'#a050ff',.5));o.boss('skyrend',440,650,z=6)
    for r in(110,150):o.danger((ell(440,656,r,r*.44)<1)&(ell(440,656,r-13,(r-13)*.44)>1)&(o.X>440))
    o.danger(ell(300,690,20,9)<1);thr([((418,606),(300,690))])
    for x,y in((236,620),(300,572),(560,566),(640,612),(660,690),(226,690)):p('dg_spike3',x,y)
    for x,y in((372,560),(508,560)):p('ld_cryst',x,y,light=(0,-14,40,'#70d8ff',.5))
    for x,y in((270,650),(620,650)):o.torch(x,y)
@lay(4)
def d4(o,d):
    p,foe,ell=o.put,o.foe,o.ell
    for x in(352,548):
        for y in(672,738):p('dg_col4',x,y)
    foe('voidsteel-knight',404,716);foe('voidsteel-knight',496,716,True);o.torch(390,664);o.torch(510,664)
    # B one real, two copies
    for x in(76,132,186,240):p('dg_mirror4',x,628,light=(0,-22,26,'#d090ff',.4))
    foe('shadow-stalker',92,692,alpha=.55,tint=('#b080ff',.35));foe('shadow-stalker',158,712);foe('shadow-stalker',222,692,True,alpha=.55,tint=('#b080ff',.35))
    for i in range(4):p('dg_shadowfoot',178+i*13,722+(i%2)*3,sh=0)
    # C the glowing guard
    foe('voidsteel-knight',690,694);foe('voidsteel-knight',792,694,True);foe('voidsteel-knight',742,722)
    o.danger(ell(742,720,30,13)<1);d['lights'].append((742,700,44,'#8ff0ff',1.));
    for x in(660,824):p('dg_col4',x,640)
    # D the study
    p('dg_desk',140,460,light=(16,-20,46,'#ffd070',.6));p('dg_chest',78,496);foe('soul-leech',196,506,True)
    for x,y in((92,440),(112,508),(172,430)):p('gw_page',x,y,sh=.3)
    # E both together
    for x in(330,570):
        for y in(440,540):p('dg_col4' if y==440 else 'dg_col4b',x,y)
    for x,g_ in((372,1),(450,0),(528,1)):
        foe('blinkshade',x,506,alpha=1 if not g_ else .75,tint=None if not g_ else('#8ff0ff',.25))
        if g_:o.danger(ell(x,506,25,11)<1);d['lights'].append((x,488,36,'#8ff0ff',.9))
    p('rg_fire',754,452,light=(0,-10,60,'#ffa040',.7));p('dg_bed',712,456);p('dg_bed',796,464,flip=True)
    # the throne room
    p('lair4_b',450,196,sh=0,z=-70);o.boss('void-regent',450,240,z=4)
    for x,f in((330,0),(570,1),(390,0),(510,1)):
        y=272 if x in(330,570) else 296;o.danger(ell(x,y,28,12)<1);p('boss_void-regent',x,y,flip=bool(f),alpha=.9,tint=('#8ff0ff',.30));d['lights'].append((x,y-34,42,'#8ff0ff',.7))
    for x in(240,300,600,660):p('dg_col4',x,146);p('dg_col4b',x,312) if x in(240,660) else None
    o.torch(262,230);o.torch(638,230)
@lay(5)
def d5(o,d):
    p,foe,ell=o.put,o.foe,o.ell
    for x,y in((82,712),(222,712)):o.torch(x,y)
    foe('aether-sentinel',112,738);foe('aether-sentinel',194,738,True)
    # B the beam hall
    def beam(x0,y0,x1,y1,w):
        def f(dr):dr.line([(x0,y0),(x1,y1)],fill=(255,240,150,120),width=w);dr.line([(x0,y0),(x1,y1)],fill=(255,255,235,220),width=max(2,w//3))
        o.layer(f)
    o.danger(o.line_(64,440,200,560,11));p('dg_mirror',66,444,light=(0,-20,36,'#fff0a0',.7))
    for x,y in((94,520),(166,476),(98,590),(176,590)):p('dg_col5',x,y)
    foe('sunscale-drake',150,552,True);beam(66,426,204,548,9)
    # C the shrinking floor
    R=ell(196,222,150,72);o.danger((R>.36)&(R<1.1));foe('ember-oracle',112,232);foe('ember-oracle',280,232,True)
    def cir(cx,cy,rx,ry):o.ground(lambda dr:[dr.ellipse((cx-rx-i,cy-ry-i,cx+rx+i,cy+ry+i),outline=(255,224,120,255)) for i in(0,1)])
    cir(196,222,90,43);cir(196,222,58,28)
    for i,(x,y) in enumerate(((410,146),(438,136),(466,146),(494,136),(424,162),(452,164))):p('dg_jar',x,y,light=(0,-8,18,'#8fe8ff',.4))
    p('dg_chest',522,156)
    # E both
    R=ell(742,214,132,70);o.danger((R>.46)&(R<1.12));cir(742,214,89,47);o.danger(o.line_(640,176,840,244,9)&(R<.46));p('dg_mirror',648,196,light=(0,-20,36,'#fff0a0',.7));p('dg_col5',760,236);p('dg_col5',712,196);foe('glowbark-titan' if 0 else 'ember-oracle',800,206,True);beam(650,176,846,238,8)
    p('rg_fire',790,432,light=(0,-10,60,'#ffa040',.7));p('dg_bed',752,434);p('dg_bed',830,442,flip=True)
    # Solmarch
    R=ell(478,430,196,104);o.danger((R>.62)&(R<1.02));cir(478,430,154,82);o.danger(o.line_(478,440,330,500,10)&(R<.62));o.boss('solmarch',478,438,z=4,light=(0,-50,80,'#ffe080',.4))
    for x,y in((372,410),(584,410),(400,484),(556,484)):p('dg_col5',x,y)
    beam(470,380,322,492,10)
    for x,y in((420,352),(446,344),(510,344),(536,352)):p('dg_jar',x,y,light=(0,-8,20,'#8fe8ff',.4))
    p('sh_stair',478,694,light=(0,-10,50,'#b080ff',.6));o.torch(410,694,'p');o.torch(546,694,'p')
@lay(6)
def d6(o,d):
    p,foe,ell=o.put,o.foe,o.ell
    for x,y in((372,712),(528,712)):o.torch(x,y)
    foe('supernova-hawk',414,700,sh=.3);foe('supernova-hawk',488,732,True,sh=.3)
    def pull(cx,cy,r):
        def f(dr):
            for s in range(6):
                q=[(cx+np.cos(s*np.pi/3+t*.045)*r*(1-t/44)*1.,cy+np.sin(s*np.pi/3+t*.045)*r*.5*(1-t/44)) for t in range(34)];dr.line(q,fill=(200,140,255,255),width=2)
        o.ground(f)
    pull(150,646,84);o.danger(ell(150,646,34,17)<1);p('dg_orb',150,646,light=(0,-26,50,'#a050ff',.6))
    for x,y in((78,640),(228,640),(186,686)):p('dg_post',x,y)
    foe('nebula-seer',236,680,True)
    # C the shield
    q=o.star(150,424,74);o.ground(lambda dr:None);kk=q&o.fl;o.a[kk]=(o.a[kk]*.5+np.array((90,220,255))*.5).astype(np.uint8);e=kk&(edt(kk)<=2);o.a[e]=hx('#d8f8ff');foe('starmetal-colossus',150,430)
    o.danger((ell(150,424,104,50)>.8)&(ell(150,424,104,50)<1));foe('comet-archer',232,428,True)
    # D five empty seats
    for i,x in enumerate((380,413,446,479,512)):p('dg_seat',x,546+abs(i-2)*7)
    p('dg_chest',446,586)
    # E both
    pull(230,186,110);q=o.star(286,184,50);kk=q&o.fl;o.a[kk]=(o.a[kk]*.5+np.array((90,220,255))*.5).astype(np.uint8);e=kk&(edt(kk)<=2);o.a[e]=hx('#d8f8ff')
    o.danger(ell(170,188,28,14)<1);p('dg_orb',170,188,light=(0,-26,50,'#a050ff',.6));foe('starmetal-colossus',286,190,True);p('dg_post',224,220);p('dg_post',232,156)
    p('rg_fire',520,158,light=(0,-10,60,'#ffa040',.7));p('dg_bed',480,160);p('dg_bed',560,166,flip=True)
    # Himothy
    pull(612,382,190);q=o.star(612,384,126,.5);kk=q&o.fl;o.a[kk]=(o.a[kk]*.55+np.array((90,220,255))*.45).astype(np.uint8);e=kk&(edt(kk)<=2);o.a[e]=hx('#d8f8ff')
    p('lair6_b',612,378,sh=0,z=-20);o.boss('himothy',612,382,light=(0,-60,110,'#ffd070',.55));o.danger((ell(612,384,206,104)<1)&(ell(612,384,184,92)>1))
    for x,y in((452,350),(776,350),(500,450),(724,450)):p('dg_post',x,y)
    p('dg_orb',486,398,light=(0,-26,50,'#a050ff',.6))
if __name__=='__main__':
    from multiprocessing import Pool
    ks=[int(v) for v in sys.argv[1:]] or list(range(1,7));noise(1,5)
    for k in ks:build(k)
