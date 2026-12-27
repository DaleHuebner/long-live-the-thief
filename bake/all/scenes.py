# one background per area, 640 x 300, same pixel size as the sprites
import numpy as np,sys
from PIL import Image,ImageDraw
W,H=640,360;HZ=158
hx=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.
BY=np.tile(B4,(H//4+1,W//4+1))[:H,:W];Y,X=np.mgrid[0:H,0:W]
def ramp(cols,v):   # value 0..1 to stepped colors, blended with a checker pattern
    n=len(cols)-1;i=np.clip(np.floor(v*n+BY*.9),0,n).astype(int);return np.array([hx(c) for c in cols],np.uint8)[i]
def noise(seed,sx,sy,w=W,h=H):
    r=np.random.default_rng(seed);g=r.random((h//sy+3,w//sx+3));y,x=np.mgrid[0:h,0:w];fx,fy=x/sx,y/sy;ix,iy=fx.astype(int),fy.astype(int);tx,ty=fx-ix,fy-iy;tx,ty=tx*tx*(3-2*tx),ty*ty*(3-2*ty)
    return (g[iy,ix]*(1-tx)+g[iy,ix+1]*tx)*(1-ty)+(g[iy+1,ix]*(1-tx)+g[iy+1,ix+1]*tx)*ty
def ridge(seed,base,amp,s=60,rough=.4):
    n=noise(seed,s,1)[0]*(1-rough)+noise(seed+9,max(s//4,2),1)[0]*rough*.7+noise(seed+5,3,1)[0]*rough*.3;return base-amp*n
def ground(a,cols,seed,tuft=None,path=None):   # flat ground with rows that get wider toward the viewer
    dep=np.clip((Y-HZ)/(H-HZ),0,1);u=(X-W/2)/(.35+dep*1.1);v=60*np.log(1+dep*6)
    r=np.random.default_rng(seed);g=r.random((64,64));q=lambda s,t:(lambda fx,fy:(lambda ix,iy,tx,ty:(g[iy%64,ix%64]*(1-tx)+g[iy%64,(ix+1)%64]*tx)*(1-ty)+(g[(iy+1)%64,ix%64]*(1-tx)+g[(iy+1)%64,(ix+1)%64]*tx)*ty)(np.floor(fx).astype(int),np.floor(fy).astype(int),fx-np.floor(fx),fy-np.floor(fy)))(u/s,v/t)
    val=.55*q(34,14)+.45*q(9,5);val=np.clip((val-.25)*1.7,0,1)*.75+dep*.12;m=Y>=HZ;a[m]=ramp(cols,val)[m]
    if path:
        c=W/2+60*np.sin(v/26.);wd=(46+130*dep)*(.85+.3*q(12,6));p=m&(np.abs(X-c)<wd);a[p]=ramp(path,np.clip(val*1.1,0,1))[p]
    if tuft:
        for _ in range(240):
            y=int(HZ+2+(H-HZ-4)*r.random()**.8);x=int(r.integers(2,W-3));k=1+int((y-HZ)/55)
            for j,dx in enumerate((-1,0,1)):a[max(0,y-k-(j==1)):y+1,x+dx*(1 if k<2 else 2)]=hx(tuft[(j+x)%len(tuft)])
    return dep
def draw(a,fn):im=Image.fromarray(a);fn(ImageDraw.Draw(im));a[:]=np.array(im)
def trunk(d,x,w,top,bot,c,seed,br=3):   # tree trunk with roots and side branches
    r=np.random.default_rng(seed);dk,md,lt=c;L=[(x-w*.5,top),(x-w*.55,bot-w*.8),(x-w*1.15,bot)];R=[(x+w*1.15,bot),(x+w*.55,bot-w*.8),(x+w*.5,top)];d.polygon(L+[(x-w*.3,bot-1),(x,bot+1),(x+w*.4,bot-1)]+R,fill=hx(md));d.polygon([(x+w*.12,top),(x+w*.16,bot-w*.6),(x+w*.55,bot)]+R,fill=hx(dk));d.line([(x-w*.40,top),(x-w*.44,bot-w*.9)],fill=hx(lt),width=max(1,int(w*.12)))
    for i in range(int(w*1.5)):
        yy=r.uniform(top+4,bot-6);xx=x+r.uniform(-.35,.35)*w;d.line([(xx,yy),(xx,yy+r.uniform(3,9))],fill=hx(dk if xx<x else lt) if r.random()<.75 else hx(dk))
def clump(a,cx,cy,rx,ry,cols,seed):   # leafy ball lit from the top left
    n=noise(seed,5,4);e=((X-cx)/rx)**2+((Y-cy)/ry)**2;m=e+n*.55<1.25;v=np.clip(.62-.42*(X-cx)/rx*.5-.55*(Y-cy)/ry+.55*(n-.5),0,1);a[m]=ramp(cols,v)[m]
def stars(a,n,seed,top=HZ,cols=('#ffffff','#cfd8ff','#ffe9a8')):
    r=np.random.default_rng(seed)
    for _ in range(n):
        x,y=r.integers(2,W-2),r.integers(1,top);c=hx(cols[r.integers(0,len(cols))]);a[y,x]=c
        if r.random()<.12:a[y-1:y+2,x]=c;a[y,x-1:x+2]=c
def glow(a,cx,cy,r,c,k=.8):
    v=np.clip(1-np.hypot(X-cx,(Y-cy))/r,0,1)*k;s=np.floor(v*5+BY*.9)/5;s=np.clip(s,0,1)[...,None];a[:]=(a*(1-s)+np.array(hx(c))*s).astype(np.uint8)
def rock(d,x,y,w,h,c):
    dk,md,lt=c;d.polygon([(x-w,y),(x-w*.8,y-h*.6),(x-w*.25,y-h),(x+w*.45,y-h*.85),(x+w*.95,y-h*.3),(x+w,y)],fill=hx(dk));d.polygon([(x-w,y),(x-w*.8,y-h*.6),(x-w*.25,y-h),(x+w*.1,y-h*.5),(x-w*.1,y)],fill=hx(md));d.polygon([(x-w*.8,y-h*.6),(x-w*.25,y-h),(x+w*.45,y-h*.85),(x+w*.1,y-h*.5)],fill=hx(lt))
def s1():
    a=ramp(['#f3e3a0','#cfe0a0','#9fcf9a','#6fae86','#4b8a72'],np.clip(np.abs(X-330)/420+Y/500,0,1));r=np.random.default_rng(1)
    for x in range(-10,650,24):draw(a,lambda d:trunk(d,x+r.integers(-6,6),r.integers(5,9),20,HZ+4,('#4f8a6c','#5d987a','#74ad8a'),x+50))
    for i in range(16):clump(a,i*44-8,34+18*np.sin(i*2.1),44,34,['#3a7a5a','#4f9468','#6fb07a','#97cb8c'],40+i)
    for x in(-6,74,150,498,566,640):draw(a,lambda d:trunk(d,x,15,10,HZ+10,('#3b2a22','#5a4030','#7f5e42'),x+99))
    for i,(x,y) in enumerate([(-8,30),(50,6),(118,24),(178,2),(250,-12),(330,-20),(410,-12),(478,4),(540,22),(600,4),(652,32)]):clump(a,x,y,56,38,['#17402f','#235a38','#357a40','#5a9c48','#92c25a'],70+i)
    for i in range(22):clump(a,i*31-6,HZ-2+3*np.sin(i*1.7),22,13+4*np.sin(i*2.9),['#1b4632','#27603a','#3b7f42','#5f9f4c'],200+i)
    ground(a,['#2f6a3a','#3f8242','#569a4a','#79b354'],3,('#7fbf58','#4d9246','#a6d46a'),['#8a6a40','#a5824e','#c09c60','#d6b878'])
    for i,(x,y,rx,ry) in enumerate([(28,H-10,58,40),(84,H+2,46,28),(612,H-8,60,44),(556,H+4,44,26),(118,HZ+16,24,14),(522,HZ+18,26,15)]):clump(a,x,y,rx,ry,['#143a2c','#1f5638','#2f7a40','#57a04c'],300+i)
    def th(d):   # thorny berry bushes
        r=np.random.default_rng(12)
        for x,y,rx,ry,n in((28,H-10,54,36,16),(84,H+2,42,24,9),(612,H-8,56,40,17),(556,H+4,40,22,9),(118,HZ+16,20,10,6),(522,HZ+18,22,11,6)):
            z=1 if rx>25 else .5
            for _ in range(n):
                t,q=r.uniform(0,6.28),r.uniform(.15,.95);px,py=x+np.cos(t)*rx*q,y+np.sin(t)*ry*q
                if py>H-3:continue
                if r.random()<.55:d.ellipse([px-3.5*z,py-3.5*z,px+3.5*z,py+3.5*z],fill=hx('#8c1f38'));d.ellipse([px-3*z,py-3*z,px+2*z,py+2*z],fill=hx('#d8455a'));d.point((px-1,py-1),fill=hx('#ffd0c8'))
                else:d.polygon([(px-2*z,py+2*z),(px+2*z,py+2*z),(px+r.choice((-3,3))*z,py-7*z)],fill=hx('#d8b88a'))
    draw(a,th);return a
def s2():
    a=ramp(['#c9d3dc','#b4c2cf','#98aabb','#8094a8'],1-Y/190)
    for sd,b,am,c1,c2 in((3,150,120,'#8ea0b2','#a7b6c4'),(8,162,95,'#71859a','#8a9cae'),(14,170,62,'#566a80','#6d8094')):
        t=ridge(sd,b,am,70,.55);m=(Y>t[None]);a[m]=hx(c1);sl=np.gradient(noise(sd,70,1)[0]);lit=m&((np.sin(X*.13+Y*.09)+np.sin(X*.05-Y*.17)+sl[None]*90)>.55);a[lit]=hx(c2);sn=m&(Y<t[None]+10+6*np.sin(X*.4))&(t[None]<b-am*.55);a[sn]=hx('#eef3f6')
        f=np.clip((Y-(b-34))/40,0,1)*(.6+.4*noise(sd+30,60,12))*(Y<HZ+2);s=np.floor(f*4+BY*.9)/4;a[:]=(a*(1-.75*s[...,None])+np.array(hx('#d5dde4'))*.75*s[...,None]).astype(np.uint8)
    def pines(d):
        r=np.random.default_rng(7)
        for i,x in enumerate(list(range(-4,170,34))+list(range(470,650,34))):
            h=r.integers(66,118);b=HZ+6;c=('#2c4450','#3c5a62','#557680');d.rectangle([x-2,b-14,x+2,b],fill=hx('#4a3028'))
            for j in range(6):
                y=b-10-j*(h-16)/6;w=(6-j)*4+4;d.polygon([(x-w,y),(x,y-h/4.2),(x+w,y),(x+w*.5,y-3),(x,y+2),(x-w*.5,y-3)],fill=hx(c[0]));d.polygon([(x-w,y),(x,y-h/4.2),(x-w*.1,y-4)],fill=hx(c[1]));d.line([(x-w*.8,y-3),(x-1,y-h/4.4)],fill=hx('#dfe8ec'))
    draw(a,pines);ground(a,['#4d5d6b','#5f7080','#738595','#8a9ba9'],5,('#9fb0a8','#6f8a80'),['#6b6a70','#7f7f86','#97989e','#aeb0b4'])
    draw(a,lambda d:[rock(d,x,y,w,h,('#3e4c5a','#5a6b7a','#8496a4')) for x,y,w,h in((60,205,44,46),(20,290,60,54),(585,212,48,52),(628,296,50,64),(182,170,16,14),(462,172,18,16))])
    f=np.clip(1-np.abs(Y-HZ-6)/22,0,1)*noise(77,80,10);s=np.floor(f*5+BY*.9)/5;a[:]=(a*(1-.7*s[...,None])+np.array(hx('#dbe3e9'))*.7*s[...,None]).astype(np.uint8);return a
def s3():
    a=ramp(['#3f5f86','#30466e','#263657','#1c2742','#141b30'],np.clip(np.hypot((X-320)/330,(Y-120)/170),0,1));t=ridge(21,150,60,40,.6);a[(Y>t[None])]=hx('#1e2b49')
    c=26+34*noise(5,34,1)[0]+30*np.maximum(0,noise(8,11,1)[0]-.55)*4;a[Y<c[None]]=hx('#111628');a[(Y<c[None])&(Y>c[None]-3)]=hx('#33456c')
    def st(d):
        r=np.random.default_rng(3)
        for i in range(26):
            x=r.integers(0,W);h=r.integers(24,86)*(1.3 if abs(x-320)>190 else .6);w=h*.16+3;d.polygon([(x-w,12),(x+w,12),(x+1,12+h),(x,12+h)],fill=hx('#1a2340'));d.polygon([(x-w,12),(x-w*.2,12),(x,12+h)],fill=hx('#3a4f7a'))
        for i in range(9):   # hanging silk ropes and webs
            x=30+i*74+r.integers(-20,20);d.line([(x,0),(x+r.integers(-12,12),r.integers(60,130))],fill=hx('#9fb4d8'))
        for cx,cy,R,a0,a1 in((0,0,150,0,90),(640,0,170,90,180),(330,-20,84,20,160)):
            A=np.radians(np.linspace(a0,a1,7));[d.line([(cx,cy),(cx+R*np.cos(t),cy+R*np.sin(t))],fill=hx('#b9c9e6')) for t in A]
            for k in range(1,7):
                rr=R*k/6.5;P=[(cx+rr*np.cos(t),cy+rr*np.sin(t)) for t in A]
                for p,q in zip(P,P[1:]):mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2;d.line([p,(mx+(cx-mx)*.08,my+(cy-my)*.08),q],fill=hx('#8ea4cc'))
        for x,y,h in((96,HZ+8,46),(112,HZ+12,30),(82,HZ+12,24),(544,HZ+8,54),(562,HZ+12,34),(528,HZ+12,26)):d.polygon([(x-6,y),(x-7,y-h*.7),(x,y-h),(x+7,y-h*.7),(x+6,y)],fill=hx('#2f9fc0'));d.polygon([(x-6,y),(x-7,y-h*.7),(x,y-h),(x-1,y)],fill=hx('#7fe3f2'));d.line([(x-3,y-3),(x-4,y-h*.68)],fill=hx('#e4fcff'))
    draw(a,st);ground(a,['#1f2a48','#2a3960','#384c78','#4a6190'],6,('#4f6aa0','#6f8cc0'),['#3c4468','#4d5680','#626c98','#7c86b0']);glow(a,96,HZ-14,64,'#6fd8ee',.45);glow(a,544,HZ-16,70,'#6fd8ee',.45)
    draw(a,lambda d:[rock(d,x,y,w,h,('#161d34','#26345a','#46598a')) for x,y,w,h in((26,284,52,50),(612,290,54,58),(196,174,18,14),(450,172,16,12))]);return a
def s4():
    a=ramp(['#5a4a94','#43357a','#2f245c','#201842','#160f30'],np.clip(np.hypot((X-430)/480,(Y-60)/210),0,1));stars(a,90,4,130);m=np.hypot(X-430,Y-58);a[m<30]=hx('#d9d2f4');a[(m<30)&(np.hypot(X-438,Y-64)>30)]=hx('#f6f3ff')
    for x,y,r in((420,50,5),(440,66,7),(428,74,3)):a[np.hypot(X-x,Y-y)<r]=hx('#bdb2e4')
    t=ridge(33,152,46,50,.6);a[Y>t[None]]=hx('#2b2154')
    def tree(d,x,y,h,c,sd,w0):
        r=np.random.default_rng(sd)
        def go(x,y,an,l,w):
            if l<5:return
            x2,y2=x+np.cos(an)*l,y-np.sin(an)*l;d.line([(x,y),(x2,y2)],fill=hx(c[0]),width=max(1,int(w)));
            if w>2:d.line([(x-w*.25,y),(x2-w*.2,y2)],fill=hx(c[1]),width=max(1,int(w*.4)))
            for k in range(2 if w>1.2 else 1+(r.random()<.6)):go(x2,y2,an+(-1)**k*r.uniform(.22,.72),l*r.uniform(.62,.82),w*.66)
        d.polygon([(x-w0*1.3,y+2),(x-w0*.4,y-h*.16),(x+w0*.4,y-h*.16),(x+w0*1.4,y+2)],fill=hx(c[0]));go(x,y,np.pi/2+r.uniform(-.12,.12),h*.34,w0)
    draw(a,lambda d:[tree(d,x,HZ+4,h,('#4b3f7c','#5f5294'),sd,5) for x,h,sd in((60,120,1),(150,100,2),(236,84,3),(330,92,9),(410,86,4),(500,110,5),(590,120,6))]);draw(a,lambda d:[tree(d,x,y,h,('#a7a4c6','#e4e2f2'),sd,9) for x,y,h,sd in((14,HZ+14,180,11),(108,HZ+8,150,12),(548,HZ+8,156,13),(628,HZ+16,186,14))])
    ground(a,['#2a2150','#372b66','#483a80','#5e4e9a'],8,('#7a69bc','#9c8cd8','#584a92'),['#4a4066','#5c517c','#736894','#8e84ac'])
    for x,y in((180,112),(470,126),(270,132),(60,190),(592,196),(376,104)):glow(a,x,y,20,'#b78cff',.75);a[np.hypot(X-x,Y-y)<3]=hx('#f3e8ff')
    def gr(d):
        for x,y,s in((196,HZ+18,1),(452,HZ+20,1),(40,268,2),(604,274,2)):d.rounded_rectangle([x-8*s,y-20*s,x+8*s,y],5*s,fill=hx('#4a4664'));d.rounded_rectangle([x-8*s,y-20*s,x+4*s,y],5*s,fill=hx('#7f7b9c'));d.line([(x-5*s,y-13*s),(x+1*s,y-13*s)],fill=hx('#4a4664'),width=s);d.line([(x-5*s,y-9*s),(x-1*s,y-9*s)],fill=hx('#4a4664'),width=s)
    draw(a,gr);return a
def s5():
    a=ramp(['#fff6c8','#ffe49a','#f9c878','#eeaa72','#d98f78'],np.clip(np.hypot((X-320)/420,(Y-90)/200),0,1));m=np.hypot(X-320,Y-86);a[(np.sin(np.arctan2(Y-86,X-320)*16)>.35)&(m>46)&(m<190-0*X)&(BY<.55)]=hx('#fff0b4');a[m<40]=hx('#fffbe6')
    def tw(d,x,w,top,c,dome=True):
        dk,md,lt,gd=c;d.rectangle([x-w,top,x+w,HZ+4],fill=hx(md));d.rectangle([x+w*.3,top,x+w,HZ+4],fill=hx(dk));d.rectangle([x-w,top,x-w*.72,HZ+4],fill=hx(lt));d.rectangle([x-w-3,top,x+w+3,top+5],fill=hx(gd))
        if dome:d.pieslice([x-w-1,top-w-2,x+w+1,top+w],180,360,fill=hx(gd));d.pieslice([x-w+3,top-w+1,x+w*.2,top+w*.7],180,300,fill=hx('#fff2b0'));d.line([(x,top-w-2),(x,top-w-14)],fill=hx(gd),width=2);d.ellipse([x-3,top-w-19,x+3,top-w-13],fill=hx('#fffbe6'))
        for y in range(int(top)+14,HZ-6,22):
            for k in ((-.35,.35) if w>12 else (0,)):d.rounded_rectangle([x+k*w-3,y,x+k*w+3,y+11],3,fill=hx('#b0705a'));d.line([(x+k*w-2,y+3),(x+k*w-2,y+9)],fill=hx('#ffe08a'))
    far=('#e0a878','#eec088','#f8d8a0','#e8b060');near=('#d8b08c','#f4e2c4','#fffaea','#e8a83a')
    draw(a,lambda d:[tw(d,x,w,t,far) for x,w,t in((90,12,84),(150,9,64),(214,14,100),(268,9,84),(372,9,80),(430,14,98),(490,10,60),(552,12,86))]);draw(a,lambda d:[tw(d,x,w,t,near) for x,w,t in((30,26,60),(118,20,104),(526,20,102),(612,28,56))])
    draw(a,lambda d:[d.rectangle([0,HZ-22,W,HZ+4],fill=hx('#ecd2ac')),d.rectangle([0,HZ-22,W,HZ-18],fill=hx('#fff6dc')),d.rectangle([0,HZ-6,W,HZ+4],fill=hx('#c99a74'))]+[d.rectangle([x,HZ-30,x+10,HZ-22],fill=hx('#fff0d0')) for x in range(4,W,20)])
    dep=np.clip((Y-HZ)/(H-HZ),0,1);u=(X-W/2)/(.42+dep*1.1);v=60*np.log(1+dep*6);g=Y>=HZ;ck=((np.floor(u/30)+np.floor(v/13))%2==0);n=noise(12,6,3);base=ramp(['#e0b890','#ecc99c','#f6dcb2','#fff0d0'],np.clip(.35+.35*ck+.35*(n-.5)+dep*.1,0,1));a[g]=base[g];ln=g&((np.abs(u/30-np.round(u/30))<.03/(.4+dep))|(np.abs(v/13-np.round(v/13))<.045));a[ln]=hx('#c08a62')
    p=g&(np.abs(X-W/2)<(34+96*dep));a[p]=ramp(['#8f2f2c','#a83a30','#c24a34'],np.clip(n*.9,0,1))[p];e=g&(np.abs(np.abs(X-W/2)-(31+90*dep))<2+3*dep);a[e]=hx('#f4c24a')
    def pots(d):
        for x,y,s in((70,214,1.4),(572,214,1.4),(24,292,2.0),(618,292,2.0)):
            for k in range(-3,4):d.line([(x,y-16*s),(x+k*6*s,y-(34-abs(k)*3)*s)],fill=hx('#e39a2a'),width=int(2*s));d.ellipse([x+k*6*s-3*s,y-(37-abs(k)*3)*s,x+k*6*s+3*s,y-(31-abs(k)*3)*s],fill=hx('#ffd75e'))
            d.polygon([(x-10*s,y-16*s),(x+10*s,y-16*s),(x+7*s,y),(x-7*s,y)],fill=hx('#f4ead8'));d.polygon([(x+2*s,y-16*s),(x+10*s,y-16*s),(x+7*s,y),(x+2*s,y)],fill=hx('#cdb093'));d.rectangle([x-12*s,y-19*s,x+12*s,y-15*s],fill=hx('#e8a83a'))
    draw(a,pots);return a
def s6():
    a=ramp(['#3f4ea6','#2c3684','#1f2563','#151845','#0c0d2c'],np.clip(np.hypot((X-320)/400,(Y-150)/190),0,1));n=noise(3,70,34)*noise(4,24,12);s=np.clip((n-.28)*3,0,1);k=np.floor(s*4+BY*.9)/4;a[:]=(a*(1-.55*k[...,None])+np.array(hx('#b65cb4'))*.55*k[...,None]).astype(np.uint8);stars(a,220,5,HZ)
    glow(a,320,60,120,'#ffe9a0',.55);m=np.abs(X-320)*np.abs(Y-60);a[(m<70)&(np.hypot(X-320,Y-60)<62)]=hx('#ffe07a');a[(m<22)&(np.hypot(X-320,Y-60)<56)]=hx('#fffdf0');a[np.hypot(X-320,Y-60)<13]=hx('#fffdf0')
    def fall(d):
        for x,y,l in((110,40,60),(210,22,44),(510,46,64),(590,20,40),(440,16,36)):
            for i in range(l):c=('#fffdf0','#ffd9f0','#b98ae8','#6f64c8')[min(3,i*4//l)];d.rectangle([x+i,y-i*.55,x+i+1,y-i*.55+max(0,2-i*3//l)],fill=hx(c))
        for x,y,w in((70,112,34),(156,86,18),(486,84,20),(572,110,38)):d.polygon([(x-w,y),(x-w*.5,y-w*.28),(x+w*.5,y-w*.25),(x+w,y),(x+w*.35,y+w*.6),(x-w*.1,y+w*.95),(x-w*.6,y+w*.45)],fill=hx('#2b3270'));d.polygon([(x-w,y),(x-w*.5,y-w*.28),(x+w*.5,y-w*.25),(x+w,y),(x,y+w*.12)],fill=hx('#7b8ad2'));d.polygon([(x-w,y),(x,y+w*.12),(x-w*.1,y+w*.95),(x-w*.6,y+w*.45)],fill=hx('#4552a0'))
    draw(a,fall);t=ridge(51,166,34,46,.7);m=(Y>t[None])&(Y<HZ+3);a[m]=hx('#232a62');a[m&(Y<t[None]+3)]=hx('#6271c0')
    ground(a,['#262d68','#333c80','#444f9a','#5a68b6'],9,None,['#3b3f84','#4b52a0','#6069ba','#7d87d2'])
    r=np.random.default_rng(6);dep=(Y-HZ)/(H-HZ)
    def cr(d):
        for _ in range(9):
            x,y=r.integers(20,W-20),r.integers(HZ+10,H-8);w=8+30*(y-HZ)/(H-HZ);d.ellipse([x-w,y-w*.32,x+w,y+w*.32],fill=hx('#6d7bcc'));d.ellipse([x-w*.86,y-w*.24,x+w*.86,y+w*.3],fill=hx('#1d2254'))
        for _ in range(26):
            x,y=r.integers(4,W-4),r.integers(HZ+6,H-4);s=1+(y-HZ)//60;d.polygon([(x,y-4*s),(x+s,y-s),(x+4*s,y),(x+s,y+s),(x,y+4*s),(x-s,y+s),(x-4*s,y),(x-s,y-s)],fill=hx('#ffe9a0'))
        for x,y,h in((40,212,52),(60,220,32),(596,214,58),(578,222,34)):d.polygon([(x-8,y),(x-9,y-h*.7),(x+2,y-h),(x+9,y-h*.62),(x+8,y)],fill=hx('#7a5ac0'));d.polygon([(x-8,y),(x-9,y-h*.7),(x+2,y-h),(x-1,y)],fill=hx('#e79ae0'));d.line([(x-5,y-4),(x-5,y-h*.62)],fill=hx('#fff0ff'))
    draw(a,cr);return a
if __name__=='__main__':
    for i in [int(c) for c in (sys.argv[1] if len(sys.argv)>1 else '123456')]:Image.fromarray([s1,s2,s3,s4,s5,s6][i-1]()).convert('P',palette=Image.Palette.ADAPTIVE,colors=128,dither=0).save(f'out/scene-{i}.png')
