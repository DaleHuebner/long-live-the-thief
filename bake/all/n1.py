from kit import *
import styles as hs
def _kerchief(f):
    H=f.H;C0=V(0,.35,-.35);S=1.17
    f.cap(S,rh*.18,ry*.62,'leaf',(0,.35,-.35))
    A_=[];cz,cy=rh*.18-.2,ry*.62;ax,ay,az=rh*.9*1.13,ry*1.13,rh*.9*1.13   # the folded edge: straight over the forehead, then down behind the ears
    xs=ax*np.sqrt(max(1-(cy/ay)**2-(cz/az)**2,.01))
    for u in np.linspace(-1,1,33):
        rx=ax*np.sqrt(1-(cy/ay)**2);rz=az*np.sqrt(1-(cy/ay)**2);t0=np.arctan2(xs/rx,cz/rz);t=u*t0;A_.append(V(np.sin(t)*rx,cy,np.cos(t)*rz))
    dn=[V(ax*np.sqrt(max(1-(y/ay)**2-(cz/az)**2,.01)),y,cz) for y in np.linspace(cy,-ry*.72,14)[1:]]
    L_=[q*V(-1,1,1) for q in dn[::-1]]+A_+dn;L_=[H+C0+q for q in L_];n=len(L_)
    for i in range(n-1):f.a(C(L_[i],L_[i+1],.85*min(1,.35+i*.12,.35+(n-1-i)*.12),.85*min(1,.35+(i+1)*.12,.35+(n-2-i)*.12),m('leafD')))
    for th,ph in((-52,58),(-14,66),(24,62),(60,54),(-95,40),(98,36),(5,88),(-140,48),(140,46),(180,60)):   # small flowers, sewn on
        a,b=np.radians(th),np.radians(ph);o=V(np.sin(a)*np.cos(b),np.sin(b),np.cos(a)*np.cos(b));p=H+C0+o*V(rh*S,ry*S,rh*S)*1.0;f.a(plate(p,frame(nrm(np.cross(o,V(.3,.1,-1))),o),star_poly(5,1.15,.62),.35,'linen'),E(p+o*.3,(.42,.42,.42),m('must')))
def remy():   # Starbrook's healer: kerchief, big braid, herb apron, always carrying a lamp
    f=Fig(38,crouch=.5,lean=.3,step=1.6);a=f.a;top,wa,H=f.top,f.wa,f.H;shoes(f,'hideD','strap')
    LR=np.linalg.norm(wa+V(0,1,0)-V(0,2.2,0))
    def sk(q):
        an=ang(q);y=q[...,1]+LR/2;ap=.80+.0*y;return WH((an<ap)&(y>3.0),WH((an>ap-.13)|(y<4.0),m('leaf'),m('linen')),WH(y<1.3,m('must'),m('teal')))
    skirt(f,sk,2.2,8.4,9,.6)
    torso(f,'teal');bib=lambda q:m('linen');a(K(top+V(0,-T*.28,.55),wa+V(0,.6,.55),ch*.62,ws*.78,m('linen'),0,0,.98))
    for k in(-1,1):a(C(top+V(k*2.6,.5,1.6),top+V(k*2.5,-T*.3,ch*.78),.62,.6,m('linen')))
    lf=top+V(.1,-T*.47,ch*.93);a(plate(lf+V(0,-1.5,0),frame((.18,1,0),(0,0,1)),leaf_poly(3.6,1.25),.35,'leaf'))
    belt(f,'must',None);neck(f,'skinT');a(K(top+V(0,1.0,.2),top+V(0,-1.5,.35),lb*1.35,sw*.66,m('linen'),0,0,.86,0,.8))
    pt=sash(f,(ch*.72,-.8,ch*.3),(-ws*.98,.6,ws*.5),.55,'strap',2.1)
    b=wa+V(-ws*1.32,-2.6,ws*.72);R=rot(-42);a(B(b,(2.5,2.3,1.35),.7,m('hide'),R),B(b+V(0,1.0,0)+R@V(0,0,.35),(2.6,1.2,1.3),.5,m('hideD'),R),E(b+R@V(0,.2,1.75),(.5,.5,.4),m('gold')))
    for x,c in((-1.5,'gem'),(.1,'crystal'),(1.6,'sap')):a(*bottle(b+V(0,2.9,0)+R@V(x,0,-.3),c,.72))
    h,u,_=arm_(f,-1,(-.72,-.10,.42),'teal','skinT',cuff='linen',short=True);f.hand(h,V(0,1,0),f.cam((.1,0,1)),'skinT',1.35);a(*lantern(h-V(0,.8,0),.92))
    h,u,_=arm_(f,1,(.30,-.46,.74),'teal','skinT',cuff='linen',short=True);d=nrm(f.cam((.12,1,.12)));f.hand(h,d,f.cam((-.1,0,1)),'skinT',1.3)
    for x,z,l in((-.62,.1,6.4),(.62,.25,6.9),(0,-.1,8.6)):
        e=h+d*l+f.cam((x*5,0,z));a(C(h-d*2.4+f.cam((-x*2,0,0)),e,.32,.28,m('leafD')))
        for t in(.50,.70):
            for s in(-1,1):p=h+(e-h)*t;a(leaf(p,f.cam((s,.55,.25)),f.cam((0,0,1)),1.9,.62,'leaf',None,.02,.35))
        fl=frame(f.cam((x*.4,1,.2)),f.cam((x*.3,.25,1)));a(plate(e,fl,star_poly(5,1.95,1.05),.4,'bloom'),E(e+fl@V(0,0,.5),(.62,.62,.45),m('star')))
    face(f,'irisR','hairC','faceT',smile=.5)
    n0=len(f.P);hs.cap(f,'hairC',1.05,.10,.40,low=-.60);hs.fringe(f,'hairC',bulge=1.06,seed=3)
    for th,e in((-74,-.62),(-88,-.60),(72,-.66),(86,-.62)):hs.lock(f,'hairC',[hs.at(th,56,1.03),hs.at(th,24,1.12),hs.at(th,-6,1.14),hs.out(th)*1.06+V(0,e,0)],.155,.75,wob=.03)
    hs.hide(f.P[n0:],lambda v:((v-H)[:,1]>ry*.80)|((v-H)[:,2]<-rh*.05)&((v-H)[:,1]>-ry*.45))   # the kerchief lies over it
    # kerchief tied at the back, and a braid over the near shoulder
    _kerchief(f);kn=H+V(0,-ry*.12,-rh*1.24);a(E(kn,(1.5,1.3,1.1),m('leaf')))
    for s in(-1,1):a(plate(kn+V(s*.6,0,-.3),frame((s*.85,-1,-.25),(0,.1,-1)),leaf_poly(5.0,1.5),.35,'leaf'))
    braid(f,'hairC',[(-.86,-.42,-.10),(-.98,-.80,.52),(-.72,-1.22,1.06),(-.55,-1.72,1.20)],1.55,8,'must')
    return f.P,dict()
def corvin():   # a Collector with very good manners: long coat, white gloves, a cup of tea
    f=Fig(38,crouch=-.6,lean=.0,step=1.7,stance=3.0);stand(f);a=f.a;top,wa,H=f.top,f.wa,f.H
    legs(f,'dark','hairB','hairB',.6,wide=.92);coat(f,'wine','gold',5.0,6.9,1.1,1.12,grow=1.5,amp=.35)
    torso(f,'wine');a(K(top+V(0,-.2,.9),wa+V(0,1.4,1.05),ch*.42,ws*.42,m('page'),0,0,1.25));neck(f,'skin')
    for k in(-1,1):a(C(top+V(k*2.6,.4,ch*.42),top+V(k*2.5,-T*.36,ch*.80),1.0,.85,m('wineD')),C(top+V(k*2.5,-T*.36,ch*.80),wa+V(k*1.9,1.2,ws*.88),.85,.55,m('wineD')))
    for y in(-.52,-.66,-.8):a(E(top+V(.05,T*y,ch*.90-(abs(y)-.5)*1.4),(.42,.42,.35),m('gold')))
    belt(f,'strap','gold')
    # cravat, high collar and the sun badge of the Crown
    a(E(top+V(0,-.5,ch*.72),(1.35,1.05,.9),m('page')),blob([E(top+V(0,-2.1,ch*.86),(1.15,1.7,.55),0),E(top+V(0,-3.0,ch*.88),(1.5,1.0,.5),0)],.6,'page'),E(top+V(0,-.7,ch*.88),(.5,.5,.4),m('gem')))
    a(F(top+V(0,1.6,-.2),None,6.5,lambda q:np.maximum.reduce([np.abs(np.hypot(q[...,0],q[...,2]*1.08)-(3.6+.16*q[...,1]))-.42,np.abs(q[...,1])-2.0,(q[...,2]-1.9)*.8]),lambda q:WH(q[...,1]>1.25,m('gold'),m('wine')),.6))
    for k in(-1,1):a(E(V(k*sw*.98,f.shY-.35,.1),(2.9,1.25,2.7),m('gold')),*[C(V(k*(sw*.98+1.7*np.sin(t)),f.shY-1.3,.1+1.9*np.cos(t)),V(k*(sw*.98+1.95*np.sin(t)),f.shY-2.7,.1+2.1*np.cos(t)),.34,.3,m('gold')) for t in np.linspace(-.5,2.4,7)])
    bd=top+V(-3.3,-T*.27,ch*.80);a(plate(bd,frame((0,1,0),(-.35,0,1)),star_poly(8,1.75,1.05),.35,'sun'),E(bd+V(-.12,0,.45),(.62,.62,.4),m('gem')))
    # tea: cup in the near hand, saucer in the far one
    h,u,_=arm_(f,-1,(.16,-.20,.74),'wine','skin',cuff='wineD');c=h+f.cam((3.5,.9,.9));f.hand(h,f.cam((.1,1,.05)),f.cam((.6,.0,1)),'dark',1.3)
    a(K(c+V(0,1.15,0),c+V(0,-1.0,0),1.95,1.05,lambda q:WH(np.abs(q[...,1]-.45)<.28,m('sun'),m('page'))),E(c+V(0,1.12,0),(1.6,.18,1.6),m('hide')),torus(c+f.cam((-2.15,.1,0)),1.0,.30,'page',f.cam((0,0,1))))
    h,u,_=arm_(f,1,(.24,-.52,.66),'wine','skin',cuff='wineD');f.hand(h,f.cam((-1,.1,.2)),f.cam((0,1,.1)),'dark',1.3);s=h+f.cam((-1.6,1.5,.7))   # the saucer lies on the open hand
    a(K(s+V(0,.5,0),s-V(0,.9,0),3.0,1.5,m('page')),E(s+V(0,.55,0),(2.3,.3,2.3),m('page')),torus(s+V(0,.45,0),2.95,.28,'sun',V(0,1,0)))
    face(f,'irisK','hairB',smile=.25,nose=1.1,nar=.64,brows=(.25,.1))
    for k in(-1,1):   # thin, neat moustache
        p=[H+on_face(k*x,-ry*y)+V(0,0,.25) for x,y in((.25,.47),(1.3,.50),(2.5,.50),(3.0,.43))];a(*[C(p[i],p[i+1],(.42,.40,.30)[i],(.40,.30,.12)[i],m('hairB')) for i in range(3)])
    hs.slick(f,'hairB')   # combed back, parted on one side
    return f.P,dict()
def maren():   # Queen of the Sunhold: white and gold, a crown of sun rays, a tired and stubborn face
    f=Fig(38,crouch=0,lean=0,step=1.0);a=f.a;top,wa,H=f.top,f.wa,f.H;shoes(f,'sun')
    LR=np.linalg.norm(wa+V(0,1,0)-V(0,1.2,0))
    def sk(q):
        x,z,y=q[...,0],q[...,2],q[...,1]+LR/2;an=ang(q);w=.30+.0*y;pn=an<.36;e=(an>.29)&pn;s=np.minimum.reduce([(np.abs(an)*np.hypot(x,z)/1.3)**.75+(np.abs(y-t)/1.7)**.75 for t in(5.2,10.2,15.0)])<1
        return WH(y<1.4,m('sun'),WH(pn,WH(e|s,m('sun'),m('wine')),WH((y>2.2)&(y<2.9),m('sun'),m('marble'))))
    ct=top+V(0,.2,-ch*.5);a(cape(ct,V(-1.0,1.8,-14.5),sw*.8,11.0,'wine','sun',(0,.15,-1),0,7,3,.9,tw=1.3,curl=2.4,under='wineD'))
    skirt(f,sk,1.2,10.6,11,.6,.8);torso(f,'marble');neck(f,'face')
    a(K(top+V(0,-T*.36,.3),wa+V(0,.2,.3),ch*.80,ws*1.0,lambda q:WH(np.abs(q[...,0])<.35,m('sun'),m('wine')),0,0,.80));belt(f,'sun',None);a(E(wa+V(.2,.3,ws*1.02),(1.3,1.3,.6),m('gold')),E(wa+V(.2,.3,ws*1.14),(.75,.75,.5),m('gem')))
    a(K(top+V(0,.9,.1),top+V(0,-T*.26,.35),lb*1.45,sw*1.0,lambda q:WH(q[...,1]<-1.55,m('sun'),m('marble')),9,.35,.85,.6,.8),E(top+V(0,-T*.18,ch*.98),(1.15,1.3,.6),m('gem')))
    h,u,_=arm_(f,-1,(-.66,-.18,.55),'marble','skin',cuff='sun',flare=1.6,inn='wineD');d=nrm(f.cam((-.05,1,.03)));f.hand(h,d,f.cam((.3,0,1)),'skin',1.3)
    a(C(h-d*17.5,h+d*11.0,.62,.62,m('sun')),E(h-d*17.8,(1.0,1.0,1.0),m('gold')),K(h+d*12.4,h+d*10.2,1.7,.8,m('gold')));tp=h+d*15.8;RS=frame(d,f.cam((0,0,1)))
    a(plate(tp,RS,star_poly(10,5.0,2.9),.55,'sun'),E(tp+RS@V(0,0,.3),(2.35,2.35,1.3),m('g_sun')),E(tp+RS@V(-.3,.35,1.2),(1.1,1.1,.7),m('g_sun2')))
    h,u,_=arm_(f,1,(.02,-.46,.74),'marble','skin',cuff='sun',flare=1.5,inn='wineD');f.hand(h,f.cam((1,.15,0)),f.cam((0,.3,1)),'skin',1.25)
    face(f,'irisY','hairY',smile=-.35,lip='lipR',nar=.66,brows=(.35,-.35))
    g_=hs.R_(5);hs.cap(f,'hairY',1.06,.12,.40,low=-.60);T_=V(0,.34,-1.12);hs.gather(f,'hairY',T_,20,g_,140,.160,1.10);hs.knot(f,'hairY',T_+V(0,-.02,-.14),1.35)   # combed back into a great knot
    st=hs.crown_part()
    for q,b_,y in((-8,-26,.34),(-20,-44,.14),(-32,-60,-.16),(-44,-74,-.44),(8,26,.34),(20,44,.14),(32,60,-.16),(44,74,-.44)):hs.lock(f,'hairY',[st(q),hs.at(q*.6+b_*.4,58,1.14),hs.at(b_,32,1.17),hs.out(b_*1.06)*1.12+V(0,y,0)],.155,.75,wob=.02)
    n0=len(f.P)
    cc=H+V(0,ry*.86,-.3);Rr=rot(0,-9);a(*xf([torus(cc,rh*.79,.8,'sun'),torus(cc+V(0,1.5,0),rh*.80,.45,'gold')],cc,Rr))
    for i in range(12):
        t=2*np.pi*i/12;o=V(np.sin(t),0,np.cos(t));l=(8.2 if i==0 else 6.6) if i%2==0 else 4.0;p=cc+Rr@(o*rh*.80+V(0,.9,0));a(shard(p,Rr@(o*.24+V(0,1,0)),l,1.35 if i%2==0 else 1.0,'sun',Rr@o,.5))
        if i%2==0:a(E(cc+Rr@(o*rh*.92+V(0,.6,0)),(.62,.62,.62),m('gem')))
    for p in f.P[n0:]:p.bn='crown'
    return f.P,dict(H=212)
def wren():   # Corvin's sister: tower robe, a broken cuff, and a wren on her finger
    f=Fig(38,crouch=.4,lean=.2,step=1.4);a=f.a;top,wa,H=f.top,f.wa,f.H;shoes(f,'hide')
    LR=np.linalg.norm(wa+V(0,1,0)-V(0,2.4,0));skirt(f,lambda q:WH(q[...,1]<-LR/2+1.2,m('sky'),WH((q[...,1]>-LR/2+2.0)&(q[...,1]<-LR/2+2.7),m('sky'),m('robe'))),2.4,7.9,9,.75);torso(f,'robe');neck(f,'skin')
    a(*[C(wa+V(np.sin(t)*ws*1.13,.4,np.cos(t)*ws*.94),wa+V(np.sin(t+.27)*ws*1.13,.4,np.cos(t+.27)*ws*.94),.55,.55,m('hide')) for t in np.arange(0,6.28,.262)])
    kn=wa+V(1.5,.3,ws*.98);a(E(kn,(.95,.95,.7),m('hide')));[a(C(kn,kn+V(x,-l,.7),.45,.4,m('hide')),E(kn+V(x,-l-.4,.75),(.6,.8,.55),m('hideD'))) for x,l in((-.7,5.2),(.8,6.4))]
    shawl(f,'sky','page',low=.42,wide=1.14);a(E(top+V(0,-T*.2,sw*.80),(1.0,1.0,.6),m('gold')))
    h,u,_=arm_(f,-1,(-.62,.10,.62),'robe','skin',cuff='sky');f.hand(h,nrm(f.cam((1,.15,.1))),f.cam((0,.35,1)),'skin',1.25)
    fg=h+f.cam((-1.2,1.0,1.3));a(C(h+f.cam((-.4,.7,.9)),fg+f.cam((-1.7,.35,.2)),.5,.42,m('skin')))   # finger the bird sits on
    b=fg+f.cam((-1.1,2.5,.1));bz=f.cam((1,.15,.35));a(blob([E(b,(2.0,1.75,1.75),0,frame((0,1,0),bz)),E(b+f.cam((1.15,1.35,.3)),(1.3,1.25,1.25),0)],.8,'fur'),E(b+f.cam((.75,-.5,.9)),(1.35,1.1,1.0),m('page')),C(b+f.cam((2.2,1.35,.6)),b+f.cam((3.5,1.25,.8)),.42,.08,m('must')),E(b+f.cam((1.55,1.65,1.35)),(.33,.36,.3),m('eye')))
    a(plate(b+f.cam((-1.5,.4,-.1)),frame(f.cam((-.62,1,0)),f.cam((0,0,1))),[(-.6,0),(.6,0),(.85,3.4),(-.55,3.6)],.4,'furD'),plate(b+f.cam((-.4,.35,1.45)),frame(f.cam((-1,-.35,0)),f.cam((0,0,1))),leaf_poly(2.4,.95),.3,'furD'));[a(C(b+f.cam((x,-1.5,.2)),fg+f.cam((x-.9,.25,.2)),.2,.2,m('must'))) for x in(-.2,.6)]
    h,u,_=arm_(f,1,(.42,-.72,.42),'robe','skin');f.hand(h,f.cam((.2,-1,.2)),f.cam((-.2,0,1)),'skin',1.25)
    a(K(h-u*2.6,h-u*.9,lb*.98,lb*.98,m('steelD')),torus(h-u*2.6,lb*.98,.32,'steel',u),torus(h-u*.9,lb*.98,.32,'steel',u));a(*chain([h-u*1.8+f.cam((2.4,-1.2,.8)),h-u*1.8+f.cam((3.5,-4.5,.9)),h-u*1.8+f.cam((3.6,-9.5,.9))],'steel',1.35,.46))
    face(f,'irisK','hairB',smile=.5,nar=.78);hs.long_(f,'hairB')
    return f.P,dict()
B_=dict(remy=remy,corvin=corvin,maren=maren,wren=wren)
