# The same three classes with different looks: skin, hair, eyes, facial hair and outfit color
import sys
from kit import *
import kit,hd,locks
SKIN={'fair':(['#7a4440','#b8786a','#e6a888','#fbd2b4','#fff0dc'],['#9a5c54','#d08c78','#f3bfa2','#fddcc4','#fff3e4'],'#b0565a'),
'light':(MATS['skin'],MATS['face'],MATS['lip'][0]),'tan':(MATS['skinT'],MATS['faceT'],'#8a4034'),
'olive':(['#54342a','#845638','#b98456','#dbb07e','#f2d8aa'],['#744a34','#9e6d4a','#cb9a6c','#e4bd90','#f5ddb6'],'#8c4a3a'),
'brown':(MATS['skinD'],MATS['faceD'],MATS['lipD'][0]),'deep':(['#1f1014','#351d1e','#50302a','#704638','#946450'],['#2a1618','#3f2422','#5a372e','#76503f','#987058'],'#542428')}
HAIR={'blue':MATS['hairM'],'black':MATS['hairB'],'brown':MATS['hairC'],'red':MATS['hairO'],'blond':MATS['hairY'],'silver':MATS['hairG'],'pink':['#3a1230','#742a54','#b84c80','#e88aac','#ffd0dc'],'green':['#0c2420','#174a3a','#2c7a56','#5cae7a','#b4e6b0']}
EYES={'blue':'#34507e','green':'#35604a','purple':'#5f4590','brown':'#5a3420','amber':'#96661c','gray':'#56607a'}
CLOTH={'red':(MATS['red'],MATS['redD']),'green':(MATS['green'],MATS['greenD']),'purple':(MATS['purple'],MATS['purpleD']),
'blue':(['#0c1838','#17305e','#28559a','#4c86c8','#9cc8ec'],['#08102a','#102244','#1c3e70','#33629a','#6a9ccc']),'wine':(MATS['wine'],MATS['wineD']),
'black':(['#0b0b14','#191a28','#2b2d40','#454960','#737990'],['#08080f','#12131e','#202230','#343748','#565b70']),
'teal':(['#06201f','#0d3c3a','#1a6460','#38928a','#84ccbc'],['#041615','#092a29','#124745','#266864','#569c90']),'orange':(['#36140c','#6e2a12','#b04e1c','#e08438','#fcc67c'],['#280e0a','#501d10','#823816','#ae6028','#dc9a56'])}
MATS['fade']=['#000000']*5;MATS['buzzm']=['#000000']*5;MATS['brow']=['#000000']*5;MATS['xhair']=['#000000']*5;MATS['iris']=['#000000']
for n in('brow','xhair','iris','fade','buzzm'):ID[n]=max(ID.values())+1;RAMP[ID[n]]=MATS[n];MATSN[ID[n]]=n
FLAT.add(ID['iris'])
F0={k:getattr(Fig,k) for k in('__init__','face','mop','beard')};NOW={}
def init(s,*a,**k):F0['__init__'](s,*a,**k);NOW['f']=s
Fig.__init__=init
BASE=dict(RAMP);paint([E((0,40,0),3,m('skin'))])   # fixes the pixel grid once
# faces ---------------------------------------------------------------------
# three builds: a man, a woman, and the one in between that the figures always had
JAW={'man':.27,'woman':.50,'neither':.40}
def face_of(f,kind,stub=False):   # same skull and same colors, other brows, eyes, mouth and jaw
    j=JAW[kind];t0=hd.taper;hd.taper=lambda y:1-j*np.clip((-y/ry-.3)/.7,0,1)**1.5;H=f.H;sk=hd.stubble if stub else m('face');of=hd.on_face
    try:
        if kind=='neither':F0['face'](f,'iris','brow',.86,True,1.,sk if stub else None);return
        g=t0 and hd.taper;w=kind=='woman';sh=lambda q,g=g:_with(g,q)
        f.a(F(H,None,ry*1.2,sh,sk,.7),C(H+V(0,-ry*.2,rh*.9),H+V(0,-ry*(.34 if w else .37),rh*(.97 if w else 1.03)),.34 if w else .46,.48 if w else .72,m('face')))
        if w:
            q=[of(-1.45,-ry*.572),of(-.5,-ry*.612),of(.5,-ry*.612),of(1.45,-ry*.572)];f.a(*[C(H+a,H+b,.30,.30,m('lip')) for a,b in zip(q,q[1:])]);f.a(C(H+of(-.45,-ry*.665),H+of(.45,-ry*.665),.33,.33,m('lip')))
        else:
            q=[of(-1.55,-ry*.612),of(-.6,-ry*.632),of(.6,-ry*.632),of(1.55,-ry*.612)];f.a(*[C(H+a,H+b,.26,.26,m('lip')) for a,b in zip(q,q[1:])])
        for k in(-1,1):
            an=np.radians(23);c=H+V(np.sin(an)*k*rh*.86,-ry*.15,np.cos(an)*rh*.88);R=rot(k*23);X=R[:,0];eh=1.2*(1.0 if w else .74);f.a(*hd.eye(c,R,k,eh,m('white'),m('iris'),1.06 if w else .96))
            if w:   # long lashes that lift at the outer corner, thin high brows
                f.a(C(c+X*k*1.75+V(0,eh*1.10,-.15),c+X*k*1.0+V(0,eh*.92,.14),.17,.38,m('lash')),C(c+X*k*1.0+V(0,eh*.92,.14),c+X*k*.1+V(0,eh*1.14,.32),.38,.42,m('lash')),C(c+X*k*.1+V(0,eh*1.14,.32),c-X*k*.8+V(0,eh*.92,.3),.42,.28,m('lash')))
                f.a(C(c+X*k*1.45+V(0,eh+1.55,-.2),c+X*k*.5+V(0,eh+2.2,.05),.13,.22,m('brow')),C(c+X*k*.5+V(0,eh+2.2,.05),c-X*k*.85+V(0,eh+1.75,.25),.22,.2,m('brow')))
            else:   # heavy straight brows, low over the eye
                f.a(C(c+X*k*1.02+V(0,eh*.92,.12),c-X*k*.78+V(0,eh*1.0,.3),.24,.28,m('lash')))
                f.a(C(c+X*k*1.6+V(0,eh+1.35,-.2),c+X*k*.4+V(0,eh+1.72,.15),.32,.46,m('brow')),C(c+X*k*.4+V(0,eh+1.72,.15),c-X*k*1.10+V(0,eh+1.55,.35),.46,.46,m('brow')))
    finally:hd.taper=t0
def _with(g,q):
    t=hd.taper;hd.taper=g
    try:return hd.skull(q)
    finally:hd.taper=t
# hair styles ---------------------------------------------------------------
def messy(f,mt):F0['mop'](f,mt)
def bald(f,mt):pass
def crop(f,sc,cz,cy,mat,low=-.42,off=(0,0,0)):   # short hair: a clean line from the temple over the ear to the back of the neck
    r=np.array([rh*.9,ry,rh*.9])*sc;e=E((0,0,0),r,0)
    def fn(q):
        x,y,z=q[...,0],q[...,1],q[...,2];side=np.maximum(cz-z,y-cy);lim=ry*np.interp(z/rh,[-.95,-.62,-.30,.0,.3],[low,low*.85,.10,.14,.16]);return np.maximum(np.maximum(e.f(q),-side),(lim-y)*.7)
    f.a(F(f.H+V(*off),None,max(r)+.6,fn,m(mat),.6))
def onhead(th,y,k=1.08):   # a point on the hair, th degrees around from the front, y up the head
    t=np.radians(th);r=.9*rh*k*np.sqrt(max(1-(y/k)**2,.02));return V(np.sin(t)*r,y*ry,np.cos(t)*r)
def comb(f,mt,L_,k=1.09):   # thin locks that lie on the head: (start angle, start height, end angle, end height, width)
    for t0,y0,t1,y1,w in L_:
        n=7;p=[f.H+onhead(t0+(t1-t0)*u**1.2,y0+(y1-y0)*u,k) for u in np.linspace(0,1,n+1)];wd=[rh*w*min(1,.55+1.4*u)*(1-u**3.2)+.16 for u in np.linspace(0,1,n+1)]
        for i in range(n):f.a(C(p[i],p[i+1],wd[i],wd[i+1],m(mt)))
FR=[(-70,.86,-62,.34,.15),(-50,.90,-50,.26,.15),(-34,.92,-36,.38,.15),(-20,.93,-21,.30,.15),(-4,.94,-6,.40,.15),(12,.94,10,.31,.15),(28,.92,26,.39,.15),(44,.90,43,.28,.15),(60,.88,58,.36,.15)]
def fringe(f,mt,dy=0):comb(f,mt,[(a,b,c,d+dy,w) for a,b,c,d,w in FR])
def buzz(f,mt):crop(f,1.04,rh*.16,ry*.46,'buzzm')
def top_(f,mt,k=1.10,y0=.40,cz=.5):   # hair only on top of the head
    e=E((0,0,0),np.array([rh*.9,ry,rh*.9])*k,0);f.a(F(f.H,None,ry*k+.6,lambda q:np.maximum(e.f(q),(ry*(y0+.10*np.clip(q[...,2]/rh,0,1))-q[...,1])*.7),m(mt),.6))
def short(f,mt):   # short and textured on top, faded on the sides
    crop(f,1.035,rh*.14,ry*.46,'fade',-.46);top_(f,mt,1.09,.42)
    for th,ph,ln,w,b in((-62,34,.34,.21,(-.02,.02,.10)),(-40,36,.38,.22,(-.10,-.04,.10)),(-20,38,.40,.22,(-.10,-.05,.10)),(0,39,.42,.22,(-.08,-.03,.10)),(20,38,.40,.22,(.08,-.05,.10)),(41,36,.38,.22,(.10,-.04,.08)),(64,34,.34,.21,(.05,.0,.06)),
      (-90,34,.32,.21,(0,.04,.08)),(-118,34,.32,.22,(0,.04,.04)),(-148,34,.32,.22,(0,.03,.0)),(180,34,.32,.22,(0,.03,.0)),(148,34,.32,.22,(0,.03,.0)),(118,34,.32,.22,(0,.04,.04)),(90,34,.32,.21,(0,.04,.08)),
      (-50,56,.36,.24,(-.05,.0,.10)),(-15,58,.38,.24,(-.06,.0,.12)),(22,57,.38,.24,(.06,.0,.12)),(58,56,.36,.24,(.05,.0,.10)),(-100,56,.34,.24,(0,.02,.04)),(-150,56,.34,.24,(0,.02,.0)),(150,56,.34,.24,(0,.02,.0)),(100,56,.34,.24,(0,.02,.04)),(-30,78,.34,.24,(-.05,.0,.08)),(60,78,.34,.24,(.05,.0,.06)),(180,78,.34,.24,(0,.0,-.04))):f.spike(th,ph,ln,w,b,mt,.90)
def braid2(f,mt,pts,r,n,tie='gold',end=2.6):   # braid through points given in head sizes, thick at the start
    q=bez([f.H+V(*p)*V(rh,ry,rh) for p in pts],n)
    for i in range(n+1):
        c=q[min(i,n)];s_=r*(1-.38*i/n);t=nrm(q[min(i+1,n)]-q[max(i-1,0)]);x=nrm(np.cross(t,V(0,0,1)) if abs(t[2])<.9 else V(1,0,0));f.a(E(c+x*(-1)**i*s_*.32,(s_,s_*.95,s_),m(mt)))
    d=nrm(q[-1]-q[-2]);f.a(K(q[-1]+d*r*.2,q[-1]+d*r*1.0,r*.86,r*.84,m(tie)),C(q[-1]+d*r*.9,q[-1]+d*(r*.9+end),r*.62,.15,m(mt)))
def viking(f,mt):   # shaved sides, long top pulled back into a braid over the shoulder
    crop(f,1.03,rh*.12,ry*.46,'fade',-.46)
    for x,w in((-.44,.18),(-.30,.22),(-.15,.24),(.0,.25),(.15,.24),(.30,.22),(.44,.18)):   # combed straight back over the top
        strand(f,mt,(x,.62-.5*x*x,.72),(x*1.15,1.44-1.0*x*x,.1),(x*.45,.42,-1.02),w,rh*w*.8)
    b=f.H+V(0,.38,-1.06)*V(rh,ry,rh);f.a(E(b,(2.0,1.9,1.6),m(mt)),torus(b+V(-.3,-.6,-1.1),1.35,.6,'gold',(0,-.6,-1)))
    braid2(f,mt,((-.10,.26,-1.22),(-.62,.0,-1.55),(-1.12,-.45,-1.30),(-1.30,-1.02,-.90)),1.8,8,'gold',2.2)
def swept(f,mt):   # combed over to one side
    crop(f,1.10,rh*.20,ry*.42,mt,-.55)
    for x0,x1,y1,w in((-.62,.10,.62,.26),(-.60,.46,.50,.28),(-.56,.74,.40,.27),(-.30,.92,.52,.25),(.0,.98,.66,.22)):strand(f,mt,(x0,.72 if x0<-.4 else .9,.42),((x0+x1)/2,1.22,.86),(x1,y1,.74 if x1<.7 else .52),w,.35)
def bangs(f,mt,L_,y0=.62,z0=.7):   # pointed locks that lie on the forehead
    comb(f,mt,[(th+dx*10,.88,th+dx*55,y1,w*.78) for th,dx,y1,w in L_]+[(th+11,.90,th+11+dx*45,y1+.13,w*.62) for th,dx,y1,w in L_],1.12)
def mohawk(f,mt):
    crop(f,1.03,rh*.16,ry*.46,'stub',-.5)
    for th,ph,ln in((0,46,.52),(0,60,.74),(0,76,.88),(180,86,.92),(180,68,.86),(180,50,.76),(180,32,.66),(180,14,.54),(180,-4,.42)):f.spike(th,ph,ln,.30,(0,.06,-.10),mt,.86)
def afro(f,mt):
    ps=[]
    for ph,n in((88,1),(62,6),(36,10),(10,11),(-16,11),(-38,9)):
        for i in range(n):
            t=2*np.pi*(i+.5*(ph%4==2))/n;q=np.radians(ph);d=V(np.sin(t)*np.cos(q),np.sin(q),np.cos(t)*np.cos(q));an=abs(np.degrees(np.arctan2(d[0],d[2])))
            if ph<30 and an<74 or ph<45 and ph>30 and an<20 and 0:continue
            f.a(E(f.H+d*V(rh,ry,rh)*1.10+V(0,ry*.12,-.4),(rh*.36,rh*.36,rh*.36),m(mt)))
    f.cap(1.16,-rh*.05,ry*.42,mt,(0,ry*.06,-.3))
def tail(f,mt):
    f.cap(1.08,rh*.2,ry*.36,mt);bangs(f,mt,((-46,-.10,.0,.22),(-22,.08,.16,.26),(4,.20,.18,.26),(30,.24,.06,.24)),.62,.72)
    b=f.H+V(0,.62,-1.02)*V(rh,ry,rh);f.a(torus(b,1.5,.65,'gold',(0,.35,-1)))
    for x,w in((-.12,.24),(.10,.26)):strand(f,mt,(x*.4,.62,-1.0),(x-.35,1.05,-2.1),(x-.75,-.75,-2.3),w)
def bob(f,mt):
    f.cap(1.08,rh*.3,ry*.34,mt);hsheet(f,mt,-.80,60);bangs(f,mt,((-48,-.04,-.02,.25),(-24,.02,.12,.27),(0,.06,.14,.27),(24,.08,.12,.27),(46,.06,-.02,.24)),.58,.72)
def long_(f,mt):
    f.cap(1.08,rh*.34,ry*.36,mt);hsheet(f,mt)
    for k in(-1,1):strand(f,mt,(.74*k,.05,-.6),(.98*k,-.7,-.98),(.70*k,-1.75,-1.5),.26);strand(f,mt,(.48*k,.05,-.76),(.62*k,-.8,-1.16),(.45*k,-2.2,-1.8),.28)
    for x in(-.28,.02,.3):strand(f,mt,(x,.0,-.82),(x*1.1,-.8,-1.2),(x*1.2,-2.35,-1.9),.28)
    bangs(f,mt,((-50,-.08,-.10,.24),(-26,-.14,.10,.27),(-2,.2,.08,.27),(24,.26,.08,.25),(46,.12,-.10,.22)),.6,.72)
def braids(f,mt):
    f.cap(1.08,rh*.3,ry*.34,mt);bangs(f,mt,((-48,-.10,-.02,.24),(-24,-.12,.14,.27),(2,.14,.14,.27),(26,.22,.10,.25),(46,.1,-.04,.22)),.6,.72)
    for k in(-1,1):braid(f,mt,((.86*k,.05,-.1),(1.12*k,-.6,.25),(.72*k,-1.1,.9),(.62*k,-1.75,1.02)),1.55,8)
def bun(f,mt):
    updo(f,mt,(0,.86,-.72),.46);bangs(f,mt,((-46,-.12,.02,.22),(-20,-.2,.2,.24),(8,.24,.2,.24),(34,.26,.04,.22)),.62,.72)
def lowtail(f,mt):   # ponytail tied at the neck, for hats
    f.cap(1.08,rh*.2,ry*.36,mt);bangs(f,mt,((-46,-.10,.0,.22),(-22,.08,.16,.26),(4,.20,.18,.26),(30,.24,.06,.24)),.62,.72);b=f.H+V(0,-.45,-.98)*V(rh,ry,rh);f.a(torus(b,1.5,.65,'gold',(0,-.5,-1)))
    for x,w in((-.12,.24),(.10,.26)):strand(f,mt,(x*.4,-.42,-.92),(x-.30,-.75,-1.7),(x-.45,-1.75,-1.75),w)
STYLE=dict(viking=viking,lowtail=lowtail,messy=messy,bald=bald,buzz=buzz,short=short,swept=swept,mohawk=mohawk,afro=afro,tail=tail,bob=bob,long=long_,braids=braids,bun=bun)
# facial hair ---------------------------------------------------------------
def tufts(f,mt,L_):
    H=f.H
    for p,q,w,bow in L_:
        p,q=(np.array(v_,float)*V(taper(v_[1]),1,1-(1-taper(v_[1]))*.35) for v_ in(p,q));md=(p+q)/2+nrm(V(p[0],0,p[2]))*bow;n=5;U=np.linspace(0,1,n+1);bz=[H+(1-u)**2*p+2*u*(1-u)*md+u*u*q for u in U];wd=[w*min(1,(.55+1.6*u))*(1-u**2.2)+.12 for u in U]
        f.a(locks.tube(bz,wd,m(mt),H,.85))
def tache(f):tufts(f,'tacheM',[((k*.25,-ry*.45,rh*.96),(k*3.5,-ry*.60,rh*.82),.72,.4) for k in(-1,1)])
def goatee(f):tache(f);tufts(f,'beardM',[((k*1.0,-ry*.80,rh*.84),(k*.6,-ry*1.12,rh*.86),1.0,.4) for k in(-1,1)]+[((0,-ry*.80,rh*.86),(.05,-ry*1.26,rh*.86),1.05,.4)])
def fullb(f):F0['beard'](f,'beardM')
def longb(f):   # hangs straight down from the chin here, the game lays it on the chest
    F0['beard'](f,'beardM')
    for lay,(n,w,z,t0) in enumerate(((7,.17,.70,-.3),(8,.15,.80,0.))):
        for i in range(n):
            x=(i-(n-1)/2)/((n-1)/2)*(.52-.06*lay);y=-2.06+1.30*x*x+.10*(i%2)-.02*i;locks.lock(f,'beardM',[(x*1.02,-.66-.10*(abs(x)<.3)+.30*x*x,z-.28*x*x),(x*1.14,-1.04,z+.20-.34*x*x),(x*1.02,(y-1.04)/2,z+.18-.30*x*x),(x*.66,y+.10,z+.14-.10*x*x)],w,.75,n=13,wob=.03,tone=t0+.12*((i*7)%3-1))
def viking_b(f):   # full beard gathered into one thick braid with gold rings
    F0['beard'](f,'beardM')
    for x,y,w in((-.34,-1.22,.22),(.34,-1.22,.22),(-.16,-1.30,.24),(.16,-1.30,.24)):strand(f,'beardM',(x,-.72,.74),(x*1.1,-1.0,.98),(x*.35,y,.98),w)
    f.a(K(f.H+V(-.01*rh,-1.20*ry,.97*rh),f.H+V(-.01*rh,-1.34*ry,.97*rh),2.05,2.0,m('gold')))
    locks.plait(f,'beardM',((-.01,-1.40,.96),(.03,-1.64,.95),(-.03,-1.90,.94),(.0,-2.20,.94)),1.66,6,'gold',2.05)
BEARD=dict(viking=viking_b,none=None,stubble='stub',tache=tache,goatee=goatee,full=fullb,long=longb)
def under_hat(f,ps):   # keep hair below the brim of the mage's hat
    Rm=rot(0,-10,4);hb=f.H+V(0,ry*.52,-.2);o=[]
    def cut(w):q=(w-hb)@Rm;r=np.hypot(q[...,0],q[...,2]);b=.22*np.cos(2*np.arctan2(q[...,2],q[...,0]))*(r/(rh*1.78))**2*4;return q[...,1]+.009*r*r-b+.1
    for p in ps:o.append(locks.same(P(p.c,p.R,p.rad,(lambda p:lambda q:np.maximum(p.f(q),cut(q@p.R.T+p.c)*.8))(p),p.mat,min(p.k,.7)),p))
    return o
# build ---------------------------------------------------------------------
def cowl(f):   # the hood lying on the shoulders behind the neck
    t=f.top;f.a(K(t+V(0,2.0,-.3),t+V(0,-1.6,-.2),lb*1.75,sw*.92,m('green'),7,.35,.9,.5,.8))
    f.a(blob([E(t+V(0,1.6,-ch*.95),(5.6,2.5,2.6),0),E(t+V(-3.6,1.5,-ch*.45),(2.6,1.9,2.6),0),E(t+V(3.6,1.5,-ch*.45),(2.6,1.9,2.6),0),E(t+V(-.4,-1.6,-ch*1.35),(3.4,3.0,1.9),0),E(t+V(-.6,-4.2,-ch*1.45),(1.3,1.9,1.1),0)],2.2,'green'))
    f.a(E(t+V(0,3.0,-ch*.78),(4.3,1.5,1.7),m('greenD')))
    f.a(E(t+V(-2.7,.2,ch*.75),(.95,.95,.55),m('steel')),E(t+V(-2.7,.2,ch*.86),(.45,.45,.4),m('gem')))
MAGIC_HAIR=[]
def own_hair():   # the mage's own long hair, kept as pieces that any head can wear
    if not MAGIC_HAIR:
        keep=dict(NOW);fc=Fig.face;Fig.face=lambda s,*a,**k:NOW.__setitem__('n',len(s.P));P_=hd.magic();MAGIC_HAIR.append((NOW['f'].H,[p for p in P_[NOW['n']:] if not callable(p.mat) and p.mat==m('hairG')]));Fig.face=fc;NOW.update(keep)
    return MAGIC_HAIR[0]
def long2(f,mt):
    H0,ps=own_hair()
    for p in ps:f.a(locks.same(P(p.c-H0+f.H,p.R,p.rad,p.f,m(mt),p.k),p))
STYLE['long']=long2
def build(cls,style='messy',beard='none',mask=True,head=True):   # pieces of one figure; head=False takes off the hat or hood
    b=BEARD[beard];Fig.beard=lambda s,mt,t=.34:None;Fig.mop=lambda s,mt:None
    def fc(s,iris,br,narrow=1.,mouth=True,pup=1.,skin=None):F0['face'](s,'iris','brow',narrow,mouth or not mask,pup,hd.stubble if b=='stub' else None);NOW['n']=len(s.P)
    Fig.face=fc;P_=hd.melee(38,True) if cls=='melee' else getattr(hd,cls)();f=NOW['f'];n=NOW['n'];tail_=P_[n:]
    if cls=='magic':P_[n:]=[p for p in tail_ if callable(p.mat) or p.mat!=m('hairG')] if head else []
    if cls=='ranged':
        mk=[p for p in tail_[:2]] if mask else [C(f.top+V(0,-1,0),f.H,lb*.95,lb*.9,m('skin'))]
        P_[:]=[p for p in P_[:n] if mask or callable(p.mat) or p.mat!=m('mask')]+mk+(tail_[2:] if head else [])
        if head and style=='bald':P_[:]=[p for p in P_ if callable(p.mat) or p.mat!=m('hairR')]
        if not head:
            for k in(-1,1):f.a(E(f.H+V(k*rh*.95,-ry*.16,-.5),(.8,1.4,1.0),m('face')))
            cowl(f)
    if cls=='magic' and not head:
        for k in(-1,1):f.a(E(f.H+V(k*rh*.95,-ry*.16,-.5),(.8,1.4,1.0),m('face')))
    if callable(b) and not(cls=='ranged' and mask):b(f)
    n0=len(f.P)
    if cls=='ranged' and head:
        if style in STYLE_R:STYLE_R[style](f,'xhair')
    else:
        STYLE['lowtail' if cls=='magic' and style=='tail' else style](f,'xhair')
        if cls=='magic' and head:f.P[n0:]=under_hat(f,f.P[n0:])
    return f
def paint_idx(om,oz,ov,oi,clamp=CL,inner=.9,thr=(.30,.42,.54,.68,.85,.985)):   # same drawing rules as paint2, but keeps (material, tone) so colors can be swapped later; tone 7 = inner line, 8 = outline
    soft={m(n) for n in FACES+FT};H,W=om.shape;K_=np.zeros((H,W),int);T_=np.zeros((H,W),int);op=om>0;band=np.digitize(ov,thr)
    for k,(lo,hi) in clamp.items():band=np.where(om==k,np.clip(band,lo,hi),band)
    b2=band.copy()
    for y in range(1,H-1):
        for x in range(1,W-1):
            if op[y,x]:
                nb=[band[a,b] for a,b in((y-1,x),(y+1,x),(y,x-1),(y,x+1)) if om[a,b]==om[y,x]]
                if len(nb)>=3 and all(q!=band[y,x] for q in nb):b2[y,x]=int(np.median(nb))
    band=b2;fleck={m('stub'),m('fade'),m('buzzm')}
    for y,x in zip(*np.where(op)):
        k=om[y,x];fl=k in FLAT;t=0 if fl else band[y,x]
        if k in fleck and (x+2*y)%4==0:t=max(t-1,1)
        if not fl:
            for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
                a,b=y+dy,x+dx
                if 0<=a<H and 0<=b<W and op[a,b] and om[a,b] not in FLAT and oi[a,b]!=oi[y,x]:
                    dz=oz[a,b]-oz[y,x]
                    if k in soft and om[a,b]==k and (dy,dx) not in((0,-1),(-1,0)):continue
                    if dz>inner:t=(2 if om[a,b]==k else 1) if k in soft else 7;break
                    if dz>.22 and om[a,b]!=k:t=max(band[y,x]-2,0)
        K_[y,x]=k;T_[y,x]=t
    for y in range(H):
        for x in range(W):
            if op[y,x]:continue
            for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
                a,b=y+dy,x+dx
                if 0<=a<H and 0<=b<W and op[a,b] and om[a,b] not in NOL:K_[y,x]=om[a,b];T_[y,x]=8;break
    return K_.astype(np.uint8 if K_.max()<256 else np.uint16),T_.astype(np.uint8)
OLN=hx('#17111f')
def tones(r):   # the nine colors a ramp gives
    u=up7(r) if len(r)>1 else np.repeat([hx(r[0])],7,0);r0=hx(r[0]);return np.clip(np.vstack([u,[r0*.7+OLN*.3],[r0*.3+OLN*.7]]),0,255).astype(np.uint8)
def index(cls,ss=3,**k):
    f=build(cls,**k);W,H,s=240,212,2.72;hd.LAST['H']=np.asarray(f.H,float)
    u,v=hd.head_px(38,s);dx,dy=((q-x%1+.5)%1-.5 for q,x in zip(kit.FR_,(u,v)))
    return paint_idx(*render2(f.P,yaw=38,W=W,H=H,oy=-H/2+17+dy,ox=(0 if cls=='ranged' else 4)+dx,scale=s,metal=METAL,ss=ss))
def colors(cls,skin,hair,eyes,cloth):   # every material's nine tones for one choice of colors
    set_colors(cls,skin,hair,eyes,cloth);return {k:tones(r) for k,r in RAMP.items()}
def color(ix,pal):
    K_,T_=ix;im=np.zeros(K_.shape+(4,),np.uint8)
    for k in np.unique(K_):
        if k:w=K_==k;im[w,:3]=pal[k][T_[w]];im[w,3]=255
    return Image.fromarray(im)
def set_colors(cls,skin,hair,eyes,cloth):
    RAMP.clear();RAMP.update(BASE);sk,fc,lp=SKIN[skin];hr=HAIR[hair];S=lambda n,r:RAMP.__setitem__(ID[n],r);mix=lambda a,rs:['#%02x%02x%02x'%tuple(int(p*a+q*(1-a)) for p,q in zip(hx(x),hx(y))) for x,y in zip(fc,rs)]
    S('skin',sk);S('face',fc);S('lip',[lp]);S('stub',mix(.70,[hr[1]]*5));S('fade',mix(.42,hr));S('buzzm',mix(.22,hr))
    for n in('hairM','hairR','hairG','beardM','xhair','brow'):S(n,hr)
    S('tacheM',[hr[1],hr[1],hr[2],hr[3],hr[4]]);dk=skin in('brown','deep');S('iris',['#26110f' if dk and eyes=='brown' else EYES[eyes]])
    if dk:S('lash',['#2a1618']);S('white',['#efe0d6'])
    c,cd={'melee':('red','redD'),'ranged':('green','greenD'),'magic':('purple','purpleD')}[cls];S(c,CLOTH[cloth][0]);S(cd,CLOTH[cloth][1])
def look(cls,skin='light',hair='blue',style='messy',eyes='blue',beard='none',cloth='red',mask=True,head=True):
    return color(index(cls,style=style,beard=beard,mask=mask,head=head,ss=NOW.get('ss',3)),colors(cls,skin,hair,eyes,cloth))
STYLE_R=dict(long=lambda f,mt:[strand(f,mt,*p) for k in(-1,1) for p in(((.62*k,.05,.62),(.86*k,-.70,.86),(.44*k,-1.52,1.16),.13),((.54*k,.0,.74),(.70*k,-.60,.96),(.30*k,-1.24,1.14),.10),((.70*k,-.05,.52),(.98*k,-.80,.74),(.66*k,-1.40,1.10),.10))],braids=lambda f,mt:[braid(f,mt,((.60*k,-.45,.62),(.80*k,-.9,.95),(.60*k,-1.35,1.2),(.5*k,-1.95,1.2)),1.4,7) for k in(-1,1)])
