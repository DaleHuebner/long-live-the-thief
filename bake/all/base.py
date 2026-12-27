# Armor sets: a figure whose pieces are tagged (helm, chest, legs, gloves, boots, shield) so each can be shown worn or alone
import sys
from kit import *
import kit,hd
def reg(d,metal=()):
    for n,r in d.items():
        MATS[n]=r
        if n not in ID:ID[n]=max(ID.values())+1
        RAMP[ID[n]]=r;MATSN[ID[n]]=n
        if len(r)==1:FLAT.add(ID[n])
        if n.startswith('g_'):NOL.add(ID[n])
    METAL.update(ID[n] for n in metal)
reg({'dam':['#171c28','#343e50','#66748a','#a4b2c2','#f0f5f8'],'damD':['#121622','#262e3e','#4a566a','#7a889c','#b4c0cc'],'wool':['#4c4a5c','#7e7d8c','#b4b4bc','#e2e0dc','#fffdf6'],'woolD':['#2c3144','#4a536c','#74809a','#a2aec0','#ccd6de'],
'shade':['#09070f','#151120','#262038','#403858','#6c6288'],'shadeD':['#06050b','#0e0b17','#1a1628','#2c2640','#4a4264'],'vsilk':['#120a2a','#26154e','#44287e','#6e4ab2','#ae90e6'],'vsilkD':['#0c071c','#190e36','#2e1a58','#4c3182','#7a5cb4'],
'aeth':['#465668','#869eac','#c4dada','#eefaf4','#ffffff'],'aethD':['#2f3c50','#5c7284','#94aeb6','#c4d8d8','#eef8f4'],'sscale':['#4a1a10','#8c3c18','#d27c26','#f7bc42','#fff2a8'],'sscaleD':['#30100e','#5e2414','#96501c','#c88428','#eec25c'],
'stars':['#0a1030','#182a5c','#2c559a','#5a98cc','#b6e8f4'],'starsD':['#070b22','#101c42','#1e3a70','#3c6c9e','#78acc8'],'ssilk':['#0c0b26','#1b1a48','#312f74','#5552a4','#908cd4'],'ssilkD':['#080718','#131232','#232152','#3d3a78','#66629e'],'nebula':['#33103f','#68246e','#a8489a','#e084b8','#ffd0dc'],
'blood':['#2a0410','#6a0a1c','#b8152c','#f0404a','#ffb4a4'],'bloodD':['#17030c','#3a0714','#6c0f20','#a02030','#d65a58'],'ebon':['#08060c','#15101a','#2a2230','#4c4052','#84748a'],'straw':['#4a2f18','#8a6430','#c69c50','#ecd088','#fff4c4'],
'vtrim':['#24164a','#46308a','#7656c4','#ab8df0','#ebe0ff'],'g_red':['#ff5058'],'g_red2':['#ffd4c4'],'g_leaf':['#c6f07a'],'g_white':['#ffffff']},('dam','damD','aeth','aethD','starm','starmD','vsteelD','blood','bloodD','ebon','tungD','vtrim'))
def mx(M,q):return M(q) if callable(M) else m(M)
def MT(M):return M if callable(M) else m(M)
def tr(M,T_,cond):return lambda q:WH(cond(q),m(T_),mx(M,q))
def flat_(a):
    o=[]
    for x in a:o+=flat_(x) if isinstance(x,(list,tuple)) else [x]
    return o
class G(Fig):
    def __init__(s,yaw=38,icon=False,**k):s.cur='body';s.icon=icon;s.yaw=yaw;super().__init__(yaw,**k)
    def a(s,*p):
        p=flat_(p)
        for q in p:q.part=s.cur
        s.P+=p
def opened(M,L_):return lambda q:WH(q[...,1]>L_/2-.35,m('inside'),mx(M,q))   # dark inside at the open end of a boot or glove
def neckhole(f,y=1.7,r=2.7):   # dark opening at the top of a chestplate, for the piece shown alone
    if f.icon:f.a(E(f.top+V(0,y,0),(r,.45,r*.86),m('inside')))
ORDER=('helm','chest','gloves','boots','shield')
def fig(icon,crouch=.9,lean=.3,step=2.4,stance=4.3):
    return G(30,True,crouch=.3,lean=0,step=.4,stance=4.4) if icon else G(38,crouch=crouch,lean=lean,step=step,stance=stance)
POSE={'worn':((-.62,-.72,.35),(.86,-.36,.40)),'icon':((-.50,-.82,.25),(.50,-.82,.25))}
def arms(f,pose=None,sx=sw,sy=1.6):
    f.arm={};ps=pose or POSE['icon' if f.icon else 'worn']
    for k,p in zip((-1,1),ps):
        S=V(k*sx,f.shY-sy,f.lean*.8);h=S+f.cam(p)*AL*2;el=ik(S,h,AL*1.02,(k*.6,-.4,-.7));f.arm[k]=(S,el,h,nrm(h-el))
def fist(f,k,mat,r=1.5):   # closed hand; on the shield side it holds the grip
    S,el,h,u=f.arm[k]
    if f.icon or k<0:d=nrm(np.cross(u,f.cam((1,0,.25)))) ;f.hand(h+u*.4,d,u+f.cam((0,0,.25)),mat,r)
    else:f.hand(h,V(0,1,0),f.cam((0,0,1)),mat,r)
def pl(c,n,up,poly,th,mat,bend=None,k=.7):return plate(np.asarray(c,float),frame(np.asarray(up,float),np.asarray(n,float)),poly,th,mat,bend,k)
def head_opening(cz,cy,wx,low,low2):
    def o(q):return np.maximum.reduce([cz*rh-q[...,2],q[...,1]-cy*ry,np.abs(q[...,0])-wx*rh])
    def b(q):return ry*np.where(q[...,2]>cz*rh-.2,low,low2)-q[...,1]
    return o,b
def helm(f,mat,trim,sc=1.2,cz=.36,cy=.36,wx=9,low=-.62,low2=-.62,tw=1.,off=(0,.15,-.3),sq=(1,1,1),box=None,flare=0):   # open helmet: shell with dark lining and a trimmed edge
    r=np.array([rh*.9,ry,rh*.9])*sc*np.array(sq);e=E((0,0,0),r,0);bx=None if box is None else B((0,0,0),np.array(box),1.6,0)
    base=(lambda q:e.f(q)) if bx is None else (lambda q:np.maximum(bx.f(q),e.f(q/1.16)*1.16))
    o,b=head_opening(cz,cy,wx,low,low2)
    fn=lambda q:np.maximum.reduce([base(q)-(flare*np.clip(-q[...,1]/ry,0,1)**2 if flare else 0),-o(q),b(q)])
    f.a(F(f.H+V(*off),None,max(r)+2+flare,fn,lambda q:WH(base(q)<-.75,m('inside'),WH((o(q)<tw)|(b(q)>-tw),m(trim),mx(mat,q))),.6))
def clip_y(ps,y,soft=.8):   # cut pieces off above height y
    o=[]
    for p in ps:
        q=P(p.c,p.R,p.rad,(lambda p:lambda q:np.maximum(p.f(q),((q@p.R.T+p.c)[...,1]-y)*soft))(p),p.mat,min(p.k,.7));locks.same(q,p);q.part=p.part;o.append(q)
    return o
def fringe(f,mat,top=.40,L_=((-46,.03,-.08,.21),(-24,.12,.04,.24),(0,.20,-.08,.24),(24,.18,.04,.22),(44,.1,-.12,.18))):   # hair that shows under the edge of a helmet or hat
    import styles as hs
    n=len(f.P);hs.fringe(f,mat,((-44,-49,.02),(-32,-38,.20),(-20,-26,.04),(-8,-13,.26),(5,3,.08),(18,18,.28),(30,34,.06),(42,48,.18)),1.0,58,.135)
    ps=f.P[n:];hs.hide(ps,lambda v,_y=f.H[1]+(top+.03)*ry:v[:,1]>_y)
    for p in ps:p.part=f.cur
def ears(f):
    for k in(-1,1):f.a(E(f.H+V(k*rh*.95,-ry*.16,-.5),(.8,1.4,1.0),m('face')))
def loin(f,tl,tw,mat,z0=.35):   # cloth that hangs from the belt and lies over the leg in front
    wa=f.wa;ty=wa[1]-.3;gy=np.linspace(0,tl,24);gx=np.linspace(-tw-.5,tw+.5,9);legs=[p for p in f.P if p.c[1]<wa[1]+1.5 and p.part in('legs','boots','body')];gz=np.linspace(14,2,241)
    dz=np.array([max([ws*1.0+z0]+[gz[h.argmax()] for h in(np.min([np.nan_to_num(p.d(np.stack([gz*0+x,gz*0+ty-y,gz],-1)),nan=9.) for p in legs],0)<.0 for x in gx) if h.any()]) for y in gy])+.42
    dz=np.maximum.accumulate(dz);dz=np.maximum(dz,np.convolve(np.pad(dz,3,'edge'),np.ones(7)/7,'valid'));zc=(dz[0]+dz[-1])/2;sl=lambda q:np.interp(-q[...,1]+tl/2,gy,dz)-zc
    f.a(F(V(0,ty-tl/2,zc),None,np.hypot(tl/2,tw)+abs(dz[-1]-dz[0])/2+.8,lambda q:np.maximum(np.maximum(np.abs(q[...,0])-tw,np.abs(q[...,1])-tl/2),np.abs(q[...,2]-sl(q))-.3)*.8,lambda q:mat(q,tl,tw),.6))
def edge_cloth(c,t,extra=None):   # cloth with a trimmed edge
    def g(q,tl,tw):
        o=WH((np.abs(q[...,0])>tw-.6)|(q[...,1]<-tl*.5+.8),m(t),m(c));return o if extra is None else extra(q,o)
    return g
def scales(a,b,s=2.1,wrap=None):   # overlapping scales, each with a dark lower edge
    def g(q):
        x=q[...,0] if wrap is None else np.arctan2(q[...,2],q[...,0])*wrap;y=q[...,1];r=np.floor(y/s);u=((x/s+.5*(r%2))%1)-.5;v=y/s-r;return WH((v<.30+1.1*u*u*2)&(v>-.2),m(b),m(a))
    return g
def spots(base,sp,n=26,seed=1,r=.36,R=9.):   # tiny stars at fixed places
    g=np.random.RandomState(seed);pt=g.uniform(-R,R,(n*4,3))
    def f(q):
        d=np.full(q.shape[:-1],9.)
        for p in pt:d=np.minimum(d,np.abs(q-p).max(-1))
        return WH(d<r,m(sp),mx(base,q))
    return f
def helix(f,a,b,r,turns,mat,w=.42,ph=0,thorn=None,n=None):   # vine wound around a limb
    a,b=np.asarray(a,float),np.asarray(b,float);d=nrm(b-a);x=nrm(np.cross(d,V(.3,.2,1)));z=np.cross(x,d);n=n or int(turns*9);q=[a+(b-a)*t+(x*np.cos(ph+t*turns*2*np.pi)+z*np.sin(ph+t*turns*2*np.pi))*r for t in np.linspace(0,1,n+1)]
    f.a([C(q[i],q[i+1],w,w,m(mat)) for i in range(n)])
    if thorn:
        for i in range(2,n,4):
            c=(q[i]+q[i+1])/2;o=c-(a+d*((c-a)@d));f.a(C(c,c+nrm(o)*1.5+d*.3,.38,.06,m(thorn)))
def wreath(f,mats,y=.5,sc=1.24,l=3.0,w=1.3,n=13,a0=-115,a1=115,tilt=28,vein=None,off=(0,.15,-.3)):   # leaves lying around the head
    for i,t in enumerate(np.linspace(a0,a1,n)):
        r_=np.radians(t);c=f.H+V(*off)+V(np.sin(r_)*rh*.9*sc*np.sqrt(max(1-(y/sc)**2,.05)),ry*y,np.cos(r_)*rh*.9*sc*np.sqrt(max(1-(y/sc)**2,.05)));n_=nrm(V(np.sin(r_),.25,np.cos(r_)));s=1 if t>=0 else -1;d=V(np.cos(r_)*s,0,-np.sin(r_)*s)*.62+V(0,.72+(i%2)*.30,0)
        f.a(leaf(c+n_*.3,d+n_*.25,n_,l*(1.12 if i%2 else 1),w,mats[i%len(mats)],vein))
def finish(f,parts=None,**k):
    hd.LAST['H']=np.asarray(f.H,float);P_=[p for p in f.P if parts is None or p.part in parts];return paint(P_,yaw=f.yaw,**k)
