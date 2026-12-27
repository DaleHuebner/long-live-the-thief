# moretrees.py AREA [names]: other shapes of the trees of an area (tree<i>_3 to _6) and the one you can cut (cut<i>), into art/flora
import sys,json,os;sys.path.insert(0,'/home/user/bake/all')
import numpy as np
from trees import *
import flora,blib;flora.BOT[0]=52;flora.bigger(3);flora.LEAF[0]=3
from flora import make
i=int(sys.argv[1]);O=os.environ.get('OUT','/home/user/game/art/flora/')
BK={1:('pbark','pbarkD'),2:('mbark','mbarkD'),3:('ebark','ebarkD'),4:('gbark','gbarkD'),5:('lbark','lbarkD'),6:('sbark','sbarkD')}[i];WD={1:('pwood','pwoodD'),2:('mwood','mwoodD'),3:('ewood','ewoodD'),4:('gwood','gwoodD'),5:('lwood','lwoodD'),6:('swood','swoodD')}[i]
def bark(seed,s=1.3):return crackmat(*BK,'aether',s,seed) if i==5 else starmat(*BK,seed) if i==6 else barkmat(*BK,s,seed,.11 if i==3 else 0.)
LV={1:(('moss','oval',2.3),('moss','oval',2.3)),2:(('mah','oval',2.5),('mah','oval',2.5)),3:(('eb','point',2.6),('eb','point',2.6)),4:(('gh','round',2.2),('gh','round',2.2)),5:(('gl','big',1.9),('glE','big',1.8)),6:(('neb','big',1.9),('nebP','big',1.9))}[i]
def drips(cl,x,y,z,g,s,n):
    for _ in range(n):
        px=x+g.uniform(-1,1)*s
        if i==4:l=g.uniform(8,20);cl.append((V(px,y-l*.5,z+g.uniform(-3,4)),(.5,l*.5,.5),'gh','dripS',17,{'lift':.02}))
        elif i==2:l=g.uniform(5,11);cl.append((V(px,y-s*.4-l*.5,z+s*.6),(.55,l*.6,.5),'lich','dripS',13,{'lift':.04}))
def hang(P_,x,y,z,g):
    if i==3:p=V(x,y,z);l=g.uniform(8,16);s=2.8;P_+=[C(p+V(0,5,0),p-V(0,l,0),.42,.42,m('thread')),E(p-V(0,l+s*1.4,0),(s,s*1.75,s),lambda q_:WH(np.abs((q_[...,1]+.35*q_[...,0])%2.3-1.1)<.42,m('silkD'),m('thread')))]
    if i==5:P_+=[C(V(x,y+8,z),V(x,y+2,z),.4,.4,m('lbark')),E((x,y,z),(2.1,2.7,2.1),m('aether'))]
    if i==6:p=V(x,y,z);P_+=[C(p+V(0,6,0),p-V(0,4,0),.35,.35,m('gold')),plate(p-V(0,7.5,0),frame((0,1,0),(0,0,1)),star_poly(5,3.8,1.7),1.0,'starg',edge=2.0)]
def broad(seed,h,R,lean,crown,low,n,half=1.):   # trunk height, thickness, lean, crown radius, lowest branch, branches
    g=g_(seed);top=V(lean,h,0);mid=V(lean*.35+g.uniform(-3,3),h*.5,g.uniform(-2,2));B_=limb([(0,-1,0),tuple(mid*.5+V(g.uniform(-2,2),0,0)),tuple(mid),tuple(top)],[R*1.25,R,R*.86,R*.62],12)+roots(R,5+seed%3,R*1.35,R*.38,g.uniform(0,60),seed);cl=[];P_=[];T_=[]
    for k in range(n):
        a=np.radians(k*360/n+g.uniform(-22,22)+20);d=V(np.cos(a),0,np.sin(a));y0=h*(low+(1-low)*g.uniform(.0,.8));f=y0/h;o=V(*(mid*2*f if f<.5 else mid+(top-mid)*(f-.5)*2));L=crown*g.uniform(.62,1.0);e=o+d*L*V(1,0,.8)+V(0,crown*g.uniform(.35,.85),0)
        B_+=limb([tuple(o),tuple((o+e)*.5+V(0,-crown*.06,0)),tuple(e)],[R*.52,R*.36,R*.14],7);T_.append((e,crown*g.uniform(.38,.52)))
    T_.append((top+V(g.uniform(-3,3),crown*.75,0),crown*.55))
    if i!=4:T_.append((top+V(0,crown*.35,crown*.45),crown*.52))
    P_=[rblob(B_,2.0,bark(seed))]
    for k,(e,s) in enumerate(T_):
        if g.uniform()>half:continue
        lv=LV[0] if g.uniform()<.75 else LV[1]
        if i==6:lv=(('neb','nebP','nebB')[k%3],'big',1.9)
        cl.append((tuple(e),(s,s*(.45 if i in(3,4) else .68),s),*lv))
        if g.uniform()<.6:q=nrm(V(g.uniform(-1,1),g.uniform(-.2,.5),g.uniform(-.3,1)));cl.append((tuple(e+q*s*.8),(s*.6,s*(.3 if i in(3,4) else .42),s*.6),*lv))
        if i in(2,4):drips(cl,*e,g,s,5 if i==4 else 2)
        if i in(3,5,6) and e[2]>-4 and g.uniform()<.55:hang(P_,e[0]+g.uniform(-3,3),e[1]-s*.8,e[2]+s*.4,g)
    if half<1:   # twigs without leaves
        for k,(e,s) in enumerate(T_):
            if k>=n:e=top;s=s*.8
            for _ in range(3):q=nrm(V(g.uniform(-1,1),g.uniform(.1,1),g.uniform(-.6,.6)));P_+=[C(e,e+q*s*g.uniform(.7,1.2),R*.13,.25,m(BK[0]))]
    X=abs(lean)+crown*1.8;return P_,cl,dict(W=int(X*2.2*1.36)+90,H=int((h+crown*1.9)*2.72)+40,yaw=0,ox=-lean*1.36,crown=(lean,h+crown*.4,0))
def pine(seed,H,R0,rows,bend=0.):   # rows of boughs that get smaller to the top, never quite even
    g=g_(seed);P_=[rblob([C((0,-1,0),(bend*.3,H*.4,0),R0,R0*.75,0),C((bend*.3,H*.4,0),(bend,H*.86,0),R0*.72,.9,0)]+roots(R0*.95,5,R0*1.25,R0*.4,20,seed),2.2,barkmat('pbark','pbarkD',1.2,seed))];cl=[];W=H*.27*(1.25 if rows<5 else 1.)
    for j in range(rows):
        f=j/(rows-1);y=H*(.34+.56*f);R=W*(1-f*.80)*g.uniform(.88,1.12);bx=bend*(y/H)**1.5;n=max(5,int(9-4*f));c0=V(bx,y+1,0);cl.append((c0,(R*.56,R*.44,R*.56),'pine','needle',2.4,{'lift':-.05}))
        for q in range(n):
            a=2*np.pi*(q+.5*(j%2)+g.uniform(-.2,.2))/n;d=V(np.cos(a),0,np.sin(a));L=R*g.uniform(.72,1.16)
            for t_,rr,dy in((.40,.27,-.02),(.62,.225,-.14),(.82,.165,-.28),(.98,.10,-.40)):cl.append((c0+V(0,dy*R-1,0)+d*L*t_,(R*rr,R*rr*.80,R*rr),'pine','needle',2.0,{'lift':.03-.05*(t_<.5)}))
    cl+=[(V(bend,H*.95,0),(3.2,5.4,3.2),'pine','needle',2.8,{'lift':.06}),(V(bend,H,0),(1.8,4,1.8),'pine','needles',6,{'lift':.10})]
    return P_,cl,dict(W=int(W*6.4)+60,H=int(H*2.9)+30,yaw=0,crown=(0,H*.55,0))
def cutme():   # the one to cut: lighter bark, no low boughs, and (in bite) a notch that somebody has already made
    P_,cl,o=TREE[i-1]('tree')
    if i==1:cl=[c for c in cl if c[0][1]>47 or np.hypot(c[0][0],c[0][2])<8 and c[0][1]>47];P_=P_[:1]
    return P_,cl,o
def bite(im,ft):   # an axe has been here: a deep notch with fresh wood in it, and chips on the ground
    from PIL import Image,ImageDraw
    a=np.array(im);K=8;fx,fy=ft;yc=int(fy-46);row=a[yc,:,3]>127;x0=x1=int(fx)
    while not row[x0]:x0+=1
    while x0>0 and row[x0-1]:x0-=1
    x1=max(x1,x0)
    while x1<a.shape[1]-1 and row[x1+1]:x1+=1
    w=x1-x0+1;dp=min(w*.66,34);h=min(19,w*.42);hx=lambda c:tuple(int(c[k:k+2],16) for k in(1,3,5))+(255,)
    W={1:('#a06a34','#f0cc86','#fff0c0'),2:('#a85a34','#f0a870','#ffd8a8'),3:('#4a4468','#b8a8d8','#ece0ff'),4:('#8a6cb8','#efe4ff','#ffffff'),5:('#a87432','#ffdc92','#fff6cc'),6:('#6a5cc0','#c8b8ff','#fff6c0')}[i];ink=(22,14,26,255)
    L=Image.new('RGBA',(im.width*K,im.height*K),(0,0,0,0));d=ImageDraw.Draw(L);P=lambda *q:[((x)*K,(y)*K) for x,y in q];xl=x0-1.5
    d.polygon(P((xl-1.5,yc-h-2.5),(x0+dp+2.5,yc+.5),(xl-1.5,yc+h+2.5)),fill=ink);d.polygon(P((xl+1,yc-h+1),(x0+dp,yc),(xl+1,yc+1)),fill=hx(W[0]));d.polygon(P((xl+1,yc+1),(x0+dp,yc),(xl+1,yc+h-1)),fill=hx(W[1]))
    for q in(.35,.68):d.line(P((xl+2,yc+1+h*q*.95),(x0+dp*(1-q*.8),yc+.8+h*q*.18)),fill=hx(W[0]),width=int(1.1*K))
    d.line(P((xl+1,yc+1.2),(x0+dp-2,yc+.4)),fill=hx(W[2]),width=int(1.8*K))
    er=Image.new('L',L.size,0);de=ImageDraw.Draw(er);tip=x0+dp*.42;d.polygon(P((xl-4,yc-h*.80),(tip+2,yc),(xl-4,yc+h*.80)),fill=ink);de.polygon(P((xl-5,yc-h*.80+1.2),(tip,yc),(xl-5,yc+h*.80-1.2)),fill=255)
    for x,y,r in((x0-14,fy+4,5),(x0-4,fy+12,4.2),(x0-24,fy+13,4.4),(x0+dp,fy+16,4)):
        d.polygon(P((x-r-1.4,y+.5),(x-1,y-r*.6-1.4),(x+r+1.4,y-.5),(x+1,y+r*.6+1.4)),fill=ink);d.polygon(P((x-r,y+.4),(x-1,y-r*.6),(x+r,y-.4),(x+1,y+r*.6)),fill=hx(W[1]))
    n=max(0,int(fy+22-im.height));B=Image.new('RGBA',(im.width,im.height+n),(0,0,0,0));B.paste(im,(0,0));L=L.convert('RGBa').resize(im.size,Image.BOX).convert('RGBA');B.alpha_composite(L);E_=np.array(er.resize(im.size,Image.BOX));A=np.array(B);A[:im.height][E_>127]=0;return Image.fromarray(A),ft
def lighter():
    for n in BK:
        L=blib.RAMP.get(n)
        if L is None:continue
        L=[tuple(int(c[k:k+2],16) for k in(1,3,5)) if isinstance(c,str) else tuple(c[:3]) for c in L] if not isinstance(L,np.ndarray) else L
        W_=blib.RAMP[WD[0]];W_=[tuple(int(c[k:k+2],16) for k in(1,3,5)) if isinstance(c,str) else tuple(c[:3]) for c in W_] if not isinstance(W_,np.ndarray) else W_
        o=[tuple(int(a*.62+b*.38+10) if a*.62+b*.38<245 else 255 for a,b in zip(x,y)) for x,y in zip(L,W_)];blib.RAMP[n]=['#%02x%02x%02x'%c for c in o] if isinstance(blib.RAMP[n][0],str) else (np.array(o,blib.RAMP[n].dtype) if isinstance(blib.RAMP[n],np.ndarray) else o)
S={1:{3:lambda:pine(31,72,4.6,5),4:lambda:pine(32,134,6.2,8,5.),5:lambda:broad(33,46,7.2,5,27,.55,5),6:lambda:pine(34,100,7.0,6,-9.)},
2:{3:lambda:broad(41,40,5.4,-6,19,.55,4),4:lambda:broad(42,82,8.0,9,22,.62,5),5:lambda:broad(43,48,9.4,-12,31,.5,6),6:lambda:broad(44,62,7.6,7,22,.45,6,.35)},
3:{3:lambda:broad(51,38,5.0,5,19,.6,4),4:lambda:broad(52,84,7.0,-7,22,.6,6),5:lambda:broad(53,50,8.4,9,31,.45,6),6:lambda:broad(54,64,7.0,-10,23,.4,6,.4)},
4:{3:lambda:broad(61,40,5.0,-5,18,.5,5),4:lambda:broad(62,82,7.4,6,22,.6,6),5:lambda:broad(63,48,8.8,-9,30,.45,7),6:lambda:broad(64,62,7.6,8,24,.35,7,.2)},
5:{3:lambda:broad(71,38,5.2,4,19,.6,4),4:lambda:broad(72,80,7.4,-6,22,.6,6),5:lambda:broad(73,46,9.4,8,32,.5,6),6:lambda:broad(74,60,7.8,-9,23,.45,6,.45)},
6:{3:lambda:broad(81,40,5.2,-5,19,.55,4),4:lambda:broad(82,84,7.4,8,22,.6,6),5:lambda:broad(83,48,9.2,-10,31,.5,6),6:lambda:broad(84,62,7.6,9,23,.45,6,.4)}}[i]
w=sys.argv[2:] or ['3','4','5','6','cut'];o={}
for n in w:
    if n=='cut':sp=cutme();lighter();im,ft=make(sp,3.0,tilt=36,yaw=sp[2].get('yaw',30),seed=1);im,ft=bite(im,ft);nm=f'cut{i}'
    else:im,ft=make(S[int(n)](),3.0,tilt=36,seed=int(n));nm=f'tree{i}_{n}'
    im.save(O+nm+'.png');o[nm]=[im.size[0],im.size[1],int(ft[0]),int(ft[1])];print(nm,im.size,ft,flush=True)
import fcntl
f=open(O+f'info{i}.json','r+') if os.path.exists(O+f'info{i}.json') else open(O+f'info{i}.json','w+');fcntl.flock(f,2);t=f.read();J=json.loads(t) if t else {};J.update(o);f.seek(0);f.truncate();json.dump(J,f);f.close()
