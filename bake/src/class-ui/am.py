# Melee sets
from base import *
def knight(s,icon=False,weapon=None,pose=None):
    f=fig(icon);a=f.a;top,wa,H=f.top,f.wa,f.H;M,D,TR_,U=MT(s['M']),MT(s['D']),s['T'],m(s['U']);t_=lambda M_,c:tr(M_,TR_,c)
    arms(f,pose)
    for k in(-1,1):
        hip,kn,an=f.foot[k];u=nrm(an-kn);v=nrm(kn-hip);f.cur='legs'
        a(C(hip,kn,lb*1.4,lb*1.15,U),C(kn,an,lb*1.05,lb*.9,U),K(hip+v*1.8,kn-v*1.0,lb*1.55,lb*1.32,t_(s['D'],lambda q:np.abs(q[...,1])>1.9)))
        f.cur='boots%d'%k;f.boot(k,s.get('Bm',s['D'] if isinstance(s['D'],str) else 'damD'),'dark',s.get('Bm',s['D'] if isinstance(s['D'],str) else 'damD'));a(K(kn+u*.9,an-u*1.0,lb*1.24,lb*1.12,opened(s['M'],np.linalg.norm(an-kn)-1.9)))
        a(K(an-u*1.5,an-u*.4,lb*1.32,lb*1.42,m(TR_)),K(kn+u*1.4,kn+u*2.2,lb*1.42,lb*1.36,m(TR_)))
        for j in(0,1):a(E((an[0]+k*.4,2.15-j*.35,an[2]+1.3+j*1.35),(1.95-j*.15,1.35-j*.1,1.15),M))
        f.cur='legs';s['knee'](f,k,kn,u) if 'knee' in s else a(E(kn+V(0,.1,lb*.62),(lb*.98,lb*1.08,lb*.85),M),E(kn+V(0,.2,lb*1.32),(.95,1.15,.5),m(TR_)))
        f.cur='boots%d'%k
        if 'boot' in s:s['boot'](f,k,kn,an,u)
    f.cur='chest';chest=top+V(0,-T*.3,0);f.chest=chest
    a(K(top+V(0,-T*.25,0),wa,ch*.9,ws,U,0,0,.74),E(chest,(ch,T*.42,ch*.74),t_(s['M'],lambda q:np.abs(q[...,1]+2.9)<.42)))
    for k in(-1,1):a(E(chest+V(k*2.35,1.0,ch*.36),(2.6,2.5,1.75),M))
    for j in range(3):a(K(wa+V(0,4.3-j*1.35,0),wa+V(0,2.7-j*1.35,0),ws*1.0+j*.12,ws*1.1+j*.12,M if j%2==0 else D,0,0,.8))
    a(K(wa+V(0,1.2,0),wa+V(0,-.7,0),ws*1.18,ws*1.2,m(s.get('belt','strap')),0,0,.82));s['buckle'](f) if 'buckle' in s else a(B(wa+V(0,.25,ws*1.0),(1.55,1.35,.5),.35,m(TR_)),B(wa+V(0,.25,ws*1.08),(.8,.65,.55),.2,m(s['gem'])))
    f.cur='legs'
    for k in(-1,1):
        for j in range(2):a(K(wa+V(k*(ws*.82+j*.45),-.4-j*2.1,.2),wa+V(k*(ws*1.0+j*.6),-3.1-j*2.1,.3),2.0,2.35,t_(s['M'],lambda q:q[...,1]<-.85),0,0,.9))
    if 'loin' in s:s['loin'](f)
    f.cur='body';a(C(top+V(0,-1,0),H,lb*.95,lb*.9,m('skin')));f.cur='chest'
    s['collar'](f) if 'collar' in s else a(K(top+V(0,1.3,.2),top+V(0,-1.2,.4),lb*1.3,sw*.66,D,0,0,.85))
    for k in(-1,1):
        S,el,h,u=f.arm[k];f.cur='body';a(C(S,el,lb*1.1,lb*1.0,U),E(el,(lb*1.15,)*3,M));f.cur='chest';a(C(S,S+(el-S)*.42,lb*1.12,lb*1.08,U));s['shoulder'](f,k,S)
        f.cur='gloves%d'%k;a(K(el+u*.8,h-u*1.0,lb*1.14,lb*.97,opened(s['M'],np.linalg.norm(h-el)-1.8)),K(el+u*1.5,el+u*2.3,lb*1.32,lb*1.27,m(TR_)),K(h-u*2.3,h-u*1.0,lb*1.05,lb*1.42,t_(s['M'],lambda q:q[...,1]<-.2)));fist(f,k,s.get('hand','hideD'))
        if 'glove' in s:s['glove'](f,k,el,h,u)
    f.cur='shield'
    if s.get('shield') and (not weapon or getattr(weapon,'sh',0)):
        S,el,h,u=f.arm[1];n=nrm(f.cam((.22,.10,1)));c=h+n*2.6;s['shield'](f,c,n,frame((0,1,0),n))
    if 'chestx' in s:f.cur='chest';s['chestx'](f,chest)
    f.cur='chest';neckhole(f,1.55)
    f.cur='body';f.face('irisM','hairM',.74);f.beard('beardM');ears(f);fringe(f,'hairM')
    f.cur='helm';s['helm'](f)
    if weapon:f.cur='weapon';weapon(f)
    return f
def paul(M,TR_,n=3,sc=1.,tilt=20):   # layered shoulder plates
    def g(f,k,S):
        R=rot(0,0,-k*tilt)
        for j in range(n):f.a(E(S+R@V(k*(.5+j*.75),1.5-j*1.35,0),(lb*(1.75-.06*j)*sc,lb*(1.2-.12*j)*sc,lb*(1.75-.04*j)*sc),(lambda jj:tr(M,TR_,lambda q:q[...,1]<(.42,.12,-.55)[jj]))(j),R))
    return g
def disc(f,c,R,r,mat,bow=.045,th=.8):   # round shield, slightly domed
    f.a(F(c,R,r+2,lambda q:np.maximum(np.hypot(q[...,0],q[...,1])-r,np.abs(q[...,2]+bow*(q[...,0]**2+q[...,1]**2))-th)*.85,mat,.6))
rad=lambda q:np.hypot(q[...,0],q[...,1])
def heater(f,c,SR,mat,hw=5.7,hh=7.3,top=0):   # classic shield shape
    shw=lambda y:WH(y>0,hw,hw*np.sqrt(np.clip(1-(np.clip(y,-hh,0)/-hh)**2,0,1)))
    def sf(q):q=np.clip(q,-60,60);x=np.abs(q[...,0]);return np.maximum(np.maximum((x-shw(q[...,1]))*.6,(np.abs(q[...,1])-hh-top*np.clip(1-x/hw,0,1))*.9),np.abs(q[...,2]+.035*q[...,0]**2)-.85)
    f.a(F(c,SR,hh*1.4+top,sf,lambda q:mat(q,np.minimum(shw(q[...,1])-np.abs(q[...,0]),hh+top*np.clip(1-np.abs(q[...,0])/hw,0,1)-q[...,1])),.55))
# 1 Copper, the Briarwood ---------------------------------------------------
def antler(f,mat,k,s=1.,base=(.62,.86,-.05)):
    b=f.H+V(k*base[0],base[1],base[2])*V(rh,ry,rh);p=lambda x,y,z:b+V(k*x,y,z)*s
    f.a(tube([b,p(1.8,2.6,-.4),p(3.4,5.0,-.2),p(3.6,8.0,.4)],[.95*s,.8*s,.62*s,.16],mat,10),tube([p(1.9,2.8,-.4),p(4.0,3.6,.6),p(5.2,5.2,1.0)],[.66*s,.5*s,.12],mat,6),tube([p(3.3,5.2,-.2),p(1.9,6.6,.6),p(1.6,7.8,.8)],[.55*s,.42*s,.12],mat,6))
def m1():
    def hel(f):
        helm(f,'copper','gold',1.2,.30,.40,9,-.5,-.55);a=f.a
        a(tube([f.H+V(0,ry*(1.24*np.cos(t))+.15,rh*1.12*np.sin(t)-.3) for t in np.radians((68,40,10,-30,-65))],[.55,.7,.7,.7,.5],'gold',12))
        for k in(-1,1):antler(f,'bark',k)
        wreath(f,('leaf','leafD'),.42,1.25,3.3,1.45,14,-118,118,28,'moss')
        for th,y in((-50,.62),(24,.60),(72,.62)):t=np.radians(th);a(E(f.H+V(np.sin(t)*rh*1.06,ry*y,np.cos(t)*rh*1.04),.72,m('rose')))
    def sh(f,k,S):
        paul('copper','gold',2)(f,k,S)
        for j,(an,l) in enumerate(((-38,4.6),(0,5.2),(38,4.6))):
            zz=np.sin(np.radians(an));n=nrm(V(k*.35,1,zz*.5));f.a(leaf(S+V(-k*.6,4.3+.25*(j==1),zz*1.2),V(k*1,-.16,zz*1.25),n,l+1.0,1.9,('leafD','leaf','leafD')[j],'moss',.075))
    def shield(f,c,n,R):
        disc(f,c,R,7.0,lambda q:WH(rad(q)>5.7,m('copper'),WH(rad(q)>5.1,m('gold'),m('barkD'))));z=lambda x,y,k=1.0:c+R@V(x,y,k-.045*(x*x+y*y))
        for i in range(12):t=2*np.pi*i/12;d=R@V(np.cos(t),np.sin(t),0);f.a(C(z(np.cos(t)*6.6,np.sin(t)*6.6,.6),z(np.cos(t)*6.6,np.sin(t)*6.6,.6)+d*2.3,.75,.08,m('copper')))
        for an,l in((90,5.0),(38,4.3),(142,4.3)):t=np.radians(an);f.a(pl(z(0,-2.2,1.0),R[:,2],R@V(np.cos(t),np.sin(t),.05),leaf_poly(l*1.35,1.7),.45,lambda q,e:WH(np.abs(q[...,0])<.30,m('moss'),m('leaf')),lambda x,y:-.02*y*y))
        f.a(C(z(0,-2.0,1.2),z(0,-4.4,1.1),.5,.4,m('moss')),E(z(0,-2.2,1.5),(1.0,1.0,.8),m('rose')))
    def glove(f,k,el,h,u):helix(f,el+u*2.4,h-u*2.2,lb*1.16,1.6,'moss',.40,k,'leaf')
    def boot(f,k,kn,an,u):helix(f,kn+u*2.4,an-u*1.6,lb*1.24,1.8,'moss',.42,k*2,'leaf')
    def coll(f):
        for i in range(9):t=np.radians(-100+25*i);n=nrm(V(np.sin(t),.5,np.cos(t)));f.a(leaf(f.top+V(np.sin(t)*3.0,1.2,np.cos(t)*2.7),V(np.sin(t),-.62,np.cos(t)),n,4.0,1.6,('leaf','leafD')[i%2],'moss',.05))
    return dict(M='copper',D='copperD',T='gold',U='hideD',gem='rose',shoulder=sh,helm=hel,shield=shield,glove=glove,boot=boot,collar=coll,loin=lambda f:loin(f,7.4,2.1,edge_cloth('leafD','moss',lambda q,o:WH((np.abs(q[...,0])<.3),m('moss'),o))))
# 2 Damascus, Greyfog Ridge -------------------------------------------------
def waves(a,b,k=3.1):return lambda q:WH(np.sin(q[...,1]*k+1.5*np.sin(q[...,0]*1.25+q[...,2]*.9))>.42,m(b),m(a))
DAM=waves('dam','damD');DAMD=waves('damD','dam',3.1)
def furring(f,c,rx,rz,y,mat,n=14,l=2.0,r=1.2,out=.8,down=-.8,a0=0,a1=360):   # thick fur trim made of soft tufts
    for i in range(n):t=np.radians(a0+(a1-a0)*i/n);d=V(np.sin(t),0,np.cos(t));p=np.asarray(c)+V(d[0]*rx,y,d[2]*rz);f.a(tube([p,p+d*l*.45*out+V(0,down*l*.35,0),p+d*l*out*.6+V(0,down*l,0)],[r,r*.8,.12],mat,4))
def ramhorn(f,k,mat='bone',s=1.):
    c=f.H+V(k*rh*1.16,ry*.12,-.8);q=[]
    for i,t in enumerate(np.linspace(100,-300,22)):
        r=(4.5-2.9*i/21)*s;an=np.radians(t);q.append(c+V(k*(.4+2.8*i/21),np.sin(an)*r,-np.cos(an)*r*.95))
    n=44;Q=bez(q,n);w=np.interp(np.linspace(0,1,n+1),[0,.25,1],[1.75,1.65,.25])*s;f.a([C(Q[i],Q[i+1],w[i]*(1.0 if i%4<3 else .86),w[i+1]*(1.0 if i%4<3 else .86),m(mat if i%4<3 else 'lion')) for i in range(n)])
def m2():
    def hel(f):
        helm(f,DAM,'steel',1.2,.30,.38,.80,-.5,-.6);f.a(tube([f.H+V(0,ry*1.24*np.cos(t)+.15,rh*1.13*np.sin(t)-.3) for t in np.radians((66,40,10,-30,-65))],[.6,.8,.8,.8,.5],'steel',12))
        for k in(-1,1):ramhorn(f,k)
    def sh(f,k,S):paul(DAM,'steel',3,1.04)(f,k,S);furring(f,S+V(k*.3,3.3,0),2.3,2.5,0,'lion',16,2.9,1.0,.95,-.62);furring(f,S+V(k*.1,3.9,0),1.0,1.2,0,'lion',9,2.4,1.0,.95,-.35)
    def shield(f,c,n,R):
        def mt(q,e):
            x,y=q[...,0],q[...,1];pk=np.maximum.reduce([1.9-np.abs(x-.4)*1.35,.2-np.abs(x+3.0)*1.2,.4-np.abs(x-3.7)*1.3]);sn=(pk-y<1.5+.5*np.cos(x*4))&(pk>-1.2)
            return WH(e<1.15,DAM(q),WH(e<1.65,m('steel'),WH(y<-3.6+.45*np.sin(x*1.5),m('fog'),WH(y<pk,WH(sn,m('fog'),m('slate')),WH(np.hypot(x+2.7,y-3.9)<1.6,m('g_sun2'),m('navy'))))))
        heater(f,c,R,mt,6.0,7.6);
        for x,y in((-5.2,6.8),(5.2,6.8),(-5.3,1),(5.3,1),(-4.3,-4.0),(4.3,-4.0)):f.a(E(c+R@V(x,y,1.1-.035*x*x),(.55,.55,.45),m('steel')))
    def coll(f):furring(f,f.top,3.5,3.1,.6,'lion',15,3.2,1.5,.9,-.65);furring(f,f.top,2.9,2.6,1.4,'lionD',11,2.0,1.2,.8,-.35)
    def boot(f,k,kn,an,u):furring(f,kn+u*1.7,2.5,2.5,0,'lion',16,2.6,.8,.5,-.95)
    def glove(f,k,el,h,u):
        R=frame(-u,f.cam((0,0,1)))
        for i in range(15):t=2*np.pi*i/15;d=R@V(np.cos(t),0,np.sin(t));p=el+u*1.2+d*2.1;f.a(tube([p,p+d*.7+u*1.2,p+d*.6+u*2.9],[.85,.75,.1],'lion',4))
    return dict(M=DAM,D=DAMD,T='steel',U='slateD',Bm='damD',gem='crystal',shoulder=sh,helm=hel,shield=shield,collar=coll,boot=boot,glove=glove,loin=lambda f:loin(f,7.0,2.2,edge_cloth('navy','steel')))
# 3 Tungsten, the Loomdeep --------------------------------------------------
def keyhole(f,c,R,s=1.,mat='g_blue'):f.a(E(c+R@V(0,1.0*s,0),(1.45*s,1.35*s,.5),m(mat),R),pl(c+R@V(0,-1.1*s,0),R[:,2],R[:,1],[(-.36*s,1.3*s),(.36*s,1.3*s),(.95*s,-1.6*s),(-.95*s,-1.6*s)],.42,mat))
def m3():
    def hel(f):
        H=f.H;helm(f,'tung','brass',1.2,.34,.36,.78,-.62,-.62,.9,(0,.3,-.2),(1,1,1),(rh*1.12,ry*1.14,rh*1.12));fr=rh*1.02
        f.a(B(H+V(0,ry*.66,fr-.3),(rh*.86,1.75,1.0),.5,lambda q:WH((np.abs(q[...,1])>1.15)|(np.abs(q[...,0])>rh*.86-.6),m('brass'),m('tungD'))),B(H+V(0,ry*1.18,0),(1.5,.9,rh*.9),.4,m('brass')))
        keyhole(f,H+V(0,ry*.66,fr+.75),np.eye(3),.72)
        for x in(-4.3,4.3):f.a(E(H+V(x,ry*.66,fr+.7),(.6,.6,.4),m('brass')))
        for k in(-1,1):f.a(C(H+V(k*rh*1.0,ry*.16,.6),H+V(k*rh*1.30,ry*.16,.6),2.3,2.1,m('brass')),C(H+V(k*rh*1.30,ry*.16,.6),H+V(k*rh*1.44,ry*.16,.6),1.1,.9,m('tung')))
    def sh(f,k,S):
        R=rot(0,0,-k*10);f.a(B(S+V(k*1.5,1.3,0),(3.5,2.5,3.5),1.0,lambda q:WH(q[...,1]<-1.55,m('brass'),m('tung')),R),B(S+V(k*2.0,-1.7,0),(2.7,1.7,2.9),.8,m('tungD'),R))
        for z in(-1.9,1.9):f.a(E(S+R@V(k*4.9,2.3,z),(.55,.55,.55),m('brass')))
        for x in(-1.4,1.9):f.a(E(S+R@V(k*(1.5)+x,2.0,3.5),(.55,.55,.45),m('brass')))
    def shield(f,c,n,R):
        f.a(F(c,R,12,lambda q:np.maximum(np.maximum(np.abs(q[...,0])-5.9,np.abs(q[...,1])-8.2),np.maximum(np.abs(q[...,0])+np.abs(q[...,1])-12.4,0*q[...,0]-9))*.7+0 if False else np.maximum(np.maximum(np.maximum(np.abs(q[...,0])-5.9,np.abs(q[...,1])-8.2),(np.abs(q[...,0])+np.abs(q[...,1])-12.6)*.7),np.abs(q[...,2]+.03*q[...,0]**2)-.95),
          lambda q:(lambda e:WH(e<1.2,m('tung'),WH(e<1.75,m('brass'),m('tungD'))))(np.minimum(np.minimum(5.9-np.abs(q[...,0]),8.2-np.abs(q[...,1])),(12.6-np.abs(q[...,0])-np.abs(q[...,1]))*.7)),.6))
        z=lambda x,y,k=1.0:c+R@V(x,y,k-.03*x*x)
        for y in(-4.6,4.6):f.a(B(z(0,y,1.0),(4.3,.75,.5),.25,m('tung'),R),*[E(z(x,y,1.55),(.5,.5,.4),m('brass')) for x in(-3.2,3.2)])
        f.a(E(z(0,0,.9),(3.0,3.0,1.0),lambda q:WH(rad(q)>2.35,m('brass'),m('tung')),R));keyhole(f,z(0,-.1,1.85),R,.95)
        for i in range(8):t=np.pi/4*i+.39;f.a(E(z(np.cos(t)*3.4,np.sin(t)*3.4,1.0),(.42,.42,.5),m('brass')))
    def knee(f,k,kn,u):f.a(B(kn+V(0,.2,lb*.62),(lb*.92,lb*.95,lb*.85),.9,m('tung')),E(kn+V(0,.2,lb*1.55),(.8,.8,.5),m('brass')))
    def cx(f,c):f.a(B(c+V(0,.4,ch*.78),(3.3,2.7,.9),.6,lambda q:WH((np.abs(q[...,0])>2.6)|(np.abs(q[...,1])>2.0),m('brass'),m('tungD'))));keyhole(f,c+V(0,.3,ch*.78+1.0),np.eye(3),.78)
    def boot(f,k,kn,an,u):f.a(B(V(an[0]+k*.45,1.5,an[2]+1.9),(2.15,1.35,3.0),.7,m('tung'),rot(k*8)),B(V(an[0]+k*.45,.9,an[2]+4.6),(2.0,.8,.7),.3,m('brass'),rot(k*8)))
    def glove(f,k,el,h,u):R=frame(-u,f.cam((0,0,1)));f.a(B(el+u*3.0,(2.7,1.7,2.7),.8,m('tung'),R),*[E(el+u*3.0+R@V(x,0,2.7),(.5,.5,.4),m('brass')) for x in(-1.4,1.4)])
    return dict(M='tung',D='tungD',T='brass',U='chitin',gem='thread',shoulder=sh,helm=hel,shield=shield,knee=knee,chestx=cx,boot=boot,glove=glove,hand='tungD',loin=lambda f:loin(f,7.2,2.1,lambda q,tl,tw:WH(q[...,1]<-tl*.5+.8,m('brass'),WH((np.floor(q[...,0]/.8)+np.floor(q[...,1]/1.1))%2<1,m('stars'),m('chitin')))))
# 4 Voidsteel, the Ghostwood ------------------------------------------------
def m4():
    def hel(f):
        H=f.H;helm(f,'vsteel','vtrim',1.2,.30,.36,.74,-.68,-.62)
        for k in(-1,1):
            f.a(spike(H+V(k*rh*.62,ry*.86,.2),V(k*.42,1,-.35),9.4,1.7,'vsteel',(k*-1.0,1.6,-1.0),7),spike(H+V(k*rh*1.0,ry*.42,-.8),V(k*1,.75,-.55),6.4,1.4,'vsteel',(0,1.6,-.6),6))
            f.a(spike(H+V(k*rh*.72,-ry*.55,rh*.72),V(k*.25,-1,.3),2.8,1.2,'vsteel',(0,0,.3),4))
        f.a(spike(H+V(0,ry*.62,rh*.98),V(0,1,.12),6.4,1.5,'vsteel',(0,.8,-1.4),6),E(H+V(0,ry*.60,rh*1.10),(1.1,1.35,.6),m('g_vio')),E(H+V(0,ry*.60,rh*1.18),(.5,.7,.6),m('g_vio2')))
    def sh(f,k,S):
        paul('vsteel','vtrim',3,1.06)(f,k,S)
        for z,l in((-1.8,5.2),(.9,6.6)):f.a(spike(S+V(k*1.6,2.6,z),V(k*.85,1,-.1),l,1.3,'vsteel',(k*-1.2,1.0,0),6))
        f.a(E(S+V(k*2.2,1.7,3.0),(.8,1.0,.6),m('g_vio')))
    def shield(f,c,n,R):
        poly=[(0,9.2),(2.2,6.4),(6.6,7.6),(5.6,3.0),(7.4,.2),(4.6,-3.2),(3.2,-7.0),(0,-10.4)];poly=poly+[(-x,y) for x,y in poly[1:-1]][::-1]
        f.a(plate(c,R,poly,.8,lambda q,d:WH(d>-1.2,m('vsteel'),WH(d>-1.75,m('vtrim'),m('vsteelD'))),lambda x,y:-.03*x*x))
        z=lambda x,y,k=1.0:c+R@V(x,y,k-.03*x*x);eye=lambda q:0
        f.a(plate(z(0,.4,.9),R,[(-3.6,0),(-1.8,1.6),(0,2.2),(1.8,1.6),(3.6,0),(1.8,-1.6),(0,-2.2),(-1.8,-1.6)],.5,'g_vio'),E(z(0,.4,1.4),(1.0,1.9,.6),m('vsteelD'),R),E(z(-.35,1.2,1.8),(.35,.5,.5),m('g_vio2'),R))
    def cx(f,c):
        c=c+V(0,.7,ch*.80);f.a(pl(c,(0,0,1),(0,1,0),[(-3.4,0),(-1.7,1.6),(0,2.1),(1.7,1.6),(3.4,0),(1.7,-1.6),(0,-2.1),(-1.7,-1.6)],.45,'vtrim',lambda x,y:-.05*x*x),pl(c+V(0,0,.35),(0,0,1),(0,1,0),[(-2.3,0),(0,1.3),(2.3,0),(0,-1.3)],.45,'g_vio',lambda x,y:-.05*x*x),E(c+V(0,0,.75),(.5,1.2,.45),m('vsteelD')))
    def loin_(f):
        w=f.wa
        for k,x,l,z in((-1,-1.5,9.2,.6),(1,1.5,8.2,.6)):f.a(cape(w+V(x,-.2,ws*.98),w+V(x*1.35,-l,ws*1.6+z),1.5,1.9,'vcape','vtrim',(0,0,1),1.8,3,2,.25,.32,3+k,.35,.3))
    def boot(f,k,kn,an,u):f.a(spike(V(an[0]+k*.5,1.6,an[2]+4.2),V(k*.1,.35,1),3.0,1.35,'vsteel',(0,.7,0),5),spike(kn+V(0,.8,lb*1.0),V(0,1,.35),3.8,1.3,'vsteel',(0,.3,.3),5))
    def glove(f,k,el,h,u):o=nrm(np.cross(u,f.cam((0,0,1)))*-k);f.a([spike(el+u*(1.6+1.9*i)+o*1.6,o-u*.9,3.2-.5*i,1.0,'vsteel',(0,0,0),5) for i in range(3)])
    return dict(M='vsteel',D='vsteelD',T='vtrim',U='night',gem='vglow',shoulder=sh,helm=hel,shield=shield,chestx=cx,loin=loin_,boot=boot,glove=glove,hand='vsteelD')
# 5 Aetherium, the Sunhold --------------------------------------------------
def wing(c,R,k,s,mats,n=4):   # feathered wing cut from flat plates
    o=[]
    for i in range(n):
        t=np.radians(62-24*i);l=(8.6-1.45*i)*s;d=R@V(np.cos(t)*k,np.sin(t),0);o.append(pl(np.asarray(c)+R@V(k*.2*i,-.95*i*s,.32*(n-i)),R[:,2],d,[(-.35*s,0),(-1.25*s,l*.5),(-.9*s,l*.82),(0,l),(.95*s,l*.74),(1.15*s,l*.4),(.35*s,0)],.36,mats[i%len(mats)]))
    return o
def sunface(f,c,R,r,n=12,core='g_aeth',ray='sun'):f.a(plate(c,R,star_poly(n,r,r*.62),.45,ray),E(c+R@V(0,0,.4),(r*.52,r*.52,.75),m('sun'),R),E(c+R@V(0,0,.85),(r*.33,r*.33,.6),m(core),R))
def m5():
    def hel(f):
        H=f.H;helm(f,'aeth','sun',1.2,.30,.40,.80,-.55,-.6);c=H+V(0,ry*.72,-rh*.55);r_=rh*1.50;t_=np.radians(np.linspace(-38,218,44));f.a([C(c+V(np.cos(p),np.sin(p),0)*r_,c+V(np.cos(q),np.sin(q),0)*r_,.6,.6,m('sun')) for p,q in zip(t_,t_[1:])])
        for i in range(13):t=np.radians(-30+20*i);d=V(np.cos(t),np.sin(t),0);f.a(C(c+d*r_,c+d*(r_+(3.4 if i%2 else 2.0)),.7,.1,m('sun')))
        for k in(-1,1):f.a(wing(H+V(k*rh*1.08,ry*.26,.3),rot(k*32),k,.86,('aeth','aeth'),4),E(H+V(k*rh*1.12,ry*.22,.9),(1.3,1.6,1.3),m('sun')))
        f.a(pl(H+V(0,ry*.44,rh*1.07),V(0,.2,1),(0,1,0),[(0,-1.4),(1.5,1.2),(.8,2.0),(0,5.4),(-.8,2.0),(-1.5,1.2)],.5,'sun'),E(H+V(0,ry*.66,rh*1.13),(.8,1.0,.6),m('g_aeth')))
    def sh(f,k,S):
        paul('aeth','sun',3,1.08)(f,k,S);R=frame(V(k*.5,1,0),V(k*.2,.2,1));f.a(E(S+V(k*1.4,1.6,3.2),(1.0,1.0,.55),m('sun')),E(S+V(k*1.4,1.6,3.55),(.55,.55,.45),m('g_aeth')))
        for j,(y,l) in enumerate(((2.6,5.2),(1.5,4.4))):f.a(pl(S+V(k*2.0,y,-.4+j*.4),V(k*.1,.25,1),V(k*1,.55-.25*j,0),[(-.4,0),(-1.2,l*.45),(-.7,l*.8),(0,l),(.9,l*.7),(1.0,l*.35),(.4,0)],.4,'aeth'))
    def shield(f,c,n,R):
        f.a([C(c+R@V(np.cos(t)*6.0,np.sin(t)*6.0,-.6),c+R@V(np.cos(t)*l,np.sin(t)*l,-.6),1.25,.12,m('sun')) for t,l in((2*np.pi*i/16,9.4 if i%2==0 else 7.9) for i in range(16))])
        disc(f,c,R,6.7,lambda q:WH(rad(q)>5.6,m('sun'),m('aeth')));sunface(f,c+R@V(0,0,1.0),R,3.6,12)
    def cx(f,c):sunface(f,c+V(0,.6,ch*.80),np.eye(3),2.9,10)
    def boot(f,k,kn,an,u):f.a(wing(an+V(k*1.9,2.0,-.6),rot(k*70),k,.46,('aeth',),3))
    return dict(M='aeth',D='aethD',T='sun',U='woolD',gem='aether',shoulder=sh,helm=hel,shield=shield,chestx=cx,boot=boot,hand='strap',loin=lambda f:loin(f,8.2,2.2,edge_cloth('page','sun',lambda q,o:WH((np.abs(q[...,0])/.9)**.8+(np.abs(q[...,1]+.4)/1.7)**.8<1,m('sun'),o))))
# 6 Starmetal, the Starfall -------------------------------------------------
STM=spots('starm','g_white',26,4,.24)
def m6():
    def hel(f):
        H=f.H;helm(f,'starm','starg',1.2,.30,.38,.80,-.58,-.6)
        f.a(pl(H+V(0,ry*.70,rh*1.08),V(0,.2,1),(0,1,0),star_poly(5,3.6,1.55),.65,'starg'),E(H+V(0,ry*.72,rh*1.20),(.85,.85,.6),m('g_white')))
        for i,t in enumerate((38,20,2,-18,-40,-62,-84)):   # comet tail along the top of the helmet
            r_=np.radians(t);n=V(0,np.cos(r_),np.sin(r_));p=H+V(0,ry*1.18*np.cos(r_)+.1,rh*1.08*np.sin(r_)-.3);l=(3.2,4.6,5.8,6.8,7.6,8.0,7.6)[i];f.a(tube([p,p+n*l*.5+V(0,.2,-1.0),p+n*l*.72+V(0,.6,-l*.62)],[1.5,1.35,.1],('starg','starg','aeth','stars','stars','nebula','nebula')[i],7))
        for k in(-1,1):f.a(spike(H+V(k*rh*1.02,ry*.36,.0),V(k*1,.62,-.3),4.8,1.5,'starg',(0,.8,0),5),spike(H+V(k*rh*1.06,ry*.02,.0),V(k*1,-.05,-.3),3.4,1.3,'starm',(0,0,0),5))
    def sh(f,k,S):
        paul('starm','starg',3,1.06)(f,k,S);R=frame(V(k*.35,1,0),V(k*.75,.45,.6));f.a(plate(S+V(k*2.2,2.2,1.9),R,star_poly(5,4.0,1.75),.6,lambda q,d:WH(d>-.55,m('starg'),m('stars'))),E(S+V(k*2.5,2.4,2.3)+R[:,2]*.4,(.8,.8,.6),m('g_star')))
    def shield(f,c,n,R):
        f.a(plate(c,R,star_poly(5,10.4,5.3),.85,lambda q,d:WH(d>-1.15,m('starm'),WH(d>-1.75,m('starg'),spots('ssilk','g_white',26,7,.26,9)(q*V(1,1,0)))),lambda x,y:-.02*(x*x+y*y)));z=lambda x,y,k=1.0:c+R@V(x,y,k)
        f.a(plate(z(0,0,1.0),R,star_poly(5,3.9,1.7),.5,'starg',lambda x,y:-.02*(x*x+y*y)),E(z(0,0,1.6),(1.1,1.1,.6),m('g_white'),R))
    def cx(f,c):f.a(pl(c+V(0,.5,ch*.80),(0,0,1),(0,1,0),star_poly(5,3.0,1.3),.55,'starg',lambda x,y:-.03*x*x),E(c+V(0,.5,ch*.80+.7),(1.0,1.0,.5),m('g_white')))
    def boot(f,k,kn,an,u):f.a(pl(kn+V(0,.4,lb*1.5),(0,.1,1),(0,1,0),star_poly(5,2.3,1.0),.45,'starg'))
    def glove(f,k,el,h,u):o=f.cam((0,0,1));f.a(pl(el+u*3.4+o*2.5,o,-u,star_poly(5,1.9,.85),.4,'starg'))
    return dict(M='starm',D='starmD',T='starg',U='ssilkD',gem='starg',shoulder=sh,helm=hel,shield=shield,chestx=cx,boot=boot,glove=glove,hand='starmD',loin=lambda f:loin(f,8.0,2.2,lambda q,tl,tw:WH((np.abs(q[...,0])>tw-.6)|(q[...,1]<-tl*.5+.8),m('starg'),spots('ssilk','g_white',14,3,.24,5)(q*V(1,1,0)))))
SETS=[m1,m2,m3,m4,m5,m6]
def make(i,icon=False,**k):return knight(SETS[i](),icon,**k)
