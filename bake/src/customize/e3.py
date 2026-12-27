# The Loomdeep: enemies for levels 21 to 30
from mob import *
def golem():
    yaw=36;cm=cam(yaw);P_=[]
    # an old mine worker: barrel body, one slit eye, one fist bigger than the other
    for k in(-1,1):
        x=k*7.6;z=2.5*k;P_+=[B(V(x,2.4,z+1.6),(5.2,2.4,6.6),1.2,m('tungD')),K(V(x,14.5,z),V(x,4.6,z),4.0,5.0,m('tung')),torus(V(x,6.4,z),4.9,.8,'brass'),C(V(x,15,z),V(k*6,21,0),4.4,4.8,m('tungD'))]
    P_.append(blob([E((0,24.5,0),(11.5,6,9.5),0)],1,'tungD'))
    def plates(p):return WH(np.abs(p[...,1]-34.2)<.9,m('tungD'),m('tung'))
    P_.append(blob([E((0,37,0),(15.0,14.5,12.5),0),E((0,46,-.5),(13.0,8.5,10.5),0)],3,plates))
    # a round furnace window with blue light
    D=V(0,34.5,11.6);P_+=[torus(D+V(0,0,.4),6.3,1.5,'brass',(0,-.08,1)),E(D+V(0,0,-.2),(5.6,5.6,1.8),m('thread'))]
    for x in(-2.8,0,2.8):P_.append(C(D+V(x,-5.2+abs(x)*.35,1.9),D+V(x,5.2-abs(x)*.35,1.9),.62,.62,m('tungD')))
    # head: a miner's cap sunk between the shoulders
    H=V(0,54.0,5.0);P_+=[blob([E(H,(7.2,6.0,6.6),0)],1,'tung'),blob([E(H+V(0,4.2,-.8),(7.9,5.0,7.4),0)],1,'brass'),torus(H+V(0,3.6,-.4),7.7,.8,'brass',(0,1,.10))]
    P_.append(plate(H+V(0,-1.6,6.0),frame((0,1,0),(0,0,1)),[(-4.6,-1.3),(4.6,-1.3),(4.6,1.3),(-4.6,1.3)],.6,'black',lambda x,y:-.075*x*x));P_.append(plate(H+V(0,-1.6,6.4),frame((0,1,0),(0,0,1)),[(-3.7,-.65),(3.7,-.65),(3.7,.65),(-3.7,.65)],.55,'g_blue',lambda x,y:-.075*x*x))
    P_+=[C(H+V(0,6.2,3.6),H+V(0,6.8,7.4),2.5,2.5,m('tungD')),E(H+V(0,6.9,8.6),(2.2,2.2,1.6),m('g_blue')),torus(H+V(0,6.85,8.2),2.6,.6,'brass',(0,.1,1))]
    for k in(-1,1):
        S=V(k*16.0,46.5,-.5);P_+=[E(S,(6.9,6.7,6.9),m('tung')),torus(S+V(k*1.0,-2.2,0),6.4,.95,'brass',(k*.4,1,0))]
        big=k<0;h=S+(cm(-2.5,-24,11) if big else cm(6.5,-22.5,8));el=ik(S,h,13.2,(k*.9,-.1,-.6));u=nrm(h-el);w=1.25 if big else .92
        P_+=[C(S,el,3.7,3.5,m('tungD')),E(el,(4.4,4.4,4.4),m('tung')),K(el+u*1.6,h-u*1.6,4.2*w,5.8*w,m('tung')),torus(h-u*2.2,5.7*w,.9,'brass',u),blob([E(h+u*3.4,(5.8*w,5.8*w,5.4*w),0,frame(u,cm(0,0,1)))],1,'tungD')]
        for i in range(4):c=h+u*(3.8*w)+cm((i-1.5)*2.5*w,0,4.0*w);P_.append(C(c,c+u*3.6*w-cm(0,0,1.4*w),1.45*w,1.3*w,m('tung')))
        P_.append(C(h+u*2.0*w+cm(k*4.6*w,0,2.4*w),h+u*5.8*w+cm(k*2.6*w,0,5.4*w),1.45*w,1.25*w,m('tung')))
    P_=scale(P_,1.0);fx=[];c=flat(cm(62,0,18))
    for i in range(20):t=2*np.pi*i/20;o=V(np.cos(t),0,np.sin(t));fx.append(shard(c+o*17-V(0,1.2,0),o*.6+V(0,1,0),(9.5,6.5)[i%2],2.4,('tung','tungD')[i%2],(0,1,0),.8))
    fx+=[gring(c,23.5,.8,'g_blue'),gring(c,9.5,.8,'g_blue')]+[C(c+V(0,.6,0)+flat(cm(np.cos(a),0,np.sin(a)))*2,c+V(0,.6,0)+flat(cm(np.cos(a),0,np.sin(a)))*8.5,.9,.2,m('g_blue')) for a in np.radians((20,95,160,230,310))]
    fx+=[dash(c+V(0,16,0)+cm(x,y,0),V(0,-1,0),l,1.0,'g_blue') for x,y,l in((-7,2,15),(0,0,22),(7,2,15))]
    return P_,fx,dict(yaw=yaw,W=230,H=210,ox=2,fox=-50)
def memwing(S,Rw,s,mat,armmat,thumb='bone'):   # bat wing: arm, three fingers, one clean sheet of skin
    w=lambda x,y,z=0:S+Rw@V(x*s,y*s,z*s);el,wr=(15,15),(26,36);tips=[(62,40),(56,12),(41,-8),(20,-15)]
    def scal(p,q_,d):
        mx,my=(p[0]+q_[0])/2,(p[1]+q_[1])/2;c_=np.array(wr);v=c_-np.array([mx,my]);v=v/np.linalg.norm(v);return [tuple((1-t)**2*np.array(p)+2*t*(1-t)*(np.array([mx,my])+v*d*2)+t*t*np.array(q_)) for t in(.2,.4,.6,.8)]
    poly=[(0,3),el,wr,(35.5,39.6),(44.2,41.0),(53.5,41.2),tips[0]]+scal(tips[0],tips[1],7)+[tips[1]]+scal(tips[1],tips[2],6)+[tips[2]]+scal(tips[2],tips[3],5)+[tips[3]]+scal(tips[3],(2,-16),3.5)+[(2,-16)]
    o=[plate(S,Rw,[(x*s,y*s) for x,y in poly],.4,mat,None,.8),C(w(0,2),w(*el),4.0*s,2.9*s,m(armmat)),E(w(*el),(3.2*s,)*3,m(armmat)),C(w(*el),w(*wr),2.8*s,2.1*s,m(armmat)),E(w(*wr),(2.7*s,)*3,m(armmat))]
    for t in tips:md=((wr[0]+t[0])/2+(t[1]-wr[1])*-.05,(wr[1]+t[1])/2+(t[0]-wr[0])*.07);o+=tube([w(*wr),w(*md),w(*t)],[1.6*s,1.2*s,.45],armmat,8)
    return o+[C(w(*wr),w(wr[0]-1.5,wr[1]+8.0),1.4*s,.12,m(thumb))]
def wyvern():
    yaw=44;cm=cam(yaw);P_=[];y=44
    # a small pale flyer with huge ears, hanging in the air
    P_.append(body([(0,y+4,9,5.4),(0,y+1,2,7.2),(0,y-6,-5,6.6),(0,y-13,-10,4.4)],'silkD',2,12))
    P_.append(body([(0,y+1.0,12.2,3.4),(0,y-3,7.6,4.8),(0,y-9.5,-.6,4.4)],'silk',1.5,8))
    H=V(0,y+13,17);P_+=[body([(0,y+4,8,5.2),(0,y+9,12,4.2),(0,y+12,15,4.0)],'silkD',1.5,6),blob([E(H,(5.8,5.4,5.8),0),C(H+V(0,-1.0,3),H+V(0,-2.8,9.8),3.7,2.5,0)],1.6,'silkD'),blob([C(H+V(0,-4.0,2.4),H+V(0,-6.2,8.6),2.5,1.5,0)],1,'silk'),blob([C(H+V(0,-3.0,4.5),H+V(0,-4.6,9.6),2.1,1.4,0)],1,'g_blue')]
    for k in(-1,1):
        P_+=[E(H+V(k*4.2,1.2,4.0),(1.5,1.5,1.5),m('black')),E(H+V(k*4.5,1.5,4.9),(.75,.8,.7),m('g_blue')),C(H+V(k*4.9,3.4,2.4),H+V(k*2.2,2.3,6.4),1.0,.75,m('chitin')),E(H+V(k*1.2,-1.4,12.0),(.6,.55,.5),m('black'))]
        P_+=[leaf(H+V(k*3.6,3.0,-1.6),V(k*.62,1,-.42),V(k*.15,.35,1),17.5,6.2,'silkD',None,.03,.7),leaf(H+V(k*4.2,4.6,-.9),V(k*.62,1,-.42),V(k*.15,.35,1),13.5,4.0,'vcape',None,.03,.5)]
        for z,l in((9.4,2.6),(7.2,1.8)):P_.append(C(H+V(k*(2.6-z*.05),-2.6,z),H+V(k*(2.5-z*.05),-2.6-l,z+.2),.55,.1,m('bone')))
    for i,(yy,z) in enumerate(((y+13,5.0),(y+8.6,-.6),(y+4,-7),(y-3,-13))):P_.append(shard(V(0,yy-2.0,z+1.5),V(0,1,-.75),6.5,2.0,'chitin',(1,0,0),.6))
    for k in(-1,1):
        X=nrm(cm(k*.96,.06 if k<0 else .06,-.28));Y=nrm(V(0,1,0)-X*X[1]);P_+=memwing(V(k*5.2,y+4.5,2),np.stack([X,Y,np.cross(X,Y)],1),.80,'vcape','silkD')
        hip=V(k*4.6,y-11,-6);kn=V(k*7.4,y-17,1.5);an=V(k*6.8,y-26,-1.5);P_.append(blob([C(hip,kn,3.9,2.5,0),C(kn,an,2.3,1.5,0)],1.2,'silkD'));P_+=claw(an,V(k*.10,-.75,.75),V(0,.7,.7),7.2,1.05,'bone',.65,3,'silkD')+[C(an,an+V(0,-3.0,-3.2),.9,.1,m('bone'))]
    tl=[(0,y-13,-10,4.2),(-3,y-22,-18,2.9),(-11,y-26,-23,2.0),(-20,y-21,-25,1.2),(-25,y-14,-25,.8)];P_.append(body(tl,'silkD',1.2,18));te=V(*tl[-1][:3]);td=nrm(te-V(*tl[-2][:3]));P_.append(plate(te-td*.8,frame(td,cm(0,0,1)),[(-.7,0),(-3.8,3.0),(0,10.5),(3.8,3.0),(.7,0)],.6,'vcape'))
    P_=scale(P_,.92);fx=[];mo=H*.92+cm(9,-4,4)
    for i,t in enumerate((.32,.66)):
        d=nrm(cm(1,-.42,.1));p=mo+d*(31+28*i);fx+=[E(p,(3.4,3.4,3.4),m('thread'))]+[dash(p-d*3.6+cm(0,yy,0),d,l,.7,'g_blue') for yy,l in((1.8,7),(0,11),(-1.8,7))]
    q=bez([mo+cm(12,16,0),mo+cm(42,19,0),mo+cm(68,4,0),mo+cm(80,-26,0),mo+cm(84,-46,0)],22)
    fx+=[C(q[i],q[i]+(q[i+1]-q[i])*1.7,.4+i*.04,.45+i*.04,m('g_blue')) for i in range(3,20,3)];d=nrm(q[22]-q[19]);fx.append(plate(q[21],frame(d,cm(0,0,1)),[(-4.6,0),(4.6,0),(0,9.0)],.5,'g_blue'))
    return P_,fx,dict(yaw=yaw,W=330,H=250,ox=0,fox=-60)
def weaver():
    yaw=40;cm=cam(yaw);P_=[]
    # its abdomen is a spool wound with silk
    A=V(0,27,-15);ax=nrm(V(0,.34,-1));R=frame(ax,(0,1,0))
    P_.append(P(A,R,16,lambda q:np.maximum(np.hypot(q[...,0],q[...,2])-(9.4+1.3*np.cos(np.clip(q[...,1]/9.0,-1,1)*1.5)),np.abs(q[...,1])-9.0)*.8,lambda q:WH(np.abs(q[...,1]-1.2)<2.1,m('thread'),WH(np.floor((q[...,1]+20)/1.5)%2==0,m('silk'),m('silkD'))),.7))
    for s,r in((-1,10.6),(1,12.0)):P_+=[P(A+ax*s*10.0,R,14,(lambda r:lambda q:np.maximum(np.hypot(q[...,0],q[...,2])-r,np.abs(q[...,1])-1.5))(r),lambda q:WH(np.hypot(q[...,0],q[...,2])>7.2,m('wood'),m('hideD')),.8),torus(A+ax*s*10.0,r,1.35,'wood',ax)]
    P_+=[E(A+ax*12.2,(3.0,3.0,1.8),m('brass'),frame((0,1,0),ax)),C(A+ax*12,A+ax*17,1.5,.3,m('chitin'))]
    P_.append(blob([E((0,23.5,5),(8.4,6.8,8.6),0),E((0,25,-2),(5,4.5,5),0)],2,'chitin'));H=V(0,25.0,14.5);P_.append(blob([E(H,(7.0,6.2,5.8),0)],1,'chitin'))
    for x,yy,z,r in((2.5,.5,5.2,2.1),(5.0,2.3,3.0,1.35),(1.6,4.2,4.0,1.0),(4.9,-1.4,3.4,.9)):
        for k in(-1,1):P_+=[E(H+V(k*x,yy,z),(r,r,r*.75),m('black'),rot(k*x*10)),E(H+V(k*(x-.1*r),yy+r*.2,z+r*.42),(r*.62,r*.62,r*.5),m('g_blue'),rot(k*x*10))]
    for k in(-1,1):P_+=tube([H+V(k*2.4,-3.8,4.2),H+V(k*3.4,-6.4,6.4),H+V(k*1.7,-9.6,6.2)],[1.7,1.35,.12],'silkD',7)
    for k in(-1,1):   # legs: brass knees, pale tips; the front pair is raised to throw
        for bz,kx,ky,kz,fx_,fz in((3,17,39,10,24,20),(-1,19,41,-3,29,-1),(-4,17,39,-15,25,-21)):
            b=V(k*6.4,24,bz+4);kn=V(k*kx,ky,kz);ft=V(k*fx_,.4,fz);P_+=[C(b,kn,1.9,1.5,m('chitin')),E(kn,(2.0,2.0,2.0),m('brass')),C(kn,ft,1.45,.45,lambda q:m('chitin')),C(kn+(ft-kn)*.72,ft,1.05,.15,m('silk'))]
        b=V(k*5.6,25,12);kn=V(k*13.5,40,18);ft=kn+(cm(-2,14.5,5) if k<0 else cm(8.5,12.5,1));P_+=[C(b,kn,1.9,1.5,m('chitin')),E(kn,(2.0,2.0,2.0),m('brass')),C(kn,ft,1.4,.5,m('chitin')),C(kn+(ft-kn)*.7,ft,1.0,.15,m('silk'))]
    fx=[];c=V(0,34,0)+cm(76,0,14);n=10
    for i in range(n):t=2*np.pi*i/n+.15;fx.append(C(c,c+cm(np.cos(t)*29*(1 if i%2 else .92),np.sin(t)*29*(1 if i%2 else .92),0),.62,.42,m('silk')))
    for rr in(8,16,24):
        for i in range(n):
            a,b_=(2*np.pi*(i+j)/n+.15 for j in(0,1));p0,p2=(c+cm(np.cos(t)*rr,np.sin(t)*rr,0) for t in(a,b_));p1=c+cm(np.cos((a+b_)/2)*rr*.83,np.sin((a+b_)/2)*rr*.83,0);fx+=tube([p0,p1,p2],[.62,.62],'thread',6)
    return P_,fx,dict(yaw=yaw,W=260,H=200,ox=0,fox=-50)
def boulder():
    yaw=46;cm=cam(yaw);P_=[]
    # an armadillo whose shell is real rock
    b=blob([E((0,21,-2),(15.5,14,20),0),E((0,18,12),(10.5,10,9),0)],4,'lionD');P_.append(b)
    for i,(z,r,h) in enumerate(((-19,10.0,20),(-12.5,15.0,24),(-5,18.0,26),(3,18.0,26),(10.5,15.0,24.0))):   # overlapping bands of stone
        c=V(0,h-r*.10,z)
        P_.append(P(c,None,r+1,(lambda r:lambda q:np.maximum((np.linalg.norm(q/V(r,r,6.2),axis=-1)-1)*5.0,-(q[...,1]+r*.50)))(r),m(('slate','slateD')[i%2]),.6))
    for z,h,l in((-12.5,38,6.5),(-5,43,8),(3,43,8),(10.5,37.5,6.5)):P_.append(rock(V(0,h+.6,z),l*.62,'slate',int(z+80),(1.0,.9,.8)))
    H=V(0,17.5,24.5);P_+=[blob([E(H,(6.6,6.2,6.4),0),C(H+V(0,-1.6,4),H+V(0,-4.4,12.5),4.2,2.1,0)],1.6,'lion'),E(H+V(0,-4.4,14.6),(1.7,1.4,1.2),m('snout'))]
    P_.append(plate(H+V(0,5.9,-.4),frame((0,.10,1),(0,1,-.1)),[(-5.6,-5.5),(5.6,-5.5),(5.2,2),(2.6,8.4),(0,10.0),(-2.6,8.4),(-5.2,2)],1.2,'slate',lambda x,y:-.085*x*x-.012*np.maximum(y,0)**2))
    for k in(-1,1):
        P_+=[E(H+V(k*4.7,.2,4.6),(1.35,1.45,1.3),m('g_blue')),E(H+V(k*5.1,.1,5.4),(.55,.95,.6),m('black')),leaf(H+V(k*4.8,3.4,-3.0),V(k*.65,.9,-.4),V(k*.4,.1,1),8.5,2.7,'lion','snout',.05,.6)]
        for z,s in((11,3),(-11,0)):P_+=[blob([C(V(k*9.6,14,z),V(k*11.4,3.6,z+s),4.6,3.2,0)],1,'lionD')]+paw(V(k*11.4,0,z+s+.6),3.2,'lionD','bone',(k*.1,0,1),3,3.0)
    P_.append(body([(0,16,-22,4.6),(0,11,-31,3.0),(-1,6,-39,1.7),(-3,4,-45,.4)],'lionD',1,9));P_+=[torus(V(0,13.4,-27),3.9,1.1,'slate',(0,-.5,-1)),torus(V(-.5,8.4,-35),2.7,.95,'slate',(-.1,-.5,-1))]
    P_=scale(P_,.92);fx=[];c=V(0,17,0)+cm(74,0,12)
    fx+=[rock(c,16.5,'slate',7,(1,1,1))]+[torus(c,16.0,1.5,'slateD',cm(np.sin(a),.12,np.cos(a)*.5)) for a in(.55,1.25)]
    fx+=[dash(c+cm(-19,y,0),cm(1,0,0),l,1.1,'g_blue') for y,l in((9,13),(0,19),(-9,13))]
    q=[c+cm(np.cos(a)*25,np.sin(a)*25,0) for a in np.radians(np.linspace(-38,72,22))];fx+=[C(q[i],q[i+1],.3+.05*i,.3+.05*(i+1),m('g_blue')) for i in range(21)];d=nrm(q[21]-q[19]);fx.append(plate(q[21],frame(d,cm(0,0,1)),[(-4.2,0),(4.2,0),(0,7.5)],.5,'g_blue'))
    return P_,fx,dict(yaw=yaw,W=290,H=170,ox=4,fox=-50)
def serpent():
    yaw=40;cm=cam(yaw);P_=[]
    # one coiled body, two necks: the high head spits, the low one strikes
    def sk(p):
        a=np.degrees(np.arctan2(p[...,0],p[...,2]));return m('scale')
    T=np.linspace(0,2*np.pi*1.62,46);co=[V(np.sin(t+.6)*(23-6.5*i/45),6.6+9.5*(i/45)**1.5,np.cos(t+.6)*(19-5.5*i/45)-4) for i,t in enumerate(T)]
    r=np.interp(np.arange(46),[0,10,30,45],[1.0,4.6,7.0,7.4]);P_+=[C(co[i]-V(0,max(6.6-r[i],0),0),co[i+1]-V(0,max(6.6-r[i+1],0),0),r[i],r[i+1],m('scale')) for i in range(45)]
    for i in range(12,45,4):   # woven diamonds along the back
        d=nrm(co[i+1]-co[i-1]);o=nrm(flat(co[i]-V(0,0,-4)));n=nrm(o*.55+V(0,1,0));p=co[i]-V(0,max(6.6-r[i],0),0)+n*(r[i]-.05);P_.append(plate(p,frame(d,n),[(0,-3.6),(2.3,0),(0,3.6),(-2.3,0)],.42,lambda q,e:WH(e>-.75,m('thread'),m('silk'))))
    e=co[-1]
    for nm,pts,look,up in(('hi',[e,V(-2,27,2),V(-6,44,-3),V(-8,57,3)],cm(.92,.10,.55),0),('lo',[e,V(3,22,6),V(9,33,10),V(12,34,20)],cm(1,-.16,.45),1)):
        P_.append(body([(*pts[0],7.0),(*pts[1],6.6),(*pts[2],5.4),(*pts[3],4.6)],'scale',1.6,16))
        n0=len(P_)-1;L=nrm(look);H=pts[3]+L*4.5+V(0,1.5,0);F_=frame(V(0,1,0)-L*L[1],L);w=lambda x,y,z:H+F_@V(x,y,z)
        # hood behind the head
        nk=pts[3]-V(0,4.0,0)-L*2.0;P_.append(plate(nk,frame(nrm(V(0,1,0)-L*.12),cm(.42,0,.9)),[(-3,-15),(3,-15),(8.2,-8),(11.0,.5),(9.0,7.5),(4,11.0),(-4,11.0),(-9.0,7.5),(-11.0,.5),(-8.2,-8)],1.0,lambda q,d:WH(d>-1.0,m('thread'),m('scale')),lambda x,y:.045*x*x)) if nm=='hi' else None
        if nm=='hi':P_[-1].nocast=True
        ga=2.6 if nm=='hi' else 4.2
        P_+=[blob([E(w(0,1.0,0),(6.0,4.6,6.4),0,F_),C(w(0,.4,3),w(0,-.6,10.5),4.4,3.0,0)],1.6,'scale'),blob([C(w(0,-ga,1.0),w(0,-ga*1.9,9.2),3.5,2.2,0)],1,'scaleB'),blob([C(w(0,-ga*.72,2.5),w(0,-ga*1.25,8.6),3.1,2.0,0)],1,'maw')]
        for k in(-1,1):
            P_+=[E(w(k*4.7,2.1,4.4),(1.5,1.35,1.6),m('g_blue')),E(w(k*5.2,2.0,5.0),(.5,1.1,.65),m('black')),C(w(k*5.1,3.9,2.4),w(k*3.0,2.5,7.6),1.1,.8,m('scale')),E(w(k*1.2,.6,13.0),(.5,.5,.4),m('black'))]
            P_+=tube([w(k*2.2,-1.8,10.6),w(k*2.4,-5.4,11.8),w(k*2.0,-9.4,10.4)],[1.25,1.0,.1],'bone',7)
        if nm=='hi':
            hh,hl=w(0,-3,11),L
            for q in P_[n0:]:q.nocast=True
        else:lh,ll=w(0,-3,12),L
    q=[co[0]+V(0,-5.4,0),co[0]+V(0,-5.0,0)-nrm(co[1]-co[0])*5];P_+=[E(q[0]-nrm(co[1]-co[0])*(j*2.6),(2.3-j*.4,2.3-j*.4,1.7),m('silkD'),frame((0,1,0),co[1]-co[0])) for j in range(4)]
    P_=scale(P_,1.0);fx=[]
    d=nrm(cm(1,-.10,.15));p=hh+d*46;fx+=[body([(*(p-d*17),.3),(*(p-d*7),2.4),(*p,4.6),(*(p+d*2),4.4)],'thread',1,8),E(p-d*23+cm(0,2.5,0),(1.6,1.6,1.6),m('thread')),E(p-d*29+cm(0,-1.5,0),(1.1,1.1,1.1),m('thread')),E(p-d*15+cm(0,-5.0,0),(1.3,1.3,1.3),m('thread'))]
    c=lh+cm(26,-2,4)
    for x in(-3.6,3.6):fx+=swoosh(c+cm(x-16,-2,0),cm,20,-46,46,1.6,'g_blue2' if x<0 else 'g_blue')
    return P_,fx,dict(yaw=yaw,W=250,H=230,ox=0,fox=-50)
B_={'tungsten-golem':golem,'cave-wyvern':wyvern,'silkweaver':weaver,'boulderback':boulder,'twinfang-serpent':serpent}
