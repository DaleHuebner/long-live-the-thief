# The weavers of the Loomdeep for people who do not like spiders: the same two foes as cats and as friendly blobs.
# Same names as the spiders with -cat or -blob behind them; mob_rig.gd picks one by the setting "spiders".
from mob import *
def on(bone,*ps):   # these pieces follow one bone
    o=[]
    def go(a):
        for x in a:
            if isinstance(x,(list,tuple)):go(x)
            else:x.bn=bone;o.append(x)
    go(ps);return o
def bend_(bones,*ps):   # these pieces bend between the given bones
    for p in ps:p.only=bones
    return list(ps)
def mir(d):
    o={}
    for n,s in d.items():
        a,b=s.split('>');A=[float(q) for q in a.split(',')];B=[float(q) for q in b.split(',')]
        for k,t in((1,'L'),(-1,'R')):o[n[:1]+t+n[1:] if n[0] in'FB' else n+t]=f'{k*A[0]},{A[1]},{A[2]}>{k*B[0]},{B[1]},{B[2]},{B[3]}'
    return o
def yarn(c,r,a='thread',b='silk',d='silkD',R=None):   # wound ball: three bundles of thread that cross each other
    Rs=[rot(20,30),rot(100,-35),rot(-40,75)]
    def mt(q):
        n=q/np.maximum(np.linalg.norm(q,axis=-1,keepdims=True),1e-6);out=None
        for i,(M_,w) in enumerate(zip(Rs,(.42,.40,9.))):
            t=n@M_;u=t[...,1];s=WH(np.abs(((u*r/2.7)%1)-.5)<.17,m(d),m(a) if i!=1 else m(b))
            out=s if out is None else WH(done,out,s);k=np.abs(u)<w;done=k if i==0 else done|k
        return out
    return P(np.asarray(c,float),R,r+.6,lambda q:np.linalg.norm(q,axis=-1)-r,mt,.7)
def eye(H,rx,ry,rz,az,el,w,h,iris='thread',shut=False):   # big soft eyes that lie on the round head
    o=[]
    for k in(-1,1):
        t=np.radians(az);e=np.radians(el);d=V(np.sin(t)*k*np.cos(e),np.sin(e),np.cos(t)*np.cos(e));c=H+d*V(rx,ry,rz);n=nrm(d/V(rx,ry,rz));R=frame((0,1,0),n)
        o+=[E(c-n*.1,(w*1.14,h*1.10,.55),m('black'),R),E(c+n*.12+R@V(0,-h*.16,0),(w*.84,h*.76,.55),m(iris),R),E(c+n*.30+R@V(0,-h*.02,0),(w*.50,h*.66,.55),m('black'),R),E(c+n*.62+R@V(-w*.30,h*.36,0),(w*.30,h*.26,.4),m('g_white'),R),E(c+n*.62+R@V(w*.30,-h*.34,0),(w*.15,h*.13,.35),m('g_white'),R)]
    return o
def cathead(H,s,fur,pale,stripe,ear='rose',iris='thread',cheeks=1.,tufts_=()):   # round, with wide cheeks, a short muzzle and big ears
    H=np.asarray(H,float);h=blob([E(H,(10.6*s,9.2*s,9.2*s),0),E(H+V(5.0*s,-2.9*s,2.0*s),(5.4*s*cheeks,4.5*s,5.4*s),0),E(H+V(-5.0*s,-2.9*s,2.0*s),(5.4*s*cheeks,4.5*s,5.4*s),0)]+[C(H+V(k*8*s,y*s,.5*s),H+V(k*(8+l)*s,(y-l*.62)*s,-.4*s),2.5*s,.5*s,0) for k in(-1,1) for y,l in tufts_],3*s if not tufts_ else 1.3*s,fur)
    def mt(q):   # three stripes on the brow and two on each cheek
        x,y,z=(q/s)[...,0],(q/s)[...,1],(q/s)[...,2];b=(y>3.6-np.abs(x)*.10)&(z>-3)&((np.abs(x)<.75)|((np.abs(np.abs(x)-2.9)<.65)&(y>4.7)));c=(np.abs(x)>8.7)&(z>-2)&(z<5.5)&((np.abs(y+.6)<.65)|(np.abs(y+3.0)<.65));return WH(b|c,m(stripe),m(fur))
    f0=h.c-H;h.mat=lambda q:mt(q+f0)
    o=[h,blob([E(H+V(2.0*s,-3.7*s,8.7*s),(2.7*s,2.1*s,2.0*s),0),E(H+V(-2.0*s,-3.7*s,8.7*s),(2.7*s,2.1*s,2.0*s),0),E(H+V(0,-5.6*s,7.9*s),(2.1*s,1.5*s,1.9*s),0)],.7*s,pale)]
    o.append(blob([E(H+V(.55*s,-2.05*s,10.5*s),(.75*s,.55*s,.6*s),0),E(H+V(-.55*s,-2.05*s,10.5*s),(.75*s,.55*s,.6*s),0),E(H+V(0,-2.6*s,10.55*s),(.45*s,.5*s,.5*s),0)],.4*s,'rose'))
    for k in(-1,1):
        o+=tube([H+V(0,-3.3*s,10.7*s),H+V(k*.9*s,-4.55*s,10.75*s),H+V(k*2.2*s,-4.2*s,10.6*s)],[.26*s,.30*s,.2*s],'black',5)
        for i in range(3):   # whiskers
            a=H+V(k*4.0*s,(-3.0-.75*i)*s,8.9*s);o.append(C(a,a+V(k*7.4,1.5-1.5*i,-1.0)*s,.27*s,.12*s,m('g_white')))
        p=H+V(k*6.3*s,6.0*s,-.4*s);d=nrm(V(k*.40,1,-.06));R=frame(d,V(k*.30,.0,1))
        tri=lambda w,l:[(-w,-2.2),(w,-2.2),(w*.86,l*.30),(w*.18,l*.93),(0,l),(-w*.18,l*.93),(-w*.86,l*.30)]
        o+=[plate(p,R,[(x*s,y*s) for x,y in tri(4.4,8.6)],1.15*s,fur,lambda x,y:-.055*x*x/s),plate(p+R[:,2]*.95*s,R,[(x*s,y*s) for x,y in tri(2.7,5.9)],.6*s,ear,lambda x,y:-.055*x*x/s)]
    return o+eye(H,10.4*s,9.0*s,9.5*s,31,3,2.15*s,2.75*s,iris)
def catleg(k,x,z,h,r,mat,sock,back=False):   # short leg with a soft round paw, no claws
    p=[V(k*x,h,z),V(k*(x+.3),h*.52,z+(1.6 if back else -.9)),V(k*(x+.3),r*.85,z-(.8 if back else 0))]
    a=blob([C(p[0],p[1],r*(1.55 if back else 1.25),r*1.05,0),C(p[1],p[2],r*1.05,r*.95,0)],r*.5,mat);ft=p[2]*V(1,0,1);y1=h*.36;c=a.c;a.mat=lambda q:WH((q+c)[...,1]<y1,m(sock),m(mat))
    b=blob([E(ft+V(0,r*.72,r*.55),(r*1.18,r*.78,r*1.45),0)]+[E(ft+V((i-1)*r*.68,r*.55,r*1.75),(r*.46,r*.5,r*.5),0) for i in range(3)],r*.28,sock);n=('B' if back else 'F')+('L' if k>0 else 'R');return bend_([n,n+'2','body'],a)+on(n+'2',b)
def needles(c,l,s=1.):   # two knitting needles
    o=[]
    for k in(-1,1):d=nrm(V(k*.75,1,.22*k));o+=[C(c-d*l*.55,c+d*l*.55,.55*s,.45*s,m('tung')),E(c+d*l*.58,(1.25*s,)*3,m('brass'))]
    return o
def bell(p,s=1.):p=np.asarray(p,float);return [E(p,(1.7*s,1.7*s,1.7*s),m('brass')),torus(p,1.72*s,.3*s,'brass'),E(p+V(0,-.75*s,1.35*s),(.4*s,.75*s,.4*s),m('black'))]
# --- the Silkweaver: a small gray cat with a ball of yarn on its back
def weaver_cat():
    P_=[];F='hairS';S='slate';W='silk'
    b=blob([E((0,17.5,6),(7.6,7.8,7.4),0),E((0,17.0,-3),(8.6,8.4,9.0),0),E((0,17.0,-10),(8.4,8.2,7.6),0)],4,F);c=b.c
    def mt(q):
        q=q+c;x,y,z=q[...,0],q[...,1],q[...,2];return WH(y<11.6+np.abs(x)*.15,m(W),WH((np.abs(((z+20.4-np.abs(x)*.12)/5.2)%1-.5)<.17)&(y>15.5)&(z<4),m(S),m(F)))
    b.mat=mt;P_+=on('body',b)
    H=V(0,28.5,14.5);P_+=on('head',cathead(H,1.0,F,W,S))
    P_+=on('body',torus((0,20.8,10.2),6.7,1.15,'thread',(0,1,.72)),bell((0,15.2,16.4),1.0))
    for z,bk in((8.0,False),(-11.0,True)):
        for k in(-1,1):P_+=catleg(k,5.0,z,14.0,2.75,F,W,bk)
    # yarn: tied on with one thread, two needles in it, the loose end hangs down at the side
    Y=V(0,33.6,-8.5);r=9.6;P_+=on('body',yarn(Y,r),needles(Y+V(0,7.4,-.5),15.5),E((0,24.6,-8.2),(5.6,1.7,5.6),m('wood')),torus((0,17,-8.4),9.5,.62,'thread',(0,.05,1)))
    P_+=on('body',tube([Y+V(8.8,-2.6,2.2),V(10.8,26,-5),V(10.0,19,-7.5),V(11.6,13.5,-4.5)],[.62,.6,.55],'thread',16))
    # tail: up, with a curl at the end
    T_=body([(0,20,-15,2.6),(0,20.5,-21,2.5),(0,26,-26.5,2.4),(0,34,-27.5,2.4),(0,40,-24.5,2.3),(1.5,40.6,-20.5,1.9)],F,1.2,22);tc=T_.c
    def tm(q):q=q+tc;y=q[...,1]+(q[...,2]>-24)*(q[...,1]>36)*9;return WH(y>41.5,m(W),WH((np.abs((y/5.4)%1-.5)<.17)&(y>22),m(S),m(F)))
    T_.mat=tm;P_+=bend_(['tail','tail2'],T_)
    J=dict(body='0,17,-12>0,18,6,8',head='0,21,9>0,29,15,9',tail='0,20,-14>0,26,-26,2.5',tail2='0,26,-26>0,41,-22,2.5',**mir({'F':'5,14,8>5.3,7.3,7.1,2.6','F2':'5.3,7.3,7.1>5.3,1,8,2.4','B':'5,14,-11>5.3,7.3,-9.4,2.8','B2':'5.3,7.3,-9.4>5.3,1,-11.8,2.4'}))
    return P_,[],dict(J=J,kind='quad',yaw=40)
def loomframe(F0,w,h,deep=8.):   # the loom she carries, strung with blue thread, the cloth half done
    o=[]
    for k in(-1,1):o+=[C(F0+V(k*w*.74,-deep*.5,0),F0+V(k*w,h,0),1.8,1.45,m('wood')),E(F0+V(k*w,h+1.1,0),(2.2,2.2,2.2),m('brass')),C(F0+V(k*w*.74,-deep*.4,0),F0+V(k*w*.5,-deep,4 if deep<10 else 9),1.7,1.5,m('wood'))]
    o+=[C(F0+V(-w-3,h-3,.6),F0+V(w+3,h-3,.6),1.6,1.6,m('wood')),C(F0+V(-w*.88,2.5,.6),F0+V(w*.88,2.5,.6),1.5,1.5,m('wood'))]
    for i in range(9):x=(i-4)/4*.80;o.append(C(F0+V(x*w*.92,3,1.0),F0+V(x*w,h-3.4,1.0),.42,.42,m('thread')))
    a=h*.36;o.append(plate(F0+V(0,3.2,1.0),frame(V(0,1,0),V(0,0,1)),[(-w*.76,0),(w*.76,0),(w*.80,a),(-w*.80,a)],.5,lambda q,d:WH(np.abs(q[...,1]-a*.5)<1.0,m('vglow'),WH(np.abs(q[...,1]-a*.5)<2.3,m('silk'),m('silkD')))));return o
def specs(H,rx,rz,az,y,r):   # round reading glasses
    o=[];c=[]
    for k in(-1,1):
        t=np.radians(az);d=V(np.sin(t)*k,0,np.cos(t));p=H+V(d[0]*rx,y,d[2]*rz)+d*1.1;o.append(torus(p,r,.42,'brass',d));c.append(p-V(k,0,0)*r*np.cos(t)+V(0,0,1)*r*np.sin(t));o.append(C(p+V(k,0,0)*r*np.cos(t)-V(0,0,1)*r*np.sin(t),H+V(k*rx*1.0,y+.6,0),.38,.34,m('brass')))
    return o+tube([c[0],(c[0]+c[1])/2+V(0,.9,.3),c[1]],[.4,.4],'brass',6)
def shawl_(c,t,r0,r1,n,mats=('thread','silkD','silk'),jag=1.4,sq=.9):   # a knitted shawl around the shoulders, pointed at the hem
    k=K(t,c,r0,r1,0,n,.45,sq,.6,.8);L=np.linalg.norm(np.asarray(t,float)-np.asarray(c,float))/2
    def mt(q):
        an=np.arctan2(q[...,0],q[...,2]);z=np.abs(((an*n/(2*np.pi))%1)*2-1)*jag;y=q[...,1]+L-z;return WH(y<1.5,m(mats[0]),WH(y<3.0,m(mats[1]),WH((np.abs(((y+z*.3)/2.6)%1-.5)<.10),m(mats[1]),m(mats[2]))))
    k.mat=mt;return k
# --- the Loom Mother: a large cream cat with a gray bun, glasses, a shawl, and the loom on her back
def loom_cat():
    P_=[];F='bone';S='sand';W='silk'
    b=blob([E((0,31,9),(14.5,14.5,12.5),0),E((0,29.5,-6),(16.5,15.6,15.5),0),E((0,29,-18),(16,15,12.5),0)],7,F);c=b.c;b.mat=lambda q:WH(((q+c)[...,1]<20.5),m('silk'),m(F));P_+=on('body',b)
    H=V(0,54,20);s=1.52;hd=cathead(H,s,F,W,S,cheeks=1.10,tufts_=((-.6,5.6),(-3.6,5.2),(-6.0,3.6)));P_+=on('head',hd,specs(H,10.4*s,9.9*s,31,.5*s,4.7))
    # the bun with two needles
    B0=H+V(0,15.0,-4.0);P_+=on('head',blob([E(H+V(0,10.2,-2.5),(8.4,5.0,8.0),0),E(B0,(5.8,4.8,5.6),0)],1.6,'silkD'),torus(H+V(0,12.6,-3.4),4.9,.95,'thread',(0,1,-.08)))
    for k in(-1,1):d=nrm(V(k,.55,.12));P_+=on('head',C(B0-d*8,B0+d*10,.6,.5,m('tung')),E(B0+d*10.6,(1.4,1.4,1.4),m('brass')))
    P_+=on('body',shawl_((0,30.5,6.5),(0,45,14.0),9.8,20.0,10,jag=1.8),E((0,38.6,26.2),(2.2,2.2,1.3),m('brass')),E((0,38.6,27.3),(1.25,1.25,.9),m('thread')))
    for z,bk in((13.5,False),(-19.0,True)):
        for k in(-1,1):P_+=catleg(k,9.6,z,24.0,4.7,F,W,bk)
    F0=V(0,50,-13);P_+=on('body',loomframe(F0,15.5,29),torus((0,29.2,-13.5),17.3,.95,'thread',(0,.05,1)),E((0,44.0,-11),(10.5,2.6,9.5),m('wood')))
    T_=body([(0,34,-27,4.6),(2,33,-36,5.8),(6,40,-44,7.0),(9,52,-46,7.2),(9,63,-42,5.6),(7,69,-37,1.0)],F,2.2,22);tc=T_.c;T_.mat=lambda q:WH((q+tc)[...,1]>57+1.6*np.sin((q+tc)[...,0]*1.6),m(W),m(F));P_+=bend_(['tail','tail2'],T_)
    J=dict(body='0,30,-20>0,32,10,14',head='0,42,14>0,55,20,14',tail='0,34,-26>5,38,-43,5',tail2='5,38,-43>8,68,-38,5',**mir({'F':'9.6,24,13.5>9.9,12.5,12.6,4.6','F2':'9.9,12.5,12.6>9.9,1.5,13.5,4.2','B':'9.6,24,-19>9.9,12.5,-17.4,5','B2':'9.9,12.5,-17.4>9.9,1.5,-19.8,4.2'}))
    return P_,[],dict(J=J,kind='quad',yaw=40)
# --- friendly blobs: a round lump of jelly that hops, with a soft face, two stubby arms and drops along its foot
def jelly(r,h,mat,dk,n=9,seed=3):
    g=np.random.RandomState(seed);ps=[E((0,h*.36,0),(r,h*.40,r*.94),0),E((0,h*.62,-.02*r),(r*.80,h*.38,r*.77),0)]
    for i in range(n):a=2*np.pi*(i+g.uniform(-.2,.2))/n;q=r*g.uniform(.80,.92);ps.append(E((np.sin(a)*q,r*.15,np.cos(a)*q*.95),(r*g.uniform(.26,.36),r*.17,r*g.uniform(.26,.36)),0))
    b=blob(ps,r*.26,mat);c=b.c
    def mt(q):   # dark dots on the back
        q=q+c;x,y,z=q[...,0],q[...,1],q[...,2];d=np.zeros(x.shape,bool)
        for a,yy,s in((150,.62,.13),(205,.46,.17),(112,.40,.12),(250,.66,.11),(178,.80,.10)):
            t=np.radians(a);p=V(np.sin(t)*r*.86,yy*h,np.cos(t)*r*.86);d|=(x-p[0])**2+(y-p[1])**2+(z-p[2])**2<(s*r*1.5)**2
        return WH(d,m(dk),m(mat))
    b.mat=mt;return b
def smile(b,H,y,w,mat='black'):   # a smile laid on the skin of the blob
    o=[]
    for t in np.linspace(-1,1,9):o+=hug(b,(0,y+w*.34*t*t,0),(0,0,1),(1,0,0),[np.degrees(np.arctan2(t*w,H))],.05,40)
    return [C(o[i],o[i+1],.42*w/3,.42*w/3,m(mat)) for i in range(8)]
def blobface(b,y,az,w,h,iris,R0,cheek='rose',mouth=3.0,my=None):
    o=[]
    for k in(-1,1):
        p=hug(b,(0,y,0),(0,0,1),(1,0,0),[k*az],0,60)[0];q=hug(b,(0,y+.8,0),(0,0,1),(1,0,0),[k*az],0,60)[0];d=nrm(np.cross(nrm(q-p),V(np.cos(np.radians(az)),0,-k*np.sin(np.radians(az)))));d=d if d[2]>0 else -d;R=frame((0,1,0),d)
        o+=[E(p,(w*1.12,h*1.10,.55),m('black'),R),E(p+d*.2+R@V(0,-h*.22,0),(w*.80,h*.68,.55),m(iris),R),E(p+d*.36+R@V(0,-h*.05,0),(w*.54,h*.66,.55),m('black'),R),E(p+d*.66+R@V(-w*.30,h*.38,0),(w*.32,h*.27,.4),m('g_white'),R),E(p+d*.66+R@V(w*.30,-h*.36,0),(w*.16,h*.13,.35),m('g_white'),R)]
        p=hug(b,(0,y-h*1.05,0),(0,0,1),(1,0,0),[k*(az+15)],-.12,60)[0];o.append(E(p,(w*.85,h*.38,.6),m(cheek),frame((0,1,0),nrm(p*V(1,.2,1)))))
    return o+smile(b,R0,y-h*1.0 if my is None else my,mouth)
def nub(k,r,y,l,w,mat):return blob([C((k*r*.74,y,r*.16),(k*(r+l*.55),y-l*.18,r*.34),w*1.05,w*.95,0),E((k*(r+l*.85),y-l*.05,r*.42),(w*1.1,)*3,0)],w*.5,mat)
def weaver_blob():
    M_='bloom';b=jelly(17.0,30.0,M_,'rose_i',9);P_=on('body',b,blobface(b,18.0,24,2.5,3.4,'membrane',15.,mouth=2.9))
    P_+=on('armL',nub(1,16.0,13.5,6.0,2.7,M_))+on('armR',nub(-1,16.0,13.5,6.0,2.7,M_))
    # a ball of yarn for a hat, one end hangs down in front of the side
    Y=V(0,35.4,-1.0);P_+=on('head',yarn(Y,8.2),needles(Y+V(0,5.8,-1.0),14.0),torus((0,29.2,-.6),7.9,1.5,'silkD'),tube([Y+V(7.4,-3.0,2.2),V(11.6,29,3.0),V(14.6,22,3.4),V(17.0,14.5,2.0)],[.62,.6,.55],'thread',16))
    J=dict(body='0,3,0>0,20,0,16',head='0,27,-.5>0,38,-1,9',armR='-13,13.5,3>-22,13,7,3',armL='13,13.5,3>22,13,7,3');return P_,[],dict(J=J,kind='hop',yaw=40)
def loom_blob():
    M_='aether';b=jelly(27.0,56.0,M_,'thread',11,5);P_=on('body',b,blobface(b,40.0,23,3.3,4.4,'thread',20.,mouth=3.9))
    hp=hug(b,(0,40,0),(0,0,1),(1,0,0),[23],0,60)[0]
    for k in(-1,1):   # glasses
        p=hp*V(k,1,1);d=nrm(p*V(1,0,1)+V(0,4,0));P_+=on('body',torus(p+d*1.5,5.4,.5,'brass',d));e=hug(b,(0,41.5,0),(0,0,1),(1,0,0),[k*62],.3,60)[0];P_+=on('body',C(p+d*1.3+V(k*4.9,.5,-2.1),e,.45,.4,m('brass')))
    x=hp[0]-4.9;P_+=on('body',tube([V(-x,40.8,hp[2]+3.0),V(0,41.6,hp[2]+3.6),V(x,40.8,hp[2]+3.0)],[.45,.45],'brass',6))
    P_+=on('body',shawl_((0,13.0,0),(0,32.0,-.5),25.0,31.0,12,jag=2.4,sq=1.),E((0,22.6,29.4),(2.5,2.5,1.3),m('brass')),E((0,22.6,30.5),(1.45,1.45,.9),m('thread')))
    P_+=on('armL',nub(1,27,20.5,8.5,4.2,M_))+on('armR',nub(-1,27,20.5,8.5,4.2,M_))
    B0=V(0,60.5,3.0);P_+=on('head',blob([E((0,53.5,1.5),(12.0,5.4,11.6),0),E(B0,(6.6,5.4,6.2),0)],1.8,'silkD'),torus((0,57.4,2.6),5.6,1.05,'thread',(0,1,0)))
    for k in(-1,1):d=nrm(V(k,.55,.12));P_+=on('head',C(B0-d*9,B0+d*11,.62,.5,m('tung')),E(B0+d*11.6,(1.45,1.45,1.45),m('brass')))
    P_+=on('body',loomframe(V(0,47,-20.5),15.5,34,17.))
    J=dict(body='0,5,0>0,40,0,26',head='0,49,0>0,64,2,9',armR='-21,20.5,5>-36,19,11,4',armL='21,20.5,5>36,19,11,4');return P_,[],dict(J=J,kind='hop',yaw=40)
B_={'silkweaver-cat':weaver_cat,'loom-mother-cat':loom_cat,'silkweaver-blob':weaver_blob,'loom-mother-blob':loom_blob}
