# Greyfog Ridge: enemies for levels 11 to 20
from mob import *
def bear():
    yaw=40;cm=cam(yaw);P_=[]
    # rearing up on its hind legs, slabs of ridge stone on its back
    b=blob([E((0,28,-1),(14.5,14.5,12.5),0),E((0,46,0),(13.5,13.5,11.5),0),E((0,57,1.5),(11.5,8.5,9.5),0)],5,'furD');P_.append(b)
    P_.append(shell(b,.7,lambda p:np.maximum((np.hypot(p[...,0]/8.4,(p[...,1]-39)/18.5)-1)*6,2-p[...,2]),'fur'))
    for k in(-1,1):
        P_+=[blob([C(V(k*8.5,24,0),V(k*12.0,14,5),8.4,6.0,0),C(V(k*12.0,14,5),V(k*10.5,4,1.5),5.6,4.6,0)],2.5,'furD')]+paw(V(k*11.0,0,3.5),4.6,'furD','bone',(k*.15,0,1),3,3.0)
    H=V(0,67,7);P_.append(blob([E(H,(9.2,8.4,8.6),0),E(H+V(0,-3.2,4),(7.2,5.2,5.6),0),C((0,58,2),H,9.0,7.0,0)],2.5,'furD'))
    P_.append(blob([C(H+V(0,-1.2,7),H+V(0,-1.4,13.2),4.2,3.2,0)],1,'fur'));P_.append(E(H+V(0,.6,16.2),(2.3,1.7,1.4),m('black')))
    P_.append(blob([C(H+V(0,-6.6,5.5),H+V(0,-8.6,11.0),3.3,2.4,0)],1,'fur'));P_.append(blob([C(H+V(0,-4.6,7),H+V(0,-5.4,12.2),3.0,2.2,0)],1,'maw'))
    for k in(-1,1):
        P_+=[E(H+V(k*8.0,6.6,-1.5),(3.7,3.7,2.2),m('furD'),rot(k*20)),E(H+V(k*8.1,6.4,.2),(2.1,2.1,1.2),m('fur'),rot(k*20)),E(H+V(k*4.4,2.2,7.6),(1.5,1.3,1.1),m('g_fog'),rot(k*22)),E(H+V(k*4.5,2.0,8.6),(.6,.9,.5),m('black'),rot(k*22)),C(H+V(k*6.6,4.9,5.6),H+V(k*2.2,3.4,8.9),1.35,1.05,m('furD'))]
        P_+=[C(H+V(k*2.0,-3.8,14.0),H+V(k*2.0,-6.6,14.2),.75,.12,m('bone')),C(H+V(k*1.7,-7.2,12.4),H+V(k*1.7,-4.8,12.6),.65,.12,m('bone'))]
    # arms raised, claws out
    for k,p,pl in((-1,(-12,11,9),(-.8,-.9,-.3)),(1,(14,13,5),(.8,-.8,-.2))):
        S=V(k*12.5,56,1);h=S+cm(*p);A,el,u=arm(S,h,10.8,pl,5.6,'furD',4.4);f=nrm(cm(.55,-.35,.75));P_+=[A,blob([E(h+u*1.2,(5.0,5.0,4.8),0)]+[E(h+u*2.6+f*3.0+cm((i-1.5)*2.7,-abs(i-1.5)*.5,-(i-1.5)*1.2),(1.9,1.9,1.9),0) for i in range(4)],1.3,'furD')]
        for i in range(4):b0=h+u*2.4+f*4.2+cm((i-1.5)*2.7,-abs(i-1.5)*.5,-(i-1.5)*1.2);P_+=tube([b0,b0+f*3.0+V(0,-1.0,0),b0+f*4.6+V(0,-4.4,0)],[1.15,.95,.1],'bone',5)
    for k in(-1,1):   # stone shoulder slabs
        P_+=[rock(V(k*13.0,61.5,-3),8.2,'slate',31+k,(1,.8,1)),rock(V(k*8.6,67.0,-8.5),5.6,'slateD',35+k,(1,1.1,1))]
    P_+=[rock(V(-14.5,43,-9.5),6.6,'slateD',41,(.8,1.1,1)),rock(V(-13.0,28.0,-9.5),6.0,'slate',44,(.8,1,1))]
    P_=scale(P_,.90);fx=[];c=V(0,48,0)+cm(47,0,12)
    for dx,dy,a in((0,0,1),(22,-9,-1)):
        for i in range(3):
            p=c+cm(dx+(i-1)*6.4,dy,0);fx+=swoosh(p-cm(17*a,0,0),cm,21,-44*1,44,1.5,'g_fog') if a>0 else swoosh(p+cm(13,0,0),cm,21,136,224,1.5,'g_fog')
    return P_,fx,dict(yaw=yaw,W=220,H=250,ox=0,fox=-50)
def spitter():
    yaw=48;cm=cam(yaw);P_=[]
    # a mountain llama with slabs for a saddle and a mouth full of pebbles
    pf=[E((0,31,6),(9.5,9.5,9),0),E((0,31,-8),(9.8,9.8,10),0)];
    for i in range(46):
        u=1-2*(i+.5)/46;t=i*2.39996;d=V(np.sqrt(1-u*u)*np.cos(t),u,np.sqrt(1-u*u)*np.sin(t));p=V(0,30.5,-1)+d*V(9.8,9.0,18);
        if p[1]>24:pf.append(E(p,3.4,0))
    P_.append(blob(pf,1.6,'sand'))
    nk=[(0,33,13,7.4),(0,43,18.5,6.0),(0,53,19.5,5.2),(0,61,20,5.0)];P_.append(body(nk,'sand',1.6,9))
    for i in range(9):t=2*np.pi*i/9;o=V(np.sin(t),0,np.cos(t));P_+=spike(V(0,41,17.5)+o*4.6,o*.55+V(0,-1,0),9.5,2.3,'sand',(0,-1,0),4)
    H=V(0,65,21);P_.append(blob([E(H,(5.8,5.8,6.2),0),C(H+V(0,-1,3),H+V(0,-2.4,9.6),4.4,3.3,0)],1.6,'sand'))
    for k in(-1,1):   # cheeks packed with stones
        P_+=[blob([E(H+V(k*4.6,-2.6,4.6),(3.9,3.9,4.2),0)],1,'sand'),E(H+V(k*4.9,1.9,3.6),(1.5,1.7,1.4),m('black')),E(H+V(k*5.3,2.3,4.6),(.55,.6,.5),m('g_fog')),C(H+V(k*5.7,4.1,1.8),H+V(k*3.0,3.5,6.0),.95,.75,m('sandD'))]
        P_+=tube([H+V(k*3.4,4.4,-1.5),H+V(k*5.0,9.5,-2.2),H+V(k*3.8,15.5,-.8)],[2.0,2.1,.25],'sand',9);P_.append(leaf(H+V(k*3.7,6.0,-.4),V(k*.18,1,.05),(k*.25,0,1),7.0,1.4,'snout',None,.02,.35))
    P_+=[E(H+V(0,-3.2,12.0),(2.5,2.4,1.8),m('snout')),E(H+V(0,-3.4,13.3),(1.35,1.45,.8),m('black')),E(H+V(0,-.3,12.0),(1.9,.9,1.0),m('sandD'))]
    for dx,l,dz in((-2.2,5.5,.2),(0,7.5,0),(2.2,5.5,.2)):P_.append(shard(H+V(dx,4.4,1.4),V(dx*.10,1,-.10),l,1.9,'slate',(0,0,1),.8))
    # stone slabs strapped over the back
    for z,h,s in((4.5,8.6,0),(-4,10.5,1),(-12.5,8.8,2)):
        P_.append(shard(V(0,37.5,z),V(0,1,-.22),h,5.2,'slate',(1,0,0),.55))
    w_=P_[0]
    for z in(5.5,-13.0):
        q=hug(w_,(0,30.6,z),(1,0,0),(0,1,.1),range(0,361,15),.35);P_+=[C(q[i],q[i+1],1.0,1.0,m('strap')) for i in range(24)]
    P_+=[rock(V(-11.8,33.0,-4),5.4,'slateD',51,(.75,1,1.1)),rock(V(11.8,33.0,-4),5.4,'slateD',52,(.75,1,1.1))]
    for k,z,s in((-1,9,3),(1,9,-2),(-1,-11,2),(1,-11,-3)):P_+=leg((k*5.2,25,z),(k*6.0,14.5,z+(1.2 if z>0 else 3.0)+s*.5),(k*5.8,4.0,z+s),2.2,'sand','hoof',1.0,1)
    P_+=[blob([E((0,34,-20),(3.0,4.0,3.0),0),E((0,30,-22),(2.2,3.2,2.2),0)],1,'sand')]
    P_=scale(P_,.86);fx=[];g0=flat(cm(0,0,8));hd=scale([E(H+V(0,-3.4,13.3),1,1)],.86)[0].c
    for i,(x,y,r) in enumerate(((44,52,4.4),(66,50,5.4),(88,39,4.8))):
        p=hd*V(1,0,1)*.6+cm(x-14,0,4);p[1]=y;fx+=[rock(p,r,'slate',60+i,(1.05,1,1))]+[dash(p-cm(r+1.5,(-1.5,.2,1.8)[i],0)+cm(0,dy,0),cm(1,(.35,0,-.45)[i],0),l,.6,'g_fog') for dy,l in((2,7),(-2,7))];fx.append(gring(p,r*1.35,.6))
    return P_,fx,dict(yaw=yaw,W=220,H=230,ox=-14,fox=-50)
def caller():
    yaw=36;cm=cam(yaw);P_=[]
    # a hooded herder whose long horn breathes fog
    P_.append(K((0,40,0),(0,4.5,0),5.0,13.2,lambda q:WH(q[...,1]<-14.6,m('fogD'),m('veil')),9,.9,.92,.4,.95))
    P_+=[puff(V(x,y,z),r,s,mt,6,.6) for x,y,z,r,s,mt in((-9.5,3.5,6,6.0,3,'fog'),(9,3.0,8.5,6.2,4,'fog'),(-1,2.8,13,6.2,6,'fog'),(-12,3.4,-6,5.4,5,'fogD'),(11,3.2,-5,5.6,7,'fogD'))]
    P_.append(cape(V(0,46,-4.2),V(-2,8,-14),7.0,14.5,'veilD','fogD',(0,.2,-1),1.6,6,3,1.2,seed=31,tw=1.0,curl=3.0))
    P_.append(blob([E((0,42,0),(6.8,8.0,5.2),0)],1,'veil'));P_+=[K((0,37,0),(0,34.4,0),6.2,6.6,m('strap'),0,0,.86),B((0,35.7,5.7),(1.5,1.4,.6),.3,m('brass'))]
    H=V(0,55.5,1.6);P_.append(E(H+V(0,-.6,1.2),(5.0,6.0,4.6),m('black')))
    for k in(-1,1):P_.append(E(H+V(k*2.2,-.2,5.4),(1.25,.95,.6),m('g_fog'),rot(k*20)))
    def hood(q):
        e=np.linalg.norm(q/V(7.2,7.8,7.4),axis=-1);d=(e-1)*7.0;t=np.clip((q[...,1]-2)/17,0,1);ax=np.stack([0*t,2+17*t,-3.0-7.5*t*t],-1);d2=(np.linalg.norm(q-ax,axis=-1)-(6.4*(1-t)**.8+.35))*.7;h=np.clip(.5+.5*(d-d2)/3,0,1);d=d+(d2-d)*h-3*h*(1-h);op=np.linalg.norm((q-V(0,-1.6,7.0))/V(5.2,6.4,6.6),axis=-1);return np.maximum(d,-(op-1)*5.0)
    P_.append(F(H,None,23,hood,lambda q:WH(np.linalg.norm((q-V(0,-1.6,7.0))/V(5.2,6.4,6.6),axis=-1)<1.15,m('fogD'),m('veil')),.55))
    P_.append(K((0,50.5,.4),(0,42.0,.2),4.6,10.4,lambda q:WH(q[...,1]<-3.0,m('fogD'),m('veil')),9,.5,.84,.3,.75));P_.append(E((0,47.6,6.8),(1.5,1.5,.9),m('brass')))
    # the horn: from the mouth to a wide bell resting on the ground
    a0=H+V(0,-3.4,5.4);pts=[a0,a0+cm(10,-7.5,7),a0+cm(24,-23,11),a0+cm(38,-40.5,14),a0+cm(47,-45.5,17),a0+cm(54,-37,23)];q=bez(pts,40);r=np.interp(np.arange(41),[0,20,34,40],[.9,1.6,2.8,5.6]);P_+=[C(q[i],q[i+1],r[i],r[i+1],m('bark')) for i in range(25)];P_.append(blob([C(q[i],q[i+1],r[i],r[i+1],0) for i in range(24,37)],.6,'bark'))
    for p in P_[-26:]:p.bn='horn'
    for i in(3,11,19,27,34):P_.append(torus(q[i],r[i]+.15,.65,'brass',q[i+1]-q[i-1]))
    bd=nrm(q[40]-q[36]);P_+=[K(q[36]-bd*.6,q[40],3.4,6.0,m('bark')),torus(q[40]-bd*.3,6.0,.95,'brass',bd),P(q[40]+bd*.1,frame(bd,cm(0,0,1)),6.5,lambda p:np.maximum(np.hypot(p[...,0],p[...,2])-5.3,np.abs(p[...,1])-.4)*.8,m('black'),.8)]
    for k,i in((-1,6),(1,12)):
        S=V(k*7.2,46.6,0);h=q[i];A,el,u=arm(S,h,9.2,(k*.9,-1,-.2),2.4,'veil');P_+=[A,K(el+u*1.0,h-u*1.4,2.7,4.0,lambda p:WH(p[...,1]<-2.0,m('fogD'),m('veil')))]+hand(h,q[i+1]-q[i-1],cm(0,.3,1),'paleD',1.35)
    fx=[];c=flat(q[40])
    for x,y,z,rr,s,mt in((15,9,-2,8,1,'fog'),(29,7,6,8.5,2,'fog'),(43,8,0,9.5,3,'fog'),(39,12,-5,9,8,'fog'),(59,6.5,5,8,4,'fog'),(24,20,-7,8,5,'fogD'),(40,22,-8,9.5,6,'fogD'),(56,18,-8,8,7,'fogD')):fx.append(puff(c+cm(x,0,z)*V(1,0,1)+V(0,y,0),rr,s+70,mt,6,.66))
    return P_,fx,dict(yaw=yaw,W=260,H=230,ox=-28,fox=-120)
def wolf():
    yaw=52;cm=cam(yaw);P_=[]
    # head low, back legs loaded: about to jump
    b=body([(0,34,17,8.6),(0,34.5,9,9.0),(0,34,0,7.6),(0,35,-9,6.8),(0,35,-18,7.2)],'slate',2,16);P_.append(b)
    P_.append(body([(0,29.5,14,6.2),(0,28.5,6,6.4),(0,30,-3,5.2)],'fogD',1.5,8))
    H=V(0,38,36);P_+=[body([(0,36,16,8.2),(0,38.5,25,7.0),(0,38,33,5.8)],'slate',1.5,8),blob([E(H,(6.0,5.6,6.0),0),C(H+V(0,-1.2,3),H+V(0,-3.2,12.0),3.7,2.3,0)],1.6,'slate'),blob([C(H+V(0,-4.0,2),H+V(0,-6.2,9.4),2.6,1.4,0)],1,'slate'),blob([C(H+V(0,-3.2,5),H+V(0,-5.0,11.0),2.0,1.3,0)],1,'maw'),E(H+V(0,-2.2,14.0),(1.6,1.3,1.1),m('black'))]
    for k in(-1,1):
        P_+=[E(H+V(k*3.9,1.0,4.6),(1.5,1.2,1.4),m('g_fog')),E(H+V(k*4.3,.9,5.4),(.55,.9,.6),m('black')),C(H+V(k*5.0,3.2,2.6),H+V(k*2.0,1.7,7.0),1.0,.75,m('slateD')),leaf(H+V(k*3.4,3.2,-1.4),V(k*.42,1,-.55),V(k*.35,.3,1),9.5,2.9,'slate','slateD',.04,.8)]
        for z,l in((11.6,3.0),(8.6,1.7)):P_.append(C(H+V(k*(2.7-z*.09),-2.9,z),H+V(k*(2.6-z*.09),-2.9-l,z+.2),.6,.1,m('bone')))
    # blood red mane, rows of long pointed locks
    sk=blob([p for q in (P_[0],P_[2]) for p in q.parts],2,'slate')
    for j,(z,n,l,lim) in enumerate(((7,9,10,.30),(13,12,12,.0),(19,13,13,-.35),(25,13,12,-.7),(30.5,12,9.5,-1))):
        for i in range(n):
            t=2*np.pi*(i+.5*(j%2))/n;o=V(np.sin(t),np.cos(t),0)
            if o[1]<lim:continue
            p=hug(sk,(0,35.5+max(z-20,0)*.2,z),o,(0,0,1),[0],-.8,22)[0];P_+=spike(p,o*.60+V(0,0,-1),l*(1 if o[1]>-.2 else .8),2.4,'red',(0,-.7,0),4)
    for i in range(5):P_+=spike(V(0,41.5-i*.25,2-i*4.6),V(0,.62,-1),8.0-i*.6,1.8,'red',(0,-.8,0),4)
    for k,z,s,f in((-1,15,5,1),(1,15,-2,1)):P_+=fore(k,6.0,z,31,2.9,'slate',s,'bone',1.25)
    for k,z,s in((-1,-17,2),(1,-17,-5)):P_+=hind(k,5.6,z,33,3.1,'slate',s,'bone',1.2)
    tl=[(0,37,-23,2.2),(0,38,-31,3.6),(0,34,-39,3.9),(0,27,-45,.3)];P_.append(body(tl,'slate',1.5,12));P_.append(body([(0,32.5,-41.0,3.3),(0,29.5,-43.5,2.4),(0,25,-46.5,.2)],'red',1.2,6))
    P_=scale(P_,.92);fx=[];c=V(0,4,0)+cm(38,0,8)
    q=bez([V(0,50,0)+cm(20,2,6),V(0,66,0)+cm(46,0,6),V(0,40,0)+cm(74,0,6),V(0,26,0)+cm(80,0,6)],24)
    for i in range(0,23,3):fx.append(C(q[i],q[i+1]+(q[i+1]-q[i])*.7,.5+i*.035,.55+i*.04,m('g_fog')))
    c=V(0,22,0)+cm(86,0,8)
    for s in(-1,1):   # a bite: two rows of teeth closing
        for i in range(5):x=(i-2)*5.0;fx.append(shard(c+cm(x,s*(11.5-abs(i-2)*1.2),0),cm(0,-s,0),9.0-abs(i-2)*1.3,2.2,'g_fog',cm(0,0,1),.5))
        fx+=swoosh(c+cm(0,s*1.5,0),cm,14,25 if s>0 else 205,155 if s>0 else 335,1.1,'g_fog',1.05,0,18,.82)
    return P_,fx,dict(yaw=yaw,W=290,H=190,ox=-6,fox=-60)
def quill():
    yaw=46;cm=cam(yaw);P_=[]
    b=blob([E((0,18,-3),(14,13.5,17),0),E((0,16,10),(10.5,10,10),0)],5,'furD');P_.append(b)
    H=V(0,17,21);P_.append(blob([E(H,(7.6,7.2,7.6),0),C(H+V(0,-1.4,4),H+V(0,-3.2,12.0),4.8,2.6,0)],1.8,'fur'));P_.append(E(H+V(0,-2.6,14.4),(2.3,1.9,1.5),m('black')))
    for k in(-1,1):
        P_+=[E(H+V(k*4.8,.9,6.0),(1.5,1.7,1.4),m('black')),E(H+V(k*4.95,1.4,7.2),(.6,.65,.5),m('g_fog')),C(H+V(k*6.3,3.7,4.2),H+V(k*2.8,2.3,7.9),1.0,.75,m('furD')),E(H+V(k*6.6,4.6,-.4),(2.6,2.9,1.4),m('furD'),rot(k*30)),C(H+V(k*.8,-5.0,11.2),H+V(k*.8,-7.6,11.2),.7,.5,m('bone'))]
    # quills: long, banded, fanned back in even rows
    def qm(i,n):return lambda j:m('furD' if j<1 else 'bone' if j<n-2 else 'slateD')
    for i in range(96):
        w=1-(i+.5)/96*1.05;t=i*2.39996;d=V(np.sqrt(max(1-w*w,0))*np.cos(t),w,np.sqrt(max(1-w*w,0))*np.sin(t))
        if d[2]>.40-.25*abs(d[0]) or w<.05:continue
        p=hug(b,(0,17.5,-3),d,(0,0,1) if abs(d[2])<.9 else (0,1,0),[0],-.6,30)[0];e=nrm(d*V(1,1.05,.9)+V(0,.12,-.55));l=(24 if w>.3 else 19)+(i%3)*1.4;P_+=tube([p,p+e*l*.5,p+e*l+V(0,-.8,0)],[1.3,1.05,.12],qm(0,6),6)
    for i,(x,y) in enumerate(((-4.5,1.0),(-2.2,2.2),(0,2.8),(2.2,2.2),(4.5,1.0))):p=H+V(x,5.0+y*.5,-1.0);d=nrm(V(x*.09,.9,-.55));P_+=tube([p,p+d*5,p+d*11],[1.1,.9,.12],qm(0,6),6)
    for k,z,s in((-1,12,3),(1,12,-1),(-1,-10,3),(1,-10,-2)):P_+=[blob([C(V(k*7.6,12,z),V(k*8.6,3.2,z+s),4.2,2.9,0)],1,'furD')]+paw(V(k*8.6,0,z+s+.6),3.0,'furD','bone',(0,0,1),3,2.0)
    P_=scale(P_,.98);fx=[];o=V(0,30,0)+cm(12,0,6)
    for i,a in enumerate((58,40,22,4,-13)):
        d=cm(np.cos(np.radians(a)),np.sin(np.radians(a)),0);p=o+d*(46 if i%2 else 53);fx+=tube([p,p+d*9,p+d*19],[.9,1.25,.12],lambda j:m('furD' if j<1 else 'bone' if j<4 else 'slateD'),6)+[dash(p-d*2.5,d,8,.6,'g_fog')]
    return P_,fx,dict(yaw=yaw,W=240,H=190,ox=6,fox=-40,fH=340)
B_={'ridge-bear':bear,'crag-spitter':spitter,'fog-caller':caller,'bloodmane-wolf':wolf,'quillback':quill}
