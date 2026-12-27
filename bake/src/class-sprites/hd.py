import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from eng2 import *
from chars import ik
MATS={'skin':['#7a3f3a','#b0654e','#dc9069','#f5bd90','#ffe0ba'],'face':['#9a5446','#c9785a','#eba67c','#fbcda0','#ffeace'],'lip':['#a5493f'],'stub':['#5e4350','#7d5a5c','#a87b6c','#bd8f7b','#d0a68c'],
'hairM':['#100e24','#1f2045','#363a6b','#5a6799','#a3b6dc'],'tacheM':['#1f2045','#33396c','#53608f','#7282b0','#a3b6dc'],'beardM':['#16162f','#262a50','#3c4374','#5a6799','#94a4cc'],'hairR':['#1d0d18','#43191f','#7a3226','#b85c34','#ee9e5c'],'hairG':['#3c3d5e','#6a6d90','#a3a9c4','#d8deeb','#ffffff'],
'copper':['#3a1720','#7c3227','#c0602f','#ee9850','#ffe6b0'],'copperD':['#2c111c','#5b2222','#8f4227','#c3703a','#eeb070'],'gold':['#4d2a12','#8f5a1c','#d49632','#f8d264','#fff6c4'],
'steel':['#262b40','#4c5675','#8592b0','#c6d2e0','#ffffff'],'steelD':['#1f2338','#3b4462','#66728f','#97a4bd','#d5deea'],'dark':['#0f0d18','#1b1826','#2a2638','#3d394f','#5a566e'],
'red':['#330c22','#63162c','#9e2838','#cf4a46','#f28566'],'redD':['#260818','#4a1024','#74192c','#9e3238','#c95a4c'],'navy':['#11112a','#1f2344','#343c68','#50608f','#8193c0'],
'hide':['#2a1814','#4f3221','#805435','#b3834f','#e3bd84'],'hideD':['#1a1013','#33201c','#54362a','#7a543b','#a88058'],'strap':['#160d10','#2a1817','#442a22','#654334','#8d6549'],
'green':['#081217','#102226','#1b3936','#2f5648','#5c8468'],'greenD':['#060c11','#0b171b','#132827','#1f3a34','#345548'],'inside':['#07070e','#0c0d16','#121422','#1b1e2e','#272b3c'],'mask':['#0f121c','#1d2230','#303749','#4a5367','#717b90'],
'linen':['#544657','#8c7a6d','#c6b194','#ece0c4','#fffdf4'],'linenD':['#43374a','#6f5f5c','#a08c79','#c9b89a','#e8dcc0'],'purple':['#1a1038','#321e64','#5434a0','#7f5acc','#bf9ff5'],'purpleD':['#120a28','#221446','#3a2374','#573a9c','#7f60c6'],
'wood':['#29120d','#54290f','#874d25','#bb7b40','#e9bd80'],'teal':['#0b2230','#13404c','#217077','#43a39b','#93dcc6'],'page':['#8d7a6b','#c9b795','#efe4cc','#fffaea','#ffffff'],
'gem':['#4a0c24','#9a1c3a','#e2405a','#ff8f94','#fff0ee'],'crystal':['#1e6f94','#37a9c6','#7fe3ee','#d2fbfb','#ffffff'],
'eye':['#1a1230'],'white':['#f3e3d8'],'lash':['#5a333a'],'irisM':['#34507e'],'irisR':['#35604a'],'irisG':['#5f4590'],'shine':['#dfe6f2'],'glow':['#8ff3f5'],'glow2':['#ffffff'],'string':['#e8dcc0'],'star':['#ffe27a']}
ID={n:i+1 for i,n in enumerate(MATS)};RAMP={ID[n]:r for n,r in MATS.items()};m=lambda n:ID[n]
FLAT={ID[n] for n,r in MATS.items() if len(r)==1};METAL={m('copper'),m('copperD'),m('gold'),m('steel'),m('steelD'),m('gem'),m('crystal')}
CL={m('face'):(3,5),m('stub'):(3,5),m('beardM'):(1,5),m('tacheM'):(2,5)};NOL={m('glow'),m('glow2'),m('string')}
W=np.where
def band_mat(L,base,trim,top=0,bot=1.):  # trim along the ends of a K piece
    return lambda q:W((q[...,1]>L/2-top)|(q[...,1]<-L/2+bot),m(trim),m(base))
rh,ry,L,T,sw,lb,ch,ws=7.3,7.5,16.5,13.5,6.7,2.2,5.6,4.2
LAST={}
def stubble(q):   # where the stubble grows: jaw, chin and upper lip
    an=np.degrees(np.abs(np.arctan2(q[...,0],q[...,2])));y=q[...,1]/ry;jaw=y<np.interp(an,[0,9,16,22,34,50,66,84],[-.72,-.71,-.6,-.53,-.58,-.47,-.22,.06]);lip=(an<24)&(y<-.47)&(y>-.57)
    return W(jaw|lip,m('stub'),m('face'))
def taper(y):return 1-.40*np.clip((-y/ry-.3)/.7,0,1)**1.5   # cheeks narrow toward the jaw
def skull(q):   # head shape under hair and beard: rounded on top, narrower jaw, small defined chin
    t=taper(q[...,1]);p=np.stack([q[...,0]/t,q[...,1],(q[...,2]-.95*np.exp(-((q[...,1]/ry+.6)/W(q[...,1]>-ry*.6,.18,.26))**2))/(1-(1-t)*.1)],-1);a=np.array([rh*.9,ry,rh*.9]);b=np.array([rh*.42,ry*.42,rh*.62]);c=q-V(0,-ry*.62,rh*.28)
    el=lambda v,k:(lambda n,g:n*(n-1)/np.maximum(g,1e-9))(np.linalg.norm(v/k,axis=-1),np.linalg.norm(v/(k*k),axis=-1));u,v=el(p,a),el(c,b);h=np.clip(.5+.5*(u-v)/1.4,0,1);return u+(v-u)*h-1.1*h*(1-h)*np.clip((-q[...,1]/ry-.2)/.25,0,1)
def on_face(x,y):   # point on the front of the face, so the mouth sits on the skin
    z=np.linspace(rh*1.3,0,400);return V(x,y,z[np.argmax(skull(np.stack([z*0+x,z*0+y,z],-1))<0)])
class Fig:
    def __init__(s,yaw,crouch=1.4,lean=.5,step=3.8,stance=4.5):
        s.P=[];s.Y=rot(yaw);s.crouch,s.lean=crouch,lean;s.hipY=L-crouch;s.shY=s.hipY+T;s.top=V(0,s.shY,lean*.8);s.wa=V(0,s.hipY+1,lean*.2)
        s.H=V(0,s.shY+.9+ry*.92,lean+.6);s.foot={};LAST['H']=s.H
        for k in(-1,1):
            ank=V(k*stance,2.6,step*k-1.2);hip=V(k*ws*.5,s.hipY,lean*.2);s.foot[k]=(hip,ik(hip,ank,(L+1.2)/2,(k*.35,0,1)),ank)
    def a(s,*p):s.P+=p
    def cam(s,v):return V(*v)@s.Y
    def hand(s,h,ax,out,mat='skin',r=1.45):
        ax=nrm(ax);out=np.asarray(out,float);out=nrm(out-ax*(out@ax));sd=np.cross(ax,out);s.a(E(h,(r*1.05,r*1.05,r*1.05),m(mat)))
        for i in range(4):
            c=h+ax*(i-1.5)*.82+out*.95;s.a(C(c-sd*.9,c+sd*.75+out*.1,.58,.52,m(mat)))
        s.a(C(h+sd*1.0+ax*.9,h+sd*1.15+ax*1.9+out*.8,.6,.5,m(mat)))
    def face(s,iris,brow,narrow=1.,mouth=True,pup=1.,skin=None):
        H=s.H;s.a(F(H,None,ry*1.2,skull,skin or m('face'),.7))
        s.a(C(H+V(0,-ry*.2,rh*.9),H+V(0,-ry*.36,rh*1.0),.42,.62,m('face')))
        if mouth:s.a(C(H+on_face(-.75,-ry*.62),H+on_face(.85,-ry*.6),.24,.24,m('lip')))
        for k in(-1,1):
            an=np.radians(23);d=V(np.sin(an)*k,0,np.cos(an));c=H+V(np.sin(an)*k*rh*.86,-ry*.15,np.cos(an)*rh*.88);R=rot(k*23);X=R[:,0];eh=1.2*narrow
            s.a(E(c,(.98,eh,.45),m('white'),R),E(c+d*(.2+.06*(1-pup))-X*k*.08+V(0,eh*.62*(1-pup),0)-X*.12*(pup<1),(.7*pup,eh*.94*pup,.42),m(iris),R))
            s.a(C(c+X*k*.95+V(0,eh*.78,.15),c-X*k*.75+V(0,eh*1.02,.3),.3,.32,m('lash')))
            s.a(C(c+X*k*1.2+V(0,eh+1.75,-.1),c-X*k*.95+V(0,eh+1.45*(1.6-.6*narrow),.25),.22,.32,m(brow)))
    def spike(s,th,ph,ln,w,bend,mat,base=.8,curl=(0,0,0)):
        t,q=np.radians([th,ph]);d=V(np.sin(t)*np.cos(q),np.sin(q),np.cos(t)*np.cos(q));b=s.H+d*V(rh,ry,rh)*base;e=b+d*ln*rh*1.12+V(*bend)*rh;mid=(b+e)/2+V(*curl)*rh*.9;n=7
        bz=[(1-u)**2*b+2*u*(1-u)*mid+u*u*e for u in np.linspace(0,1,n+1)];wd=[w*rh*(1-u**1.15)*1.02+.16 for u in np.linspace(0,1,n+1)]
        for i in range(n):s.a(C(bz[i],bz[i+1],wd[i],wd[i+1],m(mat)))
    def lock(s,th,dx,y1,w,mat,y0=.8,z0=.6):
        t=np.radians(th);H=s.H;b=H+V(np.sin(t)*rh*.68,ry*y0,np.cos(t)*rh*z0);md=H+V(np.sin(t)*rh*1.02+dx*rh*.25,ry*(.62+y1*.25),np.cos(t)*rh*1.12);e=H+V(np.sin(t)*rh*.98+dx*rh,ry*y1,np.cos(t)*rh*1.0);n=7
        bz=[(1-u)**2*b+2*u*(1-u)*md+u*u*e for u in np.linspace(0,1,n+1)];wd=[w*rh*min(1,1.5*(1-u)**.8)+.14 for u in np.linspace(0,1,n+1)]
        for i in range(n):s.a(C(bz[i],bz[i+1],wd[i],wd[i+1],m(mat)))
    def cap(s,sc,cz,cy,mat,off=(0,0,0)):
        r=np.array([rh*.9,ry,rh*.9])*sc;e=E((0,0,0),r,0);s.a(F(s.H+V(*off),None,max(r)+.6,lambda q:np.maximum(e.f(q),-np.maximum(cz-q[...,2],q[...,1]-cy)),m(mat) if isinstance(mat,str) else mat,.7))
    def mop(s,mat):   # short, messy cut: rounded shape breaking into pointed tufts, ears showing, short at the neck
        e=E((0,0,0),np.array([rh*.9,ry,rh*.9])*1.14,0)
        def fn(q):
            x,y,z=q[...,0],q[...,1],q[...,2];keep=np.maximum(y-ry*.4,np.maximum(np.minimum(rh*.3-z,(y-ry*.12)*1.),0*z-9));low=np.minimum(-rh*.24-z,y+ry*.62)
            return np.maximum(e.f(q),-np.maximum(keep,low))
        s.a(F(s.H,None,ry*1.14+.6,fn,m(mat),.7))
        for th,ph,ln,w,bx,by,bz in[(-34,50,.5,.24,-.34,-.34,.2),(-4,56,.5,.24,-.3,-.3,.24),(24,52,.5,.24,.34,-.3,.2),(48,42,.48,.24,.3,-.36,.12),(-15,86,.72,.27,-.2,.06,-.1),(75,72,.7,.26,.3,-.02,0),(-80,70,.7,.27,-.3,-.04,0),(180,66,.72,.28,0,-.05,-.3),(30,66,.6,.25,.3,-.05,.12),(-40,64,.62,.26,-.3,-.08,.1),
          (62,46,.68,.27,.22,-.2,.04),(100,48,.7,.28,.2,-.2,-.1),(140,48,.7,.28,.14,-.22,-.16),(-64,46,.68,.27,-.22,-.2,.04),(-102,48,.7,.28,-.2,-.2,-.1),(-142,48,.7,.28,-.14,-.22,-.16),(180,42,.7,.28,0,-.24,-.2),
          (82,26,.62,.26,.2,-.28,.02),(118,25,.62,.27,.18,-.28,-.1),(152,24,.62,.27,.1,-.3,-.16),(-82,26,.62,.26,-.2,-.28,.02),(-118,25,.62,.27,-.18,-.28,-.1),(-152,24,.62,.27,-.1,-.3,-.16),(180,20,.62,.27,0,-.3,-.18),
          (100,6,.48,.23,.12,-.32,-.06),(130,4,.48,.25,.1,-.34,-.1),(160,2,.48,.25,.04,-.36,-.12),(-100,6,.48,.23,-.12,-.32,-.06),(-130,4,.48,.25,-.1,-.34,-.1),(-160,2,.48,.25,-.04,-.36,-.12),
          (120,-18,.34,.22,.04,-.3,-.02),(150,-20,.34,.23,.02,-.3,-.05),(-120,-18,.34,.22,-.04,-.3,-.02),(-150,-20,.34,.23,-.02,-.3,-.05),(180,-20,.34,.23,0,-.3,-.05)]:s.spike(th,ph,ln*(.8 if ph<60 else .86),w*1.16,(bx*.8,by*.85,bz*.8),mat,.84,(bx*-.12,.1,bz*-.12))
        for q in((-70,-.12,-.14,.24),(-46,-.3,.16,.29),(-18,-.42,.1,.31),(6,-.34,.4,.27),(26,.42,.36,.27),(48,.3,.06,.28),(68,.1,-.14,.22)):s.lock(*q,mat,.86,.66)
    def beard(s,mat,t=.34):   # full, trimmed beard: soft base along the jaw, pointed tufts over it, moustache on top, mouth left open
        H=s.H
        def fn(q):
            an=np.degrees(np.abs(np.arctan2(q[...,0],q[...,2])));top=ry*np.interp(an,[0,10,17,22,34,50,66,84],[-.78,-.77,-.68,-.56,-.6,-.48,-.24,.08])
            return np.maximum(np.maximum(skull(q)-t,(q[...,1]-top)*.7),(an-84)*.06)
        s.a(F(H,None,ry*1.35,fn,m(mat),.7))
        def tuft(p,q,w,bow=.5,mt=mat):
            p,q=(np.array(v_,float)*V(taper(v_[1]),1,1-(1-taper(v_[1]))*.35) for v_ in(p,q));md=(p+q)/2+nrm(V(p[0],0,p[2]))*bow;n=5;U=np.linspace(0,1,n+1);bz=[H+(1-u)**2*p+2*u*(1-u)*md+u*u*q for u in U];wd=[w*min(1,(.55+1.6*u))*(1-u**2.2)+.12 for u in U]
            for a_ in range(n):s.a(C(bz[a_],bz[a_+1],wd[a_],wd[a_+1],m(mt)))
        for k in(-1,1):
            for an,y0,y1,w,r0,r1 in((74,-.2,-.62,.85,.93,.86),(60,-.4,-.84,.95,.92,.82),(46,-.55,-.97,1.05,.9,.78),(31,-.68,-1.07,1.1,.88,.76)):
                t0=np.radians(an)*k;t1=np.radians(an-7)*k;tuft((np.sin(t0)*rh*r0,ry*y0,np.cos(t0)*rh*r0),(np.sin(t1)*rh*r1,ry*y1,np.cos(t1)*rh*r1),w)
            tuft((k*1.45,-ry*.82,rh*.8),(k*.9,-ry*1.14,rh*.8),1.05)
            tuft((k*.3,-ry*.45,rh*.96),(k*3.0,-ry*.66,rh*.82),.6,.4,'tacheM')
        tuft((0,-ry*.86,rh*.84),(.1,-ry*1.2,rh*.84),1.0)
    def boot(s,k,mat,sole,cuff,strap=None,tall=.5):
        hip,kn,ank=s.foot[k];x,_,z=ank;s.a(C((x,1.75,z-1.2),(x+k*.5,1.35,z+3.4),1.85,1.6,m(mat)),B((x+k*.25,.32,z+1.0),(1.75,.42,3.7),.3,m(sole),rot(k*8)),E((x+k*.5,1.4,z+4.1),(1.45,1.15,1.3),m(cuff)))
        s.a(C(ank+(kn-ank)*tall,ank,lb*1.12,lb*.95,m(mat)))
        if strap:
            for t in(.12,.34):q=ank+(kn-ank)*t;u=nrm(kn-ank);s.a(K(q+u*.4,q-u*.4,lb*1.22,lb*1.2,m(strap)),B(q+V(0,0,lb*1.18),(.6,.6,.25),.15,m('gold')))
def melee(yaw=38,beard=True):
    f=Fig(yaw,crouch=1.6);a=f.a;top,wa,H=f.top,f.wa,f.H
    for k in(-1,1):
        hip,kn,an=f.foot[k];u=nrm(an-kn);v=nrm(kn-hip)
        a(C(hip,kn,lb*1.4,lb*1.15,m('navy')),K(hip+v*1.8,kn-v*1.0,lb*1.55,lb*1.32,lambda q:W(np.abs(q[...,1])>1.9,m('gold'),m('copperD'))))
        f.boot(k,'copperD','dark','copper');a(C(kn+u*1.2,an-u*1.2,lb*1.22,lb*1.08,lambda q:W(np.abs(q[...,0]-k*.3)<.0,m('gold'),m('copper'))))
        a(K(an-u*1.5,an-u*.4,lb*1.32,lb*1.42,m('gold')),K(kn+u*1.4,kn+u*2.2,lb*1.42,lb*1.36,m('gold')),E(kn+V(0,.1,lb*.62),(lb*.98,lb*1.08,lb*.85),m('copper')),E(kn+V(0,.2,lb*1.32),(.95,1.15,.5),m('gold')))
        for j in(0,1):a(E((an[0]+k*.4,2.15-j*.35,an[2]+1.3+j*1.35),(1.95-j*.15,1.35-j*.1,1.15),m('copper')))
    chest=top+V(0,-T*.3,0)
    a(K(top+V(0,-T*.25,0),wa,ch*.9,ws,m('navy'),0,0,.74))
    a(E(chest,(ch,T*.42,ch*.74),lambda q:W((np.abs(q[...,1]+2.9)<.42)|((np.abs(q[...,0])<.4)&(q[...,1]<1.6)),m('gold'),m('copper'))))
    for k in(-1,1):a(E(chest+V(k*2.35,1.0,ch*.36),(2.6,2.5,1.75),m('copper')))
    for j in range(3):a(K(wa+V(0,4.3-j*1.35,0),wa+V(0,2.7-j*1.35,0),ws*1.0+j*.12,ws*1.1+j*.12,m('copper' if j%2==0 else 'copperD'),0,0,.8))
    a(K(wa+V(0,1.2,0),wa+V(0,-.7,0),ws*1.18,ws*1.2,m('strap'),0,0,.82),B(wa+V(0,.25,ws*1.0),(1.55,1.35,.5),.35,m('gold')),B(wa+V(0,.25,ws*1.08),(.8,.65,.55),.2,m('gem')))
    for k in(-1,1):  # hip plates
        for j in range(2):a(K(wa+V(k*(ws*.82+j*.45),-.4-j*2.1,.2),wa+V(k*(ws*1.0+j*.6),-3.1-j*2.1,.3),2.0,2.35,lambda q:W(q[...,1]<-.85,m('gold'),m('copper')),0,0,.9))
        a(B(wa+V(k*3.3,-.9,ws*.72),(1.15,1.3,.8),.4,m('hide'),rot(k*28)))if k>0 else None
    tl=7.6;tw=1.9;ty=wa[1]-.3;gy=np.linspace(0,tl,24);gx=np.linspace(-tw-.5,tw+.5,9);legs=[p for p in f.P if p.c[1]<wa[1]+1.5];gz=np.linspace(14,2,241)   # cloth: hangs from the belt and drapes over whichever leg is in front
    dz=np.array([max([ws*1.0+.35]+[gz[h.argmax()] for h in(np.min([np.nan_to_num(p.d(np.stack([gz*0+x,gz*0+ty-y,gz],-1)),nan=9.) for p in legs],0)<.0 for x in gx) if h.any()]) for y in gy])+.42
    dz=np.maximum.accumulate(dz);dz=np.maximum(dz,np.convolve(np.pad(dz,3,'edge'),np.ones(7)/7,'valid'));zc=(dz[0]+dz[-1])/2
    sl=lambda q:np.interp(-q[...,1]+tl/2,gy,dz)-zc
    a(F(V(0,ty-tl/2,zc),None,np.hypot(tl/2,tw)+abs(dz[-1]-dz[0])/2+.8,lambda q:np.maximum(np.maximum(np.abs(q[...,0])-tw,np.abs(q[...,1])-tl/2),np.abs(q[...,2]-sl(q))-.3)*.8,lambda q:W((np.abs(q[...,0])>1.35)|(q[...,1]<-tl*.5+.75),m('gold'),W((np.abs(q[...,0])/1.1)**.8+(np.abs(q[...,1]+.6)/1.7)**.8<1,m('gold'),m('red'))),.6))
    a(C(top+V(0,-1,0),H,lb*.95,lb*.9,m('skin')),K(top+V(0,1.7,.2),top+V(0,-.5,.35),lb*1.3,sw*.72,m('red'),7,.35,.85),K(top+V(0,.5,.3),top+V(0,-2.2,.5),sw*.55,sw*.86,m('red'),6,.4,.82,1.2),E(top+V(0,-1.6,ch*.78),(1.15,1.15,.7),m('gold')),E(top+V(0,-1.6,ch*.92),(.6,.6,.5),m('gem')))
    al=(T*.62+4.2)/2
    for k,pose,ax in((-1,(-.62,-.6,.35),(-.72,-.62,.3)),(1,(.5,-.38,.7),(0,1,0))):
        S=V(k*sw,f.shY-1.6,f.lean*.8);h=S+f.cam(pose)*al*2;el=ik(S,h,al*1.02,(k*.6,-.4,-.7));u=nrm(h-el)
        a(C(S,el,lb*1.1,lb*1.0,m('navy')),E(el,(lb*1.15,)*3,m('copper')),E(el-u*.2+V(k*.3,0,-.6),(1.15,1.15,1.0),m('gold')),C(el+u*1.3,h-u*1.0,lb*1.12,lb*.95,m('copper')),K(el+u*1.5,el+u*2.3,lb*1.32,lb*1.27,m('gold')),K(h-u*2.3,h-u*1.0,lb*1.05,lb*1.42,lambda q:W(q[...,1]<-.2,m('gold'),m('copper'))))
        R=rot(0,0,-k*20)
        for j in range(3):a(E(S+R@V(k*(.5+j*.75),1.5-j*1.35,0),(lb*(1.75-.06*j),lb*(1.2-.12*j),lb*(1.75-.04*j)),(lambda jj:lambda q:W(q[...,1]<(.42,.12,-.55)[jj],m('gold'),m('copper')))(j),R))
        a(E(S+V(k*1.6,1.9,1.9),(.62,.62,.5),m('gem')))
        if k<0:
            d=nrm(f.cam(ax));f.hand(h,d,f.cam((.2,.3,1)),'hideD',1.5);FR=frame(d,f.cam((0,0,1)));BL=20.5;bw=1.6
            def blade(q):
                y=q[...,1];w=W(y>BL*.34,bw*np.clip((BL*.5-y)/(BL*.16),0,1),bw*(1-.06*np.sin(np.clip(y/BL+.5,0,1)*3.1)));x=np.abs(q[...,0]);return np.maximum(np.maximum((x-w)*.8,np.abs(q[...,2])-.72*np.clip(1.05-.8*x/bw,0.05,1)),np.abs(y)-BL/2)
            a(F(h+d*(BL/2+3.0),FR,BL/2+2,blade,lambda q:W((np.abs(q[...,0])<.36)&(q[...,1]<BL*.24),m('steelD'),m('steel')),.7))
            g=h+d*2.6;X=FR[:,0];a(B(g,(2.5,.62,.85),.3,m('gold'),FR),E(g+X*3.0-d*.1,(.95,.85,.85),m('gold'),FR),E(g-X*3.0-d*.1,(.95,.85,.85),m('gold'),FR),E(g+FR[:,2]*.75,(.8,.8,.5),m('gem'),FR),C(h-d*3.0,h+d*2.2,.78,.78,lambda q:W(np.sin((q@d)*5)>.2,m('strap'),m('hide'))),E(h-d*3.6,(1.15,1.0,1.15),m('gold'),FR),E(h-d*3.6+FR[:,2]*.8,(.5,.5,.5),m('gem'),FR))
        else:
            f.hand(h,ax,f.cam((0,0,1)),'hideD',1.5);n=nrm(f.cam((.42,.08,.9)));SR=frame((0,1,0),n);hw,hh=5.7,7.3
            shw=lambda y:W(y>0,hw,hw*np.sqrt(np.clip(1-(np.clip(y,-hh,0)/-hh)**2,0,1)))
            def shield(q):
                q=np.clip(q,-60,60);z=q[...,2]+.035*q[...,0]**2-.0;w=shw(q[...,1]);x=np.abs(q[...,0]);e=np.minimum(w-x,W(q[...,1]>0,hh-q[...,1],9));th=W((e<1.35),1.15,.75)
                sr=(x/3.6)**.72+(np.abs(q[...,1]-.7)/4.6)**.72;th=W(sr<1,.8+.55*(1-sr),th);return np.maximum(np.maximum((x-w)*.6,(np.abs(q[...,1])-hh)*.9),np.abs(z)-th)
            def smat(q):
                w=shw(q[...,1]);x=np.abs(q[...,0]);rim=(x>w-1.3)|(q[...,1]>hh-1.3)|(q[...,1]<-hh+2);in2=((x>w-1.75)|(q[...,1]>hh-1.75)|(q[...,1]<-hh+2.7));sr=(x/3.6)**.72+(np.abs(q[...,1]-.7)/4.6)**.72;quart=(q[...,0]>0)^(q[...,1]>.7)
                return W(sr<1,m('gold'),W(rim,m('copper'),W(in2,m('gold'),W(quart,m('red'),m('redD')))))
            c=h+n*2.1+V(0,-.3,0);a(F(c,SR,hh*1.35,shield,smat,.55))
            for x,y in((-4.9,6.6),(0,6.7),(4.9,6.6),(-5.0,1),(5.0,1),(-4.2,-3.4),(4.2,-3.4)):a(E(c+SR@V(x,y,1.1-.035*x*x),(.48,.48,.4),m('steel'),SR))
    CL_=np.linalg.norm(V(0,1,0));ct=top+V(0,.3,-ch*.6);cb=V(-.5,f.hipY*.22,-ch*.62-7.5);LL=np.linalg.norm(ct-cb);a(K(ct,cb,sw*.8,sw*1.4,lambda q:W(q[...,1]<-LL/2+1.1,m('gold'),W(q[...,1]<-LL/2+1.7,m('redD'),m('red'))),9,.75,.3,.4,.8))
    f.face('irisM','hairM',.74,skin=None if beard else stubble)
    for k in(-1,1):a(E(H+V(k*rh*.95,-ry*.16,-.5),(.8,1.4,1.0),m('face')))
    f.beard('beardM') if beard else None;f.mop('hairM')
    return f.P
def ranged(yaw=38):
    f=Fig(yaw,crouch=2.0,lean=.9,step=4.4);a=f.a;top,wa,H=f.top,f.wa,f.H
    for k in(-1,1):   # fitted trousers, tall strapped boots
        hip,kn,an=f.foot[k];u=nrm(an-kn);v=nrm(kn-hip);a(C(hip,kn,lb*1.38,lb*1.08,m('dark')),C(kn,an,lb*1.05,lb*.95,m('dark')));f.boot(k,'hideD','dark','strap','strap',.62)
        c=kn+u*2.0;a(K(c-u*1.0,c+u*1.2,lb*1.5,lb*1.25,m('hide'),5,.12),E(kn+V(0,.2,lb*.75),(lb*.82,lb*.95,lb*.55),m('hideD')))
        q=hip+v*4.2;a(K(q-v*.55,q+v*.55,lb*1.42,lb*1.36,m('strap')))
    chest=top+V(0,-T*.3,0)
    a(K(top+V(0,-T*.22,0),wa,ch*.9,ws*.98,m('dark'),0,0,.74),E(chest,(ch*.98,T*.4,ch*.73),lambda q:W(np.abs(q[...,0]-.2)<.28,m('strap'),m('hide'))))
    for j,(y,r) in enumerate(((-T*.52,1.0),(-T*.66,.98))):a(K(top+V(0,y+1.0,0),top+V(0,y-.9,0),ch*.86*r,ch*.8*r,(lambda q:W(q[...,1]<-.55,m('strap'),m('hideD'))),0,0,.77))
    for y in(-2.6,-4.6,-6.4):
        a(C(top+V(-1.15,y,ch*.74),top+V(1.5,y+.05,ch*.74),.34,.34,m('strap')),B(top+V(.2,y,ch*.8),(.62,.52,.3),.15,m('steelD')))
    # crossed belts with pouches, no loincloth
    a(K(wa+V(0,1.0,0),wa+V(0,-.7,0),ws*1.14,ws*1.16,m('strap'),0,0,.82),B(wa+V(.2,.15,ws*.98),(1.25,1.05,.4),.3,m('steel')),B(wa+V(.2,.15,ws*1.03),(.6,.45,.42),.15,m('strap')))
    bt=wa+V(ws*1.0,1.3,.5);R=rot(0,0,17);a(K(wa+R@V(0,-.2,0),wa+R@V(0,-1.5,0),ws*1.24,ws*1.26,m('hideD'),0,0,.86))
    a(K(wa+V(0,-.5,0),wa+V(0,-3.6,.1),ws*1.08,ws*1.14,m('dark'),0,0,.84))
    for an_,y in((-38,-.7),(52,-.4),(80,-.2)):
        t=np.radians(an_);p=wa+V(np.sin(t)*ws*1.3,y-.6,np.cos(t)*ws*1.08);Rr=rot(an_);a(B(p,(1.25,1.45,.85),.45,m('hide'),Rr),B(p+V(0,.75,0)+Rr@V(0,0,.22),(1.32,.75,.85),.35,m('hideD'),Rr),E(p+Rr@V(0,.25,1.1),(.34,.34,.3),m('gold')))
    a(C(top+V(0,-1,0),H,lb*.95,lb*.9,m('mask')))
    s0,s1=top+V(-ch*.78,-.9,ch*.34),wa+V(ws*.9,1.8,ws*.72);n=7   # bandolier with throwing knives
    pt=lambda t:s0+(s1-s0)*t+V(0,0,np.sin(t*np.pi)*2.1)
    for i in range(n):a(C(pt(i/n),pt((i+1)/n),.95,.95,m('strap')))
    for t in(.42,.58,.74):
        p=pt(t)+V(0,0,.85);a(C(p+V(.1,1.5,0),p+V(0,.3,.05),.36,.4,m('dark')),C(p+V(0,.35,.05),p+V(-.15,-1.75,.05),.62,.16,m('steel')),E(p+V(.1,1.75,0),(.45,.4,.4),m('steelD')))
    # split cloak behind, ragged edge
    for k,bx,bz in((-1,-4.4,-9.0),(1,2.6,-8.0)):
        ct=top+V(k*1.9,.2,-ch*.55);cb=V(bx,f.hipY*(.34 if k<0 else .42),bz);LL=np.linalg.norm(ct-cb);a(K(ct,cb,sw*.5,sw*.72,(lambda l:lambda q:W(q[...,1]<-l/2+1.15,m('gold'),W(q[...,1]<-l/2+1.75,m('greenD'),m('green'))))(LL),6,.6,.34,k*.7,.8))
    al=(T*.62+4.2)/2
    SH=[]
    for k,pose in((-1,(-.5,-.74,.35)),(1,(.92,-.2,.3))):
        S=V(k*sw,f.shY-1.6,f.lean*.8);h=S+f.cam(pose)*al*2;el=ik(S,h,al*1.02,(k*.6,-.4,-.7));u=nrm(h-el)
        a(C(S,el,lb*1.08,lb*.92,m('dark')),C(el,h-u*.8,lb*.92,lb*.78,m('dark')),C(el+u*1.0,h-u*1.3,lb*1.12,lb*.95,m('hide')),K(el+u*.8,el+u*1.6,lb*1.28,lb*1.24,m('strap')),K(h-u*2.0,h-u*1.2,lb*1.08,lb*1.06,m('strap')))
        for t in(.42,.62):
            q=el+(h-el)*t;a(K(q-u*.25,q+u*.25,lb*1.2,lb*1.18,m('hideD')))
        SH.append((S+V(0,.15,0),nrm(el-S)))
        if k<0:
            q=nrm(f.cam((.3,-1,.2)));f.hand(h,q,f.cam((-.1,.1,1)),'skin',1.4);a(K(h-u*1.5,h-u*.1,lb*.86,lb*.8,m('strap')))
            a(C(h-q*6.5,h+q*6.5,.38,.38,m('wood')),C(h+q*6.4,h+q*8.8,1.0,.12,m('steel')))
            FQ=frame(q,f.cam((0,0,1)));a(B(h-q*6.0,(1.15,1.5,.22),.1,m('red'),FQ),B(h-q*6.0,(.22,1.5,1.0),.1,m('redD'),FQ))
        else:
            d=nrm(f.cam((-.03,1,.05)));BR=frame(d,f.cam((1,0,-.55)));f.hand(h,d,f.cam((.5,.0,.9)),'skin',1.4);a(K(h-u*1.5,h-u*.1,lb*.86,lb*.8,m('strap')))
            N_=22;bl=15.5;pts=[h+BR@V(0,t*bl,(-(t*t)*5.6+max(abs(t)-.88,0)*6)) for t in np.linspace(-1,1,N_+1)]
            for i in range(N_):
                r=lambda j:1.0-.55*abs(j-N_/2)/(N_/2);a(C(pts[i],pts[i+1],r(i),r(i+1),m('wood')))
            for i in(4,5,17,18):a(C(pts[i],pts[i+1],r(i)+.22,r(i+1)+.22,m('strap')))
            for e in(0,-1):a(E(pts[e],(.6,.6,.6),m('steelD')))
            a(C(h-d*2.1,h+d*2.1,1.02,1.02,lambda q:W(np.sin((q@d)*5)>.1,m('strap'),m('hideD'))));a(C(pts[0]-BR[:,2]*.35,pts[-1]-BR[:,2]*.35,.22,.22,m('string')))
    # shoulder part of the cloak: one piece of cloth from the neck out over both shoulders and the tops of the arms
    mc=top+V(0,-.8,0);SL=(3.5,3.0)
    def mantle(q,parts=False):
        y=q[...,1];h=np.clip((2.4-y)/5.6,0,1);an=np.arctan2(q[...,2]/.98,q[...,0]);u=np.maximum((np.hypot(q[...,0],q[...,2]/.98)-(lb*1.55+(sw*1.0-lb*1.55)*h**.9+.32*h*np.cos(8*an)))*.8,np.abs(y+.4)-2.9)
        hem=(-3.3-y)
        for (S,dr),sl in zip(SH,SL):
            p=q-(S-mc);t=p@dr;v=np.linalg.norm(p-np.clip(t,0,sl)[...,None]*dr,axis=-1)-(lb*1.36+.14*np.clip(t,0,sl));v=np.maximum(v,t-sl)
            g=np.clip(.5+.5*(u-v)/2.2,0,1);u=u+(v-u)*g-2.2*g*(1-g);hem=np.where(v<.6,np.maximum(t-sl,-9),hem)
        return hem if parts else u
    a(F(mc,None,sw+lb*1.4+5,mantle,lambda q:(lambda e:W(e>-.85,m('gold'),W(e>-1.35,m('greenD'),m('green'))))(mantle(q,True)),.6))
    qd=nrm((-.42,1,-.05));qb=top+V(1.0,-T*.62,-ch*.95-1.3);ql=T*.8
    a(C(qb,qb+qd*ql,1.95,2.15,m('hideD')));
    for t in(.12,.55,.98):a(K(qb+qd*(ql*t+.55),qb+qd*(ql*t-.55),2.42,2.42,m('strap' if t<.9 else 'gold')))
    for o,z,c in((-1.1,0,'red'),(0,.7,'page'),(1.1,.1,'red'),(.2,-.9,'redD')):
        s0=qb+qd*ql+V(o,0,z);FQ=frame(qd,f.cam((0,0,1)));a(C(s0,s0+qd*3.4,.33,.33,m('wood')),B(s0+qd*3.9,(.85,1.45,.2),.1,m(c),FQ),B(s0+qd*3.9,(.2,1.45,.75),.1,m(c),FQ))
    # head: shadowed hood with a peak, half mask, sharp eyes
    f.face('irisR','hairR',.74,False)
    a(F(H+V(0,-ry*.52,rh*.1),None,rh+1,lambda q:np.maximum(skull(q+V(0,-ry*.52,rh*.1))-.8,q[...,1]-(.62+.05*np.abs(q[...,0]))),m('mask'),.7))
    a(K(H+V(0,-ry*.78,-.2),H+V(0,-ry*1.3,.1),rh*.62,rh*.74,m('mask'),7,.3,.9))
    for q in((-44,.05,.0,.24),(-20,.16,.14,.27),(4,.24,-.02,.27),(30,.2,.16,.24)):f.lock(*q,'hairR',.55,.66)
    f.cap(1.12,rh*.4,ry*.42,'inside',(0,.1,-.2));f.cap(1.27,rh*.62,ry*.56,lambda q:W(np.abs(q[...,0])<.3,m('greenD'),m('green')),(0,.35,-.4))
    # hood rim and pointed peak
    rim=[H+V(np.sin(t)*rh*1.05,ry*.02+np.cos(t)*ry*1.02+.2,rh*(.5+.5*max(np.cos(t),0)**1.5)) for t in np.linspace(-2.35,2.35,25)]
    for i in range(24):a(C(rim[i],rim[i+1],.85,.85,m('green')))
    a(C(H+V(0,ry*.72,-rh*.75),H+V(-.3,ry*.42,-rh*1.75),rh*.52,.4,m('green')),K(H+V(0,-ry*.5,-rh*.3),H+V(0,-ry*1.32,-rh*.05),rh*1.02,rh*1.02,m('green'),7,.4,.86))
    a(E(top+V(-2.7,.2,ch*.75),(.95,.95,.55),m('steel')),E(top+V(-2.7,.2,ch*.86),(.45,.45,.4),m('gem')))
    return f.P
def magic(yaw=38):
    f=Fig(yaw,crouch=.6);a=f.a;top,wa,H=f.top,f.wa,f.H
    for k in(-1,1):f.boot(k,'purpleD','strap','purple',None,.12)
    bot=V(0,2.0,0);br=9.3;LR=np.linalg.norm(wa+V(0,1,0)-bot)
    def hem(q):
        y=q[...,1]+LR/2;an=np.arctan2(q[...,2]/.88,q[...,0]);dm=np.abs(((an*7)%(np.pi))-np.pi/2)/(np.pi/2)
        return W(y<1.5,m('purple'),W(y<2.1,m('gold'),W((y<4.2)&(y>2.7)&(dm+np.abs(y-3.45)/.75<.75),m('gold'),m('linen'))))
    a(K(wa+V(0,1,0),bot,ws*1.0,br,hem,11,.7,.88,.6,.85),K(bot+V(0,3.4,0),bot+V(0,.1,0),br*.8,br*.92,m('linenD'),11,.7,.88,.6))
    ct=top+V(0,.2,-ch*.5);cb=V(-1.2,2.6,-13.5);LC=np.linalg.norm(ct-cb)   # cape: hangs from the shoulders and swings out behind the robe
    a(K(ct,cb,sw*.85,11.4,lambda q:W(q[...,1]<-LC/2+1.3,m('gold'),W(q[...,1]<-LC/2+1.9,m('purpleD'),m('purple'))),9,.85,.42,.4,.8))
    Rs=rot(0,-19);c=wa+V(0,-6.5,ws*1.02+2.0)
    a(B(c,(1.75,6.6,.42),.2,lambda q:W((np.abs(q[...,0])>1.25)|(q[...,1]<-5.7),m('gold'),W(np.minimum.reduce([(np.abs(q[...,0])/.95)**.75+(np.abs(q[...,1]-t)/1.35)**.75 for t in(3.2,-.4,-3.9)])<1,m('star'),m('purple'))),Rs))
    a(K(top+V(0,-T*.2,0),wa,ch*.9,ws,m('linen'),0,0,.74),E(top+V(0,-T*.3,0),(ch*.97,T*.42,ch*.72),m('linen')))
    for k in(-1,1):a(C(top+V(k*1.5,-1.5,ch*.62),wa+V(k*.7,1.4,ws*.82),.62,.55,m('purple')))
    a(K(wa+V(0,1.9,0),wa+V(0,-.8,0),ws*1.12,ws*1.18,lambda q:W(np.abs(q[...,1])>.85,m('gold'),m('purple')),0,0,.82),E(wa+V(.3,.5,ws*1.0),(1.35,1.2,.7),m('gold')),E(wa+V(.3,.5,ws*1.12),(.72,.65,.6),m('crystal')))
    a(B(wa+V(-3.7,-1.2,ws*.62),(1.1,1.35,.8),.4,m('hide'),rot(-35)),E(wa+V(-3.7,-.9,ws*.62)+rot(-35)@V(0,0,.95),(.33,.33,.3),m('gold')))
    a(C(top+V(0,-1,0),H,lb*.92,lb*.88,m('skin')))
    a(K(top+V(0,.8,0),top+V(0,-T*.4,.2),lb*1.5,sw*1.12,lambda q:W(q[...,1]<-2.2,m('gold'),m('purpleD')),8,.35,.85,1),K(top+V(0,1.7,0),top+V(0,-T*.24,.2),lb*1.4,sw*.98,lambda q:W(q[...,1]<-1.8,m('gold'),m('purple')),8,.35,.85,1))
    a(E(top+V(0,-T*.16,sw*.8),(1.3,1.3,.7),m('gold')),E(top+V(0,-T*.16,sw*.9),(.78,.78,.6),m('crystal')))
    al=(T*.62+4.2)/2
    for k,pose in((-1,(-.8,.0,.4)),(1,(.42,-.42,.7))):
        S=V(k*sw*.94,f.shY-1.9,f.lean*.8);h=S+f.cam(pose)*al*2;el=ik(S,h,al*1.02,(k*.6,-.4,-.7));u=nrm(h-el);e=h-u*1.5;LS=np.linalg.norm(e-el)
        a(C(S,el,lb*1.15,lb*1.25,m('linen')),K(el-u*.4,e,lb*1.15,lb*1.95,(lambda l:lambda q:W(q[...,1]<-l/2+1.0,m('purple'),W(q[...,1]<-l/2+1.5,m('gold'),m('linen'))))(LS+.4),7,.25),K(e-u*.25,e+u*.12,lb*1.6,lb*1.6,m('linenD')),C(e-u*1.0,h,lb*.62,lb*.6,m('skin')),K(h-u*1.7,h-u*1.1,lb*.76,lb*.76,m('gold')))
        if k<0:
            d=nrm(f.cam((-.28,1,.1)));f.hand(h,d,f.cam((.1,0,1)),'skin',1.3);wl=9.5;FW=frame(d,f.cam((0,0,1)));X=FW[:,0]
            a(C(h-d*3.4,h+d*wl,.6,.5,lambda q:W(np.sin((q@d)*2.2+(q@X)*2)>.75,m('gold'),m('wood'))),E(h-d*3.7,(.85,.8,.85),m('gold')),K(h+d*(wl+.4),h+d*(wl-1.0),1.05,.6,m('gold')))
            tp=h+d*(wl+2.6)
            for q in(-1,1):a(C(h+d*wl,h+d*(wl+1.5)+X*q*1.7,.42,.38,m('gold')),C(h+d*(wl+1.5)+X*q*1.7,h+d*(wl+3.3)+X*q*1.2,.38,.15,m('gold')))
            a(F(tp,FW,2.6,lambda q:(np.abs(q[...,0])/1.15+np.abs(q[...,1])/2.0+np.abs(q[...,2])/1.15-1)*.75,m('crystal'),.8))
            for x,y,r in((3.6,1.2,.42),(-3.5,.4,.42),(.4,4.6,.5),(2.6,3.6,.28),(-2.6,3.2,.3),(-3.0,-2.4,.28),(3.2,-1.8,.28)):
                p=tp+f.cam((x,y,.5));a(E(p,r,m('glow2')))
                if r>.4:
                    for v in((.85,0,0),(-.85,0,0),(0,.95,0),(0,-.95,0)):a(E(p+f.cam(v),(.34,)*3,m('glow')))
        else:
            # the ward: a round magic shield that floats in front of the open hand
            f.hand(h,f.cam((.35,.85,.2)),f.cam((.25,.1,1)),'skin',1.25);n=nrm(f.cam((.30,.12,.95)));TR=frame(f.cam((.06,1,-.1)),n);R0=6.3;c=h+n*3.0+V(0,.7,0)
            def wm(q):
                x,y=q[...,0],q[...,1];r=np.hypot(x,y);t=np.arctan2(y,x);st=(np.abs(x)/3.6)**.62+(np.abs(y)/3.6)**.62<1;ring=np.abs(r-4.05)<.26
                return W(st|ring,m('gold'),W(r<4.05,m('teal'),m('purple')))
            a(F(c,TR,R0+1,lambda q:np.maximum(np.hypot(q[...,0],q[...,1])-R0,np.abs(q[...,2]+.02*(q[...,0]**2+q[...,1]**2))-.5)*.8,wm,.7))
            a(F(c+TR@V(0,0,-.75),TR,R0+2,lambda q:np.hypot(np.hypot(q[...,0],q[...,1])-R0,q[...,2])-.8,m('gold'),.9),E(c+TR@V(0,0,.45),(1.15,1.45,.75),m('crystal'),TR))
            for k_ in range(4):
                d=TR@V(np.cos(np.pi/2*k_),np.sin(np.pi/2*k_),0);p=c+d*(R0+.7)+TR@V(0,0,-.75);a(K(p,p+d*2.0,1.05,.15,m('gold')))
    f.face('irisG','hairG',.74);f.cap(1.06,rh*.2,ry*.3,'hairG')
    def strand(p0,p1,p2,w):   # one lock of long hair; points are in head sizes, measured from the middle of the head
        p0,p1,p2=(H+V(*p)*V(rh,ry,rh) for p in(p0,p1,p2));n=6;U=np.linspace(0,1,n+1);bz=[(1-u)**2*p0+2*u*(1-u)*p1+u*u*p2 for u in U];wd=[rh*w*(1-u**3)+.3*u for u in U]
        for a_ in range(n):a(C(bz[a_],bz[a_+1],wd[a_],wd[a_+1],m('hairG')))
    for k in(-1,1):   # front locks lie on the chest, side locks stop above the shoulder, the rest falls behind the arms and over the cape
        for q in(((.8,.35,.44),(1.02,-.5,.7),(.6,-1.5,1.04),.16),((.74,.05,-.6),(.98,-.7,-.98),(.78,-1.95,-1.5),.26),((.48,.05,-.76),(.62,-.8,-1.16),(.5,-2.35,-1.8),.28)):
            strand(*[V(p[0]*k,p[1],p[2]) for p in q[:3]],q[3])
    def sheet(q):
        an=np.arctan2(np.abs(q[...,0]),q[...,2]);y=q[...,1]/ry;R_=rh*np.interp(y,[-1,-.6,-.2,.3],[.93,1.05,1.07,1.0])+.16*np.abs(np.sin(an*7));edge=-.86+.09*np.abs(((an*4.2)%1)*2-1)
        return np.maximum.reduce([(np.hypot(q[...,0],q[...,2])-R_)*.8,R_-1.7-np.hypot(q[...,0],q[...,2]),(np.radians(62)-an)*rh*.8,(edge-y)*ry*.7,(y-.3)*ry])
    a(F(H,None,rh*1.5,sheet,m('hairG'),.6))
    for x in(-.28,.02,.3):strand((x,.0,-.82),(x*1.1,-.8,-1.2),(x*1.2,-2.5,-1.9),.28)
    for q in((-50,-.08,-.16,.24),(-26,-.08,.06,.26),(-2,.1,-.04,.26),(22,.16,.12,.24),(44,.1,-.12,.22)):f.lock(*q,'hairG',.38,.74)
    R=rot(0,-10,4);up=R@V(0,1,0);hb=H+V(0,ry*.52,-.2);rr=rh*1.78
    def brim(q):
        q=np.clip(q,-60,60);r=np.hypot(q[...,0],q[...,2]);w=.22*np.cos(2*np.arctan2(q[...,2],q[...,0]))*(r/rr)**2*4;return np.maximum((r-rr)*.9,np.abs(q[...,1]+.009*r*r-w-.4)-.42)
    a(F(hb,R,rr+1.5,brim,lambda q:W(np.hypot(q[...,0],q[...,2])>rr-.85,m('gold'),W(q[...,1]+.009*(q[...,0]**2+q[...,2]**2)-.22*np.cos(2*np.arctan2(q[...,2],q[...,0]))*(np.hypot(q[...,0],q[...,2])/rr)**2*4-.4<0,m('purpleD'),m('purple'))),.7))
    k1=hb+up*ry*1.2+V(-.2,0,-.5);k2=k1+V(-.14*rh,ry*.72,-rh*.42);k3=k2+V(-.3*rh,ry*.02,-rh*.62)
    a(K(k1,hb+up*.3,rh*.56,rh*.98,m('purple'),5,.18,1,.6),C(k1,k2,rh*.555,rh*.3,m('purple')),C(k2,k3,rh*.3,.55,m('purple')),K(k1+V(0,1.0,-.2),k1+V(.05,.2,0),rh*.55,rh*.6,m('purpleD'),4,.15),E(k3+V(-.3,-.5,-.6),(.85,.85,.85),m('gold')))
    a(K(hb+up*2.9,hb+up*.35,rh*.97,rh*1.05,lambda q:W(np.abs(q[...,1])>.85,m('gold'),m('dark'))));fr=R@nrm(V(-.12,0,1));bc=hb+up*1.6+fr*rh*1.02;BF=frame(up,fr);a(B(bc,(1.6,1.5,.4),.2,lambda q:W((np.abs(q[...,0])<.85)&(np.abs(q[...,1])<.75),m('crystal'),m('gold')),BF))
    for y,an_,z in((5.0,-48,1.25),(6.4,18,1.0),(4.4,52,1.1),(8.0,-22,.85)):   # stars sewn on the hat
        t=np.radians(an_);r_=rh*(.98-.42*(y-.3)/(ry*1.2-.3));n=R@V(np.sin(t),.25,np.cos(t));p=hb+up*y+R@V(np.sin(t),0,np.cos(t))*r_;FS=frame(up,n)
        a(F(p,FS,z*1.4,(lambda zz:lambda q:np.maximum((((np.abs(q[...,0])+1e-6)/zz)**.7+((np.abs(q[...,1])+1e-6)/(zz*1.2))**.7-1)*zz*.4,np.abs(q[...,2])-.45))(z),m('star'),.7))
    return f.P
BUILD={'melee':melee,'melee-stubble':lambda yaw=38:melee(yaw,False),'ranged':ranged,'magic':magic}
def head_px(yaw,scale,tilt=10):   # where the head lands on the pixel grid, so every face is drawn with the same pixels
    Rc=rot(yaw,0,0);t=np.radians(tilt);H=LAST['H'];return (H@(V(1,0,0)@Rc))*scale,(H@(V(0,np.cos(t),-np.sin(t))@Rc))*scale
FRAC=None
def hd(cls,yaw=38,W_=208,H_=192,scale=2.72):
    global FRAC
    if FRAC is None:ranged(38);FRAC=[v%1 for v in head_px(38,scale)]
    P_=BUILD[cls](yaw);u,v=head_px(yaw,scale);dx,dy=((f-x%1+.5)%1-.5 for f,x in zip(FRAC,(u,v)))
    r=render2(P_,yaw=yaw,W=W_,H=H_,oy=-H_/2+17+dy,ox=(4 if cls!='ranged' else 0)+dx,scale=scale,metal=METAL);im=paint2(*r,RAMP,FLAT,CL,NOL,soft=(m('face'),m('beardM'),m('tacheM'),m('stub'))).copy()
    px=im.load();om=r[0]   # stubble: small darker flecks over the shaded jaw
    for y,x in zip(*np.where(om==m('stub'))):
        if (x+2*y)%4==0:c=px[int(x),int(y)];px[int(x),int(y)]=tuple(int(v*.78+w*.22) for v,w in zip(c[:3],(38,32,62)))+(255,)
    return im
if __name__=='__main__':
    from PIL import ImageDraw,ImageFont
    import glob
    O=sys.argv[1] if len(sys.argv)>1 else '/tmp/hd/';os.makedirs(O+'/game-size',exist_ok=True)
    f=ImageFont.truetype(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0],34)
    sh=Image.new('RGBA',(3*600+20,860),(132,134,142,255));d=ImageDraw.Draw(sh)
    for c,(k,t) in enumerate((('melee','Melee'),('ranged','Ranged'),('magic','Magic'))):
        im=hd(k);print(k,im.size,im.getbbox());im.save(f'{O}/game-size/{k}.png');b=im.resize((832,768),0);b.save(f'{O}/{k}.png');x0,_,x1,_=im.getbbox();d.text((c*600+310,44),t,font=f,fill='#17111f',anchor='mm');sh.paste(b,(int(c*600+310-(x0+x1)*2),70),b)
    sh.convert('RGB').save(O+'/all-three.png')
