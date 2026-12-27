# Ranged sets
from base import *
from am import disc,rad,furring,spike
def hood(f,mat,dark,peak=(-.3,ry*.42,-rh*1.75),neck=True,trim=None):
    H=f.H;f.cap(1.12,rh*.4,ry*.42,'inside',(0,.1,-.2));f.cap(1.27,rh*.62,ry*.56,mat,(0,.35,-.4))
    rim=[H+V(np.sin(t)*rh*1.05,ry*.02+np.cos(t)*ry*1.02+.2,rh*(.5+.5*max(np.cos(t),0)**1.5)) for t in np.linspace(-2.35,2.35,25)];f.a([C(rim[i],rim[i+1],.85,.85,MT(trim or dark)) for i in range(24)])
    f.a(C(H+V(0,ry*.72,-rh*.75),H+V(*peak),rh*.52,.4,MT(mat)))
    if neck:collar(f,mat)
def collar(f,mat):   # a short collar and two soft rolls of cloth round the neck: they rest on the shoulders, lower in front and at the back
    H=f.H;f.a(K(H+V(0,-ry*.42,-rh*.28),H+V(0,-ry*.86,-rh*.08),rh*.99,rh*.90,(lambda q:WH(q[...,1]>ry*.17,m('inside'),mx(mat,q))),7,.3,.86))
    for up,k,r in((0,.90,1.45),(.21,.95,1.2)):
        c=[H+V(np.sin(t)*rh*k,-ry*(.80+(.30 if np.cos(t)>0 else .20)*np.cos(t)**2-up)+.12*np.cos(5*t),rh*(-.06+.86*k*np.cos(t))) for t in np.linspace(0,2*np.pi,25)]
        f.a([C(c[n],c[n+1],r,r,MT(mat)) for n in range(24)])
def rogue(s,icon=False,weapon=None,pose=None):
    f=fig(icon,1.3,.5,2.8);a=f.a;top,wa,H=f.top,f.wa,f.H;M,D,ST=MT(s['M']),MT(s['D']),s.get('strap','strap');TX=s['T'];U=m(s.get('U','dark'));arms(f,pose)
    for k in(-1,1):
        hip,kn,an=f.foot[k];u=nrm(an-kn);v=nrm(kn-hip);f.cur='legs';a(C(hip,kn,lb*1.38,lb*1.08,U),C(kn,an,lb*1.05,lb*.92,U));q=hip+v*4.2;a(K(q-v*.55,q+v*.55,lb*1.42,lb*1.36,m(ST)),E(kn+V(0,.2,lb*.75),(lb*.82,lb*.95,lb*.55),D))
        f.cur='boots%d'%k;f.boot(k,s['B'],'dark',s.get('Bc',ST),None,.46);c=kn+u*2.0;a(K(c-u*1.0,c+u*1.3,lb*1.5,lb*1.25,lambda q:WH(q[...,1]>.85,m('inside'),mx(s['M'],q)),5,.12))
        for t in(.52,.74):q=kn+(an-kn)*t;a(K(q+u*.35,q-u*.35,lb*1.22,lb*1.2,m(ST)),B(q+V(0,0,lb*1.18),(.6,.6,.25),.15,m(TX)))
        if 'boot' in s:s['boot'](f,k,kn,an,u)
        f.cur='legs'   # leather flap on each hip
        a(K(wa+V(k*(ws*.85),-.5,.1),wa+V(k*(ws*1.2),-5.2,.3),1.9,2.7,tr(s['M'],s.get('flap',ST),lambda q:q[...,1]<-1.65),0,0,.85))
    chest=top+V(0,-T*.3,0);f.cur='chest'
    a(K(top+V(0,-T*.22,0),wa,ch*.9,ws*.98,U,0,0,.74),E(chest,(ch*.98,T*.4,ch*.73),M))
    for y in(-T*.52,-T*.66):a(K(top+V(0,y+1.0,0),top+V(0,y-.9,0),ch*.86,ch*.79,tr(s['D'],ST,lambda q:q[...,1]<-.55),0,0,.77))
    if 'front' in s:s['front'](f,chest)
    else:
        for y in(-2.6,-4.6,-6.4):a(C(top+V(-1.15,y,ch*.74),top+V(1.5,y+.05,ch*.74),.34,.34,m(ST)),B(top+V(.2,y,ch*.8),(.62,.52,.3),.15,m(TX)))
    a(K(wa+V(0,1.0,0),wa+V(0,-.7,0),ws*1.14,ws*1.16,m(ST),0,0,.82),B(wa+V(.2,.15,ws*.98),(1.25,1.05,.4),.3,m(TX)),B(wa+V(.2,.15,ws*1.03),(.6,.45,.42),.15,m(ST)))
    for an_,y in((-38,-.7),(62,-.5)):
        t=np.radians(an_);p=wa+V(np.sin(t)*ws*1.3,y-.6,np.cos(t)*ws*1.08);Rr=rot(an_);a(B(p,(1.25,1.45,.85),.45,m(s.get('pouch','hide')),Rr),B(p+V(0,.75,0)+Rr@V(0,0,.22),(1.32,.75,.85),.35,m(s.get('pouchD','hideD')),Rr),E(p+Rr@V(0,.25,1.1),(.34,.34,.3),m('gold')))
    f.cur='body';a(C(top+V(0,-1,0),H,lb*.95,lb*.9,m('mask')))
    for k in(-1,1):
        S,el,h,u=f.arm[k];f.cur='body';a(C(S,el,lb*1.08,lb*.92,U),C(el,h-u*.8,lb*.92,lb*.78,U));f.cur='chest';a(C(S,S+(el-S)*.42,lb*1.12,lb*1.02,U));s['shoulder'](f,k,S)
        f.cur='gloves%d'%k;a(C(el+u*1.6,h-u*1.1,lb*1.12,lb*.95,M),K(el+u*1.2,el+u*2.0,lb*1.3,lb*1.26,m(ST)),K(h-u*2.0,h-u*1.2,lb*1.08,lb*1.06,m(ST)),K(h-u*1.3,h-u*.1,lb*.9,lb*.82,D));fist(f,k,s.get('hand','hideD'),1.45)
        if 'glove' in s:s['glove'](f,k,el,h,u)
    f.cur='shield'
    if not weapon:S,el,h,u=f.arm[1];n=nrm(f.cam((.22,.10,1)));c=h+n*2.5;s['shield'](f,c,n,frame((0,1,0),n))
    if 'chestx' in s:f.cur='chest';s['chestx'](f,chest)
    f.cur='chest';neckhole(f,1.55)
    f.cur='body';f.face('irisR','hairR',.74,False);mk=m(s.get('mask','mask'))
    a(F(H+V(0,-ry*.52,rh*.1),None,rh+1,lambda q:np.maximum(skull(q+V(0,-ry*.52,rh*.1))-.8,q[...,1]-(.62+.05*np.abs(q[...,0]))),mk,.7),K(H+V(0,-ry*.78,-.2),H+V(0,-ry*1.3,.1),rh*.62,rh*.74,mk,7,.3,.9))
    import styles as hs;n_=len(f.P);hs.fringe(f,'hairR',((-46,-52,-.02),(-34,-40,.20),(-22,-28,.02),(-9,-14,.26),(5,3,.06),(18,19,.28),(30,34,.04),(42,49,.16)),1.05,64,.140)
    for p in f.P[n_:]:p.part=f.cur
    f.cur='helm';s['helm'](f)
    if weapon:f.cur='weapon';weapon(f)
    return f
def shed(f,mats,rows,l=4.6,w=1.7,vein=None,bend=.05,zf=.86,skip=0):   # rows of leaves or feathers lying over the shoulders
    for r,(rx,y,n,dn) in enumerate(rows):
        for i in range(n):
            t=2*np.pi*(i+.5*(r%2))/n
            if skip and abs(((np.degrees(t)+180)%360)-180)<skip:continue
            d=V(np.sin(t),0,np.cos(t)*zf);N=nrm(V(np.sin(t)*dn,1,np.cos(t)*dn));f.a(leaf(f.top+d*rx+V(0,y,0),V(np.sin(t),-dn,np.cos(t)),N,l*(1+.12*((i*7+r)%3-1)),w,mats[(i+r)%len(mats)],vein,bend))
def peb(c,R,r,mat):return E(c,(r,r,r*.7),m(mat),R)
# 1 Rawhide, the Briarwood
def stitched(a,b,x0=.0,p=1.5):return lambda q:WH((np.abs(np.abs(q[...,0]-x0)-.62)<.26)&((q[...,1]/p)%1<.55),m(b),m(a))
def r1():
    def hel(f):
        H=f.H;hood(f,lambda q:WH((np.abs(q[...,0])<.75)&((q[...,2]*.55+q[...,1]*.55)%1.0<.42),m('straw'),m('hide')),'hideD');a=f.a
        for th,l,mt in((-64,5.4,'leafD'),(-40,6.2,'leaf'),(-12,5.6,'leafD')):t=np.radians(th);n=nrm(V(np.sin(t)*.9,.5,np.cos(t)*.8));a(leaf(H+V(-rh*.86,ry*.72,rh*.42),V(np.sin(t)-.35,1.0+.25*(mt=='leaf'),-.45),V(-.35,.1,1),l,1.75,mt,'moss',.02))
        b=H+V(-rh*.92,ry*.74,rh*.44);fp=[(-.25,0),(-.3,2.4),(-1.5,3.2),(-1.75,5.0),(-1.0,5.3),(-1.7,6.6),(-1.4,8.4),(-.2,10.6),(.9,8.6),(1.5,6.4),(.8,6.0),(1.6,4.6),(1.2,3.0),(.3,2.4),(.25,0)]   # one long red feather
        a(pl(b,V(-.55,.15,1),V(-.55,1,-.30),fp,.34,lambda q,e:WH(np.abs(q[...,0]+.0)<.30,m('page'),m('red')),lambda x,y:-.022*y*y))
        a(E(H+V(-rh*.86,ry*.70,rh*.52),(1.1,1.1,.9),m('wood')),E(H+V(-rh*.86,ry*.86,rh*.50),(1.25,.65,1.0),m('barkD')))
    def sh(f,k,S):f.a(E(S+V(k*.4,.9,0),(lb*1.55,lb*1.15,lb*1.55),m('hide')))
    def shield(f,c,n,R):
        z=lambda x,y,k=1.0:c+R@V(x,y,k);disc(f,c,R,6.2,lambda q:WH(rad(q)>5.1,m('bark'),m('hide')))   # a boar's face
        for i in range(12):t=2*np.pi*i/12;f.a(C(z(np.cos(t)*4.7,np.sin(t)*4.7,.5),z(np.cos(t)*6.3,np.sin(t)*6.3,.1),.3,.3,m('straw')))
        f.a(blob([E(z(0,-1.2,.9),(2.0,1.5,1.2),0,R),E(z(0,-1.2,1.6),(1.7,1.25,.8),0,R)],.5,'snout'),*[E(z(x,-1.2,2.35),(.36,.62,.3),m('hideD'),R) for x in(-.7,.7)],*[E(z(x,1.6,.8),(.62,.75,.45),m('dark'),R) for x in(-1.9,1.9)],*[C(z(x*1.45,2.9,.75),z(x*.55,2.45,.85),.34,.38,m('hideD')) for x in(-1.9,1.9)])
        for k in(-1,1):f.a(tube([z(k*1.9,-2.2,1.0),z(k*3.6,-2.3,1.5),z(k*4.2,-.2,1.7)],[.85,.75,.1],'bone',6),leaf(z(k*3.4,3.3,.3),R@V(k*.8,1,0),R[:,2],3.4,1.5,'hideD',None,.0))
    def cx(f,c):shed(f,('leaf','leafD','leafD'),((7.0,-.5,15,1.25),(6.0,.9,13,.95),(3.6,1.8,10,.6)),4.4,1.8,'moss',.05)
    return dict(M='hide',D='hideD',B='hideD',T='gold',mask='leafD',helm=hel,shoulder=sh,shield=shield,chestx=cx,flap='leafD',glove=lambda f,k,el,h,u:f.a(leaf(el+u*1.8+f.cam((0,0,2.6)),-u+V(k*.25,0,0),f.cam((0,0,1)),3.2,1.35,'leaf','moss')))
# 2 Bearpelt, Greyfog Ridge
def tuft_fur(a,b):return lambda q:WH(np.sin(np.arctan2(q[...,2],q[...,0])*9+np.floor(q[...,1]/1.7)*1.6)+np.cos(q[...,1]*3.6)*.8>1.05,m(b),m(a))
def r2():
    FU=tuft_fur('fur','furD')
    def hel(f):
        H=f.H;hood(f,FU,'furD',(0,ry*.45,-rh*1.25));a=f.a
        for k in(-1,1):a(E(H+V(k*rh*.86,ry*1.12,-.6),(2.6,2.7,1.5),m('fur'),rot(k*20,0,-k*18)),E(H+V(k*rh*.86,ry*1.10,.55),(1.5,1.6,.8),m('snout'),rot(k*20,0,-k*18)))
        a(blob([E(H+V(0,ry*.98,rh*.72),(3.9,2.3,3.0),0),E(H+V(0,ry*.86,rh*1.12),(2.7,1.7,2.4),0)],1.2,'fur'),E(H+V(0,ry*.80,rh*1.24),(2.35,1.35,1.9),m('hide')),E(H+V(0,ry*.98,rh*1.46),(1.15,.85,.75),m('dark')))
        for k in(-1,1):a(C(H+V(k*2.6,ry*1.16,rh*.98),H+V(k*1.6,ry*1.10,rh*1.10),.34,.34,m('dark')));a(spike(H+V(k*1.9,ry*.70,rh*1.14),V(0,-1,.12),2.0,.6,'bone'),spike(H+V(k*3.3,ry*.70,rh*.92),V(0,-1,.05),1.5,.55,'bone'))
    def sh(f,k,S):f.a(E(S+V(k*.4,.6,0),(lb*1.7,lb*1.3,lb*1.7),FU));furring(f,S+V(k*.4,2.2,0),2.3,2.5,0,'fur',15,3.4,1.15,.95,-.72);furring(f,S+V(k*.1,3.1,0),1.0,1.2,0,'fur',9,2.6,1.1,.95,-.4)
    def cx(f,c):furring(f,f.top,3.0,2.8,.8,'fur',15,3.0,1.3,.9,-.6)
    def front(f,c):
        n=8;s0,s1=c+V(-ch*.72,3.4,ch*.36),c+V(ch*.62,-4.2,ch*.58);pt=lambda t:s0+(s1-s0)*t+V(0,0,np.sin(t*np.pi)*2.2);f.a([C(pt(i/n),pt((i+1)/n),1.0,1.0,m('strap')) for i in range(n)])
        for t in(.30,.46,.62,.78):p=pt(t)+V(0,0,.9);f.a(spike(p+V(.25,.7,0),V(-.25,-1,.15),2.7,.75,'bone',(-.4,0,.3)))
    def glove(f,k,el,h,u):
        o=nrm(u+f.cam((0,0,.25)));furring(f,el+u*1.4,2.3,2.3,0,'fur',12,2.4,.9,.5,-.9);d=nrm(np.cross(u,f.cam((1,0,.25))));sd=np.cross(d,o)
        if f.icon or k<0:f.a([spike(h+u*.7+d*(i-1.5)*.95+o*1.1,o+d*(i-1.5)*.32,2.5,.55,'bone',(0,0,0)) for i in range(4)])
    def shield(f,c,n,R):
        z=lambda x,y,k=1.0:c+R@V(x,y,k);disc(f,c,R,6.1,lambda q:WH(rad(q)>4.9,m('wood'),WH(rad(q)>4.45,m('barkD'),m('furD'))))
        f.a(E(z(0,-1.2,.75),(2.15,1.7,.8),m('hide'),R),*[E(z(np.sin(np.radians(t))*3.0,-1.0+np.cos(np.radians(t))*3.0,.65),(.85,1.05,.65),m('hide'),R) for t in(-54,-19,19,54)],*[spike(z(np.sin(np.radians(t))*4.0,-1.0+np.cos(np.radians(t))*4.0,.8),R@V(np.sin(np.radians(t)),np.cos(np.radians(t)),.1),2.0,.5,'bone') for t in(-54,-19,19,54)])
    return dict(M='hideD',D='strap',B='furD',Bc='furD',T='steel',strap='strap',pouch='hide',mask='mask',helm=hel,shoulder=sh,front=front,chestx=cx,glove=glove,shield=shield,flap='fur',hand='furD',boot=lambda f,k,kn,an,u:(furring(f,kn+u*1.6,2.5,2.5,0,'fur',14,2.6,.95,.55,-.9),f.a([spike(V(an[0]+k*.5+x,1.3,an[2]+4.6),V(x*.12,-.12,1),1.8,.5,'bone') for x in(-1.0,0,1.0)])))
# 3 Wyvernhide, the Loomdeep
def r3():
    SC=scales('scale','stars',2.3,6);SW=scales('scale','stars',2.3,7.5)
    def hel(f):
        H=f.H;hood(f,SW,'scale',(0,ry*.30,-rh*1.55),trim='scaleB');a=f.a
        for k in(-1,1):
            a(tube([H+V(k*rh*.72,ry*.98,.4),H+V(k*rh*1.10,ry*1.45,-rh*.5),H+V(k*rh*1.25,ry*1.60,-rh*1.45),H+V(k*rh*1.15,ry*1.95,-rh*2.1)],[1.75,1.45,.95,.12],lambda i:m('bone') if i%3<2 else m('scaleB'),14))
            b=H+V(k*rh*1.12,ry*.02,-1.0)
            for j,(y,l) in enumerate(((.75,6.6),(.25,6.4),(-.3,5.2))):d=nrm(V(k*.95,y,-.75));a(C(b,b+d*l,.55,.12,m('scale')))
            a(plate(b,frame(V(0,1,0),nrm(V(k*.62,0,.95)*V(1,1,1))),[(0,-1.2)]+[(k*4.6,-1.9),(k*3.9,.2),(k*5.8,1.4),(k*4.4,2.6),(k*4.6,4.6)]+[(0,1.6)],.3,'membrane'))
        for i in range(4):t=np.radians(35-30*i);n=V(0,np.cos(t),np.sin(t));a(spike(H+V(0,ry*1.24*np.cos(t)+.3,rh*1.12*np.sin(t)-.4),n+V(0,0,-.6),2.8-.2*i,1.0,'scaleB'))
    def sh(f,k,S):
        a=f.a;R=rot(0,0,-k*18)
        for j in range(3):a(E(S+R@V(k*(.5+j*.75),1.4-j*1.35,0),(lb*(1.72-.06*j),lb*(1.15-.1*j),lb*(1.72-.04*j)),SC,R))
        b=S+V(k*1.4,2.6,-1.2);a(plate(b,frame(V(0,1,0),nrm(V(k*.3,.1,1))),[(0,-.4),(k*1.2,-3.8),(k*2.8,-1.6),(k*4.6,-2.6),(k*5.3,.4),(k*7.2,.7),(k*3.6,2.6),(0,1.6)],.32,'membrane'),C(b+V(0,1.4,0),b+V(k*3.6,2.5,0),.6,.5,m('scale')),C(b+V(k*3.6,2.5,0),b+V(k*7.0,.8,0),.5,.12,m('scale')),spike(b+V(k*3.5,2.4,0),V(k*.1,1,0),2.2,.6,'scaleB'))
    def front(f,c):
        for j in range(5):f.a(E(c+V(.2,3.0-j*1.55,ch*.42+.1*j),(2.7-.12*j,1.05,2.1),m('scaleB')))
    def glove(f,k,el,h,u):
        for i in range(2):f.a(spike(el+u*(2.4+1.7*i)+nrm(np.cross(u,f.cam((0,0,1)))*-k)*1.8,-u*.7+nrm(np.cross(u,f.cam((0,0,1)))*-k),2.3,.8,'scaleB'))
    def boot(f,k,kn,an,u):f.a([spike(V(an[0]+k*.5+x,1.4,an[2]+4.5),V(x*.15,.05,1),2.2,.7,'scaleB',(0,-.7,0)) for x in(-1.15,0,1.15)])
    def shield(f,c,n,R):
        z=lambda x,y,k=1.0:c+R@V(x,y,k-.03*x*x);h=[(0,7.0),(3.4,5.9),(5.6,3.0),(5.4,-.4),(3.4,-4.0),(0,-7.6)]   # one great scale with a crystal set in it
        f.a(plate(c,R,h+[(-x,y) for x,y in h[1:-1]][::-1],.8,lambda q,d:WH(d>-1.05,m('scaleB'),scales('scale','stars',2.0)(q)),lambda x,y:-.03*x*x))
        f.a(E(z(0,.2,1.0),(2.3,2.6,.7),m('scaleB'),R),E(z(0,.2,1.5),(1.55,1.85,.9),m('thread'),R),E(z(-.4,.9,2.3),(.42,.5,.3),m('g_white'),R))
        for k in(-1,1):f.a(tube([z(k*3.0,5.9,.2),z(k*4.6,7.6,.5),z(k*4.6,10.0,1.0)],[1.15,.85,.1],'bone',7))
    return dict(M=SC,D='scale',B='scale',Bc='scale',T='brass',strap='strap',pouch='scaleB',pouchD='scale',U='chitin',mask='chitin',helm=hel,shoulder=sh,front=front,glove=glove,boot=boot,shield=shield,flap='scaleB',hand='chitin')
# 4 Shadowhide, the Ghostwood
def r4():
    def hel(f):
        H=f.H;hood(f,'shade','shadeD',(0,ry*.35,-rh*1.45),trim='shade');a=f.a
        for k in(-1,1):
            c=H+V(k*rh*.42,ry*1.02,rh*.72);R=frame(V(0,1,-.35),V(k*.32,.42,1));a(E(c,(2.45,2.45,1.0),m('paleD'),R),E(c+R[:,2]*.55,(1.85,1.85,.8),m('g_vio'),R),E(c+R[:,2]*1.0,(.8,.8,.6),m('night'),R))
            a(leaf(H+V(k*rh*.55,ry*1.22,rh*.25),V(k*.75,1,-.25),V(k*-.1,.2,1),6.4,1.7,'shade','paleD',.02),leaf(H+V(k*rh*.72,ry*1.12,rh*.05),V(k*1.1,.75,-.3),V(0,.2,1),5.0,1.5,'shadeD',None,.02))
        a(spike(H+V(0,ry*1.02,rh*1.02),V(0,-1,.42),2.7,1.15,'bone',(0,0,-.2)))
    def sh(f,k,S):f.a(E(S+V(k*.3,.7,0),(lb*1.55,lb*1.2,lb*1.55),m('shadeD')))
    def cx(f,c):shed(f,('shade','shadeD','shade'),((7.2,-1.4,19,1.7),(6.6,.5,17,1.25),(4.2,1.7,12,.7)),4.7,1.55,'paleD',.05)
    def front(f,c):
        for y in(1.0,-1.0,-3.0):f.a(C(c+V(-1.5,y,ch*.70),c+V(1.9,y,ch*.70),.36,.36,m('paleD')),E(c+V(.2,y,ch*.78),(.62,.62,.4),m('g_vio')))
    def glove(f,k,el,h,u):
        o=nrm(u+f.cam((0,0,.25)));d=nrm(np.cross(u,f.cam((1,0,.25))))
        if f.icon or k<0:f.a([spike(h+u*.7+d*(i-1.5)*.95+o*1.1,o+d*(i-1.5)*.32,2.3,.5,'pale') for i in range(4)])
        for i in range(5):t=2*np.pi*i/5+.4;R=frame(-u,f.cam((0,0,1)));q=R@V(np.cos(t),0,np.sin(t));f.a(leaf(el+u*1.6+q*2.2,-u+q*.55,q,3.6,1.2,'shade',None,.02))
    def shield(f,c,n,R):
        z=lambda x,y,k=1.0:c+R@V(x,y,k);disc(f,c,R,6.0,lambda q:WH(rad(q)>5.0,m('paleD'),WH((np.hypot(q[...,0]+.2,q[...,1])<3.9)&(np.hypot(q[...,0]-1.7,q[...,1]-1.1)>3.1),m('g_vio2'),spots('vsilkD','g_vio2',14,5,.26,5)(q*V(1,1,0)))))
        for i in range(14):t=2*np.pi*(i+.5)/14;f.a(leaf(z(np.cos(t)*4.9,np.sin(t)*4.9,-.35-.25*(i%2)),R@V(np.cos(t),np.sin(t),0),R[:,2],4.4,1.25,('shade','shadeD')[i%2],None,.0))
    return dict(M='shade',D='shadeD',B='shadeD',Bc='shade',T='pale',strap='night',pouch='shade',pouchD='shadeD',U='night',mask='mask',helm=hel,shoulder=sh,front=front,chestx=cx,glove=glove,shield=shield,flap='paleD',hand='shadeD',boot=lambda f,k,kn,an,u:f.a([leaf(kn+u*2.6+V(np.sin(t)*2.6,0,np.cos(t)*2.6),V(np.sin(t)*.5,-1,np.cos(t)*.5),V(np.sin(t),.2,np.cos(t)),3.8,1.3,'shade','paleD' if i%2 else None,.02) for i,t in enumerate(np.radians((-100,-60,-20,20,60,100)))]))
# 5 Sunscale, the Sunhold
def r5():
    SC=scales('sscale','sscaleD',2.3,6);SW=scales('sscale','sscaleD',2.4,7.5)
    def hel(f):
        H=f.H;hood(f,SW,'sscale',(0,ry*.30,-rh*1.35),trim='sun');a=f.a;c=H+V(0,ry*.25,-rh*.35)   # frill of sun rays, like a frilled lizard
        t=np.radians(np.linspace(-118,118,13));P0=[c+V(np.sin(x)*rh*1.20,np.cos(x)*ry*1.14,0) for x in t];P1=[c+V(np.sin(x)*(rh*1.20+l),np.cos(x)*(ry*1.14+l),-1.6) for x,l in zip(t,[4.6,6.0]*7)]
        a([C(p,q,.72,.12,m('sun')) for p,q in zip(P0,P1)])
        for i in range(12):
            q=[P0[i],P1[i]*.72+P0[i]*.28,(P0[i]+P0[i+1])/2*.5+(P1[i]+P1[i+1])/2*.5,P1[i+1]*.72+P0[i+1]*.28,P0[i+1]];o=(P0[i]+P0[i+1])/2;n=V(0,.12,1);R=frame(V(0,1,0),n);a(plate(o+V(0,0,-.5),R,[tuple(((p-o)@R)[:2]) for p in q],.35,'red' if i%2 else 'emcloth'))
        for k in(-1,1):a(spike(H+V(k*rh*.42,ry*1.10,rh*.50),V(k*.2,1,-.55),3.2,1.0,'sun'))
        a(E(H+V(0,ry*1.02,rh*.86),(1.25,1.45,.8),m('sun')),E(H+V(0,ry*1.02,rh*.98),(.7,.85,.7),m('g_aeth')))
    def sh(f,k,S):
        R=rot(0,0,-k*18)
        for j in range(3):f.a(E(S+R@V(k*(.5+j*.75),1.4-j*1.35,0),(lb*(1.75-.06*j),lb*(1.15-.1*j),lb*(1.75-.04*j)),SC,R))
        f.a([spike(S+R@V(k*(1.2+.9*j),3.2-.8*j,z),R@V(k*(.6+.3*j),1,z*.1),3.0-.3*j,.95,'sun') for j in(0,1) for z in(-1.6,1.4)])
    def front(f,c):
        for j in range(5):f.a(E(c+V(.2,3.0-j*1.55,ch*.42+.1*j),(2.6-.12*j,1.05,2.1),m('page')))
        f.a(E(c+V(.2,3.4,ch*.80),(1.3,1.3,.6),m('sun')),E(c+V(.2,3.4,ch*.88),(.7,.7,.6),m('g_aeth')))
    def shield(f,c,n,R):   # a sunflower
        z=lambda x,y,k=1.0:c+R@V(x,y,k)
        for j,(r0,l,nn,mt,zz) in enumerate(((3.2,5.4,12,'sscaleD',-.5),(2.9,4.9,12,'sun',.1))):
            for i in range(nn):t=2*np.pi*(i+.5*j)/nn;f.a(leaf(z(np.cos(t)*r0,np.sin(t)*r0,zz),R@V(np.cos(t),np.sin(t),.05),R[:,2],l,1.5,mt,None,.0,.35))
        disc(f,z(0,0,.5),R,3.9,lambda q:WH(rad(q)>3.1,m('barkD'),WH((np.floor(q[...,0]/.85)+np.floor(q[...,1]/.85))%2<1,m('bark'),m('strap'))),.06,.9)
    return dict(M=SC,D='sscaleD',B='sscaleD',Bc='sscale',T='sun',strap='redD',pouch='emcloth',pouchD='redD',U='emclothD',mask='redD',helm=hel,shoulder=sh,front=front,shield=shield,flap='sun',hand='redD',glove=lambda f,k,el,h,u:f.a([spike(el+u*(2.2+1.6*i)+nrm(np.cross(u,f.cam((0,0,1)))*-k)*1.8,-u*.6+nrm(np.cross(u,f.cam((0,0,1)))*-k),2.4,.8,'sun') for i in range(2)]))
# 6 Starscale, the Starfall
def r6():
    SC=spots(scales('stars','starsD',2.3,6),'g_white',22,3,.24);SW=spots(scales('stars','starsD',2.4,7.5),'g_white',24,6,.26)
    def hel(f):   # a close hood with a short point: a gold star on the brow, a gold seam over the top, and a comet that sweeps back along each side
        H=f.H;a=f.a;SM=scales('stars','starsD',2.4,7.5);hood(f,lambda q:WH((np.abs(q[...,0])<.62)&((q[...,2]<0)|(q[...,1]>ry*.5)),m('starg'),SM(q)),'stars',(0,ry*.32,-rh*1.45),False,'starg');collar(f,SM)
        c=H+V(0,ry*1.06,rh*.98);R=frame((0,1,0),nrm(V(0,.42,1)));a(plate(c,R,star_poly(5,3.3,1.45),.7,'starg'),E(c+R@V(0,0,.75),(1.0,1.0,.5),m('g_white'),R))
        for k in(-1,1):
            n=nrm(V(k*.92,.20,.34));o=H+V(0,.35,-.4)+n*V(rh,ry,rh)*1.25   # on the hood itself, turned a little to the front
            for d,l,w,mt,dz in((V(0,.27,-1),12.2,1.75,'starg',.40),(V(0,-.02,-1),9.4,1.5,'nebula',.18),(V(0,-.32,-1),6.8,1.2,'ssilk',0.)):
                a(plate(o+n*dz,frame(d-n*(d@n),n),[(0,-1.2),(w,1.2),(w*.86,l*.45),(0,l),(-w*.55,l*.55),(-w*.9,1.2)],.38,mt,lambda x,y:-.040*np.maximum(y,0)**2))
            a(plate(o+n*.85,frame((0,1,0),n),star_poly(5,2.5,1.1),.32,'starg'),E(o+n*1.15,(.62,.62,.62),m('g_white')))
    def sh(f,k,S):
        R=rot(0,0,-k*18)
        for j in range(3):f.a(E(S+R@V(k*(.5+j*.75),1.4-j*1.35,0),(lb*(1.75-.06*j),lb*(1.15-.1*j),lb*(1.75-.04*j)),tr(SC,'starg',lambda q:q[...,1]<(.1,-.2,-.8)[0]) if j==2 else SC,R))
        b=S+V(k*1.6,3.4,0);f.a(plate(b+V(0,1.0,0),frame((0,1,0),V(k*.25,.1,1)),[(np.cos(t)*3.3,np.sin(t)*3.3) for t in np.radians(np.linspace(-200,20,15))]+[(np.cos(t)*2.5,np.sin(t)*2.5+1.1) for t in np.radians(np.linspace(10,-190,13))],.55,'starg'))
    def front(f,c):
        for j in range(4):f.a(E(c+V(.2,2.8-j*1.8,ch*.42+.1*j),(2.5-.12*j,1.2,2.1),m('ssilk')))
        f.a(pl(c+V(.2,.4,ch*.92),(0,0,1),(0,1,0),star_poly(4,2.7,.8),.45,'starg'))
    def shield(f,c,n,R):
        z=lambda x,y,k=1.0:c+R@V(x,y,k);disc(f,c,R,6.2,lambda q:WH(rad(q)>5.2,m('starg'),spots('ssilkD','g_white',22,8,.24,6)(q*V(1,1,0))))
        for w,l,y in((1.0,6.3,0),(.62,5.0,1.25),(.62,5.0,-1.25)):d=nrm(V(-.80,.60,0));p=V(1.3,-1.2,0)+V(.60,.80,0)*y;f.a(C(z(p[0],p[1],1.0),z(p[0]+d[0]*l,p[1]+d[1]*l,.3),w,.15,m(('stars','nebula','nebula')[int(y>0)+2*int(y<0)])))
        f.a(plate(z(1.6,-1.5,1.6),R,star_poly(5,3.4,1.5),.55,'starg'),E(z(1.6,-1.5,2.2),(.9,.9,.5),m('g_white'),R))
    return dict(M=SC,D='starsD',B='starsD',Bc='stars',T='starg',strap='night',pouch='ssilk',pouchD='ssilkD',U='ssilkD',mask='night',helm=hel,shoulder=sh,front=front,shield=shield,flap='starg',hand='night',glove=lambda f,k,el,h,u:f.a(pl(el+u*3.2+f.cam((0,0,2.5)),f.cam((0,0,1)),-u,star_poly(4,2.2,.7),.4,'starg')))
SETS=[r1,r2,r3,r4,r5,r6]
def make(i,icon=False,**k):return rogue(SETS[i](),icon,**k)
