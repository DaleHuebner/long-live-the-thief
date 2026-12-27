import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import eng;from eng import *
MATS={'skin':['#7a3f3a','#b0654e','#dc9069','#f5bd90','#ffe0ba'],'face':['#a85c4a','#c9785a','#eba67c','#fbcda0','#ffe6c6'],'hairM':['#14122a','#24234a','#3a3d6e','#5b6596','#93a3c8'],'copper':['#4a1f24','#8a3d2a','#c96a35','#ee9a52','#ffdca2'],
'steel':['#2c3146','#56617e','#8d9bb5','#c9d5e2','#ffffff'],'red':['#3d1026','#6f1a30','#a42a3a','#cf4a46','#ee7c60'],'navy':['#15152b','#242848','#38406b','#525f94','#7a8abd'],
'gold':['#5a3313','#9a6420','#d79a35','#f7cf60','#fff2ae'],'hide':['#3a2219','#63402a','#94643c','#c39058','#e8c08a'],'green':['#10262a','#1c4238','#2f6a48','#559559','#94c678'],
'linen':['#5b4c5c','#94826f','#cbb797','#eee1c4','#fffbee'],'purple':['#1f1440','#3a2470','#5c3aa6','#8560d0','#bb9cf0'],'hairG':['#46476a','#777a9c','#aeb4cc','#dde3ee','#ffffff'],
'wood':['#35190f','#5f311a','#8f5228','#bf7d42','#e5b377'],'hairR':['#2c1220','#5a2326','#93402c','#c96a3a','#f0a062'],'teal':['#0f2836','#184a55','#26747a','#46a39c','#86d3bd'],
'eye':['#1c1430'],'white':['#ffffff'],'glow':['#8ff3f5'],'glow2':['#ffffff'],'string':['#e8dcc0'],'page':['#8d7a6b','#c9b795','#efe4cc','#fffaea','#ffffff']}
ID={n:i+1 for i,n in enumerate(MATS)};RAMP={ID[n]:r for n,r in MATS.items()};FLAT={ID[n] for n in('eye','white','glow','glow2','string')}
eng.CLAMP.update({ID['face']:(2,3)});eng.NOLINE|={ID['glow'],ID['glow2'],ID['string']}
m=lambda n:ID[n]
A_=dict(name='chibi',rh=10,ry=9.4,torso=10.5,leg=10,sw=5.6,limb=2.5,neck=-.5,eye=(1.3,2.5),hand=2.2,foot=2.7,stance=3.9,step=1.4,chest=5.2,waist=4.3)
B_=dict(name='blend',rh=7.6,ry=7.6,torso=13.5,leg=16,sw=6.6,limb=2.25,neck=.8,eye=(1.05,1.9),hand=1.9,foot=2.4,stance=4.4,step=3.6,chest=5.6,waist=4.2)
C_=dict(name='lean',rh=5.8,ry=6.3,torso=16,leg=22,sw=6.6,limb=2.05,neck=1.4,eye=(.85,1.35),hand=1.8,foot=2.4,stance=4.6,step=5.5,chest=5.2,waist=3.9,robe=1.3,slv=1.25)
D_=dict(name='action',rh=9.4,ry=9.0,torso=11.5,leg=12.5,sw=6,limb=2.4,neck=0,eye=(1.25,2.3),hand=2.1,foot=2.7,stance=4.4,step=4.4,chest=5.3,waist=4.2,robe=1.12,slv=1.1)
def ik(s,h,l,hint):
    s,h=V(*s),V(*h);d=h-s;D=np.linalg.norm(d)
    if D>=2*l:return (s+h)/2
    n=np.asarray(hint,float);u=d/D;n=n-u*(n@u);n=nrm(n);return (s+h)/2+n*np.sqrt(l*l-D*D/4)
def build(cls,p,pose,yaw=0):
    Yw=rot(yaw);cam=lambda v:V(*v)@Yw
    P_=[];a=P_.append
    rh,ry,L,T,sw,lb=p['rh'],p['ry'],p['leg'],p['torso'],p['sw'],p['limb']
    crouch=pose.get('crouch',0);hipY=L-crouch;lean=pose.get('lean',0)
    shY=hipY+T;sh=lambda s:V(s*sw,shY-1.6,lean*.8)
    H=V(0,shY+p['neck']+ry*.92,lean+.6)
    chibi=p['name']=='chibi';lean_=p['name']=='lean'
    pants={'melee':'navy','ranged':'navy','magic':'navy'}[cls]
    boot={'melee':'copper','ranged':'hide','magic':'hide'}[cls]
    # legs
    for s in(-1,1):
        fz=p['step']*(-s)*pose.get('lead',1)   # near leg forward
        fx=s*p['stance'];ank=V(fx,p['foot']*.9,fz-1);hip=V(s*p['waist']*.5,hipY,lean*.2)
        kn=ik(hip,ank,(L+1.5)/2,(s*.35,0,1))
        if cls!='magic':
            if lean_ or (p['name']=='blend' and cls=='ranged'):
                a(K(hip+V(0,1.5,0),kn+(ank-kn)*.45,lb*1.25,lb*2.05,m(pants),7,.35,.95,s));a(C(kn,ank,lb*.95,lb*.85,m(boot)))
            else:
                a(C(hip,kn,lb*1.35,lb*1.15,m(pants)));a(C(kn+V(0,-.8,.3),ank,lb*1.2,lb*1.05,m(boot)))
                if cls=='melee':a(E(kn+V(0,.2,lb*.8),(lb*.85,lb*.95,lb*.6),m('gold')))
            a(K(ank+V(0,L*.16+.7,0),ank+V(0,L*.16-.8,0),lb*1.4,lb*1.4,m('gold' if cls=='melee' else 'teal')))
        a(C((fx,p['foot']*.62,fz-1.6),(fx+s*.5,p['foot']*.5,fz+p['foot']*1.25),p['foot']*.78,p['foot']*.66,m(boot if cls!='magic' else 'purple')))
    # torso
    ch,ws=p['chest'],p['waist'];top=V(0,shY,lean*.8);wa=V(0,hipY+1,lean*.2)
    tm={'melee':'copper','ranged':'hide','magic':'linen'}[cls]
    a(E(top+V(0,-T*.3,0),(ch,T*.42,ch*.72),m(tm)));a(K(top+V(0,-T*.25,0),wa,ch*.92,ws,m(tm),0,0,.74))
    a(K(wa+V(0,1.7,0),wa+V(0,-.6,0),ws*1.1,ws*1.14,m({'melee':'hide','ranged':'teal','magic':'gold'}[cls]),0,0,.8))
    a(C(top+V(0,-1,0),H,lb*.95,lb*.9,m('skin')))
    if cls=='melee':
        a(K(wa,wa+V(0,-L*(.42 if not chibi else .5),0),ws*1.12,ws*1.55,m('red'),9,.4,.82))
        a(B(wa+V(0,.6,ws*.92),(1.5,1.3,.7),.3,m('gold')))
        a(E(top+V(0,-T*.3,ch*.62),(1.5,1.9,.8),m('gold')))
        a(K(top+V(0,1.3,.2),top+V(0,-1.8,.3),lb*1.35,sw*.86,m('red'),6,.3,.85))  # scarf
    if cls=='ranged':
        a(K(wa,wa+V(0,-L*(.3 if not chibi else .42),0),ws*1.12,ws*1.5,m('hide'),8,.35,.82))
        a(K(top+V(0,1.8,0),top+V(0,-T*.4,.2),lb*1.5,sw*1.12,m('green'),7,.45,.85,1))  # mantle
        a(C(top+V(-ch*.7,-T*.32,ch*.6),wa+V(ws*.8,1.6,ws*.75),.85,.85,m('wood')))
    if cls=='magic':
        bot=V(0,p['foot']*.85,0)
        a(K(wa+V(0,1,0),bot,ws*1.0,(p['stance']+p['foot'])*1.32*p.get('robe',1),m('linen'),9,.75,.88,.6,.85))
        a(K(bot+V(0,1.6,0),bot+V(0,-.3,0),(p['stance']+p['foot'])*1.32*p.get('robe',1),(p['stance']+p['foot'])*1.4*p.get('robe',1),m('purple'),9,.7,.88,.6))
        a(B((wa+V(0,-L*.36,ws*1.02+L*.05)),(1.5,L*.42,.6),.3,m('purple'),rot(0,-(18 if not chibi else 28))))
        a(K(top+V(0,1.6,0),top+V(0,-T*.34,.2),lb*1.5,sw*1.1,m('purple'),7,.35,.85,1))
        a(E(top+V(0,-T*.24,sw*.92),(1.2,1.2,.8),m('gold')))
    # arms: -1 is the near (right) hand
    al=pose.get('arm',(T*.62+4.2))/2*(1.0 if not chibi else .92)
    hands={}
    for s,key in((-1,'R'),(1,'L')):
        S=sh(s);hd=S+(cam(pose[key][1:]) if pose[key][0]=='c' else V(*pose[key]))*al*2;hands[key]=hd;el=ik(S,hd,al*1.02,pose.get('h'+key,(s*.6,-.4,-.7)))
        slv={'melee':'navy','ranged':'green' if not lean_ else 'teal','magic':'linen'}[cls]
        if cls=='magic':
            a(C(S,el,lb*1.15,lb*1.25,m('linen')));a(K(el+(el-hd)*.1,hd+(el-hd)*.2,lb*1.15,lb*2.0*p.get('slv',1),m('linen'),6,.25));a(K(hd+(el-hd)*.3,hd+(el-hd)*.16,lb*1.97*p.get('slv',1),lb*2.08*p.get('slv',1),m('purple')))
        else:
            a(C(S,el,lb*1.1,lb*.95,m(slv)));a(C(el,hd,lb*.95,lb*.85,m('skin' if cls=='ranged' else 'copper')))
            a(K(el+(hd-el)*.35,el+(hd-el)*.85,lb*1.25,lb*1.1,m('gold' if cls=='melee' else 'hide')) if cls=='ranged' else K(el+(hd-el)*.72,el+(hd-el)*.9,lb*1.4,lb*1.3,m('gold')))
        a(E(hd,p['hand'],m('skin' if cls!='melee' else 'hide')))
        if cls=='melee':
            a(E(S+V(s*1.0,.9,0),(lb*1.75,lb*1.45,lb*1.7),m('copper'),rot(0,0,-s*18)));a(E(S+V(s*1.6,-.6,0),(lb*1.75,lb*.75,lb*1.72),m('gold'),rot(0,0,-s*18)))
    # head
    a(E(H,(rh*.9,ry,rh*.9),m('face')));a(E(H+V(0,-ry*.42,rh*.12),(rh*.66,ry*.56,rh*.74),m('face')))
    ew,eh=p['eye']
    for s in(-1,1):
        an=np.radians(p.get('ea',23));c=H+V(np.sin(an)*s*rh*.88,-ry*.14,np.cos(an)*rh*.9)
        a(E(c,(ew,eh,.55),m('eye'),rot(s*23)));
        if not lean_:a(E(c+V(-.35*ew if s>0 else -.35*ew,eh*.45,.35),(ew*.5,eh*.36,.5),m('white')))
        a(C(c+V(-s*ew*1.0,eh*1.35,.2),c+V(s*ew*1.1,eh*1.6,-.2),.42,.42,m({'melee':'hairM','ranged':'hairR','magic':'hairG'}[cls])))
    hm=m({'melee':'hairM','ranged':'hairR','magic':'hairG'}[cls])
    def cap(sc,cutz,cuty,mat,off=(0,0,0)):
        r=np.array([rh*.9,ry,rh*.9])*sc;e=E((0,0,0),r,0)
        def f(q):return np.maximum(e.f(q),np.minimum(q[...,2]-cutz,cuty-q[...,1])*1.0) if False else np.maximum(e.f(q),-np.maximum(cutz-q[...,2],q[...,1]-cuty))
        return F(H+V(*off),None,max(r)+.6,f,mat,.7)
    def spike(th,ph,ln,w,bend=(0,0,0),base=.8):
        t,q=np.radians([th,ph]);d=V(np.sin(t)*np.cos(q),np.sin(q),np.cos(t)*np.cos(q));b=H+d*V(rh,ry,rh)*base;a(C(b,b+d*ln+V(*bend),w,.35,hm))
    if cls=='melee':
        a(cap(1.1,rh*.3,ry*.34,hm))
        for th,ph,ln,w,bd in[(20,80,.85,.5,(-.2,.1,-.1)),(-50,58,.95,.5,(-.1,.1,-.1)),(70,55,.9,.48,(.1,.05,0)),(-100,34,1.0,.52,(0,-.05,-.1)),(105,30,.9,.5,(0,-.1,0)),(180,48,1.05,.55,(0,0,0)),(-145,10,.95,.5,(0,-.3,0)),(145,10,.95,.5,(0,-.3,0)),(180,-8,.85,.48,(0,-.4,0)),(-75,2,.5,.4,(.0,-.5,.1)),(80,2,.45,.38,(0,-.5,.1))]:
            spike(th,ph,ln*rh,w*rh,V(*bd)*rh)
        for th,dx in((-40,-.12),(-12,.02),(18,.16),(42,.12)):
            t=np.radians(th);b=H+V(np.sin(t)*rh*.75,ry*.78,np.cos(t)*rh*.6);a(C(b,H+V(np.sin(t)*rh*1.0+dx*rh,ry*.2,np.cos(t)*rh*1.02),rh*.36,.4,hm))
        a(K(H+V(0,ry*.52,0),H+V(0,ry*.3,0),rh*1.02,rh*1.04,m('gold')))if False else None
    if cls=='ranged':
        g=m('green')
        a(cap(1.24,rh*.52,ry*.5,g,(0,.2,-.4)));a(C(H+V(0,ry*.75,-rh*.6),H+V(0,ry*.55,-rh*1.55),rh*.5,.5,g))
        a(K(H+V(0,-ry*.55,-rh*.1),H+V(0,-ry*1.25,0),rh*.98,rh*.95,g,6,.3,.9))
        for th,dx in((-42,-.05),(-20,.12),(4,.18),(28,.2)):
            t=np.radians(th);b=H+V(np.sin(t)*rh*.72,ry*.72,np.cos(t)*rh*.66);a(C(b,H+V(np.sin(t)*rh*.95+dx*rh,ry*.16,np.cos(t)*rh*1.05),rh*.27,.35,hm))
    if cls=='magic':
        a(cap(1.1,rh*.2,ry*.3,hm))
        for s in(-1,1):
            a(C(H+V(s*rh*.86,ry*.1,rh*.2),H+V(s*rh*.95,-ry*1.35,rh*.35),rh*.3,.5,hm));a(C(H+V(s*rh*.6,0,-rh*.55),H+V(s*rh*.8,-ry*1.9,-rh*.75),rh*.42,.6,hm))
        a(C(H+V(0,0,-rh*.7),H+V(0,-ry*2.1,-rh*.95),rh*.5,.7,hm))
        for th,dx in((-30,-.12),(-6,.08),(22,.16)):
            t=np.radians(th);b=H+V(np.sin(t)*rh*.7,ry*.7,np.cos(t)*rh*.66);a(C(b,H+V(np.sin(t)*rh*.98+dx*rh,ry*.14,np.cos(t)*rh*1.03),rh*.27,.35,hm))
        u=m('purple');R=rot(0,-10,4);up=R@V(0,1,0);hb=H+V(0,ry*.5,-.2)
        a(F(hb,R,rh*2+.5,(lambda rr:lambda q:np.maximum((np.hypot(q[...,0],q[...,2])-rr)*.9,np.abs(q[...,1]-.012*(q[...,0]**2+q[...,2]**2)*(-.6))-.75))(rh*1.75),u,.8))
        a(K(hb+up*ry*.42,hb,rh*.98,rh*1.04,m('gold')));k1=hb+up*ry*1.15+V(0,0,-.4);k2=k1+V(-.12*rh,ry*.7,-rh*.42)
        a(K(k1,hb+up*ry*.4,rh*.56,rh*.96,u,0,0));a(C(k1,k2,rh*.55,rh*.26,u));a(C(k2,k2+V(-.2*rh,-ry*.05,-rh*.62),rh*.26,.5,u))
    # gear
    R_,L_=hands['R'],hands['L']
    if cls=='melee':
        d=nrm(cam(pose['sword']));FR=frame(d,cam((0,.0,1)) if abs(pose['sword'][2])<.8 else cam((1,0,0)));ln=pose.get('blade',19 if not chibi else 17)
        bw=1.55
        def blade(q):
            y=q[...,1];w=np.where(y>ln*.32,bw*np.clip((ln*.5-y)/(ln*.18),0,1),bw);x=np.abs(q[...,0]);zz=np.abs(q[...,2])
            return np.maximum(np.maximum((x-w)*.8,(zz-.75*(1-.45*x/bw))),np.abs(y)-ln/2)
        a(F(R_+d*(ln/2+2.6),FR,ln/2+2,blade,m('steel'),.7));a(B(R_+d*2.3,(3.3,.75,1.0),.3,m('gold'),FR));a(C(R_-d*3,R_+d*2,.8,.8,m('wood')));a(E(R_-d*3.4,1.25,m('gold')))
        n=nrm(cam(pose.get('shn',(.42,.08,.9))));SR=frame((0,1,0),n);sc=pose.get('shs',1.0)*(1 if not chibi else .95);hw,hh=5.4*sc,7*sc
        def shw(y):return np.where(y>0,hw,hw*np.sqrt(np.clip(1-(y/-hh)**2,0,1))*1.0)
        def shield(q):
            w=shw(q[...,1]);z=q[...,2]+.035*q[...,0]**2;return np.maximum(np.maximum((np.abs(q[...,0])-w)*.6,(np.abs(q[...,1])-hh)*.9),np.abs(z)-.9)
        def smat(q):
            w=shw(q[...,1]);rim=(np.abs(q[...,0])>w-1.25)|(q[...,1]>hh-1.25)|(q[...,1]<-hh+1.9);em=((np.abs(q[...,0])/(3.5*sc))**.72+(np.abs(q[...,1]-.7)/(4.4*sc))**.72)<1
            return np.where(rim,m('copper'),np.where(em,m('gold'),m('red')))
        a(F(L_+n*1.9+V(0,-.3,0),SR,hh*1.35,shield,smat,.6))
        # cape
        ct=top+V(0,.2,-ch*.62);cb=V(pose.get('cx',0),hipY*(.3 if not chibi else .32),-ch*.62-pose.get('cz',4.5));a(K(ct,cb,sw*.8,sw*1.35,m('red'),8,.7,.32,.4,.8))
    if cls=='ranged':
        d=nrm(cam(pose['bow']));BR=frame(d,cam(pose.get('bn',(1,0,.25))));bl=pose.get('bl',14 if not chibi else 11.5);pts=[L_+BR@V(0,t*bl,(-(t*t)*4.6+(max(abs(t)-.8,0)*9))) for t in np.linspace(-1,1,13)]
        for i in range(12):a(C(pts[i],pts[i+1],.85-.3*abs(i-5.5)/6,.85-.3*abs(i-5.5)/6,m('wood')))
        a(C(L_-d*1.9,L_+d*1.9,1.15,1.15,m('hide')))
        dr=pose.get('draw');mid=(R_ if dr else (pts[0]+pts[-1])/2)
        for e in(pts[0],pts[-1]):a(C(e,mid,.36,.36,m('string')))
        if dr:
            q=nrm(L_-R_);a(C(R_,L_+q*4.5,.55,.55,m('wood')));a(C(L_+q*4,L_+q*7,1.2,.2,m('steel')));a(C(R_-q*.4,R_+q*2.4,.95,.6,m('red')))
        if 'arrow' in pose:
            q=nrm(cam(pose['arrow']));a(C(R_-q*6,R_+q*6,.5,.5,m('wood')));a(C(R_+q*6,R_+q*8.6,1.15,.2,m('steel')));a(C(R_-q*7,R_-q*4.4,1.0,.6,m('red')))
        qd=nrm((-.42,1,-.05));qb=top+V(1.0,-T*.62,-ch*.95-1.2);a(C(qb,qb+qd*T*.78,1.9,2.1,m('hide')));a(K(qb+qd*(T*.78+.6),qb+qd*(T*.78-1),2.35,2.35,m('gold')))
        for o,cm in((-1,'red'),(.1,'white'),(1.1,'red')):
            s0=qb+qd*T*.8+V(o,0,o*.3);a(C(s0,s0+qd*2.8,.4,.4,m('wood')));a(C(s0+qd*2.2,s0+qd*4.6,.85,.7,m(cm)))
    if cls=='magic':
        d=nrm(cam(pose['wand']));wl=pose.get('wl',10);a(C(R_-d*2.4,R_+d*wl,.75,.6,m('wood')));tip=R_+d*(wl+1.6);a(E(tip,1.9,m('glow')));a(E(tip+V(0,.2,.6),1.0,m('glow2')))
        for v in((4,0,0),(-4,0,0),(0,4,0),(0,-4,0)):a(E(tip+V(*v),.62,m('glow')))
        a(E(R_+d*wl,(1.2,1.2,1.2),m('gold')))
        n=nrm(cam(pose.get('bkn',(.3,.3,.9))));TR=frame(cam(pose.get('bkup',(.15,1,-.3))),n);bw,bh=4.1,5
        c=L_+n*1.1+V(.3,1.8,0)
        def bm(q):
            r=np.abs(q[...,2])<.75;em=(np.hypot(q[...,0],q[...,1]))<1.5;cr=(np.abs(q[...,0])>bw-1.1)&(np.abs(q[...,1])>bh-1.1);return np.where(r,m('page'),np.where(em|cr,m('gold'),m('teal')))
        a(B(c,(bw,bh,1.4),.25,bm,TR))
    return P_
POSE={
'chibi':{'melee':dict(R=('c',-.62,-.62,.35),L=('c',.42,-.42,.75),sword=(-.55,-.8,.25),lead=-1),'ranged':dict(R=('c',-.5,-.75,.3),L=('c',.98,-.2,.3),bow=(.12,1,.05),lead=-1,arrow=(.35,-1,.2)),'magic':dict(R=('c',-.85,-.05,.35),L=('c',.4,-.45,.75),wand=(-.3,1,.1),wl=8)},
'blend':{'melee':dict(R=('c',-.62,-.6,.35),L=('c',.5,-.38,.7),sword=(-.72,-.62,.3),crouch=1.6,lead=-1,cz=7),'ranged':dict(R=('c',-.42,-.8,.3),L=('c',.92,-.22,.3),bow=(.14,1,.05),crouch=1.6,lead=-1,arrow=(.3,-1,.2)),'magic':dict(R=('c',-.8,.0,.4),L=('c',.42,-.42,.7),wand=(-.28,1,.1),wl=10)},
'lean':{'melee':dict(R=('c',-.5,.28,.45),L=('c',.75,-.25,.5),sword=(-.55,.85,.05),crouch=4,lean=2.4,lead=-1,cz=11,blade=22,hR=(-.8,.1,-.6),shn=(.55,.08,.85)),'ranged':dict(R=(-.25,.1,.18),L=(.1,.04,1.05),bow=(0,1,.05),draw=1,crouch=3,lead=-1,bl=16,hR=(-.9,.2,-.5),bn=(1,0,.1)),'magic':dict(R=('c',.95,.12,.3),L=('c',-.5,-.45,.7),wand=(.8,.6,.1),crouch=1.5,lead=-1,lean=1.2,wl=10)}}
POSE['action']={'melee':dict(R=('c',-.8,.42,.3),L=('c',.8,-.25,.5),sword=(-.35,1,.05),crouch=2.4,lean=1.8,lead=-1,cz=9,blade=20,hR=(-.8,-.2,-.6),shn=(.5,.08,.85)),'ranged':dict(R=(-.4,-.2,.25),L=(.12,-.22,1.08),bow=(0,1,.05),draw=1,crouch=2,lead=-1,bl=14,hR=(-.9,.1,-.5),bn=(1,0,.1)),'magic':dict(R=('c',1.05,-.3,.3),L=('c',-.45,-.55,.6),wand=(.75,.65,.1),crouch=1,lead=-1,lean=1.0,wl=9)}
VIEW={'action':dict(yaw=50,tilt=10,scale=1.4),'chibi':dict(yaw=30,tilt=12,scale=1.5),'blend':dict(yaw=38,tilt=10,scale=1.38),'lean':dict(yaw=58,tilt=7,scale=1.25)}
PR={'action':D_,'chibi':A_,'blend':B_,'lean':C_}
def sprite(cls,ver,W=104,H=96,yaw=None,**kw):
    p=PR[ver];vw=dict(VIEW[ver]);
    if yaw is not None:vw['yaw']=yaw
    pr=build(cls,p,POSE[ver][cls],vw['yaw']);t=np.radians(vw['tilt'])
    oy=-H/2+9;om,oz,ov=render(pr,W=W,H=H,oy=oy,**vw);kw.setdefault('bold',BOLD[ver]);kw.setdefault('thr',THR.get(ver,(.36,.5,.68,.88)));return paint(om,oz,ov,RAMP,FLAT,**kw)
MUTE=lambda c,t:c
THR={'lean':(.40,.55,.76,.96)}
BOLD={'chibi':True,'action':True,'blend':False,'lean':True}
if __name__=='__main__':
    from PIL import ImageDraw,ImageFont
    import os,glob
    f=lambda n:ImageFont.truetype(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0],n)
    VER=[('chibi','1. Big head','Closest to your knight'),('action','2. Big head, action pose','Knight body, ninja moves'),('blend','3. Halfway','An even mix of both'),('lean','4. Tall','Closest to the ninja pack')]
    O='/mnt/project-files/design/class-sprites/3d-versions/';os.makedirs(O+'game-size',exist_ok=True)
    X0,Y0,CW,RH=330,90,400,372;sh=Image.new('RGBA',(X0+3*CW+10,Y0+4*RH+20),(128,130,138,255));d=ImageDraw.Draw(sh)
    for c,t in enumerate(('Melee','Ranged','Magic')):d.text((X0+c*CW+CW/2,48),t,font=f(34),fill='#1a1424',anchor='mm')
    for r_,(v,t,u) in enumerate(VER):
        y=Y0+r_*RH
        if r_%2==0:d.rectangle((0,y,sh.width,y+RH),fill=(140,142,150,255))
        w=t.split(', ');d.text((24,y+RH/2-(38 if len(w)>1 else 20)),(',\n').join(w),font=f(30),fill='#1a1424',anchor='lm' if len(w)==1 else None);d.text((24,y+RH/2+(44 if len(w)>1 else 18)),u,font=f(18),fill='#2c2838',anchor='lm')
        for c,k in enumerate(('melee','ranged','magic')):
            im=sprite(k,v);n=f"{t.split('.')[0]}-{v if v!='chibi' else 'big-head'}-{k}.png".replace('blend','halfway').replace('lean','tall').replace('action','big-head-action')
            im.save(O+'game-size/'+n);b=im.resize((416,384),0);b.save(O+n);sh.paste(b,(X0+c*CW-8,y-6),b)
    sh.convert('RGB').save(O+'compare-all-versions.png');sh.convert('RGB').save('/tmp/cmp.png')
