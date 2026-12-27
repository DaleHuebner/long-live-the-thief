from kit import *
def singer():   # Starbrook sings when the lamps come back
    f=Fig(38,crouch=.3,lean=.2,step=1.6);a=f.a;top,wa,H=f.top,f.wa,f.H;shoes(f,'hideD','strap');LR=np.linalg.norm(wa+V(0,1,0)-V(0,4.4,0))
    for k in(-1,1):a(C(V(k*3.0,3,f.foot[k][2][2]),V(k*2.6,8,f.foot[k][2][2]),lb*.95,lb,m('page')))
    skirt(f,lambda q:WH(q[...,1]<-LR/2+1.2,m('must'),WH((q[...,1]<-LR/2+3.2)&(q[...,1]>-LR/2+2.2),m('leaf'),m('clay'))),4.4,8.6,9,.7);torso(f,'page')
    a(K(top+V(0,-T*.34,.3),wa+V(0,.4,.3),ch*.88,ws*1.05,lambda q:WH((np.abs(np.abs(q[...,0]*2+q[...,1]*.0))<.4)&(np.sin(q[...,1]*2.6)>-.2),m('must'),m('leafD')),0,0,.80))
    for k in(-1,1):a(C(top+V(k*3.0,.3,1.4),top+V(k*2.9,-T*.40,ch*.74),.8,.8,m('leafD')))
    belt(f,'must',None);neck(f,'skin')
    # lute held across the body
    c=wa+f.cam((-1.5,3.2,8.6));ax=nrm(f.cam((.86,.50,.10)));R=frame(ax,f.cam((-.05,.15,1)))
    body_=blob([E(c,(4.4,4.9,2.4),0,R),E(c+ax*3.6,(2.7,3.0,1.9),0,R)],2.2,'wood');a(body_,E(c+R@V(0,.2,1.7),(3.7,4.3,1.0),m('must'),R),E(c+R@V(0,1.0,2.45),(1.25,1.25,.45),m('dark'),R),B(c+R@V(0,-2.6,2.7),(1.5,.35,.35),.15,m('strap'),R))
    a(B(c+ax*10.6,(.75,5.6,.55),.25,m('hideD'),R),B(c+ax*17.0+R@V(0,0,-.7),(1.15,1.7,.55),.3,m('strap'),R@rot(0,25)))
    for s in(-1,1):
        for t in(16.2,17.6):a(C(c+ax*t+R@V(s*.9,0,-.5),c+ax*t+R@V(s*2.1,0,-.5),.36,.42,m('gold')))
    for x in(-.42,.42):a(C(c+R@V(x,-2.6,3.0),c+ax*15.5+R@V(x*.8,0,.75),.13,.13,m('string')))
    for k,t in((-1,c+R@V(.4,-.6,3.6)),(1,c+ax*11.6+R@V(-.2,0,.9))):
        S=V(k*sw*.94,f.shY-1.8,f.lean*.8);h=t;el=ik(S,h,AL*1.08,(k*.9,-.9,-.2));u=nrm(h-el);a(blob([C(S,el,lb*1.45,lb*1.35,0),C(el,el+(h-el)*.45,lb*1.3,lb*1.15,0)],1.,'page'),K(el+(h-el)*.42,el+(h-el)*.58,lb*1.18,lb*.9,m('must')),C(el+(h-el)*.5,h,lb*.76,lb*.62,m('skin')));f.hand(h,ax if k>0 else f.cam((.3,1,0)),R[:,2],'skin',1.25)
    face(f,'irisM','hairO',closed='up',opened=1.1,lip='lipR',brows=(.4,.6));f.cap(1.08,rh*.3,ry*.34,'hairO');hsheet(f,'hairO',-.55,66)
    for q in((-46,-.05,-.10,.23),(-22,-.2,.14,.26),(4,.28,.06,.26),(30,.24,.12,.24),(50,.1,-.1,.2)):f.lock(*q,'hairO',.46,.72)
    for k in(-1,1):braid(f,'hairO',[(k*.85,-.35,-.25),(k*1.12,-.85,.05),(k*1.05,-1.45,.35),(k*1.0,-1.95,.45)] if k<0 else [(k*.85,-.35,-.25),(k*1.1,-.8,-.1),(k*1.08,-1.35,.0),(k*1.05,-1.8,.0)],1.5,7,'leaf')
    for i in range(9):   # flower crown
        t=2*np.pi*i/9+.2;p=H+V(np.sin(t)*rh*1.0,ry*.62+.0*np.cos(t),np.cos(t)*rh*1.0-.3);o=V(np.sin(t),.45,np.cos(t));a(plate(p+nrm(o)*.6,frame((0,1,0),o),star_poly(5,1.75,1.0),.35,('page','bloom','must')[i%3]),E(p+nrm(o)*1.1,(.55,.55,.55),m('star')))
    a(torus(H+V(0,ry*.60,-.3),rh*1.0,.55,'leaf'))
    return f.P,dict(W=230)
def miner():   # Bellridge: big beard, candle on the helmet, the town bell in one hand
    f=Fig(38,crouch=1.0,lean=.4,step=2.4,stance=4.8);stand(f,.8);a=f.a;top,wa,H=f.top,f.wa,f.H;legs(f,'navy','hideD','strap',.55,wide=1.15);torso(f,'hide',1.12)
    a(K(wa+V(0,.8,0),wa+V(0,-4.4,0),ws*1.24,ws*1.42,m('navy'),0,0,.86),K(top+V(0,-T*.36,.5),wa+V(0,-.2,.5),ch*.82,ws*1.18,m('navy'),0,0,.92));belt(f,'strap','brass',1.12,.1)
    for k in(-1,1):a(C(top+V(k*3.0,.6,1.2),top+V(k*2.7,-T*.40,ch*.86),.8,.8,m('navy')),E(top+V(k*2.7,-T*.42,ch*.94),(.6,.6,.45),m('brass')))
    pk=wa+V(.2,3.2,ws*1.18);a(B(pk,(1.9,1.4,.5),.35,m('navy')))
    neck(f,'skin')
    h,u,_=arm_(f,-1,(-.66,-.14,.52),'hide','skin',cuff='strap',ct=None,w=1.12);d=nrm(f.cam((-.62,1,-.30)));f.hand(h,d,f.cam((.3,0,1)),'hideD',1.45);a(C(h-d*7.0,h+d*15.0,.72,.72,m('wood')));pt=h+d*14.0;pr=nrm(f.cam((1,.48,.0)));q=[pt+pr*x-d*(x*x*.035) for x in np.linspace(-9.5,9.5,9)]
    a(*[C(q[i],q[i+1],.35+1.15*np.sin(np.pi*i/8)**.7,.35+1.15*np.sin(np.pi*(i+1)/8)**.7,m('steel')) for i in range(8)],B(pt,(1.35,1.5,1.35),.4,m('steelD'),frame(d,pr)))
    h,u,_=arm_(f,1,(.40,-.34,.66),'hide','skin',cuff='strap',ct=None,w=1.12);f.hand(h,V(0,1,0),f.cam((-.1,0,1)),'hideD',1.45)
    b=h-V(0,1.8,0);a(C(h+V(0,1.4,0),b-V(0,1.0,0),.62,.62,m('wood')),K(b-V(0,1.0,0),b-V(0,6.2,0),1.7,3.4,lambda q:WH(np.abs(q[...,1]+1.1)<.3,m('gold'),m('brass')),0,0,1,0,1.5),torus(b-V(0,6.2,0),3.45,.6,'brass'),E(b-V(0,1.1,0),(1.75,.8,1.75),m('brass')),E(b-V(0,7.0,0),(1.0,1.0,1.0),m('strap')))
    face(f,'irisB','hairO',nose=1.7,brows=(.1,.1),nar=.8,smile=.2);f.beard('hairO',.6)
    for p in f.P:
        if not callable(p.mat) and p.mat==m('tacheM'):p.mat=m('hairO')
    for k in(-1,0,1):a(C(H+V(k*2.4,-ry*.95,rh*.72),H+V(k*1.6,-ry*(1.75-.18*abs(k)),rh*.80),2.0,.4,m('hairO')))
    for k in(-1,1):a(*[C(H+V(k*x0,-ry*y0,rh*z0),H+V(k*x1,-ry*y1,rh*z1),r0,r1,m('hairO')) for x0,y0,z0,x1,y1,z1,r0,r1 in((.3,.47,1.04,2.2,.58,.98,.75,.7),(2.2,.58,.98,3.9,.50,.80,.7,.2))])
    f.cap(1.06,rh*.1,ry*.2,'hairO');a(blob([E(H+V(0,ry*.50,-.3),(rh*1.16,ry*.78,rh*1.16),0)],1,'brass'));a(torus(H+V(0,ry*.44,-.2),rh*1.14,.9,'brass'))
    f.P[-2]=P(f.P[-2].c,None,f.P[-2].rad,(lambda e:lambda q:np.maximum(e(q),-(q[...,1]+.6)))(f.P[-2].f),f.P[-2].mat,.7)
    a(B(H+V(0,ry*.95,rh*1.02),(1.6,1.0,.9),.3,m('strap')));a(*candle(H+V(0,ry*1.02,rh*1.10),2.6,.95))
    return f.P,dict(W=240,H=212)
def weaver():   # Threadwell's eldest weaver: needles in her bun, Button's scarf still growing
    f=Fig(38,crouch=1.3,lean=1.2,step=1.2);a=f.a;top,wa,H=f.top,f.wa,f.H;shoes(f,'strap');LR=np.linalg.norm(wa+V(0,1,0)-V(0,2.2,0))
    def sk(q):
        y=q[...,1]+LR/2;an=np.arctan2(q[...,0],q[...,2]);z=np.abs(((an*6/np.pi*2)%2)-1);return WH(y<1.0,m('thread'),WH(np.abs(y-3.4-z*1.5)<.45,m('silk'),WH(np.abs(y-6.2-z*1.5)<.4,m('thread'),m('veil'))))
    skirt(f,sk,2.2,8.6,9,.55);torso(f,'veil');belt(f,'silkD',None);neck(f,'face');shawl(f,lambda q:0,'silk') if False else None
    a(K(top+V(0,1.5,.1),top+V(0,-T*.52,.3),lb*1.5,sw*1.18,lambda q:WH(q[...,1]<-T*.26+.6,m('thread'),WH((np.abs(((q[...,0]+q[...,1])*.8)%2-1)<.24)|(np.abs(((q[...,0]-q[...,1])*.8)%2-1)<.24),m('silkD'),m('silk'))),8,.35,.88,.8,.75),E(top+V(0,-T*.16,sw*.80),(1.1,1.1,.6),m('gold')))
    P2=[]
    ha=top+f.cam((.6,-7.4,10.4));hb=top+f.cam((6.0,-7.0,9.4))
    for k,h in((-1,ha),(1,hb)):
        S=V(k*sw*.94,f.shY-1.8,f.lean*.8);el=ik(S,h,AL*1.05,(k*.9,-.9,-.2));u=nrm(h-el);a(blob([C(S,el,lb*1.2,lb*1.05,0),C(el,h-u*1.4,lb*1.05,lb*.9,0)],1.,'veil'),K(h-u*2.4,h-u*1.0,lb*1.1,lb*1.18,m('silk')));f.hand(h,f.cam((-k*.6,.8,0)),f.cam((0,0,1)),'skin',1.2)
        d=nrm(f.cam((-k*.75,.85,.12)));a(C(h-d*3.0,h+d*7.4,.36,.30,m('bone')),E(h-d*3.2,(.7,.7,.7),m('gem')))
    sc=(ha+hb)/2+f.cam((0,1.6,1.1));RR=frame(f.cam((0,1,-.05)),f.cam((0,.05,1)))
    a(plate(sc,RR,[(-2.5,1.0),(2.5,1.0),(2.6,-13.4),(-2.6,-13.4)],.5,lambda q,d:WH(np.floor((-q[...,1]+20)/2.7).astype(int)%2==0,m('red'),m('must')),lambda x,y:-.5*np.sin(y*.45)))
    yb=wa+f.cam((-7.4,-3.2,4.6));a(B(yb-V(0,2.0,0),(3.6,2.2,2.7),1.0,m('hide'),rot(-30)),torus(yb+V(0,.1,0),3.3,.5,'hideD'),E(yb+f.cam((-1.3,1.6,.6)),2.2,lambda q:WH(np.sin((q[...,0]+q[...,1]*.7)*3.4)>.55,m('redD'),m('red'))),E(yb+f.cam((1.7,1.3,.2)),1.9,lambda q:WH(np.sin((q[...,0]-q[...,1]*.7)*3.4)>.55,m('hide'),m('must'))))
    a(*tube([yb+V(-1.8,2.6,0),top+V(-sw*1.05,-6.5,3.0),top+V(-sw*.72,-T*.12,4.4)],[.55,.55,.55],'strap',7))
    face(f,'irisM','hairG',smile=.45,brows=(.5,.35),nar=.7)
    for k in(-1,1):   # round glasses
        t=np.radians(23);c=H+V(np.sin(t)*k*rh*.88,-ry*.17,np.cos(t)*rh*.98+.25);a(torus(c,1.85,.24,'gold',rot(k*23)@V(0,0,1)))
    a(C(H+V(-.95,-ry*.13,rh*1.06),H+V(.95,-ry*.13,rh*1.06),.24,.24,m('gold')))
    b=updo(f,'hairG',(0,1.0,-.72),.50,1.08)
    for q in((-30,-.55,.30,.2),(-6,-.45,.42,.2),(18,.5,.40,.2),(38,.35,.2,.2)):f.lock(*q,'hairG',.74,.7)
    for s in(-1,1):d=nrm(f.cam((s*.9,.62,.1)));a(C(b-d*6.4,b+d*6.8,.36,.36,m('bone')),E(b+d*7.2,(.85,.85,.85),m('thread' if s>0 else 'gem')))
    return f.P,dict()
def chandler():   # Dimwick's candle maker, hat full of lit candles against the dark
    f=Fig(38,crouch=.2,lean=.5,step=1.8,stance=3.6);stand(f);a=f.a;top,wa,H=f.top,f.wa,f.H;legs(f,'dark','hideD','strap',.55,wide=.9);LR=np.linalg.norm(wa+V(0,1,0)-V(0,5.2,-.6))
    coat(f,'vcape','vglow',4.6,7.0,1.1,1.12,inside='night',grow=1.5,amp=.35);torso(f,'vcape');a(K(top+V(0,-T*.2,.6),wa+V(0,.8,.8),ch*.55,ws*.62,m('paleD'),0,0,1.1));belt(f,'strap','steelD');neck(f,'faceT')
    shawl(f,'vsteelD','vglow',low=.40,wide=1.14)
    h,u,_=arm_(f,-1,(-.56,-.02,.62),'vcape','skinT',cuff='strap',ct=None);f.hand(h,f.cam((1,.1,0)),f.cam((0,.4,1)),'skinT',1.3);s=h+f.cam((.1,1.7,.4));a(K(s+V(0,.5,0),s+V(0,-.3,0),2.9,1.7,m('brass')),torus(s+f.cam((-3.2,.1,0)),.95,.3,'brass',f.cam((0,0,1))));a(*candle(s+V(0,.3,0),4.0,1.15,1.35))
    h,u,_=arm_(f,1,(.46,-.46,.62),'vcape','skinT',cuff='strap',ct=None);d=nrm(f.cam((.30,1,.1)));f.hand(h,d,f.cam((0,.1,1)),'skinT',1.3)
    a(C(h-d*2.0,h+d*5.2,.42,.42,m('brass')),K(h+d*5.6+f.cam((1.2,1.2,0)),h+d*5.6+f.cam((1.2,-1.8,0)),.45,1.75,m('brass'),0,0,1,0,1.4),C(h+d*5.0,h+d*5.6+f.cam((1.2,1.0,0)),.42,.42,m('brass')))   # candle snuffer
    face(f,'irisG','hairB','faceT',smile=.15,nose=1.3,brows=(.55,.2));f.cap(1.06,rh*.2,ry*.3,'hairB');hsheet(f,'hairB',-.7,70)
    for q in((-46,-.02,-.2,.22),(-22,-.2,.04,.24),(6,.2,.0,.24),(34,.2,.02,.22)):f.lock(*q,'hairB',.42,.74)
    hb,up,Rm=brimhat(f,'vsteelD','vglow',1.80,.62,.86,(-7,2),.06,'vcape',.50)
    for t,r,l in((196,1.42,3.0),(262,1.45,4.4),(305,1.42,2.6),(352,1.40,3.8),(45,1.42,2.8),(95,1.45,4.0)):t=np.radians(t);p=hb+Rm@V(np.sin(t)*rh*r,.0-.006*(rh*r)**2+.2,np.cos(t)*rh*r);a(*candle(p,l,.95,1.0))
    a(*candle(hb+up*ry*.62+V(0,1.0,0),4.0,1.2,1.25))
    return f.P,dict(H=212)
def glassmaker():   # Afterglow: she blows the lamps the Crown keeps draining
    f=Fig(38,crouch=.5,lean=.3,step=2.4,stance=4.2);stand(f,.8);a=f.a;top,wa,H=f.top,f.wa,f.H;legs(f,'emclothD','hideD','strap',.5,wide=1.05);torso(f,'must')
    LK=9.;a(K(wa+V(0,.8,.4),wa+V(0,-8.2,.6),ws*1.16,ws*1.62,lambda q:WH(ang(q)<1.15,WH((ang(q)>1.02)|(q[...,1]<-3.6),m('strap'),m('hide')),m('must')),6,.35,.92,.3),K(top+V(0,-T*.26,.6),wa+V(0,.4,.5),ch*.66,ws*.96,m('hide'),0,0,.98));belt(f,'strap','brass')
    for k in(-1,1):a(C(top+V(k*2.6,.5,1.6),top+V(k*2.7,-T*.29,ch*.82),.62,.6,m('strap')))
    for x,c in((3.4,'g_sun'),(-3.6,'glassb')):p=wa+V(x,-2.4,ws*.98);a(E(p,(1.5,1.7,1.4),m('glassb')),K(p+V(0,2.2,0),p+V(0,1.2,0),.6,.85,m('brass')))
    neck(f,'skinD');a(K(top+V(0,1.2,.2),top+V(0,-1.6,.35),lb*1.35,sw*.70,m('emcloth'),6,.25,.88,0,.8))
    h,u,_=arm_(f,-1,(-.62,-.16,.58),'must','skinD',cuff='emcloth',short=True);f.hand(h,V(0,1,0),f.cam((.2,0,1)),'hideD',1.45);a(*lantern(h-V(0,.8,0),1.25,lit=False))
    h,u,_=arm_(f,1,(.42,-.14,.68),'must','skinD',cuff='emcloth',short=True);d=nrm(f.cam((.42,1,.15)));f.hand(h,d,f.cam((-.1,0,1)),'hideD',1.45);a(C(h-d*13.0,h+d*8.5,.5,.5,m('steel')),blob([E(h+d*12.6,(3.7,3.9,3.7),0,frame(d,f.cam((0,0,1)))),E(h+d*9.4,(1.5,1.9,1.5),0,frame(d,f.cam((0,0,1))))],1.6,lambda q:WH((q@d)>14.2+(h@d)-0*q[...,0],m('ember'),m('pouch'))),E(h+d*13.2+f.cam((-1.2,.9,2.9)),(.95,1.3,.8),m('g_em2')))
    face(f,'irisY','hairB','faceD',smile=.5,lip='lipD',brows=(1.6,1.5),nar=.8);f.cap(1.0,-rh*.15,ry*.80,'hairB')
    # smooth head wrap, close to the head, tied at the back of the neck
    f.cap(1.14,rh*.20,ry*.52,lambda q:WH(np.abs(np.sin(q[...,1]*.62-q[...,2]*.42+.5))<.16,m('must'),m('emcloth')),(0,.25,-.25))
    kn=H+V(0,-ry*.30,-rh*1.16);a(E(kn,(1.4,1.2,1.0),m('emcloth')))
    for x,l in((-.8,6.2),(.5,5.0)):a(plate(kn+V(x,-.2,-.3),frame((x*.35-.25,-1,-.30),(0,.1,-1)),leaf_poly(l,1.35),.35,'emcloth'))
    for k in(-1,1):a(torus(H+V(k*rh*.99,-ry*.48,-.3),1.1,.3,'gold',(1,0,.3)))
    fb_=lambda q:np.maximum(E((0,0,0),(rh*1.085,ry*1.20,rh*1.085),0).f(q),np.abs(q[...,1]-ry*.50+q[...,2]*.10)-.85)
    a(F(H+V(0,.25,-.25),None,rh*1.3,fb_,m('must'),.6))
    return f.P,dict(W=230,H=212)
def lookout(item='torch'):   # Longshot: lives on the edge of the pit, never without rope, goggles and a spyglass
    f=Fig(38,crouch=.9,lean=.5,step=3.0,stance=4.4);stand(f,1.2);a=f.a;top,wa,H=f.top,f.wa,f.H;legs(f,'starmD','strap','hide',.62,'strap');torso(f,'night')
    a(K(top+V(0,-T*.05,.1),wa+V(0,-1.8,.1),ch*1.02,ws*1.32,lambda q:WH((np.abs(q[...,0])<1.15)&(q[...,2]>0),m('silkD'),WH((np.abs(q[...,0])<1.9)&(q[...,2]>0),m('brass'),WH(q[...,1]<-4.6,m('brass'),m('starm')))),0,0,.78));belt(f,'hideD','brass',1.12,.6);neck(f,'skinT')
    pt=sash(f,(-ch*.86,-.4,ch*.30),(ws*1.05,1.6,ws*.62),1.45,'hide',2.3)
    for j in range(15):t=j/14;p=pt(t);a(torus(p,1.42,.34,'sand' if j%2 else 'sandD',nrm(pt(min(t+.05,1.05))-pt(max(t-.05,-.05)))))
    q=wa+V(ws*1.2,1.0,ws*.5);a(torus(q+V(.4,-2.8,.6),3.0,.85,'sand',(.75,0,1)),torus(q+V(.9,-2.8,1.0),2.7,.75,'sandD',(.75,0,1)))
    if item=='torch':   # a burning torch, held up to see into the pit
        h,u,_=arm_(f,-1,(-.72,.06,.46),'silkD','skinT',cuff='hide',ct=None);d=nrm(f.cam((-.16,1,.05)));f.hand(h,d,f.cam((.2,0,1)),'hideD',1.4)
        a(C(h-d*5.6,h+d*7.4,.72,.95,m('wood')),K(h+d*10.6,h+d*6.6,1.95,1.35,m('hideD')),torus(h+d*7.2,1.5,.42,'brass',d),torus(h+d*10.4,1.95,.45,'brass',d));b=h+d*11.0
        a(body([(*(b+V(0,.6,0)),2.2),(*(b+V(0,3.0,0)),2.6),(*(b+V(0,6.4,0)+f.cam((-.7,0,0))),1.5),(*(b+V(0,10.0,0)+f.cam((-2.0,0,0))),.12)],'ember',.8,12),E(b+f.cam((.1,2.2,2.2)),(1.35,1.9,1.1),m('g_em2')))
    else:   # a signal flag
        h,u,_=arm_(f,-1,(-.66,.10,.50),'silkD','skinT',cuff='hide',ct=None);d=nrm(f.cam((-.22,1,.05)));f.hand(h,d,f.cam((.2,0,1)),'hideD',1.4)
        a(C(h-d*7.0,h+d*19.0,.6,.55,m('wood')),E(h+d*19.6,(1.0,1.0,1.0),m('brass')))
        a(plate(h+d*18.0,frame(d,f.cam((0,0,1))),[(0,.4),(-13.5,-.6),(-12.6,-9.4),(0,-8.6)],.4,lambda q,e:WH((np.abs(q[...,0]+6.4)/2.6)**.75+(np.abs(q[...,1]+4.5)/3.2)**.75<1,m('star'),WH(e>-1.0,m('must'),m('red'))),lambda x,y:.9*np.sin(x*.55)))
    h,u,_=arm_(f,1,(.44,.10,.66),'silkD','skinT',cuff='hide',ct=None);d=nrm(f.cam((.92,.42,.25)));f.hand(h,d,f.cam((0,.1,1)),'hideD',1.35)
    a(C(h-d*5.2,h-d*1.0,1.05,1.1,m('hide')),K(h+d*4.6,h-d*1.4,1.45,1.3,m('brass')),K(h+d*8.6,h+d*4.2,1.95,1.65,m('hide')),torus(h+d*8.5,1.95,.4,'brass',d),E(h+d*8.7,(1.7,.5,1.7),m('g_blue2'),frame(d,(0,1,0))),torus(h+d*4.4,1.7,.35,'brass',d))
    a(P(top+V(0,1.2,.6),frame((0,1,.15),(0,0,1)),8,lambda q:(np.hypot(np.hypot(q[...,0],q[...,2]/.95)-4.4,q[...,1])-1.75)*.85,m('red'),.7));a(*tube([top+V(-3.0,.8,-3.6),top+f.cam((-9.0,-1.0,-4)),top+f.cam((-13.5,2.2,-5)),top+f.cam((-17.0,.4,-5))],[1.6,1.7,1.5,.2],'red',12))
    face(f,'irisR','hairC','faceT',smile=.7,nar=.82,brows=(.5,.35));f.mop('hairC')
    gy=ry*.50   # goggles pushed up into the hair
    a(torus(H+V(0,gy,-.1),rh*1.20,.78,'strap',(0,1,.10)))
    for k in(-1,1):t=np.radians(k*21);n_=V(np.sin(t),.30,np.cos(t));c=H+V(np.sin(t)*rh*1.24,gy+.2,np.cos(t)*rh*1.24);a(K(c+nrm(n_)*.9,c-nrm(n_)*.9,2.35,2.35,m('brass')),E(c+nrm(n_)*.9,(1.75,.5,1.75),m('g_blue'),frame(n_,(0,1,0))),E(c+nrm(n_)*1.25+rot(k*21)@V(-.5,.5,0),(.5,.5,.4),m('g_blue2')))
    return f.P,dict(W=250,H=212)
B_=dict(singer=singer,miner=miner,weaver=weaver,chandler=chandler,glassmaker=glassmaker,lookout=lookout,lookoutflag=lambda:lookout('flag'))
