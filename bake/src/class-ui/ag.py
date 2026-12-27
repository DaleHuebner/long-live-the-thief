# Magic sets
from base import *
from am import rad,disc,furring
from ar import shed
HAIRP=[]
def own_hair():   # the mage's long silver hair, reused under every hat
    if not HAIRP:
        F0=Fig.face;box={}
        def fc(s,*a,**k):F0(s,*a,**k);box['n']=len(s.P);box['H']=s.H
        Fig.face=fc;P_=hd.magic();Fig.face=F0;HAIRP.append((box['H'],[p for p in P_[box['n']:] if not callable(p.mat) and p.mat==m('hairG')]))
    return HAIRP[0]
def hair(f):
    H0,ps=own_hair()
    for p in ps:f.a(P(p.c-H0+f.H,p.R,p.rad,p.f,p.mat,p.k))
def brim(f,R=1.72,mt='linen',under=None,edge=None,wave=.22,droop=.009,y=.50,tilt=(-10,4),jag=0,ew=.9,clip=True):   # wide hat brim; hair is cut where the hat sits
    Rm=rot(0,*tilt);hb=f.H+V(0,ry*y,-.2);rr=rh*R;U=mt if under is None else under
    lift=lambda x,z,r:wave*np.cos(2*np.arctan2(z,x))*(r/rr)**2*4-droop*r*r+.4
    edgeR=lambda x,z:rr-(jag*(.5+.5*np.cos(np.arctan2(z,x)*11)) if jag else 0)
    def fn(q):q=np.clip(q,-60,60);x,z=q[...,0],q[...,2];r=np.hypot(x,z);return np.maximum((r-edgeR(x,z))*.8,np.abs(q[...,1]-lift(x,z,r))-.42)
    def mat(q):
        x,z=q[...,0],q[...,2];r=np.hypot(x,z);b=WH(q[...,1]-lift(x,z,r)<0,mx(U,q),mx(mt,q));return b if edge is None else WH(r>edgeR(x,z)-ew,m(edge),b)
    if clip:
        cu=f.cur;f.cur='body';fringe(f,'hairG',.60);f.cur=cu
        i=[j for j,p in enumerate(f.P) if p.part=='body' and not callable(p.mat) and p.mat==m('hairG')]
        def cut(w):q=(w-hb)@Rm;x,z=q[...,0],q[...,2];r=np.hypot(x,z);return q[...,1]-lift(x,z,r)+.5
        for j in i:
            p=f.P[j];n=P(p.c,p.R,p.rad,(lambda p:lambda q:np.maximum(p.f(q),cut(q@p.R.T+p.c)*.8))(p),p.mat,min(p.k,.7));n.part='body';f.P[j]=n
    f.a(F(hb,Rm,rr+2,fn,mat,.7));f.a(K(hb+Rm@V(0,.4,0),hb+Rm@V(0,-1.6,0),rh*.98,rh*.98,m('inside')) if f.icon else []);return hb,Rm@V(0,1,0),Rm
def ward(f,c,n,R,wood,cloth,sign,r=5.6,tie=None):   # cloth stretched in a wooden hoop, floating before the hand
    f.a(F(c,R,r+1,lambda q:np.maximum(np.hypot(q[...,0],q[...,1])-r,np.abs(q[...,2])-.35)*.85,cloth if callable(cloth) else m(cloth),.7),torus(c+R@V(0,0,.1),r,.85,wood,R[:,2]))
    a=c+R@V(0,r+.9,.2);f.a(B(a,(1.0,.8,1.0),.3,m('gold'),R),E(a+R@V(0,1.1,0),(.6,.6,.6),m('gold')));sign(f,lambda x,y,k=.7:c+R@V(x,y,k),R)
def mage(s,icon=False,weapon=None,pose=None):
    f=fig(icon,.6,.5,1.6,3.9);a=f.a;top,wa,H=f.top,f.wa,f.H;M,D=MT(s['M']),MT(s['D']);TX=s['T'];arms(f,pose or (((-.62,-.70,.35),(.80,-.30,.45)) if not icon else None),sw*.94,1.9)
    for k in(-1,1):f.cur='boots%d'%k;f.boot(k,s['B'],'strap',s.get('Bc',TX),None,.10);an=f.foot[k][2];kn=f.foot[k][1];q=an+(kn-an)*.40;u=nrm(an-kn);a(K(q-u*.9,q+u*.8,lb*1.42,lb*1.25,lambda q:WH(q[...,1]>.65,m('inside'),m(s.get('Bc',TX))),6,.1));s['boot'](f,k,kn,an,u) if 'boot' in s else None
    f.cur='legs';hy=2.9;bot=V(0,hy,0);br=s.get('br',8.7);LR=np.linalg.norm(wa+V(0,1,0)-bot);hem=s['hem']
    def hm(q):y=q[...,1]+LR/2;return hem(y,np.arctan2(q[...,2]/.88,q[...,0]),q)
    jg=s.get('jag',0);sk=K(wa+V(0,1,0),bot,ws*1.0,br,hm,11,.7,.88,.6,.85)
    if jg:f0=sk.f;sk.f=lambda q:np.maximum(f0(q),(-LR/2+jg*np.abs(((np.arctan2(q[...,2],q[...,0])*2.4)%1)*2-1)-q[...,1])*.6)
    a(sk,K(bot+V(0,3.4+jg*.4,0),bot+V(0,.3+jg*.8,0),br*.78,br*.90,m('inside'),11,.7,.88,.6))
    f.cur='chest';a(K(top+V(0,-T*.2,0),wa,ch*.9,ws,M,0,0,.74),E(top+V(0,-T*.3,0),(ch*.97,T*.42,ch*.72),M),K(wa+V(0,1.9,0),wa+V(0,-.8,0),ws*1.12,ws*1.18,lambda q:WH(np.abs(q[...,1])>.85,m(TX),m(s['belt'])),0,0,.82))
    if 'front' in s:s['front'](f)
    f.cur='body';a(C(top+V(0,-1,0),H,lb*.92,lb*.88,m('skin')))
    for k in(-1,1):
        S,el,h,u=f.arm[k];e=el+(h-el)*.52;LS=np.linalg.norm(e-el)+.4;f.cur='chest'
        a(C(S,el,lb*1.15,lb*1.25,M),K(el-u*.4,e,lb*1.15,lb*1.90,(lambda l:lambda q:WH(q[...,1]<-l/2+.95,m(TX),mx(s['M'],q)))(LS),7,.25),K(e-u*.25,e+u*.12,lb*1.55,lb*1.55,m('inside')))
        f.cur='body';a(C(el,h,lb*.62,lb*.6,m('skin')));f.cur='gloves%d'%k;gl=s.get('glm',s['D']);a(C(el+(h-el)*.44,h-u*.6,lb*.98,lb*.80,MT(gl)),K(el+(h-el)*.38,el+(h-el)*.56,lb*1.2,lb*1.05,m(TX)),K(h-u*1.6,h-u*.9,lb*.98,lb*.96,m(TX)))
        if s.get('mitt') and (icon or k<0):q=h+u*.7;a(blob([E(q,(1.9,1.9,1.9),0),E(q+u*1.3,(1.75,1.6,1.7),0),E(q+f.cam((-.6*k,.1,1.25)),(.85,.85,1.0),0)],.9,s['mitt']))
        else:fist(f,k,s['hand'],1.35)
        if 'glove' in s:s['glove'](f,k,el,h,u)
    f.cur='chest';s['collar'](f);neckhole(f,2.05)
    f.cur='shield'
    if not weapon or getattr(weapon,'sh',0):S,el,h,u=f.arm[1];n=nrm(f.cam((.20,.10,1)));c=h+n*2.7+V(0,.6,0);s['ward'](f,c,n,frame((0,1,0),n))
    f.cur='body';f.face('irisG','hairG',.74);hair(f);f.cur='helm';s['hat'](f)
    if weapon:f.cur='weapon';weapon(f)
    return f
def flower(f,c,n,r,petal='rose',core='sun',k=5,ph=0):
    R=frame((0,1,0) if abs(nrm(n)[1])<.9 else (0,0,1),n);f.a([E(np.asarray(c)+R@V(np.cos(t)*r*.62,np.sin(t)*r*.62,0),(r*.52,r*.52,r*.34),m(petal),R) for t in 2*np.pi*(np.arange(k)+ph)/k],E(np.asarray(c)+R@V(0,0,r*.22),(r*.38,r*.38,r*.34),m(core),R))
def crown_at(hb,Rm,y,th,r):t=np.radians(th);d=Rm@V(np.sin(t),0,np.cos(t));return hb+Rm@V(0,y,0)+d*r,d
def cape_collar(f,mt,trim,low=.4,wide=1.12,amp=.35,n=8):
    LL=np.linalg.norm(V(0,1.7+T*low,.2));f.a(K(f.top+V(0,1.7,0),f.top+V(0,-T*low,.2),lb*1.42,sw*wide,lambda q:WH(q[...,1]<-LL/2+.8,m(trim),mx(mt,q)),n,amp,.85,1,.8))
# 1 Linen, the Briarwood
def g1():
    def hat(f):
        ST=lambda q:WH((np.floor(np.hypot(q[...,0],q[...,2])/1.15)%2<1),m('straw'),m('linen'));hb,up,Rm=brim(f,1.86,ST,'straw','leaf',.30,.010,.50,(-10,5))
        f.a(blob([E(hb+up*2.6,(rh*.96,ry*.42,rh*.96),0,Rm),E(hb+up*4.6,(rh*.80,ry*.36,rh*.80),0,Rm)],1.6,'straw'),K(hb+up*2.6,hb+up*.5,rh*1.0,rh*1.03,m('leafD')))
        for i,(th,y,r,pt) in enumerate(((-8,1.9,2.6,'rose'),(-34,2.1,2.1,'bloom'),(17,2.0,2.0,'page'),(-56,1.7,1.7,'page'),(38,1.8,1.6,'bloom'),(-20,3.9,1.6,'page'),(4,4.1,1.5,'bloom'))):p,d=crown_at(hb,Rm,y,th,rh*1.10 if y<3 else rh*1.0);flower(f,p,d+up*.45,r,pt,'sun',5,i*.3)
        for th,y,s_ in((-74,1.6,1),(-46,3.6,1),(52,2.0,-1),(26,3.8,-1),(66,1.2,-1)):p,d=crown_at(hb,Rm,y,th,rh*1.05);f.a(leaf(p,np.cross(up,d)*-s_+up*.5,d,3.8,1.4,'leaf','moss',.02))
    def hem(y,an,q):
        pt=np.abs(((an*7)%np.pi)-np.pi/2)/(np.pi/2);return WH(y<.9,m('leafD'),WH((y<4.6*(1-pt*.75)),WH(np.abs(pt-.0)<.12,m('moss'),m('leaf')),WH((np.abs(y-6.0)<.75)&(pt<.42),m('rose'),m('linen'))))
    def sign(f,z,R):
        flower(f,z(0,1.0,.8),R[:,2],3.0,'rose','sun',5,.25);f.a(C(z(0,-.8,.6),z(.3,-4.4,.5),.42,.36,m('leafD')),leaf(z(.1,-2.6,.6),R@V(-1,.55,0),R[:,2],3.0,1.2,'leaf','moss',0),leaf(z(.2,-3.0,.6),R@V(1,.5,0),R[:,2],3.0,1.2,'leaf','moss',0))
        for x,y in((-3.4,2.8),(3.4,2.4),(-3.5,-2.6),(3.3,-2.8)):f.a(E(z(x,y,.5),(.42,.42,.35),m('g_leaf')))
    def coll(f):
        shed(f,('leaf','leafD'),((5.6,-.2,14,1.0),(3.4,1.2,11,.65)),4.4,1.7,'moss',.05);flower(f,f.top+V(.2,-1.6,ch*1.02),V(0,.15,1),1.7,'rose','sun')
    def front(f):f.a([C(f.top+V(k*1.5,-1.5,ch*.62),f.wa+V(k*.7,1.4,ws*.82),.55,.5,m('leaf')) for k in(-1,1)],E(f.wa+V(.2,.5,ws*1.02),(1.3,1.2,.7),m('wood')))
    return dict(M='linen',D='linenD',T='leaf',B='hideD',Bc='leaf',belt='hide',hem=hem,hat=hat,collar=coll,front=front,hand='linen',glm='linen',ward=lambda f,c,n,R:ward(f,c,n,R,'wood','linen',sign),boot=lambda f,k,kn,an,u:flower(f,V(an[0]+k*.4,2.9,an[2]+2.9),V(0,.8,.6),1.3,'rose','sun'))
# 2 Wool, Greyfog Ridge
def knit(a,b,n=9,h=1.5,R=1):   # thick knitted columns
    return lambda q:WH(np.abs(((np.arctan2(q[...,2],q[...,0])*n/np.pi+(np.abs(((q[...,1]/h)%1)-.5))*.9)%1)-.5)<.17,m(b),m(a))
def g2():
    KW=knit('wool','woolD',8);KM=knit('must','clay',8);KD=knit('woolD','slateD',8)
    def hat(f):
        H=f.H;c=H+V(0,.2,-.3);r=np.array([rh*1.10,ry*1.62,rh*1.10]);e=E((0,0,0),r,0);BD=lambda q:WH((q[...,1]>ry*.98)&(q[...,1]<ry*1.14),m('must'),KW(q))
        n0=[j for j,p in enumerate(f.P) if p.part=='body' and not callable(p.mat) and p.mat==m('hairG')]
        for j in n0:f.P[j]=clip_y([f.P[j]],H[1]+ry*.50)[0]
        f.a(F(c,None,max(r)+.6,lambda q:np.maximum(e.f(q),(ry*.40-q[...,1])*.8),BD,.7),K(c+V(0,ry*.74,0),c+V(0,ry*.36,0),rh*1.10,rh*1.16,KM,16,.22))
        pc=c+V(0,ry*1.80,0);pts=[(lambda z_,t:V(np.sqrt(1-z_*z_)*np.cos(t),z_,np.sqrt(1-z_*z_)*np.sin(t)))(1-2*(i+.5)/30,i*2.39996) for i in range(30)];f.a(blob([E(pc,2.9,0)]+[E(pc+d*2.55,1.05,0) for d in pts],.35,'must'))   # bobble
        for k in(-1,1):f.a(blob([E(H+V(k*rh*1.10,ry*.18,-.3),(1.3,2.6,2.7),0),E(H+V(k*rh*1.08,-ry*.18,-.2),(1.0,2.0,1.7),0)],1.,'woolD'));braid(f,'must',((1.10*k,-.42,-.02),(1.12*k,-.85,.35),(.92*k,-1.35,.95)),1.15,6,'woolD')
    def hem(y,an,q):
        z=np.abs(((an*8/np.pi)%1)-.5)*2;return WH(y<1.1,m('must'),WH(np.abs(y-3.1-z*1.5)<.62,m('must'),WH(np.abs(y-4.9-z*1.5)<.5,m('wool'),WH(y<7.2,m('slateD'),m('woolD')))))
    def coll(f):
        f.a(K(f.top+V(0,1.2,0),f.top+V(0,-T*.56,.2),lb*1.5,sw*1.22,lambda q:(lambda y,z:WH(y<-3.5,m('must'),WH(np.abs(y+1.2-z*1.4)<.60,m('slateD'),WH(np.abs(y-.8-z*1.4)<.5,m('must'),m('wool')))))(q[...,1],np.abs(((np.arctan2(q[...,2],q[...,0])*6/np.pi)%1)-.5)*2),8,.4,.86,1,.8))
        for i in range(15):t=2*np.pi*i/15;d=V(np.sin(t),0,np.cos(t)*.86);f.a(C(f.top+d*sw*1.2+V(0,-T*.55,.2),f.top+d*sw*1.24+V(0,-T*.55-1.7,.2),.42,.3,m('must')))
        f.a([E(f.top+V(np.sin(t)*3.5,1.5+.25*np.cos(3*t),np.cos(t)*3.2),(1.75,1.45,1.6),m('slate' if i%2 else 'woolD')) for i,t in enumerate(np.linspace(0,6.28,15)[:-1])])
    def sign(f,z,R):   # curl of fog
        t=np.linspace(.4,4.6*np.pi/1.55,34);p=[z(np.cos(x)*.36*x,np.sin(x)*.36*x,.75) for x in t];f.a([C(p[i],p[i+1],.62-.012*i,.6-.012*i,m('g_fog')) for i in range(33)])
        f.a([C(z(np.cos(a)*5.0,np.sin(a)*5.0,.2),z(np.cos(a)*6.6,np.sin(a)*6.6,.2),.36,.36,m('must')) for a in np.linspace(0,6.28,19)[:-1]]);
        for k in(-1,1):f.a(lantern_bell(z(k*3.6,-5.8,.2)))
    return dict(M=KW,D='woolD',T='must',B='slateD',Bc='wool',belt='slateD',hem=hem,hat=hat,collar=coll,hand='must',mitt='must',glm=KD,ward=lambda f,c,n,R:ward(f,c,n,R,'barkD','navy',sign))
def lantern_bell(p,s=1.):p=np.asarray(p,float);return [C(p,p-V(0,1.2,0),.22,.22,m('strap')),K(p-V(0,1.1,0),p-V(0,3.0,0),.55,1.35,m('brass')),E(p-V(0,3.2,0),(.5,.5,.5),m('brass'))]
# 3 Silk, the Loomdeep
def webmat(a,b,n=8,step=2.6,w=.30):   # spider web drawn on a flat round surface, in local x and z
    def g(q,x,y):
        r=np.hypot(x,y);t=np.arctan2(y,x);u=((t*n/(2*np.pi))%1)-.5;sag=r*(1+.16*(1-(2*u)**2));return WH((np.abs(u)*2*np.pi/n*r<w)&0==1,m(b),WH(((np.abs(np.abs(u)-.5)*2*np.pi/n*r)<w)|(np.abs(((sag/step)%1)-.5)<w/step),m(b),m(a)))
    return g
def spider(p,cm,s=1.):
    p=np.asarray(p,float);o=[E(p,(1.7*s,1.9*s,1.6*s),m('chitin')),E(p+cm(0,-2.0*s,.3),(1.15*s,1.0*s,1.05*s),m('chitin'))]
    for k in(-1,1):o+=[E(p+cm(k*.45*s,-2.2*s,1.2*s),(.34*s,.34*s,.3),m('g_blue'))]+[C(p+cm(0,-1.2*s,0),p+cm(k*(2.5-.2*i)*s,(1.0-1.2*i)*s,.2),.26*s,.24*s,m('chitin')) for i in range(4)]+[C(p+cm(k*(2.5-.2*i)*s,(1.0-1.2*i)*s,.2),p+cm(k*(3.4-.3*i)*s,(-.6-1.3*i)*s,.4),.24*s,.1,m('chitin')) for i in range(4)]
    return o
def g3():
    WB=webmat('silk','silkD',10,2.7,.34)
    def hat(f):
        hb,up,Rm=brim(f,1.80,lambda q:WB(q,q[...,0],q[...,2]),'silkD','membrane',.24,.009,.50,(-10,4))
        k1=hb+up*ry*1.15+V(-.2,0,-.5);k2=k1+V(-.10*rh,ry*.80,-rh*.30);k3=k2+V(-.55*rh,ry*.22,-rh*.35);k4=k3+V(-.42*rh,-ry*.30,0)
        f.a(K(k1,hb+up*.3,rh*.54,rh*.98,m('silk'),5,.18,1,.6),tube([k1,k2,k3,k4],[rh*.545,rh*.34,rh*.17,.5],'silk',12),K(hb+up*3.2,hb+up*.35,rh*.96,rh*1.05,lambda q:WH(np.abs(q[...,1])>1.0,m('silkD'),m('chitin'))))
        for i,(th,y,r) in enumerate(((-9,1.8,1.05),(9,1.8,1.05),(-27,1.9,.8),(27,1.9,.8),(-43,1.8,.62),(43,1.8,.62),(-58,1.7,.5),(58,1.7,.5))):p,d=crown_at(hb,Rm,y,th,rh*1.03);f.a(E(p,(r,r,r*.8),m('g_blue')),E(p+d*.5+V(-.25,.3,0)*r,(r*.35,)*3,m('g_white')))
        e=k4+V(0,-9.5,0);f.a(C(k4,e+V(0,1.6,0),.20,.20,m('silk')),spider(e,f.cam_,.92))
        for q,a_ in((V(-.3,ry*.62,0),0),):pass
    def hem(y,an,q):
        u=((an*7/np.pi)%1)-.5;s1=2.0+2.4*(2*np.abs(u))**2;return WH(y<.9,m('membrane'),WH((np.abs(y-s1)<.32)|(np.abs(y-s1-2.0)<.30)|((np.abs(u)>.44)&(y<7.0)),m('silkD'),m('silk')))
    def coll(f):
        LL=T*.42+1.7
        def mt(q):
            an=np.arctan2(q[...,2],q[...,0]);y=q[...,1]+LL/2;u=((an*5/np.pi)%1)-.5;return WH(y<.8,m('membrane'),WH((np.abs(y-2.0-1.6*(2*np.abs(u))**2)<.32)|(np.abs(u)>.44),m('silkD'),m('silk')))
        f.a(K(f.top+V(0,1.7,0),f.top+V(0,-T*.42,.2),lb*1.42,sw*1.12,mt,10,.35,.85,1,.8));p=f.top+V(.2,-T*.16,sw*.88);f.a(E(p,(1.5,1.5,.8),m('brass')),E(p+V(0,0,.5),(.95,.95,.6),m('thread')))
    def wd(f,c,n,R):   # an open web in a hoop, with a small spider
        r=5.9;z=lambda x,y,k=.1:c+R@V(x,y,k);f.a(torus(c,r,.8,'chitin',R[:,2]))
        A=[2*np.pi*(i+.5)/10 for i in range(10)];f.a([C(z(0,0),z(np.cos(t)*r,np.sin(t)*r),.24,.24,m('g_blue2')) for t in A])
        for q in(1.9,3.5,4.9):f.a([C(z(np.cos(a_)*q,np.sin(a_)*q),z(np.cos((a_+b_)/2)*q*.88,np.sin((a_+b_)/2)*q*.88),.20,.20,m('g_blue')) for a_,b_ in zip(A,A[1:]+[A[0]+2*np.pi])]+[C(z(np.cos((a_+b_)/2)*q*.88,np.sin((a_+b_)/2)*q*.88),z(np.cos(b_)*q,np.sin(b_)*q),.20,.20,m('g_blue')) for a_,b_ in zip(A,A[1:]+[A[0]+2*np.pi])])
        f.a(spider(z(.4,.9,1.0),f.cam_,.85));
        for x,l in((-3.4,4.0),(0,5.4),(3.4,4.0)):f.a(C(z(x,-np.sqrt(r*r-x*x)),z(x,-np.sqrt(r*r-x*x)-l),.22,.22,m('silk')),E(z(x,-np.sqrt(r*r-x*x)-l),(.75,1.0,.75),m('thread')))
    return dict(M='silk',D='silkD',T='membrane',B='chitin',Bc='silkD',belt='chitin',hem=hem,hat=hat,collar=coll,hand='silkD',glm='chitin',ward=wd,front=lambda f:f.a([C(f.top+V(k*1.5,-1.5,ch*.62),f.wa+V(k*.7,1.4,ws*.82),.5,.45,m('membrane')) for k in(-1,1)],E(f.wa+V(.2,.5,ws*1.02),(1.2,1.1,.7),m('thread'))))
# 4 Voidsilk, the Ghostwood
def ghostly(p,cm,s=1.,mat='ghost',tail=(1.2,-3.6)):   # small friendly ghost
    p=np.asarray(p,float);o=[blob([E(p,(2.0*s,2.1*s,1.6*s),0),E(p+cm(.1*s,-1.6*s,0),(1.75*s,1.5*s,1.4*s),0),E(p+cm(tail[0]*.5*s,tail[1]*.8*s,0),(1.0*s,1.0*s,.8*s),0),E(p+cm(tail[0]*s,tail[1]*1.12*s,0),(.45*s,.55*s,.4*s),0)],1.1*s,mat)]
    for k in(-1,1):o+=[E(p+cm(k*.72*s,.2*s,1.45*s),(.42*s,.62*s,.4*s),m('night')),E(p+cm(k*2.0*s,-1.0*s,.6*s),(.75*s,.6*s,.6*s),m(mat))]
    return o+[E(p+cm(0,-.85*s,1.4*s),(.42*s,.5*s,.4*s),m('night'))]
def g4():
    def hat(f):
        hb,up,Rm=brim(f,1.84,'vsilk','vsilkD','vtrim',.26,.010,.50,(-10,4),.9)
        k1=hb+up*ry*1.18+V(-.2,0,-.4);k2=k1+V(.10*rh,ry*.62,-rh*.25);k3=k2+V(-.38*rh,ry*.55,-rh*.25);k4=k3+V(.10*rh,ry*.52,-rh*.05)
        f.a(K(k1,hb+up*.3,rh*.60,rh*.98,m('vsilk'),5,.18,1,.6),tube([k1,k2,k3,k4],[rh*.60,rh*.42,rh*.24,.55],'vsilk',14),torus(k1+V(.2,.6,-.1),rh*.58,.55,'vtrim',(.1,1,-.3)),torus(k2+V(-.3,.4,0),rh*.40,.48,'vtrim',(-.3,1,-.2)))
        f.a(K(hb+up*2.3,hb+up*.35,rh*.98,rh*1.05,m('vsilkD')))
        rc=lambda y:rh*.60+rh*.38*np.clip((ry*1.18-y)/(ry*1.18-.3),0,1)**.6;fr=lambda th,y,o=.25:(lambda p,d:(p+d*o,d))(*crown_at(hb,Rm,y,th-32,rc(y)))   # the hat has a face
        for k in(-1,1):p,d=fr(k*27,6.1);f.a(plate(p,frame(up,d+up*.28),[(-1.55,-.9),(1.55,-.9),(-k*1.45,1.5)],.5,'g_vio'))
        tt=np.linspace(-40,40,11);P0=[fr(t,3.35+.0010*t*t) for t in tt];f.a([C(P0[i][0],P0[i+1][0],.62,.62,m('g_vio')) for i in range(10)],[C(P0[i][0]+up*.2,P0[i][0]+up*1.5,.45,.12,m('g_vio')) for i in(3,5,7)])
        f.a(flame(k4+V(0,-.6,0),6.0,1.75,('vglow','g_vio2'),(-.7,0,0)),flame(k4+V(.1,-.2,.6),3.0,.95,('g_vio2','g_vio2'),(-.3,0,0)))
    def hem(y,an,q):return WH(y<3.4+np.abs(((an*2.4)%1)*2-1)*1.0-1.0,m('vtrim'),WH((np.abs(y-7.4)<.42),m('vtrim'),spots('vsilk','g_vio2',9,3,.24,8)(q)))
    def coll(f):
        k=K(f.top+V(0,1.9,0),f.top+V(0,-T*.50,.2),lb*1.42,sw*1.20,0,8,.4,.85,1,.8);f0=k.f;LL=1.9+T*.5;jg=lambda q:1.9*np.abs(((np.arctan2(q[...,2],q[...,0])*2.1)%1)*2-1);k.f=lambda q:np.maximum(f0(q),(-LL/2+jg(q)-q[...,1])*.6);k.mat=lambda q:WH(q[...,1]<-LL/2+jg(q)+.75,m('vtrim'),m('vsilkD'));f.a(k)
        for k_ in(-1,1):f.a(plate(f.top+V(k_*2.6,1.0,-1.2),frame(V(k_*.35,1,-.2),V(k_*.55,.1,1)),[(-1.8,0),(1.8,0),(1.5,2.6),(k_*1.0,5.2),(-1.5,2.6)],.35,lambda q,d:WH(d>-.55,m('vtrim'),m('vsilk'))))
        p=f.top+V(.2,-T*.15,sw*.92);f.a(E(p,(1.4,1.6,.7),m('vtrim')),E(p+V(0,0,.5),(.85,1.05,.6),m('g_vio')))
    def sign(f,z,R):f.a(ghostly(z(0,1.0,1.0),f.cam_,1.35,'ghost'),[E(z(x,y,.5),(.35,.35,.3),m('g_vio2')) for x,y in((-3.6,2.8),(3.7,2.0),(-3.4,-2.4),(3.0,-3.4),(-1.8,4.2))])
    return dict(M='vsilk',D='vsilkD',T='vtrim',B='night',Bc='vtrim',belt='night',hem=hem,jag=2.0,hat=hat,collar=coll,hand='vsilkD',glm='night',ward=lambda f,c,n,R:(ward(f,c,n,R,'pale','vsilkD',sign),),front=lambda f:f.a(E(f.wa+V(.2,.5,ws*1.02),(1.3,1.2,.7),m('pale')),E(f.wa+V(.2,.5,ws*1.14),(.7,.7,.5),m('g_vio'))))
# 5 Emberweave, the Sunhold
def lick(p,d,l,w,mat,side,n=8):   # one flame-shaped lock of cloth with a curled tip
    p=np.asarray(p,float);d=nrm(d);s=np.asarray(side,float);return tube([p,p+d*l*.35+s*l*.10,p+d*l*.72-s*l*.06,p+d*l+s*l*.16],[w,w*1.02,w*.55,.12],mat,n)
def g5():
    def hat(f):
        H=f.H;n0=[j for j,p in enumerate(f.P) if p.part=='body' and not callable(p.mat) and p.mat==m('hairG')]
        for j in n0:f.P[j]=clip_y([f.P[j]],H[1]+ry*.52)[0]
        c=H+V(0,.2,-.3);up=V(0,1,0);f.a(blob([E(c+V(0,ry*.72,0),(rh*1.02,ry*.52,rh*1.02),0),E(c+V(0,ry*1.18,-.4),(rh*.70,ry*.42,rh*.70),0)],2.,'emcloth'))
        for i in range(11):   # ring of flames, taller toward the back
            t=np.radians(-150+30*i);d=V(np.sin(t),0,np.cos(t));l=6.2+2.6*(1-np.cos(t))*.5+(i%2)*1.6;f.a(lick(c+d*V(rh*.94,0,rh*.94)+V(0,ry*.60,0),d*.42+up,l,2.0,('emcloth','ember')[i%2],np.cross(up,d)*(1 if i%2 else -1)))
        for i,(x,z,l) in enumerate(((0,-1.0,11.5),(-2.6,.6,8.6),(2.6,.4,9.0))):f.a(lick(c+V(x,ry*1.05,z),V(x*.06,1,-.12),l,2.6,('ember','emcloth','emclothD')[i],V((-1)**i,0,0),10))
        f.a(K(c+V(0,ry*.68,0),c+V(0,ry*.38,0),rh*1.07,rh*1.09,m('sun')),[E(c+V(np.sin(t)*rh*1.08,ry*.53,np.cos(t)*rh*1.08),(.75,.75,.6),m('aether')) for t in np.radians((-75,-50,50,75,-25,25))]);p=c+V(0,ry*.62,rh*1.10);sunny(f,p,np.eye(3),2.9)
    def hem(y,an,q):
        u=np.abs(((an*6/np.pi)%1)-.5)*2;v=np.abs(((an*6/np.pi+.5)%1)-.5)*2;return WH(y<.8,m('sun'),WH(y<5.0*(1-u)**.8+1.0,m('ember'),WH(y<8.4*(1-v)**.9+1.6,m('emcloth'),m('emclothD'))))
    def coll(f):
        cape_collar(f,'emclothD','sun',.40,1.10)
        for i in range(12):t=np.radians(-165+30*i);d=V(np.sin(t),0,np.cos(t)*.85);f.a(lick(f.top+d*sw*.92+V(0,-1.8,0),d*1.0+V(0,-.62 if abs(np.degrees(t))<50 else -.15,0),4.6+(i%2)*1.2,1.55,('ember','emcloth')[i%2],V(0,1,0)*.9))
        sunny(f,f.top+V(.2,-T*.14,sw*.96),np.eye(3),2.2)
    def sign(f,z,R):
        for i in range(8):t=2*np.pi*i/8+.39;f.a(lick(z(np.cos(t)*5.4,np.sin(t)*5.4,-.1),R@V(np.cos(t),np.sin(t),0),4.2,1.35,('ember','emcloth')[i%2],R@V(-np.sin(t),np.cos(t),0),7))
        f.a(flame(z(0,-2.9,.5),6.6,2.3,('ember','g_em2')),flame(z(0,-2.7,1.6),4.0,1.35,('g_em2','g_em2')))
    return dict(M='emcloth',D='emclothD',T='sun',B='emclothD',Bc='sun',belt='emclothD',hem=hem,hat=hat,collar=coll,hand='emclothD',glm='ember',ward=lambda f,c,n,R:ward(f,c,n,R,'sun','emclothD',sign,5.2),front=lambda f:f.a([C(f.top+V(k*1.5,-1.5,ch*.62),f.wa+V(k*.7,1.4,ws*.82),.5,.45,m('sun')) for k in(-1,1)],E(f.wa+V(.2,.5,ws*1.02),(1.3,1.2,.7),m('sun')),E(f.wa+V(.2,.5,ws*1.14),(.7,.7,.5),m('g_aeth'))))
def sunny(f,c,R,r):f.a(plate(c,R,star_poly(9,r,r*.62),.45,'sun'),E(np.asarray(c)+R@V(0,0,.45),(r*.46,r*.46,.6),m('g_em2'),R))
# 6 Starsilk, the Starfall
def planet(p,r,mat,ringm=None,ax=(.35,1,.3)):return [E(p,(r,r,r),m(mat))]+([torus(p,r*1.65,.34,ringm,ax,.6)] if ringm else [])
def g6():
    NG=spots('ssilk','g_white',30,2,.24,11)
    def neb(q):n_=np.sin(q[...,0]*.55+q[...,1]*.42)+np.sin(q[...,1]*.7-q[...,2]*.5);return WH(n_>1.15,m('nebula'),NG(q))
    def hat(f):
        hb,up,Rm=brim(f,1.86,spots('ssilk','g_white',34,9,.30,13),'ssilkD','starg',.24,.009,.50,(-10,4))
        k1=hb+up*ry*1.25+V(-.2,0,-.5);k2=k1+V(-.14*rh,ry*.85,-rh*.36);k3=k2+V(-.30*rh,ry*.40,-rh*.55);sk=spots('ssilk','g_white',34,5,.26,8)
        f.a(K(k1,hb+up*.3,rh*.56,rh*.98,sk,5,.18,1,.6),tube([k1,k2,k3],[rh*.56,rh*.31,.5],'ssilk',9),K(hb+up*2.9,hb+up*.35,rh*.97,rh*1.05,lambda q:WH(np.abs(q[...,1])>.85,m('starg'),m('nebula'))))
        e=k3+V(-.2,.6,-.5);f.a(plate(e,frame((0,1,0),f.cam((0,0,1))),star_poly(5,3.6,1.55),.65,'starg'),E(e+f.cam((0,0,.8)),(.9,.9,.5),m('g_white')))
        c=hb+up*8.8;ax=nrm(V(.20,1,.26));f.a(torus(c,rh*1.36,.42,'starg',ax));x=nrm(np.cross(ax,V(0,0,1)));z=np.cross(x,ax)   # planets on a ring around the hat
        for t,r,mt,rg in((35,1.7,'nebula',None),(105,2.2,'stars','starg'),(158,1.3,'ember',None),(-60,1.5,'sun',None)):t=np.radians(t);f.a(planet(c+(x*np.cos(t)-z*np.sin(t)*-1)*rh*1.36,r,mt,rg))
        p,d=crown_at(hb,Rm,1.7,-9,rh*1.05);f.a(pl(p,d,up,star_poly(5,2.5,1.1),.5,'starg'),E(p+d*.6,(.7,.7,.4),m('g_white')))
    def hem(y,an,q):return WH(y<.8,m('starg'),WH(y<2.6+.9*np.sin(an*4),m('nebula'),WH(y<3.3+.9*np.sin(an*4),m('starg'),NG(q))))
    def coll(f):
        cape_collar(f,spots('ssilkD','g_white',26,7,.26,8),'starg',.46,1.16);p=f.top+V(.2,-T*.16,sw*.94);f.a(pl(p,(0,.1,1),(0,1,0),star_poly(5,2.6,1.15),.5,'starg'),E(p+V(0,0,.6),(.8,.8,.5),m('g_white')))
    def wd(f,c,n,R):   # a tiny solar system
        z=lambda x,y,k=0:c+R@V(x,y,k);f.a(F(c,R,6.4,lambda q:np.maximum(np.hypot(q[...,0],q[...,1])-5.6,np.abs(q[...,2]+.6)-.3)*.85,spots('ssilkD','g_white',26,4,.26,6),.7) if 0 else F(c+R@V(0,0,-.6),R,6.4,lambda q:np.maximum(np.hypot(q[...,0],q[...,1])-5.6,np.abs(q[...,2])-.3)*.85,lambda q:spots('ssilkD','g_white',26,4,.26,6)(q*V(1,1,0)),.7),torus(c,5.9,.8,'starg',R[:,2]))
        f.a(torus(z(0,0,.2),3.7,.22,'nebula',R[:,2]),E(z(0,0,.8),(1.7,1.7,1.4),m('sun')),E(z(-.3,.4,1.9),(.6,.6,.4),m('g_white')),planet(z(3.0,2.2,.8),1.25,'stars','starg',R@V(.3,1,.5)),planet(z(-3.2,-1.8,.8),1.0,'nebula'),planet(z(1.2,-3.7,.8),.75,'ember'),plate(z(0,6.6,.4),R,star_poly(5,2.2,.95),.5,'starg'))
    return dict(M=NG,D='ssilkD',T='starg',B='ssilkD',Bc='starg',belt='nebula',hem=hem,hat=hat,collar=coll,hand='ssilkD',glm='nebula',ward=wd,front=lambda f:f.a([C(f.top+V(k*1.5,-1.5,ch*.62),f.wa+V(k*.7,1.4,ws*.82),.5,.45,m('starg')) for k in(-1,1)],pl(f.wa+V(.2,.5,ws*1.06),(0,0,1),(0,1,0),star_poly(5,2.0,.9),.45,'starg')))
G.cam_=lambda s,*v:s.cam(v)
SETS=[g1,g2,g3,g4,g5,g6]
def make(i,icon=False,**k):return mage(SETS[i](),icon,**k)
