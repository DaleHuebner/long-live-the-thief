from blib import *
def leg(hip,kn,ank,r,mat,hoof,hr=1.0,toe=0):   # animal leg: thigh, shin, hoof
    hip,kn,ank=(np.asarray(v,float) for v in(hip,kn,ank))
    return [blob([C(hip,kn,r*1.45,r*.95,0),C(kn,ank,r*.88,r*.72,0)],r*.5,mat),K(ank+V(0,1.2,0),V(ank[0],0,ank[2]+toe),r*.8*hr,r*1.12*hr,m('hoof' if hoof=='black' else hoof))]
def tufts(P_,rows,mat,l,r,tip=.1):   # short overlapping fur points; rows of (point, direction)
    for p,d in rows:P_+=spike(p,d,l,r,mat,(0,-l*.18,0),4,tip)
def vine(pts,r,mat,th='bone',seed=0,every=2,l=3.2,n=None):
    n=n or 6*(len(pts)-1);q=bez(pts,n);o=tube(pts,[r,r*1.05,r*.8] if len(np.shape(r))==0 else r,mat,n);g=np.random.RandomState(seed);rr=r if np.ndim(r)==0 else r[0]
    for i in range(1,n,every):
        d=nrm(q[i+1]-q[i-1]);s=nrm(np.cross(d,V(*g.normal(size=3))));o.append(C(q[i]+s*rr*.5,q[i]+s*(rr+l)-d*l*.3,rr*.62,.1,m(th)))
    return o
def rose(c,n,r,mat='rose',ctr='sun'):   # open flower: two rings of round petals
    R=frame(np.cross(n,V(.2,.3,1)),n);o=[]
    for j,(k,rr,s,z) in enumerate(((5,.95,.62,0),(5,.5,.46,.32))):
        for i in range(k):a=np.radians(i*360/k+j*36);o.append(E(np.asarray(c)+R@V(np.cos(a)*r*rr*.72,np.sin(a)*r*rr*.72,z*r),(r*s,r*s,r*.26),m(mat),R@rot(0,0,0)))
    o.append(E(np.asarray(c)+R@V(0,0,r*.5),r*.24,m(ctr)));return o
def briarback():
    P_=[];a=P_.extend
    body=blob([E((0,24,10),(11,13,12),0),E((0,30,5),(8.5,10.5,12),0),E((0,21.5,-7),(10.5,11,13),0),E((0,22.5,-18),(9.6,10.8,9),0),E((0,24,20),(8.4,9.6,8),0)],4,'fur')
    P_.append(body)
    P_.append(shell(body,1.0,lambda p:(23+2.2*np.sin(p[...,2]*.62)+1.2*np.sin(p[...,2]*1.5+np.sign(p[...,0]))-p[...,1])*.7+np.maximum(p[...,2]-19,0)*.9,'moss'))
    H=V(0,21,29)
    P_.append(blob([E(H,(7.6,8.4,8),0),C((0,18.5,33),(0,16.2,42),5.4,3.9,0),E((0,14.6,34),(4.6,3.8,7),0)],2.2,'fur'))
    P_.append(E((0,16.4,45.2),(4.3,3.7,1.5),m('snout')));a([E((k*1.6,16.8,46.5),(.85,1.15,.5),m('black')) for k in(-1,1)])
    for k in(-1,1):
        P_.append(E((k*5.0,23.0,34.6),(1.5,1.25,1.4),m('g_sun')));P_.append(C((k*6.3,25.6,33.4),(k*2.8,24.1,36.9),.95,.8,m('furD')))
        P_.append(plate(V(k*6.2,26.5,26),frame(nrm(V(k*.75,.75,-.25)),V(k*.25,.1,1)),leaf_poly(8.5,3.2),.7,'furD',lambda x,y:-.09*x*x))
        a(tube([(k*4.2,14.2,38.5),(k*8.4,12.6,41),(k*10.2,17.5,42.5),(k*9.4,23.5,41.5)],[1.7,1.65,1.2,.15],'bone',14));a(tube([(k*3.7,15.4,42),(k*6.0,15.0,44.4),(k*6.6,18.8,45)],[1.05,.95,.12],'bone',8))
    tufts(P_,[(V(k*x,y,z),V(k*.35,-1,.15)) for k in(-1,1) for x,y,z in((3.4,12.6,33),(5.2,14.6,30))],'furD',5.4,1.9)
    tufts(P_,[(V(0,11.8,36),V(0,-1,.1))],'furD',5,2.0)
    # briar thicket growing out of the moss
    for i,(z,h,z1,ln) in enumerate(((18,46,8,2.8),(9,51,15,3.3),(6,47,-6,3.0),(-3,48,4,3.2),(-9,43,-15,2.8),(-16,41,-8,2.8))):
        a(vine([(-9.2,31-abs(z1-4)*.12,z1),(-8.6,40+(h-45)*.7,z1+(z-z1)*.2),(0,h,(z+z1)/2),(8.6,40+(h-45)*.7,z-(z-z1)*.2),(9.2,31-abs(z-4)*.12,z)],(1.5,1.25,1.5),'bark','bone',i+3,2,3.2,20))
    for c,n,r in(((10.2,37,13.5),(1,.45,.4),4.0),((11.0,34.5,1.5),(1,.35,.15),3.6),((10.0,33.5,-12.5),(1,.4,.1),3.7),((4.0,49.5,4),(.7,.6,.5),3.5)):a(rose(V(-c[0],c[1],c[2]),nrm(V(-n[0],n[1],n[2])),r))
    for c,d in(((-c_[0],c_[1],c_[2]),(-d_[0],d_[1],d_[2])) for c_,d_ in(((10.4,31,6),(1,.1,.5)),((10,30,-5),(1,.05,-.4)),((9.6,29.6,-15),(1,.2,-.3)),((9.4,31.5,16),(1,.2,.6)))):P_.append(plate(V(*c),frame(nrm(V(*d)),V(.3,1,.4)),leaf_poly(6,2.2),.4,'leaf',lambda x,y:.05*y*y*-.3))
    a(leg((7.0,20,16),(8.0,11.5,20.5),(7.6,3.6,19),3.4,'fur','black',1,1));a(leg((-7.0,20,16),(-7.6,12.0,24),(-7.4,4.0,26),3.4,'fur','black',1,1))
    a(leg((7.0,19,-17),(8.2,11,-15),(7.6,3.6,-19),3.5,'fur','black',1,1));a(leg((-7.0,19,-17),(-7.6,11,-11),(-7.4,3.6,-13),3.5,'fur','black',1,1))
    a(tube([(0,27,-26),(0,29,-31),(2,24,-35)],[1.3,1.0,.9],'fur'));tufts(P_,[(V(2,24.4,-35),V(.2,-1,-.3))],'furD',6,1.8)
    fx=[];c=V(8,0,72);g=np.random.RandomState(4)
    for i in range(13):
        t=np.radians(i*360/13+6);p=c+V(np.cos(t)*21,-1,np.sin(t)*21);d=V(-np.cos(t),0,-np.sin(t));h=g.uniform(15,20);fx+=vine([p,p-d*2.2+V(0,h*.5,0),p+d*1.5+V(0,h*.85,0),p+d*7+V(0,h,0)],[2.3,1.8,1.2,.2],'bark','bone',i,3,2.6,12)
    return P_,fx,dict(yaw=54,W=300,H=190,ox=-26,fW=390,fox=-70)
def thistle():
    yaw=36;cm=cam(yaw);P_=[];a=P_.extend
    # gown: three tiers of long leaves over a dark underskirt
    P_.append(K((0,33,0),(0,1,0),4.2,13.5,m('leafD'),12,.7,.92,.4,.9))
    for (y,r0,l,w,n,out,mt,ph) in((14,9.2,17,4.6,13,.52,'leafD',0),(23,6.4,16,4.4,12,.50,'leaf',.5),(32,3.8,14,3.9,11,.50,'leaf',0)):
        for i in range(n):
            t=2*np.pi*(i+ph)/n;o=V(np.sin(t),0,np.cos(t));P_.append(plate(o*r0+V(0,y,0),frame(nrm(o*out+V(0,-1,0)),o+V(0,out,0)),leaf_poly(l,w),.42,(lambda mm:lambda q,d:WH(d>-.8,m('leafD' if mm=='leaf' else 'leaf'),m(mm)))(mt),lambda x,y_:.012*y_*y_*(-1)-.05*x*x))
    P_.append(blob([E((0,40,0),(4.6,5.4,3.7),0),C((0,37,0),(0,32,0),3.2,3.7,0),E((0,45.5,0),(5.2,2.6,3.2),0)],2,'plantskin'))
    # bodice of overlapping bracts, like the base of a thistle
    for y,n,ph,r in((33.5,9,0,3.9),(36.5,9,.5,4.1),(39.5,9,0,4.7)):
        for i in range(n):
            t=2*np.pi*(i+ph)/n;o=V(np.sin(t),0,np.cos(t)*.82);P_.append(plate(o*r*.92+V(0,y-1.6,0),frame(nrm(o*.32+V(0,1,0)),o),leaf_poly(5.6,1.9,6),.35,lambda q,d:WH(d>-.42,m('leafD'),m('leaf')),lambda x,y_:-.1*x*x))
    for k in(-1,1):   # collar of long thorns
        for an,l in((50,8),(82,9.5),(114,8.5)):
            t=np.radians(an);P_+=spike(V(k*np.sin(t)*3.6,46,np.cos(t)*2.6),V(k*np.sin(t)*.8,.75,np.cos(t)*.6),l,1.1,'leaf',(0,1.2,0))
    H=V(0,55.5,1.2);P_.append(C((0,45,0),H,1.9,1.8,m('plantskin')))
    face=blob([E(H,(5.3,6.0,5.2),0),E(H+V(0,-3.6,1.6),(3.0,2.8,3.0),0)],2,'plantskin');P_.append(face)
    for k in(-1,1):
        an=np.radians(24);d=V(np.sin(an)*k,0,np.cos(an));c=H+V(np.sin(an)*k*4.75,-.7,np.cos(an)*4.85);R=rot(k*24)
        P_+=[E(c,(1.35,1.25,.5),m('white'),R),E(c+R@V(-k*.1,-.05,.2),(.85,1.15,.45),m('rose_i'),R),C(c+R@V(k*1.5,1.5,.1),c+R@V(-k*1.1,.95,.4),.42,.36,m('leafD'))]
        P_.append(plate(H+V(k*4.6,0,-.2),frame(nrm(V(k,.55,-.35)),V(0,.3,1)),leaf_poly(6.5,1.5),.35,'plantskin'))
    P_.append(C(H+V(-.8,-3.9,4.4),H+V(.8,-3.85,4.45),.26,.26,m('rose')))
    # hair and crown: a thistle in bloom
    P_.append(blob([E(H+V(0,2.4,-1.4),(5.9,5.4,5.7),0),E(H+V(0,6.5,-1.4),(5.2,4.4,5.2),0)],1.5,'leaf'))
    for y,n,ph,r in((4.0,11,0,5.9),(6.6,11,.5,5.9),(9.0,10,0,4.9)):
        for i in range(n):
            t=2*np.pi*(i+ph)/n;o=V(np.sin(t),0,np.cos(t));P_.append(plate(H+V(0,y-1.0,-1.4)+o*r*.9,frame(nrm(o*.55+V(0,1,0)),o),leaf_poly(4.8,1.9,6),.35,lambda q,d:WH(d>-.45,m('bone'),m('leaf')),lambda x,y_:-.1*x*x))
    g=np.random.RandomState(2);top=H+V(0,9.5,-1.4)
    for i in range(46):
        r=np.sqrt((i+.5)/46);t=i*2.39996;o=V(np.cos(t)*r,0,np.sin(t)*r);d=nrm(o*.95+V(0,1.15-.35*r,0));L=g.uniform(10,12.5);P_+=tube([top+o*3.4,top+o*4.6+d*L*.5,top+o*4.6+d*L],[.75,.85,.3],lambda j:m('bloom'),4)
    for x,z,l in((-4.6,-2.4,15),(-3.4,-4.4,19),(-1.2,-5.2,21),(1.4,-5.2,21),(3.6,-4.2,18),(4.9,-2.0,14)):
        P_+=tube([H+V(x*.9,1,z),H+V(x*1.35,-l*.45,z*1.5),H+V(x*1.5,-l,z*1.9-1)],[1.5,1.5,.2],'bloom',8)
    for k in(-1,1):P_+=tube([H+V(k*3.0,4.6,3.6),H+V(k*5.2,.5,3.4),H+V(k*5.4,-6,3.0),H+V(k*4.6,-13,4.6)],[.9,1.35,1.15,.15],'bloom',10)
    # arms: bow of living thorn in the far hand, the near hand sends the thorns out
    for k,pose in((-1,(-.62,-.1,.62)),(1,(.86,.1,.42))):
        S=V(k*5.4,45.2,0);h=S+cm(*pose)*15;el=ik(S,h,8.2,(k*.5,-1,-.3));u=nrm(h-el);a([blob([C(S,el,1.75,1.4,0),C(el,h,1.4,1.15,0)],.6,'plantskin')])
        P_+=[plate(S+V(k*1.2,1.4,0),frame(nrm(V(k,-.55,.1)),V(k*.4,1,.3)),leaf_poly(8,2.9),.4,lambda q,d:WH(np.abs(q[...,0])<.3,m('sap'),m('leaf')),lambda x,y:-.06*x*x)]
        P_.append(K(h-u*4.2,h-u*.8,1.75,1.45,m('bark'),0,0));P_+=[C(h-u*(3.6-j*1.3),h-u*(4.6-j*1.3)+nrm(np.cross(u,V(0,1,.2)))*2.6*(1 if j%2 else -1),.5,.08,m('bone')) for j in(0,1,2)]
        if k>0:
            d=nrm(cm(.04,1,0));P_+=hand(h,d,cm(.3,0,1),'plantskin',1.25);fw=cm(1,0,.25)
            pts=[h+d*t*19+fw*(-(t*t)*7.5+max(abs(t)-.82,0)*17) for t in np.linspace(-1,1,9)];P_+=tube(pts,[.35,1.0,1.4,1.0,.35],'bark',28)
            q=bez(pts,28)
            for i in range(3,27,3):
                if abs(i-14)>2:P_.append(C(q[i],q[i]+fw*3.4+(q[i+1]-q[i-1])*.25,.62,.08,m('bone')))
            P_.append(C(q[1],q[-2],.2,.2,m('string')));P_.append(plate(q[-4],frame(cm(-.7,.6,.2),cm(0,0,1)),leaf_poly(5,1.8),.35,'leaf'));P_.append(plate(q[4],frame(cm(-.7,-.6,.2),cm(0,0,1)),leaf_poly(5,1.8),.35,'leaf'))
        else:
            P_+=[E(h,1.35,m('plantskin'))]
            for i,t in enumerate((-24,0,24)):
                d=nrm(cm(-.55,.75,.25)@rot(0,0,0)+cm(np.sin(np.radians(t))*.75,np.sin(np.radians(t))*.55,0));P_+=[C(h,h+d*2.6,.55,.42,m('plantskin'))]+[C(h+d*2.0,h+d*11.5,.75,.08,m('bone')),C(h+d*2.0,h+d*4.0,.85,.72,m('bark'))]
    fx=[]
    for i in range(9):
        c=cm(1,0,.42)*(22+i*7.2);c[1]=0;h=8+i*1.15;fx+=spike(c+V(0,-.5,0),V(.12*(-1)**i,1,.1),h,2.1-.05*i,'bark',cm(1.5,0,0),5)+spike(c+cm(1.8,0,1.6),V(.4,1,.3),h*.55,1.3,'bone',(0,0,0),4)+spike(c+cm(-1.5,0,-1.2),V(-.4,1,-.2),h*.5,1.2,'bark',(0,0,0),4)
    return P_,fx,dict(yaw=yaw,W=220,H=236,ox=-4,fW=380,fox=-74)
def stag():
    yaw=52;P_=[];a=P_.extend
    a([blob([E((0,50,13),(7.8,10.5,7),0),E((0,57,17),(5.6,7.5,6),0),C((0,58,19),(0,72,25),5.0,3.4,0)],3.5,'bark'),blob([E((0,49,-17),(8,9.5,8),0),E((0,53,-13),(6,5,6),0)],3,'bark')])
    a(tube([(0,58,12),(0,57.2,0),(0,56.5,-13)],[3.4,2.9,3.4],'bark',10));a(tube([(0,40.5,12),(0,38.6,2),(0,41,-13)],[2.2,1.7,2.0],'bark',10))
    for i,z in enumerate((8.0,2.2,-3.6,-9.4)):   # open ribs, so the light inside shows
        for k in(-1,1):P_+=tube([(k*1.4,57.4,z),(k*8.0,54,z-.6),(k*8.9,47.5,z-.4),(k*6.0,41.5,z+.4),(k*1.0,39.4,z+.8)],[1.3,1.1,.95,.85,.8],'bark' if k>0 else 'barkD',14)
    P_+=[E((0,48,-.7),(5.6,5.6,7.4),m('sap'))]
    H=V(0,75,28);P_.append(blob([E(H,(4.4,4.6,5),0),C(H+V(0,-1.5,3),H+V(0,-7.0,12.5),3.6,2.1,0)],1.5,'bone'))   # deer skull mask
    P_+=[E(H+V(0,-7.0,14.4),(1.7,1.2,.8),m('black')),C(H+V(0,2,4.2),H+V(0,-4.2,10.8),.4,.3,m('bone'))]
    for k in(-1,1):
        P_+=[E(H+V(k*3.55,-1.1,4.6),(1.5,2.0,2.1),m('black')),E(H+V(k*4.2,-1.3,5.2),(1.05,1.05,1.05),m('g_sap'))]
        P_.append(plate(H+V(k*3.4,.8,-1.6),frame(nrm(V(k,.18,-.45)),V(0,.5,1)),leaf_poly(9,2.4),.5,'bark',lambda x,y:-.08*x*x))
        b=H+V(k*2.2,3.6,-1);main=[b,b+V(k*6,8,-4),b+V(k*14,15,-5),b+V(k*17,26,-1),b+V(k*13,35,4)];P_+=tube(main,[2.1,1.9,1.6,1.2,.25],'bark',22)
        for p,q,r_,s in((b+V(k*1.6,2.6,-.8),b+V(k*2.6,8,8),b+V(k*2.0,14,11),1.1),(b+V(k*7.4,9.6,-4.2),b+V(k*5.6,17,-3),b+V(k*3.4,24,0),1.25),(b+V(k*13.6,14.6,-5),b+V(k*22,18,-5),b+V(k*26,26,-2),1.25),(b+V(k*16.8,23,-2),b+V(k*22.5,29,1),b+V(k*23,36,4),1.0),(b+V(k*5.6,16.6,-3),b+V(k*9,22,-1),b+V(k*8.5,29,2),.8)):
            P_+=tube([p,q,r_],[s,s*.8,.15],'bark',8)
        for c,d,l in((b+V(k*25.4,25,-2.4),(k,.2,.3),5.5),(b+V(k*13.4,34,3.6),(k*.6,.7,.3),5.5),(b+V(k*3.6,23,-.4),(-k*.5,.8,.3),4.6),(b+V(k*22.8,35,3.6),(k*.8,.5,.2),4.8),(b+V(k*16,18.5,-4.2),(k*.2,-1,.4),5),(b+V(k*17,26,-1),(k,.5,.2),5.5),(b+V(k*8.6,28.6,2),(k*.3,1,.2),5),(b+V(k*2.1,13.6,10.6),(k*.2,1,.4),4.6),(b+V(k*21,19.6,-4.6),(k*.6,-.6,.3),5),(b+V(k*10,13,-4.6),(-k*.2,1,.4),4.5)):P_.append(plate(c,frame(nrm(V(*d)),V(0,.35,1)),leaf_poly(l,l*.36),.35,'moss'))
        for c in(b+V(k*20,17.2,-5),b+V(k*8.8,27,1)):   # little wisps hang from the branches
            P_+=[C(c,c-V(0,5,0),.22,.22,m('barkD')),E(c-V(0,6.6,0),(1.7,2.1,1.7),m('sap')),E(c-V(0,4.6,0),(1.0,.6,1.0),m('bark'))]
    # moss mane
    rows=[]
    for y,z,r,n,l in((69,24.5,3.6,9,8),(64.5,22.0,4.6,10,9),(59.5,19.5,5.6,11,10)):
        for i in range(n):t=2*np.pi*(i+.5*(n%2))/n;o=V(np.sin(t),0,np.cos(t));rows.append((V(0,y,z)+o*V(r*.8,0,r*.8),o*.6+V(0,-1,0)))
    tufts(P_,rows,'moss',8.5,2.0)
    for hip,kn,ho,an in(((5.4,46,14),(6.4,27,17.5),0,(6.0,5,15)),((-5.4,46,14),(-6,30,25),0,(-6,14,20)),):
        hip,kn,an=(V(*v) for v in(hip,kn,an));P_.append(blob([C(hip,kn,4.2,2.1,0),C(kn,an,2.2,1.5,0)],1.4,'bark'));P_.append(K(an+V(0,1.2,0),an+V(0,-4.2,1),1.8,2.7,m('hoof')))
    for k,z0 in((1,-19),(-1,-15)):
        hip,st,hk,an=V(k*5.4,46,z0),V(k*6.6,33,z0+5),V(k*6.4,19,z0-5.5),V(k*6.2,5,z0-2);P_.append(blob([C(hip,st,5.0,3.0,0),C(st,hk,2.8,1.9,0),C(hk,an,2.0,1.5,0)],1.6,'bark'));P_.append(K(an+V(0,1.2,0),an+V(0,-4.4,1),1.8,2.7,m('hoof')))
    back=blob([E((0,56,14),(6,5,7),0),C((0,58.5,12),(0,57,-13),3.4,3.6,0),E((0,53,-16),(7.4,6.6,7.4),0)],3,'moss');P_.append(shell(back,.7,lambda p:(54.5+1.3*np.sin(p[...,2]*.8)+.8*np.sin(p[...,2]*1.9)-p[...,1])*.7,'moss'))
    tufts(P_,[(V(x,54+y,-23.5),V(x*.25,d,-1)) for x,y,d in((-1.6,0,-.5),(1.6,0,-.5),(0,1.4,-.1),(0,-1.4,-.9))],'moss',8.5,1.9)
    for p,q,r_,sd in () and ((V(-7.2,54,13),V(-8.8,46,16),V(-5.8,38,14),1),(V(-7.6,53,-14),V(-9.4,47,-19),V(-7.8,40,-18),2)):a(vine([p,q,r_],.75,'leaf','bone',sd,2,2.2,10))
    fx=[];c=V(18,0,66)
    for i in range(12):
        t=np.radians(i*30+10);p=c+V(np.cos(t)*23,-1,np.sin(t)*23);d=V(-np.cos(t),0,-np.sin(t));h=17+2*(i%3);fx+=vine([p,p-d*2.2+V(0,h*.5,0),p+d*1.5+V(0,h*.85,0),p+d*7+V(0,h,0)],[2.3,1.8,1.2,.2],'bark','bone',i,3,2.6,12)
    for i in range(9):
        q=c+cam(yaw)(27+i*6.6,0,4);q[1]=0;fx+=spike(q,V(.1*(-1)**i,1,0),9+i*1.1,2.0,'bark',cam(yaw)(1.5,0,0),5)+spike(q+cam(yaw)(1.6,0,1.6),V(.4,1,.4),6+i*.5,1.2,'bone',(0,0,0),4)
    return P_,fx,dict(yaw=yaw,W=300,H=340,ox=-22,fW=410,fox=-110)
B_={'old-briarback':briarback,'thistle-queen':thistle,'hollow-stag':stag}
