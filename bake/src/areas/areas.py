from land import *
def far_trees(a,i,y,xs,col,k,scale=1.25,seed=1,dy=6):   # a hazy row of the area's own trees
    r=np.random.default_rng(seed);im=Image.open(f'out/tree-{i}@{scale}.png').convert('RGBA');fx,fy=FT[f'tree-{i}@{scale}']
    for x in xs:
        q=im.transpose(0) if r.random()<.5 else im;A=np.array(q);yy=int(y+r.uniform(-dy,dy)-fy);xx=int(x-fx);y0,x0,y1,x1=max(0,yy),max(0,xx),min(H,yy+A.shape[0]),min(W,xx+A.shape[1])
        if x1<=x0 or y1<=y0:continue
        S_=A[y0-yy:y1-yy,x0-xx:x1-xx];m=S_[...,3]>127;a[y0:y1,x0:x1][m]=(S_[...,:3]*(1-k)+np.array(hx(col))*k).astype(np.uint8)[m]
def lamp(d,x,y,s,post='#3a2a24',lit='#ffd76a'):
    d.rectangle([x-s*.9,y-22*s,x+s*.6,y],fill=hx(post));d.line([(x,y-22*s),(x+6*s,y-22*s)],fill=hx(post),width=max(1,int(s*1.4)));cx=x+6*s;d.line([(cx,y-22*s),(cx,y-19*s)],fill=hx(post));d.rectangle([cx-3*s,y-19*s,cx+3*s,y-11*s],fill=hx(post));d.rectangle([cx-2*s,y-18*s,cx+2*s,y-12*s],fill=hx(lit));d.rectangle([cx-1*s,y-17*s,cx+.6*s,y-13*s],fill=hx('#fff8d8'))
def a1():
    hz=236;a=ramp(['#fdf2bc','#f8e6a2','#ecdc90','#d3d384','#b2c67c','#8db576','#6ca06c','#4f8866','#3b7560'],np.clip(np.hypot((X-560)/620,(Y-150)/330),0,1),.9)
    for sd,b,c,sp,w in((1,hz-6,'#8fb473',17,15),(2,hz+1,'#6a9c69',22,20),(3,hz+5,'#478159',30,27)):   # far pines
        r=np.random.default_rng(sd)
        def f(d):
            for x in range(-10,W+20,sp):
                h=r.integers(70,120)*(.8+.35*abs(x-560)/560)*(1.35 if sd==3 else 1);x2=x+r.integers(-6,6)
                for j in range(6):y=b-6-j*h/7.2;q=w*(1-j/6.4);d.polygon([(x2-q,y),(x2,y-h/4.6),(x2+q,y),(x2+q*.4,y-3),(x2,y+1),(x2-q*.4,y-3)],fill=hx(c))
                d.rectangle([x2-1,b-8,x2+1,b+2],fill=hx(c))
        draw(a,f);fogband(a,b-6,26,'#e9e3a0',.55,sd+20)
    glow(a,560,120,230,'#fff6cc',.55)
    L=Land(a,hz,3);far_trees(a,1,hz+10,[30,105,415,480,700,780,860,935],'#4c7f58',.42,seed=5)
    L.ground(['#1f5136','#2c6a3a','#3f8442','#5a9c49','#7cb552']);
    L.water(lambda d:250-150*d+34*math.sin(d*5.2),lambda d:9+74*d,['#16465e','#1f6a82','#3597a4','#74c8bf','#c9f0d8'],('#2a4a32','#c9b27a'),90,5)
    L.path(lambda d:560+36*math.sin(d*4.4)+60*d,lambda d:12+74*d,['#8a6440','#a47c4c','#bd965c','#d3b075','#e4c98e'],'#4d5a30')
    L.pebbles(60,('#6e5638','#b9a07a','#e8d8b4'),4,lambda x,y:L.p[y,x]);L.tufts(1900,['#1b4a32','#2f743c','#58a04a','#9ccc62'],7,(2,9),None,['#f3f0e0','#f6c94e','#e98aa6'],.02)
    def cott(d):   # Starbrook at the head of the brook
        for x,b,w,h in((168,240,15,17),(204,243,18,20),(300,243,17,19),(338,240,14,16)):d.rectangle([x-w,b-h,x+w,b],fill=hx('#c9ae82'));d.rectangle([x+w*.35,b-h,x+w,b],fill=hx('#9c8160'));d.polygon([(x-w-5,b-h+2),(x-w*.4,b-h-15),(x+w*.6,b-h-15),(x+w+5,b-h+2)],fill=hx('#6e4a36'));d.polygon([(x-w-5,b-h+2),(x-w*.4,b-h-15),(x+w*.1,b-h-15),(x-w*.1,b-h+2)],fill=hx('#92684a'));d.rectangle([x-w*.6,b-h+6,x-w*.1,b-h+13],fill=hx('#ffe08a'));d.rectangle([x+w*.45,b-h+6,x+w*.8,b-h+12],fill=hx('#ffd06a'));d.rectangle([x-1,b-h-22,x+4,b-h-12],fill=hx('#7c6a5c'))
    draw(a,cott)
    draw(a,lambda d:[lamp(d,x,y,s) for x,y,s in((292,262,1),(222,274,1),(318,318,1.6),(150,352,2),(300,420,2.6))])
    for x,y,s in((298,246,1),(228,258,1),(328,288,1.6),(162,322,2),(316,381,2.6)):glow(a,x,y,24*s,'#ffe08a',.60)
    for x,y,k in((96,330,1.95/2.72),(705,300,1.25/2.72),(420,292,1.25/2.72),(880,322,1.95/2.72),(620,284,1.25/2.72)):thing(L,'tree-1',x,y,x%2==0,k=k)
    thing(L,'tree-1',800,452);thing(L,'rock-1',455,462);thing(L,'rock-1',640,322,True);thing(L,'stump-1',905,506);thing(L,'rock-1',60,418,True,k=.72)
    hero(L,'melee-1-sword',590,478,True)
    bl=lambda sd,w=150:bush([((w*.3,34,0),(w*.24,20,12),'pine','oval',2.4),((w*.62,30,2),(w*.28,24,12),'pine','oval',2.4),((w*.5,18,8),(w*.3,12,10),'moss','oval',2.0)],w,64,sd)
    b=bl(3);L.put(b,None,20,548,0);L.put(bl(5),None,700,556,0);L.put(bl(7,110),None,470,300,.35)
    L.paste('#a9bd78','#12302a')
    r=np.random.default_rng(9)
    for _ in range(46):
        x,y=int(r.integers(6,W-6)),int(r.integers(120,500));a[y-1:y+2,x]=hx('#fff2a8');a[y,x-1:x+2]=hx('#fff2a8');a[y,x]=(255,255,240)
    return a
def a2():
    hz=262;a=ramp(['#e4eaee','#cfd9e1','#b3c1cd','#93a5b6','#788da2'],np.clip(1-Y/300,0,1),.9)
    for sd,b,am,c1,c2,c3 in((3,250,215,'#a2b2c1','#b9c6d1','#f2f6f8'),(8,258,160,'#8297aa','#9aacbb','#e6edf1')):
        t=ridge(sd,b,am,150);m=Y>t[None];a[m]=hx(c1);lit=m&(((X*.55+Y*.9+34*vn(sd+4,X/22,Y/26))%58)<26);a[lit]=hx(c2);sn=m&(Y<t[None]+np.clip((b-am*.36-t[None])*.42,0,40)*(1+.45*np.sin(X*.21)*np.sin(X*.07)));a[sn]=hx(c3);fogband(a,b-8,64,'#e6ecf0',.95,sd+30)
    def tower(d):   # Bellridge's bell tower above the fog
        x,b=690,250;st=('#4a5768','#667587','#8596a5');d.rectangle([x-19,96,x+19,b],fill=hx(st[1]));d.rectangle([x+7,96,x+19,b],fill=hx(st[0]));d.rectangle([x-19,96,x-13,b],fill=hx(st[2]))
        for y in range(104,b,11):d.line([(x-19,y),(x+19,y)],fill=hx(st[0]))
        d.rectangle([x-24,90,x+24,98],fill=hx(st[2]));d.rectangle([x-22,52,x-15,90],fill=hx(st[1]));d.rectangle([x+15,52,x+22,90],fill=hx(st[0]));d.rectangle([x-15,54,x+15,90],fill=hx('#2c3644'));d.polygon([(x-28,54),(x,18),(x+28,54)],fill=hx('#7a3a32'));d.polygon([(x-28,54),(x,18),(x+2,54)],fill=hx('#a3564a'));d.line([(x,18),(x,8)],fill=hx(st[0]),width=2)
        d.line([(x,54),(x,62)],fill=hx('#4a3020'),width=2);d.polygon([(x-5,62),(x+5,62),(x+8,78),(x+12,84),(x-12,84),(x-8,78)],fill=hx('#d8a240'));d.polygon([(x-5,62),(x-2,62),(x-4,84),(x-12,84),(x-8,78)],fill=hx('#f6d982'));d.ellipse([x-3,82,x+3,88],fill=hx('#8a5a1e'));d.rounded_rectangle([x-5,126,x+5,144],4,fill=hx('#ffd98a'));d.rounded_rectangle([x-5,172,x+5,190],4,fill=hx('#ffd98a'))
        for rx,ry in((622,196),(752,206),(790,222)):d.rectangle([rx-20,ry,rx+20,b],fill=hx(st[1]));d.rectangle([rx+6,ry,rx+20,b],fill=hx(st[0]));d.polygon([(rx-26,ry+2),(rx,ry-22),(rx+26,ry+2)],fill=hx('#8a463c'));d.polygon([(rx-26,ry+2),(rx,ry-22),(rx+1,ry+2)],fill=hx('#ab5e50'));d.rectangle([rx-9,ry+10,rx-2,ry+18],fill=hx('#ffd98a'))
    draw(a,tower);fogband(a,232,46,'#eaf0f3',1.25,51,130,20);fogband(a,246,30,'#f2f6f8',1.4,52,90,14)
    e=np.clip(ridge(71,hz+16,26,46)+18*np.clip((np.arange(W)-520)/160,0,1)*np.clip((860-np.arange(W))/120,0,1),hz-4,hz+34);L=Land(a,hz,13)
    cl=(Y>=e[None])&(Y<e[None]+0);L.ground(['#56646a','#69797a','#7f8f88','#97a598','#b2bca9'],e)
    rim=(Y>=e[None])&(Y<e[None]+3);a[rim]=hx('#c7d0c6');rim2=(Y>=e[None]+3)&(Y<e[None]+6);a[rim2]=hx('#4d5a62')
    L.path(lambda d:470+90*math.sin(d*3.1+.4)-30*d,lambda d:13+70*d,['#73727a','#8a8a90','#a1a2a6','#b8babc','#d0d2d1'],'#56605f')
    L.pebbles(150,('#4a5660','#8996a0','#ccd5da'),4);L.tufts(1300,['#4a5a58','#6c7f74','#93a48c','#c6d0ae'],7,(2,8),None,['#e8edf0','#b9c8f0'],.02)
    def bridge(d):   # rope bridge out over the fog
        P0,P1=(497,272),(642,238);n=15;pt=lambda q,o=0:(P0[0]+(P1[0]-P0[0])*q,P0[1]+(P1[1]-P0[1])*q+15*math.sin(math.pi*q)+o*(1-.45*q))
        d.line([pt(i/n,-20) for i in range(n+1)],fill=hx('#5c4632'),width=1)
        for i in range(n+1):
            q=i/n;x,y=pt(q);z=1-.45*q;d.line([(x+3*z,y-23*z),(x+3*z,y)],fill=hx('#5c4632'));d.polygon([(x-7*z,y+3*z),(x+3*z,y-4*z),(x+9*z,y-2*z),(x-1*z,y+5*z)],fill=hx('#b08558'));d.line([(x-1*z,y+5*z),(x+9*z,y-2*z)],fill=hx('#5a3c28'))
        d.line([pt(i/n,-17)[0:1]+(pt(i/n,-17)[1]+7,) for i in range(n+1)],fill=hx('#7a5c3e'),width=1)
        for px,py in((484,277),(503,268)):d.rectangle([px-3,py-28,px+3,py+4],fill=hx('#4a3226'));d.rectangle([px-3,py-28,px-1,py+4],fill=hx('#8a6244'))
    draw(a,bridge)
    for x,y,k in((90,316,.46),(330,298,.46),(905,372,.72),(765,306,.46)):thing(L,'tree-2',x,y,x%4==2,k=k)
    thing(L,'tree-2',215,446);thing(L,'rock-2',640,456);thing(L,'rock-2',610,336,True,k=.46);thing(L,'rock-2',60,512,True);thing(L,'stump-2',850,498);hero(L,'ranged-2-bow',488,482)
    sb=lambda sd,w=120:bush([((w*.3,24,0),(w*.24,14,12),'lich','oval',2.4),((w*.62,22,2),(w*.28,18,12),'lich','oval',2.4)],w,44,sd);L.put(sb(3),None,735,552,0);L.put(sb(4,90),None,410,330,.3);L.put(sb(6,140),None,330,556,0)
    fogband(a,hz+34,40,'#eef3f5',.75,61,120,12);fogband(a,520,44,'#eef3f5',.42,62,160,16);L.paste('#c4d0d8','#2b3640',.36);return a
def a3():
    hz=258;a=ramp(['#4f7cae','#3b6296','#2c4a7a','#20365e','#172747','#101a33'],np.clip(np.hypot((X-500)/560,(Y-190)/260),0,1),.9)
    for sd,b,am,c in((3,262,120,'#24406c'),(9,268,84,'#1c3158')):t=ridge(sd,b,am,90);a[(Y>t[None])]=hx(c)
    top=46+70*vn(5,np.arange(W)/70,np.zeros(W))+np.clip(np.abs(np.arange(W)-480)-260,0,300)*.42;a[Y<top[None]]=hx('#0c1427');a[(Y<top[None])&(Y>top[None]-4)]=hx('#2c4674')
    def far(d):   # Threadwell: houses like lanterns, hanging in one huge web over the shaft
        cx,cy=505,150;sp=[]
        for i,an in enumerate(np.radians([8,38,66,96,124,154,182,212,244,272,300,332])):e=(cx+math.cos(an)*430,cy-math.sin(an)*235);sp.append(an);d.line([(cx,cy),e],fill=hx('#7f9fd0'))
        for r in(26,50,76,104,134,166):
            for p,q in zip(sp,sp[1:]+sp[:1]):
                A=(cx+math.cos(p)*r*1.35,cy-math.sin(p)*r*.74);B=(cx+math.cos(q)*r*1.35,cy-math.sin(q)*r*.74);M=((A[0]+B[0])/2,(A[1]+B[1])/2);M=(M[0]+(cx-M[0])*.10,M[1]+(cy-M[1])*.10+2);d.line([A,M,B],fill=hx('#6d8fc4'))
    draw(a,far)
    pods=((505,150,20,1),(436,132,13,0),(574,136,13,0),(470,192,12,1),(548,196,13,0),(398,170,10,1),(612,176,10,1),(505,96,11,0))
    for x,y,r,c in pods:glow(a,x,y+r,r*3.1,('#7fe0ff','#ffd98a')[c],.55)
    def pod(d):
        for x,y,r,c in pods:
            d.line([(x,y-r*1.5),(x,y)],fill=hx('#c9d8f0'));d.ellipse([x-r,y-r*.7,x+r,y+r*1.7],fill=hx('#8ba2cc'));d.ellipse([x-r,y-r*.7,x+r*.4,y+r*1.5],fill=hx('#c3d2ea'));d.polygon([(x-r*1.15,y-r*.1),(x,y-r*1.45),(x+r*1.15,y-r*.1)],fill=hx('#4b5f96'));d.polygon([(x-r*1.15,y-r*.1),(x,y-r*1.45),(x+r*.1,y-r*.1)],fill=hx('#6f86bd'))
            w=r*.34;lt=hx(('#a8f0ff','#ffe39a')[c]);d.rounded_rectangle([x-w,y+r*.5,x+w,y+r*1.45],w,fill=lt);d.rectangle([x-r*.75,y+r*.35,x-r*.45,y+r*.75],fill=lt);d.rectangle([x+r*.45,y+r*.35,x+r*.75,y+r*.75],fill=lt)
    draw(a,pod)
    def st(d):
        r=np.random.default_rng(3)
        for i in range(34):
            x=int(r.integers(0,W));y0=int(top[x])-6;h=r.integers(20,76)*(1.4 if abs(x-480)>280 else .55);w=h*.15+3;d.polygon([(x-w,y0),(x+w,y0),(x+1,y0+h),(x,y0+h)],fill=hx('#0f1a33'));d.polygon([(x-w,y0),(x-w*.2,y0),(x,y0+h)],fill=hx('#2b4470'))
        for x,l in((60,120),(130,70),(238,96),(742,90),(822,130),(906,80)):y0=int(top[x]);d.line([(x,y0),(x,y0+l)],fill=hx('#7fdcf8'));d.ellipse([x-2,y0+l-2,x+2,y0+l+3],fill=hx('#e4fcff'))
        for (x0,y0),(x1,y1) in(((0,214),(212,236)),((742,232),(960,206))):   # silk bridges
            n=22;P=[(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n+22*math.sin(math.pi*i/n)) for i in range(n+1)]
            for k,c in((0,'#dfe9f8'),(3,'#8fa6d0')):d.line([(x,y+k) for x,y in P],fill=hx(c),width=2)
            d.line([(x,y-15) for x,y in P],fill=hx('#b9c9e6'));[d.line([(x,y-15),(x,y)],fill=hx('#7f95c4')) for x,y in P[::2]]
    draw(a,st);L=Land(a,hz,6);L.ground(['#18233f','#22325a','#30467a','#43609a','#6283ba'],np.clip(ridge(77,hz+10,16,50),hz-4,hz+20))
    L.path(lambda d:505-44*math.sin(d*3.6)-30*d,lambda d:12+76*d,['#3d4670','#4d5888','#626ea0','#7d8aba','#a0add4'],'#151d36')
    L.pebbles(150,('#141c34','#4a62a0','#93b0e0'),4);L.tufts(850,['#1a2a50','#2f5590','#4c9ccc','#a4ecff'],7,(2,7),None,['#a4ecff','#c9f6ff'],.03)
    def cry(d,x,y,h):
        for dx,k in((0,1),(-h*.26,.62),(h*.27,.72)):q=h*k;w=q*.15;X_=x+dx;d.polygon([(X_-w,y),(X_-w*1.15,y-q*.72),(X_,y-q),(X_+w*1.15,y-q*.72),(X_+w,y)],fill=hx('#2b8fb8'));d.polygon([(X_-w,y),(X_-w*1.15,y-q*.72),(X_,y-q),(X_+w*.15,y)],fill=hx('#7fe3f6'));d.line([(X_-w*.5,y-3),(X_-w*.6,y-q*.68)],fill=hx('#eafdff'))
    for x,y,h in((86,300,40),(352,286,26),(690,290,30),(938,330,46)):glow(a,x,y-h*.4,h*1.9,'#6fdcf6',.5);draw(a,lambda d:cry(d,x,y,h))
    def shr(d,x,y,s):   # glowing mushrooms
        for dx,k in((0,1),(9*s,.62),(-8*s,.5)):q=s*k;d.rectangle([x+dx-1.6*q,y-10*q,x+dx+1.6*q,y],fill=hx('#b9cdf0'));d.pieslice([x+dx-8*q,y-19*q,x+dx+8*q,y-3*q],180,360,fill=hx('#3f6fd0'));d.pieslice([x+dx-7*q,y-18*q,x+dx+3*q,y-5*q],180,360,fill=hx('#7fb4ff'));d.ellipse([x+dx-3*q,y-15*q,x+dx-1*q,y-13*q],fill=hx('#eaf6ff'))
    for x,y,s in((420,360,1.2),(640,420,1.7),(30,470,2.2),(560,300,.8)):glow(a,x,y-8*s,24*s,'#6fa8ff',.4);draw(a,lambda d:shr(d,x,y,s))
    for x,y,k in((300,312,.46),(905,316,.46),(70,372,.72),(612,300,.46)):thing(L,'tree-3',x,y,x%2==0,k=k)
    thing(L,'tree-3',768,452);thing(L,'rock-3',300,462);thing(L,'rock-3',560,344,k=.46);thing(L,'rock-3',905,500,True);thing(L,'stump-3',130,508);hero(L,'magic-3-wand',452,478)
    L.paste('#2c4a7a','#080d1c',.5)
    for x,y in((768+64,452-128),(768-52,452-140)):glow(a,x,y,44,'#7fdcf8',.30)
    r=np.random.default_rng(2)
    for _ in range(40):x,y=int(r.integers(5,W-5)),int(r.integers(150,510));a[y,x-1:x+2]=hx('#a8ecff');a[y-1:y+2,x]=hx('#a8ecff')
    return a
def a4():
    hz=254;a=ramp(['#8a74c8','#6b56ac','#51408e','#3b2d70','#2a1f54','#1c143c'],np.clip(np.hypot((X-690)/760,(Y-90)/330),0,1),.9);stars(a,150,4,210)
    glow(a,700,84,150,'#c9b8f6',.5);m=np.hypot(X-700,Y-84);a[m<46]=hx('#d9d2f4');a[(m<46)&(np.hypot(X-690,Y-76)<40)]=hx('#f6f3ff')
    for x,y,r in((686,70,7),(716,96,10),(700,112,4),(722,66,4)):a[np.hypot(X-x,Y-y)<r]=hx('#c0b5e6')
    t=ridge(33,hz+2,66,80);a[Y>t[None]]=hx('#40327a')
    def keep(d):   # Alden's keep: every door stands open and lit
        c=('#1f1744','#30265e','#483a80');b=258
        def tw(x,w,top,r=1):
            d.rectangle([x-w,top,x+w,b],fill=hx(c[1]));d.rectangle([x+w*.35,top,x+w,b],fill=hx(c[0]));d.rectangle([x-w,top,x-w*.7,b],fill=hx(c[2]))
            for q in range(int(-w)-2,int(w)+3,7):d.rectangle([x+q,top-6,x+q+3,top],fill=hx(c[1]))
            if r:d.polygon([(x-w-4,top-4),(x,top-w*2.5),(x+w+4,top-4)],fill=hx(c[0]));d.polygon([(x-w-4,top-4),(x,top-w*2.5),(x-w*.1,top-4)],fill=hx(c[2]))
        tw(352,17,150);tw(530,17,146);d.rectangle([352,184,530,b],fill=hx(c[1]));[d.rectangle([x,177,x+6,184],fill=hx(c[1])) for x in range(354,528,12)];tw(400,13,128);tw(484,13,132);tw(441,23,104);
        for x,y,w,h in((441,b,13,38),(388,b,8,24),(494,b,8,24),(352,b,7,20),(530,b,7,20)):d.pieslice([x-w,y-h-w,x+w,y-h+w],180,360,fill=hx('#e9d4ff'));d.rectangle([x-w,y-h,x+w,y],fill=hx('#e9d4ff'));d.pieslice([x-w*.55,y-h-w*.4,x+w*.55,y-h+w],180,360,fill=hx('#ffffff'));d.rectangle([x-w*.55,y-h+w*.2,x+w*.55,y],fill=hx('#ffffff'))
        for x,y in((352,176),(530,172),(400,154),(484,158),(441,132),(441,160),(420,206),(462,206),(374,210),(508,210)):d.rounded_rectangle([x-2.5,y-6,x+2.5,y+5],2,fill=hx('#d3aeff'))
    draw(a,keep);glow(a,441,238,80,'#d9b8ff',.42);fogband(a,hz-2,34,'#8a78c8',.95,50)
    far_trees(a,4,hz+12,[30,110,190,270,620,790,870,945],'#5b4c98',.55,seed=6)
    L=Land(a,hz,8);L.ground(['#231a48','#31265f','#43357a','#5a4a96','#7a6ab4'])
    L.path(lambda d:441+58*math.sin(d*3.4)+70*d,lambda d:13+70*d,['#4b426c','#5f5582','#766c9a','#9389b2','#b6add0'],'#1f173c')
    L.pebbles(80,('#241b46','#7468a4','#c4bbe4'),4);L.tufts(1300,['#271d50','#4a3b88','#7a68bc','#b7a6ee'],7,(2,9),None,['#e6daff','#c9a6ff'],.03)
    def gr(d):
        for x,y,s,tl in((318,292,1,0),(566,290,1,1),(596,300,1.2,0),(250,340,1.7,-1),(822,396,2.0,1),(396,528,2.6,0)):
            o=tl*2*s;d.ellipse([x-13*s,y-3*s,x+15*s,y+4*s],fill=hx('#1d1540'));d.polygon([(x-8*s+o,y-15*s),(x+8*s+o,y-15*s),(x+8*s,y),(x-8*s,y)],fill=hx('#4a4570'));d.ellipse([x-8*s+o,y-24*s,x+8*s+o,y-8*s],fill=hx('#4a4570'));d.polygon([(x-8*s+o,y-15*s),(x+4*s+o,y-15*s),(x+4*s,y),(x-8*s,y)],fill=hx('#8a84ac'));d.ellipse([x-8*s+o,y-24*s,x+4*s+o,y-9*s],fill=hx('#8a84ac'))
            for k,w in((17,6),(13,8),(9,5)):d.line([(x-5*s+o*.8,y-k*s),(x-5*s+w*s*.9+o*.8,y-k*s)],fill=hx('#57527c'),width=max(1,int(s)))
    draw(a,gr)
    for x,y,k in((330,304,.46),(890,330,.72),(705,302,.46)):thing(L,'tree-4',x,y,x%4==2,k=k,haze=None)
    thing(L,'tree-4',150,440);thing(L,'rock-4',702,470);thing(L,'rock-4',300,392,True,k=.46);thing(L,'stump-4',885,508);hero(L,'melee-4-sword',545,480);thing(L,'rock-4',35,528,True)
    glow(a,702,446,120,'#b78cff',.40,.45);fogband(a,524,42,'#8f7dd0',.40,62,160,16);L.paste('#5b4c98','#0f0a26',.5)
    def gh(x,y,s,fl=1):   # memories of people, thin and see-through
        yy,xx=(Y-y)/s,(X-x)/s*fl;b=((xx/np.maximum(6.2+.10*(yy+20),.5))**2+((yy+22)/11.5)**2<1)|((np.abs(xx+1.6*np.sin(yy*.22))<7-.24*np.maximum(yy+4,0))&(yy>-22)&(yy<20));v=np.clip(.62-.022*(yy+10),.10,.62)*b;q=np.clip(np.floor(v*8+BY*.9)/8,0,1)[...,None];a[:]=(a*(1-q)+np.array(hx('#dcd2ff'))*q).astype(np.uint8)
        for k in(-2.2,2.2):a[((xx-1-k)/1.0)**2+((yy+24)/1.7)**2<1]=hx('#3b2d70')
    gh(610,318,1.05);gh(394,330,1.15,-1);gh(800,322,1.0)
    for x,y in((250,170),(560,214),(360,282),(790,250),(470,360),(90,300),(930,430),(612,404)):glow(a,x,y,20,'#b78cff',.7);a[np.hypot(X-x,Y-y)<2.6]=hx('#f6eeff')
    return a
def a5():
    hz=250;a=ramp(['#fffbe0','#fff0b8','#ffe09a','#fbcb86','#f3b27c','#e59a7c'],np.clip(np.hypot((X-560)/640,(Y-130)/330),0,1),.9);an=np.arctan2(Y-120,X-560);dd=np.hypot(X-560,Y-120);m=(np.sin(an*18)>.25)&(dd>66)&(dd<440);k=(.34*np.clip(1-dd/440,0,1)*m)[...,None];a[:]=(a*(1-k)+255*k*np.array([1,.98,.86])).astype(np.uint8);a[dd<58]=hx('#fffdf0')
    def tw(d,x,w,top,c,dome=True,b=hz+4):
        dk,md,lt,gd=c;d.rectangle([x-w,top,x+w,b],fill=hx(md));d.rectangle([x+w*.35,top,x+w,b],fill=hx(dk));d.rectangle([x-w,top,x-w*.72,b],fill=hx(lt));d.rectangle([x-w-3,top,x+w+3,top+5],fill=hx(gd))
        if dome:d.pieslice([x-w-1,top-w-2,x+w+1,top+w],180,360,fill=hx(gd));d.pieslice([x-w+3,top-w+1,x+w*.2,top+w*.7],180,300,fill=hx('#fff2b0'));d.line([(x,top-w-2),(x,top-w-14)],fill=hx(gd),width=2);d.ellipse([x-3,top-w-19,x+3,top-w-13],fill=hx('#fffbe6'))
        else:[d.rectangle([x+q,top-7,x+q+4,top],fill=hx(lt)) for q in range(int(-w),int(w),9)]
        for y in range(int(top)+14,b-16,24):
            for q in((-.4,.4) if w>14 else (0,)):d.rounded_rectangle([x+q*w-3,y,x+q*w+3,y+12],3,fill=hx('#b0705a'));d.line([(x+q*w-2,y+3),(x+q*w-2,y+10)],fill=hx('#ffe08a'))
    far=('#e3b487','#f0cb98','#fae0b0','#edbb6c');mid=('#dcb896','#f2dcb8','#fff4dc','#e8ae48');near_=('#d2b096','#f6e8d0','#fffdf4','#e6a030')
    draw(a,lambda d:[tw(d,x,w,tp,far) for x,w,tp in((330,13,150),(392,10,128),(452,15,160),(640,14,150),(700,10,122),(760,16,158),(842,11,130),(905,14,150))])
    draw(a,lambda d:[tw(d,x,w,tp,mid,q) for x,w,tp,q in((300,18,176,1),(362,13,164,0),(422,18,186,1),(500,12,170,0),(618,12,170,0),(676,19,182,1),(734,13,166,0),(808,20,176,1),(880,14,160,0),(945,24,184,1))])
    def castle(d):[tw(d,x,w,tp,near_,q) for x,w,tp,q in((505,15,118,1),(612,15,118,1),(559,31,96,1))];d.pieslice([545,196,573,224],180,360,fill=hx('#8a4a34'));d.rectangle([545,210,573,hz],fill=hx('#8a4a34'));d.pieslice([549,200,569,220],180,360,fill=hx('#ffe08a'));d.rectangle([549,210,569,hz],fill=hx('#ffe08a'))
    draw(a,castle);draw(a,lambda d:[d.rectangle([215,hz-16,W,hz+4],fill=hx('#f0dcba')),d.rectangle([215,hz-16,W,hz-12],fill=hx('#fffbea')),d.rectangle([215,hz-3,W,hz+4],fill=hx('#cfa884'))]+[d.rectangle([x,hz-24,x+11,hz-16],fill=hx('#fff4dc')) for x in range(218,W,22) if abs(x-554)>24]+[d.rectangle([534,hz-16,584,hz+4],fill=hx('#f6cf80'))])
    # the wall of light: past it the night never ends, and Afterglow's lamps burn there
    wl=lambda y:214-np.maximum(0,y-hz)*2.1
    ng=X<wl(Y);sky=ramp(['#3a3f86','#2a2d69','#1c1d4c','#121233'],np.clip(1-Y/hz,0,1),.9);b=a.copy();b[:]=sky;stars(b,60,3,190,x0=0,x1=205)
    t_=ridge(9,hz-8,34,50);b[(Y>t_[None])]=hx('#191a40')
    def aft(d):
        for x,y,w,h in((30,hz,17,26),(66,hz,13,34),(100,hz,18,24),(136,hz,12,30),(168,hz,14,22)):d.rectangle([x-w,y-h,x+w,y],fill=hx('#2a2958'));d.polygon([(x-w-4,y-h),(x,y-h-16),(x+w+4,y-h)],fill=hx('#4a3f7a'));d.rounded_rectangle([x-3,y-h+7,x+3,y-h+16],2,fill=hx('#ffd76a'))
        for x,y in((48,206),(84,196),(118,204),(152,198)):d.line([(x,y),(x,hz)],fill=hx('#4a3f7a'),width=2);d.ellipse([x-5,y-6,x+5,y+6],fill=hx('#ffcf60'));d.ellipse([x-3,y-4,x+2,y+2],fill=hx('#fff6cc'))
    draw(b,aft);[glow(b,x,y,34,'#ffcf60',.5) for x,y in((48,206),(84,196),(118,204),(152,198))];q=ng&(Y<hz);a[q]=b[q]
    L=Land(a,hz,15);L.ground(['#8a8a3a','#a9a144','#c6b850','#dfd068','#f2e88e'])
    L.path(lambda d:559-46*math.sin(d*3.2)-56*d,lambda d:22+92*d,['#dcc3a4','#ead6b8','#f5e7cc','#fdf4e0'],'#b88a4a')
    gv=L.v/9.5;gu=(X-np.vectorize(lambda d:559-46*math.sin(d*3.2)-56*d)(L.dep[:,0])[:,None])/(8+30*L.dep);ln=L.p&((np.abs(gv-np.round(gv))<.055)|(np.abs(gu+.5*(np.floor(gv+.5)%2)-np.round(gu+.5*(np.floor(gv+.5)%2)))<.045));a[ln]=hx('#cdab84')
    nd=ng&(Y>=hz);a[nd]=(a[nd]*np.array([.30,.32,.62])+np.array([14,12,40])).astype(np.uint8);L.keep|=ng
    L.tufts(1500,['#7d8036','#a8a03e','#d4c454','#f8f09a'],7,(2,8),None,['#ffffff','#ff9a5a','#ffd23e'],.05);L.tufts(160,['#1c1c4a','#2e2f6c','#4a4a94','#7a78c8'],8,(2,8),lambda x,y:False)
    def pots(d):
        for x,y,s in((478,282,1),(640,282,1),(440,330,1.5),(625,346,1.5)):
            for k in range(-3,4):d.line([(x,y-16*s),(x+k*5*s,y-(34-abs(k)*3)*s)],fill=hx('#8a9a3a'),width=max(1,int(1.4*s)));q=(x+k*5*s,y-(35-abs(k)*3)*s);d.ellipse([q[0]-3*s,q[1]-3*s,q[0]+3*s,q[1]+3*s],fill=hx('#ff9a3e'));d.ellipse([q[0]-1.4*s,q[1]-1.4*s,q[0]+1.2*s,q[1]+1.2*s],fill=hx('#fff0a0'))
            d.polygon([(x-10*s,y-16*s),(x+10*s,y-16*s),(x+7*s,y),(x-7*s,y)],fill=hx('#fbf4e6'));d.polygon([(x+2*s,y-16*s),(x+10*s,y-16*s),(x+7*s,y),(x+2*s,y)],fill=hx('#d6bd9e'));d.rectangle([x-12*s,y-19*s,x+12*s,y-15*s],fill=hx('#e8a83a'));d.rectangle([x-12*s,y-19*s,x+2*s,y-17*s],fill=hx('#ffe08a'))
    draw(a,pots)
    for x,y,k in((335,302,.46),(905,318,.72),(745,298,.46)):thing(L,'tree-5',x,y,x%2==0,k=k,haze=.08)
    thing(L,'tree-5',800,456);thing(L,'rock-5',372,464);thing(L,'rock-5',700,330,k=.46,haze=.05);thing(L,'rock-5',920,520,True);thing(L,'stump-5',250,520);hero(L,'ranged-5-slingshot',530,484,True)
    sb=lambda sd,w=140:bush([((w*.3,30,0),(w*.24,18,12),'gl','oval',2.4),((w*.62,27,2),(w*.28,22,12),'glE','oval',2.4)],w,58,sd);L.put(sb(3,120),None,642,560,0);L.put(sb(4,84),None,262,322,.05)
    L.paste('#ffe6a8','#5a3a2a',.36)
    # the wall itself: a curtain of light that stands on the line between the gold pylons
    base=np.where(np.arange(W)<214,hz+(214-np.arange(W))/2.1,hz)[None];c=(X<=216)&(Y<=base);up=np.clip((base-Y)/np.maximum(base,1),0,1)
    st_=.55*vn(71,X/5.,Y*0)+.45*vn(72,X/17.,Y*0);v=np.clip(.10+.44*np.clip(st_-.34,0,1)*1.5+.62*np.clip(1-up*5.2,0,1)**1.4+.75*np.clip(1-(216-X)/26.,0,1)**1.3,0,1)*c;s_=np.clip(np.floor(v*9+BY*.9)/9,0,1)[...,None];a[:]=(a*(1-s_)+np.array([255,246,206])*s_).astype(np.uint8)
    o=np.where(X>216,np.clip(1-(X-216)/34.,0,1)**1.6*(Y<hz+4)*.8,np.clip(1-(Y-base)/(10+12*L.dep),0,1)*(Y>base)*.85);s_=np.clip(np.floor(o*6+BY*.9)/6,0,1)[...,None];a[:]=(a*(1-s_)+np.array([255,252,226])*s_).astype(np.uint8)
    def pyl(d):
        for x,s in((8,1.9),(76,1.55),(136,1.25),(182,1.0),(215,.85)):
            y=hz+(214-min(x,214))/2.1+4;h=44*s;w=6.5*s;d.ellipse([x-w*2,y-w*.6,x+w*2,y+w*.6],fill=hx('#7a6a3a'));d.rectangle([x-w*1.5,y-5*s,x+w*1.5,y],fill=hx('#e6a030'));d.rectangle([x-w*1.5,y-5*s,x,y-3*s],fill=hx('#ffe08a'));d.polygon([(x-w,y-5*s),(x-w*.6,y-h),(x+w*.6,y-h),(x+w,y-5*s)],fill=hx('#d8bfa0'));d.polygon([(x-w,y-5*s),(x-w*.6,y-h),(x+w*.15,y-h),(x+w*.25,y-5*s)],fill=hx('#fffaf0'));d.rectangle([x-w*.9,y-h-3*s,x+w*.9,y-h],fill=hx('#e6a030'));d.ellipse([x-w*.95,y-h-14*s,x+w*.95,y-h-2*s],fill=hx('#ffd75e'));d.ellipse([x-w*.6,y-h-12.5*s,x+w*.35,y-h-6*s],fill=hx('#fffdf0'))
    draw(a,pyl)
    r=np.random.default_rng(5)
    for _ in range(44):x,y=int(r.integers(230,W-5)),int(r.integers(90,500));a[y,x-1:x+2]=(255,255,238);a[y-1:y+2,x]=(255,255,238)
    return a
def a6():
    hz=248;a=ramp(['#5a62c4','#4046a4','#2d3084','#1f2064','#141446','#0c0c2e'],np.clip(np.hypot((X-480)/600,(Y-230)/300),0,1),.9);n=noise(3,130,52)*noise(8,60,30);s=np.clip((n-.26)*3.2,0,1);k=np.floor(s*6+BY*.9)/6;a[:]=(a*(1-.55*k[...,None])+np.array(hx('#c25fc0'))*.55*k[...,None]).astype(np.uint8);stars(a,330,5,hz)
    def cau(d):   # falling pieces of dead stars
        for x,y,l in((150,44,70),(300,24,48),(742,40,74),(880,70,56),(620,18,40)):
            for i in range(l):c=('#fffdf0','#ffd9f0','#b98ae8','#6f64c8')[min(3,i*4//l)];d.rectangle([x+i,y-i*.55,x+i+1,y-i*.55+max(0,3-i*4//l)],fill=hx(c))
    draw(a,cau);cx,cy=480,150;glow(a,cx,cy,190,'#ffe9a0',.70);glow(a,cx,cy,90,'#fffbe0',.75);m=np.abs(X-cx)*np.abs(Y-cy);a[(m<130)&(np.hypot(X-cx,Y-cy)<98)]=hx('#ffe07a');a[(m<48)&(np.hypot(X-cx,Y-cy)<90)]=hx('#fffdf0');a[np.hypot(X-cx,Y-cy)<20]=hx('#fffdf0')
    def rings(d):   # broken rings that still hold the Last Star
        for R,q,c in((64,.34,'#6a5ab8'),(86,.30,'#8d78d8')):
            for a0,a1 in((-24,74),(96,160),(188,262),(286,322)):d.arc([cx-R*1.5,cy-R*q*1.5,cx+R*1.5,cy+R*q*1.5],a0,a1,fill=hx(c),width=4);d.arc([cx-R*1.5,cy-R*q*1.5,cx+R*1.5,cy+R*q*1.5],a0,a1,fill=hx('#d9c8ff'),width=1)
    draw(a,rings)
    def wall(d):   # the wall of the pit, covered in the names of thieves
        for s_ in(-1,1):
            X0=lambda q:480+s_*q;d.polygon([(X0(500),60),(X0(400),92),(X0(330),140),(X0(262),196),(X0(236),hz+12),(X0(500),hz+12)],fill=hx('#14143c'));d.line([(X0(500),60),(X0(400),92),(X0(330),140),(X0(262),196),(X0(236),hz+8)],fill=hx('#5a5cb0'),width=3);d.line([(X0(500),63),(X0(400),95),(X0(330),143),(X0(262),199)],fill=hx('#2c2e74'),width=3)
            r=np.random.default_rng(20+s_)
            for j in range(11):
                y=96+j*14;x=490
                while x>250+max(0,(200-y))*1.05+ (12 if y>196 else 34):
                    w=r.integers(9,24);
                    if y>66+(500-x)*.34+8 and r.random()<.86:d.line([(X0(x),y+(500-x)*.05),(X0(x-w),y+(500-x+w)*.05)],fill=hx(('#6d70d0','#9b86e0','#ffe9a0')[0 if r.random()<.72 else (1 if r.random()<.8 else 2)]),width=2)
                    x-=w+6
    draw(a,wall)
    def isl(d,x,y,w):
        d.polygon([(x-w,y),(x-w*.55,y-w*.18),(x+w*.55,y-w*.16),(x+w,y),(x+w*.42,y+w*.55),(x-w*.06,y+w*.95),(x-w*.6,y+w*.42)],fill=hx('#20225a'));d.polygon([(x-w,y),(x-w*.55,y-w*.18),(x+w*.55,y-w*.16),(x+w,y),(x,y+w*.16)],fill=hx('#7b84d6'));d.polygon([(x-w,y),(x,y+w*.16),(x-w*.06,y+w*.95),(x-w*.6,y+w*.42)],fill=hx('#3c4096'))
    draw(a,lambda d:[isl(d,x,y,w) for x,y,w in((262,140,40),(702,152,46),(352,74,18),(604,92,20),(770,92,14))])
    for x,y in((262,140),(702,152)):
        im=Image.open('out/tree-6@1.25.png').convert('RGBA');im=im.resize((im.width*2//3,im.height*2//3),0);A=np.array(im);fx=int(FT['tree-6@1.25'][0]*2/3);yy,xx=y-A.shape[0]+4,x-fx;q=A[...,3]>127;a[yy:yy+A.shape[0],xx:xx+A.shape[1]][q]=A[...,:3][q]
    e=np.clip(ridge(88,hz+14,26,60)+16*np.exp(-((np.arange(W)-480)/150.)**2),hz-6,hz+34);glow(a,480,hz+24,230,'#ffd98a',.55,.36)
    L=Land(a,hz,16);L.ground(['#0d0e30','#181a48','#262a68','#3a408e','#5a63bc'],e);rm=(Y>=e[None])&(Y<e[None]+3);a[rm]=hx('#ffe2a0');rm=(Y>=e[None]+3)&(Y<e[None]+6);a[rm]=hx('#8d78d8')
    L.path(lambda d:480+40*math.sin(d*4.0)-20*d,lambda d:13+72*d,['#34357c','#45479a','#5a5db6','#787ed2','#a3a9ee'],'#0a0a26')
    cr=L.mask&~L.p&(np.abs(vn(31,X/54,L.v/8)-.5)<.012+.010*L.dep);a[cr]=hx('#8f6cd8');cr2=L.mask&~L.p&(np.abs(vn(31,X/54,L.v/8)-.5)<.004+.003*L.dep);a[cr2]=hx('#f0c6ff')
    sh=L.mask&~L.p&(((X*.8+Y*1.7)%170)<9+16*L.dep)&(vn(44,X/60,L.v/9)>.52);a[sh]=np.minimum(255,a[sh].astype(int)+np.array([26,28,52])).astype(np.uint8)
    L.pebbles(90,('#0c0c2a','#4a50a4','#aab0f0'),4)
    def bits(d):
        r=np.random.default_rng(6)
        for _ in range(64):
            x,y=int(r.integers(6,W-6)),int(r.integers(hz+30,H-6));s_=1+(y-hz)/150
            if L.p[y,x]:continue
            d.polygon([(x,y-4*s_),(x+s_,y-s_),(x+4*s_,y),(x+s_,y+s_),(x,y+4*s_),(x-s_,y+s_),(x-4*s_,y),(x-s_,y-s_)],fill=hx('#ffe9a0'));d.point((x,y),fill=hx('#ffffff'))
        for x,y,h in((52,352,60),(74,360,36),(928,300,38),(300,318,34),(664,300,26)):w=h*.15;d.polygon([(x-w,y),(x-w*1.15,y-h*.7),(x+w*.2,y-h),(x+w*1.15,y-h*.62),(x+w,y)],fill=hx('#7a5ac0'));d.polygon([(x-w,y),(x-w*1.15,y-h*.7),(x+w*.2,y-h),(x-w*.1,y)],fill=hx('#e79ae0'));d.line([(x-w*.6,y-4),(x-w*.6,y-h*.62)],fill=hx('#fff0ff'))
    draw(a,bits)
    for x,y,k in((330,308,.46),(905,372,.72),(642,312,.46)):thing(L,'tree-6',x,y,x%2==0,k=k,haze=.05)
    thing(L,'tree-6',190,452);thing(L,'rock-6',640,462);thing(L,'rock-6',735,338,k=.46,haze=.05);thing(L,'rock-6',60,522,True);thing(L,'stump-6',858,512);hero(L,'magic-6-tome',476,486)
    glow(a,640,440,110,'#ffe9a0',.35,.5);L.paste('#4a4fae','#05051a',.55)
    return a
if __name__=='__main__':
    for c in sys.argv[1]:save(globals()['a'+c](),c)
