# The three Starfall fights as they look on Dale's newest picture: bones are named right here
from blib import *
from mob import *
def bn(ps,b):
    ps=ps if isinstance(ps,list) else [ps]
    for p in _fl(ps):p.bn=b
    return _fl(ps)
def _fl(a):
    o=[]
    for x in a:o+=_fl(x) if isinstance(x,(list,tuple)) else [x]
    return o
def specks(base,n=60,seed=3,R=26,r=.42,sp='g_white'):
    g=np.random.RandomState(seed);pt=g.uniform(-R,R,(n,3))
    def f(q):
        d=np.full(q.shape[:-1],9.)
        for p in pt:d=np.minimum(d,np.abs(q-p).max(-1))
        return WH(d<r,m(sp),m(base))
    return f
def claw(p,d,sp,l,r,mat,n=4,curl=(0,-.5,0)):   # fan of claws from point p toward d
    d=nrm(d);sd=nrm(np.cross(d,V(0,1,.01)));o=[]
    for i in range(n):a=(i-(n-1)/2)/max(n-1,1)*sp;q=nrm(d+sd*a);o+=tube([p+sd*a*r*1.6,p+q*l*.6+V(0,l*.12,0),p+q*l+V(*curl)*l*.45],[r,r*.75,.1],mat,6)
    return o
def grab(h,R0,mat,tip,n=5,ax=(0,-1,0),r=1.2):   # long fingers closing around a ball under the hand
    ax=nrm(ax);x=nrm(np.cross(ax,V(.2,.1,1)));z=np.cross(x,ax);o=[];c=h+ax*R0*1.05
    for i in range(n):
        a=2*np.pi*i/n;s=x*np.cos(a)+z*np.sin(a);pts=[h,c+s*R0*1.0-ax*R0*.62,c+s*R0*1.12+ax*R0*.15,c+s*R0*.55+ax*R0*.95];o+=tube(pts,[r,r*.9,r*.75,.12],mat,9);o.append(E(pts[2],r*.95,m(tip)))
    return o,c
def eater():
    P_=[];sk=specks('night',90,4,34,.55);nk='night'
    # long arched body, hunched forward
    P_+=bn(blob([C(V(0,34,-12),V(0,52,-10),9,11,0),C(V(0,52,-10),V(0,60,4),11.5,9,0),C(V(0,34,-12),V(0,27,-14),8,7,0)],4,sk),'body')
    # ribcage around the black star
    c=V(0,43,3.5);P_+=bn([E(c,(8.4,9.4,7.0),m('black')),E(c+V(0,0,2.2),(6.4,7.2,6.2),m('dark_v'))],'body')
    P_+=bn(torus(c+V(0,0,5.2),7.6,1.1,'g_vio',(0,0,1)),'body')+bn(torus(c+V(0,0,6.0),6.0,.45,'g_vio2',(0,0,1)),'body')
    for k in(-1,1):
        for i in range(6):
            y=8.5-i*3.3;P_+=bn(tube([V(k*7.5,43+y+2,-6),V(k*(12.2-abs(i-2)*.7),43+y+.5,3),V(k*(6.4-abs(i-2.4)*.6),43+y-1.2,11.4)],[1.5,1.35,.15],'bone',9),'body')
    # spine plates and gold spikes
    for i in range(6):P_+=bn(spike(V(0,60-i*5.2,-17-min(i,2)*1.4),V(0,.5-.12*i,-1),7.6-i*.5,2.1,'starg',(0,1.2,0)),'body')
    for k in(-1,1):
        for i in range(3):P_+=bn(spike(V(k*(7+i*2.4),63-i*1.5,-6+i),V(k*.55,1,-.25),7.5-i,1.9,'starg'),'body')
    # skull head on a low neck
    H=V(0,60,17);P_+=bn(blob([C(V(0,59,4),V(0,60,12),7.4,5.6,0)],1,sk),'neck')
    P_+=bn(blob([E(H+V(0,1.5,0),(5.9,5.6,6.6),0),C(H+V(0,-1,3),H+V(0,-3.4,9),4.2,3.0,0)],2,'bone'),'head')
    P_+=bn(blob([C(H+V(0,-5.4,0),H+V(0,-7.2,8),3.0,2.1,0)],1,'boneD' if 'boneD' in ID else 'bone'),'jaw')
    for k in(-1,1):
        P_+=bn([E(H+V(k*3.0,1.2,5.0),(1.9,1.5,1.6),m('black')),E(H+V(k*3.1,1.3,5.9),(1.05,.8,.8),m('g_sun'))],'head')+bn(tube([H+V(k*3.4,5.0,-.5),H+V(k*8.6,9.5,-2),H+V(k*8.4,16.5,.5),H+V(k*5.6,20.5,3)],[2.0,1.7,1.1,.12],'bone',12),'head')
        for i in range(4):P_+=bn([C(H+V(k*(2.7-i*.25),-2.8,4.0+i*1.5),H+V(k*(2.6-i*.25),-5.6,4.4+i*1.5),.62,.08,m('page'))],'head')+bn([C(H+V(k*(2.2-i*.2),-5.2,3.4+i*1.4),H+V(k*(2.2-i*.2),-3.2,3.7+i*1.4),.5,.08,m('page'))],'jaw')
    # huge front arms that it walks on
    for k,s in((-1,'R'),(1,'L')):
        S=V(k*13,57,1);el=V(k*25,40,-5);h=V(k*21,13,9)
        P_+=bn(blob([C(S,el,6.6,4.9,0),C(el,(el+h)/2,5.2,4.4,0)],2,sk),'S')+[]
        for p in P_[-1:]:p.bn=None;p.only=('arm'+s,'fore'+s,'body')
        P_+=bn(blob([C(el,h,5.0,3.6,0)],1,sk),'fore'+s)+bn(spike(el+V(k*1.5,1,-2),V(k*.6,.7,-.8),9.5,2.5,'bone',(0,2,0)),'fore'+s)
        P_+=bn([E(h+V(0,-1.6,1),(4.3,3.8,4.6),m(nk))],'fore'+s)+bn(claw(h+V(0,-4,3),(k*.12,-.55,1),1.25,10,1.35,'page',4,(0,-1.1,0)),'fore'+s)
    # legs
    for k,s in((-1,'R'),(1,'L')):
        hip=V(k*7,29,-14);kn=V(k*12,19,-4);an=V(k*9.5,4,-13)
        P_+=bn([C(hip,kn,5.2,3.7,sk)],'leg'+s)+bn([C(kn,an,3.6,2.4,m(nk)),E(kn,3.8,m(nk))],'shin'+s)+bn(spike(kn+V(0,1,1),V(0,1,.5),5,1.4,'bone'),'shin'+s)+bn(claw(an+V(0,-2,1),(k*.1,-.2,1),1.2,6.4,1.1,'page',3,(0,-.7,0)),'shin'+s)
    # two small arms by the ribs
    for k,s in((-1,'R'),(1,'L')):
        a=V(k*8,36,5);b=V(k*14,31,10);d=V(k*11,27,17);P_+=bn([C(a,b,1.7,1.3,m(nk)),C(b,d,1.3,1.0,m(nk))]+claw(d,(0,-.4,1),1.0,3.6,.5,'page',3),'small'+s)
    # tail
    P_+=bn(tube([V(0,29,-18),V(2,20,-28),V(5,13,-38)],[5.6,3.8,2.2],nk,9),'tail1')+bn(tube([V(5,13,-38),V(8,14,-48),V(6,24,-55),V(3,31,-54)],[2.3,1.7,1.4,.2],nk,12),'tail2')+bn(spike(V(6,24,-55),(-.4,1,.3),9,1.5,'bone'),'tail2')
    J=dict(body='0,30,-12>0,56,-4,10',neck='0,58,2>0,60,11,6',head='0,60,11>0,60,26,6',jaw='0,55,14>0,53,25,2',tail1='0,30,-16>5,13,-38,4',tail2='5,13,-38>6,28,-55,2')
    for k,s in((-1,'R'),(1,'L')):J.update({'arm'+s:f'{k*13},57,1>{k*25},40,-5,5','fore'+s:f'{k*25},40,-5>{k*21},2,11,4','leg'+s:f'{k*7},29,-14>{k*12},19,-4,4','shin'+s:f'{k*12},19,-4>{k*9.5},1,-11,3','small'+s:f'{k*8},36,5>{k*11},27,18,1'})
    return P_,J,'quadarm'
def titan():
    P_=[];M='starm';D='starmD';G='starg'
    crack=lambda a,b,w=.5,s=1.3,sd=0:(lambda q:WH(np.abs(q[...,0]*1.0+1.6*np.sin(q[...,1]*.9+sd)+.8*np.sin(q[...,1]*2.3+sd))<w*(q[...,2]>0),m(a),m(b)))
    P_+=bn(blob([E((0,58,1),(16,12,10.5),0),E((-7,60,5),(8,7,6.5),0),E((7,60,5),(8,7,6.5),0),C((0,50,0),(0,40,0),10,9,0)],3,crack('g_em',M)),'body')
    P_+=bn([K((0,40,0),(0,35,0),11,12,m('strap'),0,0,.8),E((0,37.5,9.6),(3.2,3.0,1.8),m(G)),torus((0,40.5,0),10.6,1.1,G)],'hips')
    for k in(-1,1):P_+=bn([pl_plate((k*7,33,8),(k*.28,-1,.1),(k*.3,.1,1),12,4.6,D,G)],'hips')
    P_+=bn([pl_plate((0,34,10),(0,-1,.14),(0,.1,1),15,4.4,'night',G),pl_plate((0,34,-9),(0,-1,-.2),(0,.1,-1),14,6,'night',G)],'hips')
    H=V(0,73,5);P_+=bn([C((0,66,1),H,6,5.5,m(D))],'neck')
    P_+=bn([E(H+V(0,1,0),(7.2,7.4,7.4),m(M)),K(H+V(0,2.0,0),H+V(0,.2,0),7.7,7.9,m(G)),B(H+V(0,-1.6,6.2),(4.8,1.5,1.6),.6,m('black')),pl_plate(H+V(0,8.2,3),(0,1,-.4),(0,.4,1),4.6,1.4,G,G)],'head')
    for k in(-1,1):P_+=bn([E(H+V(k*2.4,-1.5,7.4),(1.25,.75,.6),m('g_em'))],'head')
    for i in range(6):x=(i-2.5)*1.55;P_+=bn([C(H+V(x,-3.4,6.9-abs(x)*.25),H+V(x*.92,-7.8+abs(x)*.35,6.8-abs(x)*.3),.72,.12,m('page'))],'head')
    P_+=bn([blob([E(H+V(0,-6,1),(6.0,3.0,5.4),0)],1,D)],'head')
    # one whole gold horn, one broken
    P_+=bn(tube([H+V(-6,3.4,0),H+V(-14,3.8,1),H+V(-18.5,10,2),H+V(-17.5,19,3)],[3.0,2.8,2.0,.15],G,14),'head')+bn(tube([H+V(6,3.4,0),H+V(11,3.8,1),H+V(13.4,6.4,1)],[3.0,2.5,1.9],G,7),'head')
    # old weapons stuck in its back
    for x,a,mt in((-5,-.14,'steelD'),(3,.10,'brass'),(10,.42,'steelD')):
        p=V(x,64,-9);d=nrm(V(a,1,-.35));P_+=bn([C(p,p+d*24,.95,.85,m('wood')),E(p+d*25,(1.7,1.7,1.7),m(mt)),C(p+d*17+V(-3.4,0,0),p+d*17+V(3.4,0,0),.8,.8,m(mt)),C(p+d*18,p+d*23,1.2,1.2,m('strap'))],'body')
    for k,s in((-1,'R'),(1,'L')):
        S=V(k*18,62,0);el=V(k*29,49,1);h=V(k*31,31,10)
        P_+=bn([E(S+V(k*1,1.6,0),(8.4,7.4,8.2),m(M)),torus(S+V(k*2.4,-1.2,0),7.7,1.0,G,(k*.8,.6,0)),C(S,el,5.6,4.8,m(D))]+[x for i,(ax,ay) in enumerate(((.2,1),(.65,.75),(1,.35))) for x in spike(S+V(k*(1+ax*5),2+ay*5,-1),V(k*ax,ay,-.15),7.2,1.7,'steel')],'arm'+s)
        P_+=bn([E(el,5.4,m(M)),K(el+(h-el)*.18,h-(h-el)*.12,5.9,4.7,m(G if k<0 else M)),K(el+(h-el)*.50,el+(h-el)*.60,5.9,5.8,m(D)),E(h,(4.3,4.3,4.3),m(D))]+[C(h+V(-k*1.6,-1.6+i*0,-3+i*2.0),h+V(-k*2.6,-4.0,-3+i*2.0),1.35,1.2,m(M)) for i in range(4)],'fore'+s)
        hip=V(k*8,35,0);kn=V(k*15,20,7);an=V(k*13,4,-1)
        P_+=bn([C(hip,kn,7.4,5.4,crack(G,M,.35,1,k)),E(hip,7.4,m(M))],'leg'+s)+bn([E(kn+V(0,0,1.5),(5.8,5.8,5.4),m(M)),K(kn+(an-kn)*.18,an,5.2,5.6,m(M)),torus(kn+(an-kn)*.3,5.6,.9,G,an-kn),torus(kn+(an-kn)*.95,5.9,.9,G,an-kn),E(an+V(0,-.6,3),(5.6,3.4,7.4),m(D))]+spike(kn+V(0,2,5),V(0,.7,1),7,1.9,'steel')+claw(an+V(0,-1.6,8),(k*.1,-.1,1),1.3,6.2,1.5,'page',4,(0,-.5,0)),'shin'+s)
    # sword of broken stone in the right hand: along -> up and out
    h=V(-31,31,10);d=nrm(V(-.10,.28,1));n=nrm(V(-1,.1,0));R=frame(d,n)
    pol=[(-4.4,6),(-5.4,10),(-4.2,13),(-6.0,18),(-4.8,21),(-6.6,27),(-5.2,30),(-6.8,37),(-5.0,41),(-5.6,47),(-1.5,44),(.6,49),(3.0,45),(6.2,50),(6.6,38),(6.2,24),(5.2,6)]
    P_+=bn([plate(h,R,pol,1.5,lambda q,e:WH(np.abs(q[...,0]-1.2*np.sin(q[...,1]*.35))<.55,m('g_em'),WH(e>-1.1,m('slate'),m('slateD'))),None,.7),C(h-d*7,h+d*4,1.35,1.35,m('strap')),E(h-d*8,2.3,m(G)),*tube([h+R@V(-10,8.5,0),h+R@V(-6,4.4,0),h+R@V(6,4.4,0),h+R@V(10,8.5,0)],[.3,1.9,1.9,.3],G,12)],'foreR')
    # star shield on the left arm
    c=V(33,37,17);n=nrm(V(.35,0,1));R=frame((0,1,0),n)
    P_+=bn([plate(c,R,star_poly(5,20,9.6),1.6,lambda q,e:WH(e>-1.5,m(G),WH(np.abs(q[...,0]*.6+np.sin(q[...,1]*.7)*1.2)<.4,m('g_em'),m('slateD'))),lambda x,y:-.012*(x*x+y*y)),plate(c+n*2.2,R,star_poly(5,10.5,5),1.0,'black'),plate(c+n*3.2,R,star_poly(5,8.4,3.9),1.1,'g_sun'),plate(c+n*3.9,R,star_poly(5,5,2.3),1.1,'g_sun2')]+[E(c+R@V(np.cos(a)*14,np.sin(a)*14,1.0),1.3,m(G)) for a in np.radians((90,162,234,306,18))],'shield')
    # torn cape like dark feathers
    g=np.random.RandomState(4)
    for r,(y,l,w,nn) in enumerate(((62,34,4.6,7),(58,40,4.6,8))):
        for i in range(nn):
            u=(i/(nn-1)-.5)*2;P_+=bn([leaf(V(u*13,y-r*2,-9.5-r*1.6),V(u*.42,-1,-.30),V(u*.3,.3,-1),l*(1-.12*abs(u))+g.uniform(-3,3),w,'night' if (i+r)%2 else 'veil','slateD',.012,.42)],'cape')
    J=dict(hips='0,36,0>0,42,0,10',body='0,44,0>0,64,1,13',neck='0,66,2>0,70,4,5',head='0,70,4>0,84,5,7',cape='0,62,-9>0,24,-20,8',shield='31,31,10>33,37,17,14')
    for k,s in((-1,'R'),(1,'L')):J.update({'arm'+s:f'{k*18},62,0>{k*29},49,1,6','fore'+s:f'{k*29},49,1>{k*31},31,10,5','leg'+s:f'{k*8},35,0>{k*15},20,7,6','shin'+s:f'{k*15},20,7>{k*13},1,2,5'})
    return P_,J,'biped'
def pl_plate(c,d,n,l,w,mat,trim):
    c=np.asarray(c,float);R=frame(nrm(d),np.asarray(n,float));pol=[(-w,0),(-w*1.05,l*.55),(0,l),(w*1.05,l*.55),(w,0)];return plate(c,R,pol,.75,lambda q,e:WH(e>-.95,m(trim),m(mat)),lambda x,y:-.035*x*x)
def himothy():
    P_=[];N='night';G='starg';sk=specks(N,70,9,30,.45)
    # upper body
    P_+=bn(blob([E((0,86,0),(11.5,9,7.5),0),C((0,80,0),(0,66,0),7.6,5.4,0),C((0,90,0),(0,97,1),4.6,4.0,0)],3,sk),'body')
    P_+=bn(tube([(0,83,7.6),(1.4,78,7.8),(-1.0,74,7.2),(.8,69,6.4)],[.9,.8,.8,.3],'g_em',10),'body')+bn([E((0,64,5.6),(2.4,2.4,1.5),m('g_sun'))]+[C(V(0,64,6),V(np.cos(a)*5.2,64+np.sin(a)*5.2,5.8),.9,.12,m(G)) for a in np.linspace(0,2*np.pi,9)[:-1]],'body')
    for i in range(12):
        a=2*np.pi*i/12;d=V(np.sin(a),0,np.cos(a));P_+=bn([pl_plate(V(0,97.2,.4)+d*V(5.2,0,5.0),d*V(1.15,0,1.0)+V(0,-.22-.62*abs(d[2])**1.5,0),d*.5+V(0,1.0,0),8.8-1.2*abs(d[0]),2.6,'starmD' if i%2 else 'ssilk',G)],'body')
    for i in range(12):
        a=2*np.pi*i/12;d=V(np.sin(a),0,np.cos(a));P_+=bn([pl_plate(V(0,64.5,0)+d*V(6.9,0,6.7),d*.42+V(0,-1,0),d+V(0,.35,0),12.5 if i%2 else 15.5,3.7,'starmD' if i%2 else 'ssilk',G)],'tail1')
    q=[V(np.sin(t)*7.3,65.2,np.cos(t)*7.1) for t in np.linspace(0,2*np.pi,33)];P_+=bn([C(q[i],q[i+1],1.15,1.15,m(G)) for i in range(32)],'tail1')
    # head: dark carved face, burning eyes and grin, sun crown behind
    H=V(0,106,3);P_+=bn(blob([E(H,(8.6,9.6,8.4),0),E(H+V(0,-6,2.6),(5.4,4.6,5.2),0)],2,N),'head')
    fz=lambda x,y:H+V(x,y,8.4*np.sqrt(max(1-(x/8.6)**2-(y/9.8)**2,.03))+1.5)
    for k in(-1,1):
        P_+=bn([plate(fz(k*3.4,1.4),frame((0,1,0),nrm(V(k*.42,.1,1))),[(-2.9,-.4*k-.2),(-1.0,-1.5),(2.7,-1.1+.3*k),(2.9,1.0+k*1.0),(0,.7),(-2.9,1.0-k*1.0)],.7,'g_em2')],'head')+bn([E(fz(k*3.3,1.2)+V(0,0,.55),(.75,1.1,.4),m('black'))],'head')
        P_+=bn(tube([fz(k*1.4,3.6),fz(k*4.6,5.6)+V(0,0,.7),H+V(k*8.8,10.5,3)],[1.5,1.6,.2],N,8),'head')
    q=[(-5.6,-2.6),(-4.0,-5.0),(-2.7,-3.9),(-1.4,-6.6),(0,-4.8),(1.4,-6.6),(2.7,-3.9),(4.0,-5.0),(5.6,-2.6)]
    for a,b in zip(q,q[1:]):P_+=bn([C(fz(*a),fz(*b),.95,.95,m('g_em'))],'head')
    for a in q[1:-1]:P_+=bn([C(fz(a[0],a[1]+.5),fz(a[0],a[1]+1.9),.45,.1,m('g_em2'))],'head')
    P_+=bn([plate(fz(0,6.4),frame((0,1,0),(0,.3,1)),star_poly(4,2.4,.75),.5,'g_white')],'head')
    cr=H+V(0,2,-5);P_+=bn([torus(cr,10.6,2.0,G,(0,0,1)),torus(cr+V(0,0,-.6),13.0,1.3,'ember',(0,0,1))],'crown')
    for i in range(15):
        a=np.radians(-36+252*i/14);l=(30 if i%2==0 else 22)*(1.12-.22*abs(i-7)/7);d=V(np.cos(a),np.sin(a),-.10);P_+=bn([pl_plate2(cr+d*10,d,(0,.1,1),l,3.4 if i%2==0 else 2.6)],'crown')
    # arms: dark above, gold gauntlets below, long claws
    for k,s in((-1,'R'),(1,'L')):
        S=V(k*11.5,90,0);el=V(k*25,80,-1);h=V(k*30,64,10)
        P_+=bn([E(S,(6.0,5.4,5.6),m('starmD')),torus(S+V(k*2,-1.4,0),5.2,.8,G,(k*.8,.6,0)),C(S,el,4.4,3.6,sk)],'arm'+s)
        P_+=bn([E(el,4.6,m(G)),C(el,h,4.8,3.4,lambda q:WH(np.sin(q[...,1]*1.7+q[...,2]*1.1)>.72,m('ember'),m(G)))]+spike(el+V(k*1,1,-2),V(k*.5,.6,-1),10,2.2,G,(0,2,0)),'fore'+s)
        f,c=grab(h+V(0,-1,1),6.0,G,'ember',5,(k*.1,-.75,.7),1.35);P_+=bn(f,'fore'+s)
        if k<0:P_+=bn([plate(c,frame((0,1,0),(0,.2,1)),star_poly(5,4.6,2.0),1.1,'g_white')],'foreR')
        else:P_+=bn([E(c,3.9,m('black')),torus(c,5.6,.8,'g_vio2',(.25,1,.35)),torus(c,7.0,.7,'g_vio',(.25,1,.35))],'foreL')
    # the long tail coils on the ground
    pts=[V(0,66,0),V(2,50,-1),V(6,32,2),V(4,16,4),V(-8,8,2),V(-24,7,-4),V(-36,12,-9),V(-40,24,-10),V(-34,34,-8),V(-28,40,-7)]
    rs=[5.6,8.6,9.6,9.2,8.6,7.4,5.6,4.0,2.6,.3];q=bez(pts,45);rr=np.interp(np.linspace(0,1,46),np.linspace(0,1,10),rs)
    seg=blob([C(q[i],q[i+1],rr[i],rr[i+1],0) for i in range(41)],2.2,sk,.7);seg.only=('tail1','tail2','tail3','tail4','body');P_.append(seg)
    P_+=bn([C(q[i],q[i+1],rr[i]*1.03,rr[i+1]*1.05,m('ember' if i>42 else G)) for i in range(40,45)],'tail4')
    for i in range(6,40,3):
        d=nrm(q[i+1]-q[i]);n_=nrm(np.cross(d,V(0,0,1)));n_=n_ if n_[1]<0 or i<20 else -n_;b=q[i]+n_*rr[i]*.9;P_+=[x for x in spike(b,n_+d*.4,4.4,1.5,'ember')]
    for i in(8,20,31):P_+=[torus(q[i],rr[i]+1.6,1.0,G,q[i+1]-q[i])]
    J=dict(body='0,66,0>0,94,0,8',head='0,97,1>0,112,3,8',crown='0,108,-2>0,122,-2,12',tail1='0,66,0>6,32,2,8',tail2='6,32,2>-8,8,2,8',tail3='-8,8,2>-36,12,-9,6',tail4='-36,12,-9>-28,40,-7,3')
    for k,s in((-1,'R'),(1,'L')):J.update({'arm'+s:f'{k*11.5},90,0>{k*25},80,-1,4','fore'+s:f'{k*25},80,-1>{k*30},60,13,4'})
    return P_,J,'float'
def pl_plate2(c,d,n,l,w):
    R=frame(nrm(d),np.asarray(n,float));pol=[(-w,0),(-w*.8,l*.4),(-w*.1,l),(w*.35,l*.82),(w*.95,l*.4),(w,0)];return plate(np.asarray(c,float),R,pol,1.0,lambda q,e:WH(q[...,1]>l*.74,m('ember'),WH(np.abs(q[...,0])<.5,m('sun'),m('starg'))),None)
B_={'star-eater':eater,'fallen-titan':titan,'himothy':himothy}
