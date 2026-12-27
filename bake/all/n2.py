from kit import *
import styles as hs
import e3
def nodd():   # a young Voidguard asleep on his feet: helmet slipping, spear for a pillow, soup ladle on the belt
    f=Fig(38,crouch=1.0,lean=1.0,step=1.8,stance=4.2);a=f.a;top,wa,H=f.top,f.wa,f.H
    for k in(-1,1):
        hip,kn,an=f.foot[k];u=nrm(an-kn);v=nrm(kn-hip);a(C(hip,kn,lb*1.38,lb*1.1,m('night')),C(kn,an,lb*1.1,lb,m('night')));f.boot(k,'vsteelD','dark','vsteel',None,.5)
        a(K(kn+u*1.2,an-u*.4,lb*1.32,lb*1.42,lambda q:WH(q[...,1]>2.6,m('vglow'),m('vsteel'))),E(kn+V(0,.2,lb*.7),(lb*1.02,lb*1.1,lb*.85),m('vsteel')))
    LR=8.2;skirt(f,lambda q:WH(q[...,1]<-LR/2+1.2,m('vglow'),m('vcape')),wa[1]-7.2,6.3,8,.6,1.,.86,1.0,1.02,.3)
    torso(f,'vcape');c0=top+V(0,-T*.28,0);a(E(c0,(ch*1.04,T*.36,ch*.84),m('vsteel')),K(wa+V(0,4.6,0),wa+V(0,2.0,0),ws*1.06,ws*1.12,m('vsteelD'),0,0,.82));belt(f,'strap','steelD')
    ey=top+V(-.2,-T*.30,ch*.86);a(plate(ey,frame((0,1,0),(-.05,.05,1)),[(-2.7,0),(-1.3,1.2),(0,1.55),(1.3,1.2),(2.7,0),(1.3,-1.2),(0,-1.55),(-1.3,-1.2)],.35,lambda q,d:WH(np.hypot(q[...,0],q[...,1])<.72,m('black'),m('vglow')),lambda x,y:-.06*x*x))
    l=wa+V(-ws*1.05,.2,ws*1.02)+f.cam((-1.6,0,1.2));a(C(l,l+V(-.3,-6.2,.6),.36,.36,m('wood')),E(l+V(-.35,-7.3,1.0),(1.9,1.5,1.7),m('steel')),E(l+V(0,.2,.1),(.7,.7,.7),m('strap')))
    neck(f,'skin')
    for k in(-1,1):a(E(V(k*sw*1.0,f.shY-1.2,f.lean*.8),(lb*1.75,lb*1.45,lb*1.75),m('vsteel'),rot(0,0,-k*18)),torus(V(k*(sw+.6),f.shY-2.5,f.lean*.8),lb*1.55,.36,'vglow',(k*.5,1,0)))
    # both hands on the spear, head leaning on it
    px=top+f.cam((8.9,0,5.6));base=V(px[0],1.2,px[2]);d=nrm(V(.02,1,-.0));sp=lambda y:base+d*y
    a(C(sp(-1.0),sp(54),.62,.55,lambda q:m('wood')),K(sp(56.0),sp(53.2),1.0,.8,m('gold')),shard(sp(55.6),d,9.5,1.8,'steel',f.cam((0,0,1)),.45))
    a(plate(sp(51.8)+f.cam((.3,0,0)),frame((0,1,0),f.cam((0,0,1))),[(0,1.6),(8.4,.2),(5.6,-1.6),(8.4,-3.8),(0,-4.2)],.35,lambda q,dd:WH(dd>-.75,m('vglow'),m('vcape')),lambda x,y:.5*np.sin(x*.8)))
    for k,y in((-1,24.0),(1,29.5)):
        t=sp(y);S=V(k*sw*.94,f.shY-1.8,f.lean*.8);h=t;el=ik(S,h,AL*1.12,(k*.7,-.9,-.2));u=nrm(h-el);a(blob([C(S,el,lb*1.12,lb,0),C(el,h-u*1.4,lb,lb*.85,0)],1.,'night'),K(el+u*1.0,h-u*1.2,lb*1.12,lb*1.4,lambda q:WH(q[...,1]<-1.6,m('vglow'),m('vsteel'))));f.hand(h,d,f.cam((-.2,0,1)),'dark',1.4)
    n0=len(f.P);face(f,'irisB','hairC',closed=True,smile=0,opened=.45,ears=True,brows=(.3,.5));n1=len(f.P);hs.crop(f,1.03,rh*.50,ry*.40,'hairC',-.5);hs.fringe(f,'hairC',((-64,-72,-.30),(-52,-60,-.10),(-37,-44,.14),(-21,-27,.04),(-6,-10,.26),(10,11,.14),(25,28,.28),(41,46,.10),(53,60,-.10),(64,72,-.30)),1.015,64,.135,seed=6);n2=len(f.P)
    # open helmet, a size too big and sliding back
    hc=H+V(0,.9,-.55);e=E((0,0,0),(rh*1.24,ry*1.26,rh*1.27),0)
    def helm(q):
        d_=e.f(q);op=np.maximum(-(q[...,2]-rh*.10),q[...,1]-ry*.46);return np.maximum.reduce([d_,-(d_+1.0),-op,-(q[...,1]+ry*.88)])
    ps=[F(hc,None,rh*1.5,helm,lambda q:WH((np.maximum(-(q[...,2]-rh*.10),q[...,1]-ry*.46)<.95),m('vglow'),m('vsteel')),.55),shard(hc+V(0,ry*1.12,-.6),V(0,1,-.35),6.6,1.5,'vsteelD',(1,0,0),.6),shard(hc+V(0,ry*1.0,-3.4),V(0,1,-.8),5.6,1.4,'vsteelD',(1,0,0),.6)]
    f.P+=xf(ps,H,rot(0,-13,-5));o=H+V(0,-ry*.95,-1);i0=len(f.P)-3;f.P[n0:]=xf(f.P[n0:],o,rot(38)@rot(0,8,-13)@rot(-38));h_=f.P[i0]
    def under(v):q=(v-h_.c)@h_.R;return np.maximum(-(q[...,2]-rh*.10),q[...,1]-ry*.46)>.25   # what lies under the helmet stays there
    hs.hide(f.P[n1:n2],under)
    return f.P,dict(W=230,H=212)
def button():   # the old mine golem the weavers patched up: a big button on the chest and a knitted scarf
    P_=e3.golem()[0];yaw=36;cm=cam(yaw);H=V(0,54.0,5.0);D=V(0,34.5,11.6);O=[]
    fu=lambda p:not(np.linalg.norm(p.c-D)<9.5 and p.c[2]>9.6 and p.rad<9)
    eye=[i for i,p in enumerate(P_) if np.linalg.norm(p.c-(H+V(0,-1.6,6.2)))<1.2];O=[p for i,p in enumerate(P_) if fu(p) and i not in eye]
    ax=nrm(V(0,-.02,1));Bc=D+V(1.2,-3.6,.6);R=frame((0,1,0),ax)
    def bt(q):
        r=np.hypot(q[...,0],q[...,1]);h=np.min([np.hypot(q[...,0]-x,q[...,1]-y) for x in(-1.9,1.9) for y in(-1.9,1.9)],0);d=np.maximum(r-7.6,np.abs(q[...,2])-WH(r>5.7,1.5,.8));return np.maximum(d,-(h-1.05))*.8
    O.append(P(Bc,R,8.6,bt,lambda q:WH(np.hypot(q[...,0],q[...,1])>5.7,m('red'),m('red')),.6));O.append(E(Bc-V(0,0,1.0),(6.4,6.4,1.0),m('dark')))
    for s in(-1,1):O.append(C(Bc+V(-1.9*s,-1.9,.75),Bc+V(1.9*s,1.9,.75),.62,.62,m('must')))
    # friendly round eyes
    for k in(-1,1):t=np.radians(k*26);c=H+V(np.sin(t)*6.9,-1.4,np.cos(t)*6.5);Re=rot(k*26);O+=[E(c,(2.3,2.5,.9),m('black'),Re),E(c+Re@V(0,0,.55),(1.55,1.75,.7),m('g_blue'),Re),E(c+Re@V(-.4,.5,1.0),(.55,.6,.5),m('g_blue2'),Re)]
    # scarf: striped rings round the neck, one end hanging in front
    st=lambda i:m('red') if i%2==0 else m('must')
    def stripes(q):a_=np.arctan2(q[...,0],q[...,2]);return WH(np.floor((a_+np.pi)/(np.pi/9)).astype(int)%2==0,m('red'),m('must'))
    N0=V(0,48.6,3.2);O.append(P(N0,frame((0,1,.16),(0,0,1)),14,lambda q:(np.hypot((np.hypot(q[...,0],q[...,2]/.92)-9.6)/1.0,q[...,1]/1.15)-2.7)*.85,stripes,.7));O.append(P(N0+V(0,-3.0,.7),frame((0,1,.22),(0,0,1)),15,lambda q:(np.hypot((np.hypot(q[...,0],q[...,2]/.92)-10.6)/1.0,q[...,1]/1.05)-2.5)*.85,stripes,.7))
    kn=N0+cm(-5.4,-3.4,11.0)*V(1,1,1);O.append(E(kn,(3.1,2.8,2.4),m('red')))
    for dx,l,t0 in((-4.6,20,.0),(-.6,11,.6)):
        top_=kn+cm(0,-.6,.6);RR=frame(nrm(cm(-dx*.035,1,-.05)),cm(0,.05,1));pl=[(-2.7,0),(2.7,0),(3.0,-l),(1.8,-l-2.4),(1.0,-l),(0,-l-2.4),(-1.0,-l),(-1.8,-l-2.4),(-3.0,-l)]
        O.append(plate(top_+cm(dx,0,0),RR,pl,.7,lambda q,d:WH(np.floor(-q[...,1]/3.2).astype(int)%2==0,m('red'),m('must')),lambda x,y:-1.6*np.sin(np.clip(-y/20,0,1)*2.2)))
    # stitched cloth patch on the big fist's arm
    return O,dict(W=250,H=230,yaw=yaw)
def young():   # Alden forty years ago: the ghost in the wood, laughing, a sack of stolen magic on his back
    f=Fig(38,crouch=1.9,lean=1.0,step=5.4,stance=4.2);a=f.a;top,wa,H=f.top,f.wa,f.H
    legs(f,'dark','hideD','strap',.6,'strap');torso(f,'purpleD');a(K(top+V(0,-T*.24,.3),wa+V(0,.8,.3),ch*.86,ws*1.06,lambda q:WH((np.abs(q[...,0])<.35),m('strap'),m('hide')),0,0,.80));belt(f,'strap','gold');neck(f,'skin')
    a(K(wa+V(0,-.4,0),wa+V(0,-4.2,.1),ws*1.1,ws*1.32,m('purpleD'),6,.4,.86))
    for an_ in(-30,34):t=np.radians(an_);p=wa+V(np.sin(t)*ws*1.26,-1.0,np.cos(t)*ws*1.05);a(B(p,(1.2,1.4,.85),.45,m('hide'),rot(an_)),E(p+rot(an_)@V(0,.2,.95),(.36,.36,.3),m('gold')))
    a(K(top+V(0,1.8,.1),top+V(0,-T*.30,.3),lb*1.45,sw*1.12,lambda q:WH(q[...,1]<-T*.15+.2,m('gold'),m('purple')),7,.45,.86,.4,.8),blob([E(top+V(0,1.4,-3.6),(4.2,2.0,2.6),0),E(top+V(0,-.6,-4.6),(3.0,2.6,1.6),0)],1.5,'purple'))
    # near hand: neck of the sack, thrown over the shoulder; far hand: the Queen's crown, tossed in the air
    h,u,_=arm_(f,-1,(-.40,.18,.55),'purpleD','skin',cuff='strap',ct=None,pole=(-.9,-.9,.2));sk=V(-6.5,26.5,-10.5);f.hand(h,nrm(sk+V(0,7,0)-h),f.cam((.3,.4,1)),'skin',1.35)
    nk=h+nrm(sk+V(0,8,0)-h)*2.4;a(blob([E(sk,(7.0,7.6,6.4),0),E(sk+(nk-sk)*.62,(3.4,3.4,3.4),0),C(sk+(nk-sk)*.6,nk,2.6,1.1,0)],2.4,'hide'),torus(nk-(nk-sk)*.10,1.45,.45,'gold',nk-sk),K(nk+nrm(nk-sk)*1.6,nk,1.9,.9,m('hide'),6,.3))
    a(E(sk+f.cam((-1.6,.4,5.2)),(3.0,3.2,2.4),m('hideD')))
    h,u,_=arm_(f,1,(.62,.38,.42),'purpleD','skin',cuff='strap',ct=None);f.hand(h,f.cam((1,.2,0)),f.cam((0,1,.3)),'skin',1.35)
    c=h+f.cam((4.2,7.4,.2));Rr=frame(f.cam((.22,1,.22)),f.cam((0,0,1)));a(P(c,Rr,4.8,lambda q:np.maximum(np.abs(np.hypot(q[...,0],q[...,2])-3.3)-.42,np.abs(q[...,1])-.95),m('sun'),.8))
    for i in range(7):t=2*np.pi*i/7;o=Rr@V(np.sin(t),0,np.cos(t));a(shard(c+o*3.3+Rr[:,1]*.5,Rr[:,1]+o*.12,3.6,.95,'sun',o,.5))
    a(E(c+Rr@V(0,0,3.75),(.7,.7,.5),m('gem')));[a(E(c+f.cam((x,y,1)),(r,r,r),m('g_vio2'))) for x,y,r in((-5.6,2.4,.45),(5.4,3.6,.5),(4.6,-3.0,.35),(-4.4,-2.6,.35))]
    face(f,'irisG','hairB',closed='up',opened=1.15,lip='ink',brows=(.5,.75));hs.messy(f,'hairB',.86)
    def ghost(im):   # a memory made of pale light: tinted blue and violet, with a bright edge
        A=np.array(im).astype(float);o=A[...,3]>0;l=(A[...,:3]@V(.3,.55,.15))/255;ramp=np.array([hx(c) for c in('#2b2a5e','#4c55a0','#7f92d6','#b4cdf6','#eaf6ff')]);t=np.clip(l**.8*4.2,0,3.999);i=t.astype(int);tn=ramp[i]+(ramp[i+1]-ramp[i])*(t-i)[...,None];A[...,:3]=np.where(o[...,None],A[...,:3]*.30+tn*.70,0)
        B_=A.copy();H_,W_=o.shape;pad=np.pad(o,1);ed=o&~(pad[:-2,1:-1]&pad[2:,1:-1]&pad[1:-1,:-2]&pad[1:-1,2:]);B_[ed,:3]=hx('#8f9df0');return Image.fromarray(np.clip(B_,0,255).astype(np.uint8))
    return f.P,dict(W=240,H=212,post=ghost)
def collector():   # the Crown's people: gold half mask, wide hat, a jar of taken magic on the back, a wanted poster
    f=Fig(38,crouch=-.4,lean=.1,step=2.4,stance=3.3);stand(f);a=f.a;top,wa,H=f.top,f.wa,f.H
    legs(f,'dark','hairB','hairB',.55,wide=.92);coat(f,'marble','sun',5.0,7.2,1.2,1.12,inside='marbleD',grow=1.8,amp=.35)
    jb=top+V(-1.2,-4.0,-10.2);a(F(jb,None,11,lambda q:np.maximum(np.hypot(q[...,0],q[...,2])-WH(q[...,1]>5.0,5.4-(q[...,1]-5.0)*.7,5.4),np.abs(q[...,1])-7.6)*.8,lambda q:WH(q[...,1]+.5*np.sin(np.arctan2(q[...,0],q[...,2])*4)<2.6,m('thread'),m('glassb')),.7),K(jb+V(0,9.6,0),jb+V(0,7.0,0),4.0,4.2,m('sun')),K(jb+V(0,-6.6,0),jb+V(0,-8.6,0),5.9,6.2,m('sun')),torus(jb+V(0,10.2,0),1.5,.45,'sun',(1,0,.4)))
    torso(f,'marble')
    a(K(top+V(0,-.6,.75),wa+V(0,-.5,.95),ch*.52,ws*.62,lambda q:WH(np.abs(q[...,0])>1.9,m('sun'),m('wine')),0,0,1.12));sp=top+V(.05,-T*.36,ch*1.0);a(plate(sp,frame((0,1,0),(0,0,1)),star_poly(8,1.9,1.1),.4,'sun'));belt(f,'strap','sun');neck(f,'skin')
    a(K(top+V(0,1.2,.1),top+V(0,-T*.27,.3),lb*1.5,sw*1.1,lambda q:WH(q[...,1]<-1.6,m('sun'),m('wine')),8,.35,.86,.8,.8))
    h,u,_=arm_(f,-1,(-.66,-.30,.50),'marble','hideD',cuff='wine',ct='sun');d=nrm(f.cam((-.10,1,.04)));f.hand(h,d,f.cam((.3,0,1)),'hideD',1.4)
    a(C(h-d*15.5,h+d*22.0,.55,.55,m('wood')),K(h+d*23.0,h+d*21.0,.9,.8,m('sun')),torus(h+d*27.0,4.0,.55,'sun',f.cam((.25,0,1))),K(h-d*14.6,h-d*16.4,.8,.9,m('sun')))
    h,u,_=arm_(f,1,(.34,-.26,.74),'marble','hideD',cuff='wine',ct='sun');pc=h+f.cam((.7,-1.0,1.0));PR=frame(f.cam((-.05,1,.10)),f.cam((-.06,.08,1)))
    def post_(q,d):
        x,y=q[...,0],q[...,1];hd_=np.hypot(x,(y-1.0)*.95)<2.0;sh=(np.abs(x)<3.1-(np.maximum(y+3.4,0))*.4)&(y<-.6)&(y>-3.6);fc=np.hypot(x-.15,(y-.7))<1.0;t1=(np.abs(y-5.3)<.55)&(np.abs(x)<3.6);t2=(np.abs(y+5.0)<.35)&(np.abs(x)<3.2);return WH(fc,m('page'),WH(hd_|sh|t1|t2,m('ink'),m('page')))
    a(plate(pc+PR@V(.2,-4.6,0),PR,[(-4.6,-6.6),(-1.5,-7.0),(1.2,-6.5),(4.6,-6.9),(4.6,7.2),(-4.6,7.2)],.28,post_,lambda x,y:.03*x*x-.02*(y+7)**2*(y<-2)*.5));f.hand(h+f.cam((.7,2.0,1.1)),f.cam((1,0,0)),f.cam((0,-.4,1)),'hideD',1.25)
    face(f,'irisB','hairB',nar=.66,brows=(.1,-.1));a(F(H+V(0,-ry*.52,rh*.1),None,rh+1,lambda q:np.maximum(skull(q+V(0,-ry*.52,rh*.1))-.8,q[...,1]-(.62+.05*np.abs(q[...,0]))),lambda q:WH(q[...,1]>-.35,m('sun'),m('wine')),.7),K(H+V(0,-ry*.78,-.2),H+V(0,-ry*1.3,.1),rh*.62,rh*.74,m('wine'),7,.3,.9))
    n0=len(f.P);hs.cap(f,'hairB',1.06,.10,.40,low=-.55);hs.fall(f,'hairB',hs.R_(4),16,72,lambda a:-.50,1.16,.165,flare=-.02);hs.fringe(f,'hairB',((-50,-60,-.30),(-38,-46,.02),(-26,-32,.22),(26,32,.20),(38,46,.0),(50,60,-.32)));ps=f.P[n0:];hb,up,Rm=brimhat(f,'wine','sun',1.62,.95,.86,(-6,3),.10,'sun',.50);hs.hide(ps,lambda v,_h=hb,_r=Rm:((v-_h)@_r)[:,1]+.006*(((v-_h)@_r)[:,[0,2]]**2).sum(1)>.1);fe=hb+up*3+Rm@V(-rh*.98,0,1.0)
    a(plate(fe,frame(nrm(V(-.35,1,-.55)),nrm(V(-1,.1,.5))),leaf_poly(11.5,2.0),.3,lambda q,d:WH(np.abs(q[...,0])<.3,m('sun'),m('page')),lambda x,y:-.03*y*y))
    return f.P,dict(W=230,H=224)
B_=dict(nodd=nodd,button=button,young=young,collector=collector)
