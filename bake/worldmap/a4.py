from blib import *
from a1 import tufts
def nullblade():
    yaw=36;cm=cam(yaw);P_=[]
    hy,sy=29.0,49.0
    for k in(-1,1):
        hip=V(k*3.6,hy,0);an=V(k*6.4,4.2,3.6*k-.5);kn=ik(hip,an,13.2,(k*.45,0,1));u=nrm(an-kn);v=nrm(kn-hip)
        P_+=[C(hip,kn,3.7,3.1,m('vsteelD')),K(hip+v*2.0,kn-v*1.4,4.3,3.7,m('vsteel')),C(kn,an,2.9,2.4,m('vsteelD')),K(kn+u*2.0,an-u*.8,3.5,3.3,m('vsteel')),K(an-u*1.5,an-u*.2,3.5,3.7,m('vglow'))]
        P_+=[shard(kn+V(0,-2.4,1.2),V(k*.12,1,.42),7.5,3.1,'vsteel',(0,0,1),.8),B(V(an[0]+k*.4,.6,an[2]+1.6),(2.7,.6,5.4),.4,m('dark'),rot(k*10)),blob([E((an[0]+k*.2,2.4,an[2]+.4),(2.8,2.3,3.4),0),E((an[0]+k*.8,1.7,an[2]+4.6),(2.2,1.6,3.2),0)],1,'vsteel')]
    P_.append(cape(V(0,sy+1.0,-4.4),V(-2.5,3.5,-15),7.4,14.5,'vcape','vsteelD',(0,.2,-1),7.5,6,3,1.3,seed=3,tw=.9))
    P_.append(K((0,hy+6.5,0),(0,hy-1,0),5.4,6.4,m('vsteelD'),0,0,.8))
    P_.append(blob([E((0,43.5,0),(8.2,8.0,6.2),0),E((0,36.0,0),(5.8,4.4,4.9),0)],2.5,'vsteel'));P_.append(shard(V(0,35.5,5.2),V(0,1,.12),12.5,4.6,'vsteel',(0,0,1),.55))
    P_+=[K((0,hy+3.0,0),(0,hy+.6,0),6.3,6.6,m('strap'),0,0,.82),B((0,hy+1.8,5.5),(1.9,1.7,.7),.4,m('steel'))]
    for k in(-1,1):   # hip plates and split skirt
        for j in range(2 if k<0 else 1):P_.append(plate(V(k*(5.0+j*.9),hy+1.2-j*3.4,1.2-.2*j),frame(V(-k*.22,1,-.1),V(k*.9,.1,.5)),[(-3.3,0),(3.3,0),(3.6,-4.2),(0,-6.0),(-3.6,-4.2)],.7,'vsteel' if j%2==0 else 'vsteelD',lambda x,y:-.05*x*x))
    P_.append(cape(V(0,hy+.6,5.9),V(.5,12.5,9.4),2.7,3.5,'vcape','vsteelD',(0,.1,1),2.6,2,1,.3,seed=5,curl=.3,tw=.7))
    # closed helm: thin bright slit, tall fin
    H=V(0,59.5,1.4);P_+=[K((0,54,.4),(0,49.6,.2),3.6,5.8,m('vsteelD'),0,0,.86),blob([E(H,(5.5,6.6,5.9),0),E(H+V(0,-3.9,2.2),(4.0,3.6,4.2),0)],2,'vsteel'),torus(H+V(0,-6.0,.6),4.9,.8,'vsteelD',(0,1,.15))]
    P_.append(plate(H+V(0,.5,0),frame((0,1,0),(0,0,1)),[(-4.6,.9),(-1.0,-.2),(-.55,-4.6),(.55,-4.6),(1.0,-.2),(4.6,.9),(4.6,2.0),(0,1.1),(-4.6,2.0)],.55,'black',lambda x,y:6.55-.115*x*x-.012*(y+1)**2+.03*np.clip(-y-1,0,9)));P_.append(plate(H+V(0,.5,0),frame((0,1,0),(0,0,1)),[(-3.9,1.15),(-1.0,.25),(-.9,.85),(-3.7,1.65)],.5,'g_vio',lambda x,y:6.85-.115*x*x));P_.append(plate(H+V(0,.5,0),frame((0,1,0),(0,0,1)),[(3.9,1.15),(1.0,.25),(.9,.85),(3.7,1.65)],.5,'g_vio',lambda x,y:6.85-.115*x*x))
    P_.append(K(H+V(0,8.6,-.6),H+V(0,5.6,-.3),1.5,2.6,m('vglow')))   # plume
    for dx,l,r in((0,1.0,2.5),(-1.5,.86,2.0),(1.5,.86,2.0)):P_+=tube([H+V(dx*.3,8.0,-.6),H+V(dx,14.0*l,-3.4),H+V(dx*1.3,13.0*l,-10.5),H+V(dx*1.2,5.0*l,-16),H+V(dx,-2.5*l,-17.5)],[r*.8,r*1.1,r*1.15,r*.8,.15],'vcape',18)
    for k in(-1,1):P_.append(shard(H+V(k*5.2,-1.6,-.4),V(k*.5,1,-.35),9.5,2.1,'vsteelD',(k,0,.3),.5))
    # sword held upright in front, both hands on the grip
    d=nrm(cm(.30,1,.10));g=V(0,37.0,0)+cm(11.5,0,10.0);Y=frame(d,cm(.12,0,1));bw=2.9;BL=43
    for k in(-1,1):
        S=V(k*9.6,47.6,.4);h=g-d*(1.2 if k>0 else 5.4);A,el,u=arm(S,h,10.6,(k*.9,-.6,-.4),2.9,'vsteelD');P_+=[A,K(el+u*1.2,h-u*1.6,3.1,3.8,m('vsteel')),K(h-u*2.3,h-u*1.5,3.8,3.9,m('vglow')),shard(el-u*1.2-V(0,.6,0),-u+V(0,.2,-.4),5.0,2.7,'vsteel',(0,1,0),.8)]
        for j in range(3):P_.append(E(S+V(k*(1.0+j*1.25),2.6-j*2.4,0),(5.6-.35*j,3.7-.3*j,5.4-.3*j),(lambda jj:lambda q:WH(q[...,1]<-1.0+.1*jj,m('vglow' if jj==2 else 'vsteelD'),m('vsteel')))(j),rot(0,0,-k*(22+8*j))))
        P_.append(shard(S+V(k*3.0,4.6,-.6),V(k*.7,1,-.2),8.0,2.4,'vsteelD',(0,0,1),.7));P_+=hand(h,d,cm(.2,0,1),'vsteelD',1.75)
    P_+=[C(g-d*8.6,g+d*2.0,1.05,1.05,m('strap')),shard(g-d*8.2,-d,4.2,1.9,'vsteel',(0,0,1),.9)]
    P_.append(plate(g+d*2.6,Y,[(-7.8,2.6),(-6.4,-.9),(0,-1.6),(6.4,-.9),(7.8,2.6),(4.2,1.1),(-4.2,1.1)],1.0,'vsteel'))
    P_.append(plate(g+d*3.4,Y,[(-bw,0),(bw,0),(bw*.86,BL*.62),(bw*1.2,BL*.80),(0,BL),(-bw*1.2,BL*.80),(-bw*.86,BL*.62)],.8,lambda q,e:WH(e>-.8,m('vglow'),WH(np.abs(q[...,0])<.42,m('black'),m('vsteel'))),edge=2.6))
    # oath ribbon on the grip
    P_.append(plate(g-d*7.0,frame(nrm(cm(.35,1,0)),cm(0,0,1)),[(-.9,0),(.9,0),(1.1,-6),(1.6,-10.5),(0,-9.0),(-1.6,-10.5),(-1.1,-6)],.3,'red',lambda x,y:.5*np.sin(y*.5)))
    fx=[];c=g+d*18
    for r,w,a0,a1 in((27,2.6,-62,62),(33.5,1.7,-50,50)):
        n=26;t=np.linspace(np.radians(a0),np.radians(a1),n+1);pt=[c+cm(np.cos(a)*r*.72,np.sin(a)*r,3) for a in t]
        for i in range(n):f=lambda j:.12+w*np.cos((j/n-.5)*np.pi)**1.0;fx.append(C(pt[i],pt[i+1],f(i),f(i+1),m('vglow')))
    for x,y,s in((14,14,3.2),(20,-8,2.6),(9,-20,2.2),(31,3,2.6)):fx.append(plate(c+cm(x,y,6),frame(cm(0,1,0),cm(0,0,1)),star_poly(4,s*1.5,s*.4),.4,'g_vio2'))
    return P_,fx,dict(yaw=yaw,W=260,H=280,ox=0,fox=-20)
def tint(im,ramp,al):
    a=np.array(im).astype(float);L=(a[...,:3]@V(.3,.55,.15))/255;R=up7(ramp,24);c=R[np.clip((L**.8*23).astype(int),0,23)];o=np.dstack([c,(a[...,3]>0)*al]).astype(np.uint8);return Image.fromarray(o)
def copies(offs,ramp,al=150):   # shadow copies: whole figures, farthest first, never blended into each other
    def post(im,base):
        lay=Image.new('RGBA',im.size);t=tint(base,ramp,255)
        for dx,dy in offs:s=t.transform(im.size,Image.AFFINE,(1,0,-dx,0,1,-dy));lay.paste(s,(0,0),s.split()[3])
        a=np.array(lay);a[...,3]=(a[...,3]>0)*al;o=Image.fromarray(a);o.alpha_composite(im);return o
    return post
def hunter():
    yaw=36;cm=cam(yaw);P_=[];hy,sy=31.0,49.5
    for k in(-1,1):
        hip=V(k*2.8,hy,0);an=V(k*5.0,3.8,5.0*k-1);kn=ik(hip,an,14.4,(k*.3,0,1));u=nrm(an-kn);P_+=[blob([C(hip,kn,2.7,2.1,0),C(kn,an,2.0,1.6,0)],.8,'dark'),K(kn+u*2.4,an,2.5,2.2,m('paleD')),torus(kn+u*2.9,2.45,.5,'pale',u),K(an-u*4.0,an-u*3.2,2.4,2.5,m('strap')),B(V(an[0]+k*.4,.6,an[2]+1.4),(2.1,.6,4.6),.4,m('dark'),rot(k*9)),blob([E((an[0]+k*.2,2.2,an[2]+.4),(2.2,2.0,3.0),0),E((an[0]+k*.7,1.6,an[2]+4.0),(1.7,1.4,2.8),0)],1,'paleD')]
    # long pale coat, open at the front
    P_.append(cape(V(0,hy+4,-3.0),V(-2,8.5,-11.5),5.2,11.5,'pale','paleD',(0,.2,-1),4.5,5,3,1.1,seed=8,tw=1.0,curl=2.6))
    for k in(-1,1):P_.append(cape(V(k*4.4,hy+3.6,2.0),V(k*8.6,11.5,4.6-k*1.0),3.6,5.8,'pale','paleD',(k*.85,.1,.55),3.5,3,2,.7,seed=10+k,tw=.9,curl=1.4))
    P_.append(blob([E((0,43.5,0),(6.3,8.0,4.7),0),E((0,36.5,0),(5.0,4.6,4.1),0)],2,'pale'));P_+=[K((0,hy+5.4,0),(0,hy+3.0,0),5.3,5.6,m('strap'),0,0,.82),B((.4,hy+4.2,4.7),(1.4,1.2,.5),.3,m('steelD'))]
    for y in(39.5,42.5,45.5):P_+=[E((.9,y,4.55-abs(y-43)*.06),(.6,.6,.5),m('steelD'))]
    P_.append(C(V(-5.6,50,2.6),V(5.2,37.5,4.0),1.0,1.0,m('strap')))
    # the Queen's contract, rolled and sealed
    s0=V(-5.9,hy+1.4,3.0);P_+=[C(s0+cm(-2.6,-.6,.4),s0+cm(2.8,-1.5,.4),1.25,1.25,m('page')),K(s0+cm(.3,-1.05,.4)+cm(.5,-.08,0),s0+cm(-.2,-.9,.4)-cm(.4,-.08,0),1.42,1.42,m('red')),E(s0+cm(.2,-1.1,1.8),(1.0,1.0,.5),m('gold'))]
    # quiver of quills
    qd=nrm(V(-.55,1,-.1));qb=V(1.5,36,-6.4);P_+=[C(qb,qb+qd*15,2.0,2.3,m('hideD')),K(qb+qd*15.6,qb+qd*14.2,2.7,2.7,m('strap'))]
    for o in((-1,0,.4),(.7,0,.8),(.1,0,-.8),(1.3,0,-.4)):q=qb+qd*14.5+V(*o);P_+=[C(q,q+qd*6.0,.36,.36,m('wood'))]+[plate(q+qd*4.2,frame(qd,cm(np.sin(a),0,np.cos(a))),[(-1.2,.8),(0,0),(1.2,.8),(1.2,4.2),(0,3.4),(-1.2,4.2)],.18,'bone') for a in(0,1.5)]
    # hood and bone mask with one dark slit
    H=V(0,59.0,1.6);P_.append(K((0,54.5,.6),(0,49.0,.2),3.4,7.6,m('paleD'),8,.35,.84))
    P_.append(blob([E(H+V(0,0,.5),(4.7,5.9,4.7),0),E(H+V(0,-4.4,2.6),(2.4,3.0,2.8),0)],2,'bone'))
    for k in(-1,1):P_+=[E(H+V(k*2.15,-.5,4.85),(1.5,.72,.7),m('black'),rot(k*22,0,-k*12)),E(H+V(k*2.15,-.55,5.25),(.62,.5,.55),m('g_vio'),rot(k*22)),C(H+V(k*1.1,-3.0,5.2),H+V(k*.9,-5.6,5.1),.26,.2,m('strap'))]
    P_.append(plate(H+V(0,2.4,4.6),frame((0,1,-.25),(0,.2,1)),[(-.55,-1.2),(.55,-1.2),(.4,2.2),(-.4,2.2)],.45,'vglow'))
    def hood(q):
        e=np.linalg.norm(q/V(6.6,7.6,7.0),axis=-1);d=(e-1)*6.4;pk=np.linalg.norm((q-V(0,3.8,-5.6))/V(3.2,3.4,5.6),axis=-1);d2=(pk-1)*3.2;h=np.clip(.5+.5*(d-d2)/3,0,1);d=d+(d2-d)*h-3*h*(1-h);op=np.linalg.norm((q-V(0,-1.4,6.6))/V(4.9,6.2,6.6),axis=-1);return np.maximum(d,-(op-1)*4.8)
    P_.append(F(H,None,13,hood,lambda q:WH(np.linalg.norm((q-V(0,-1.4,6.6))/V(4.9,6.2,6.6),axis=-1)<1.13,m('paleD'),m('pale')),.55))
    P_.append(K((0,53.6,.6),(0,46.4,.4),4.4,9.4,lambda q:WH(q[...,1]<-2.7,m('paleD'),m('pale')),9,.45,.8,.3,.7));P_.append(E((0,50.4,6.2),(1.5,1.5,.8),m('gold')));P_.append(E((0,50.4,6.9),(.75,.75,.5),m('gem')))
    # heavy crossbow, aimed across
    ax=nrm(cm(1,-.10,.42));up=nrm(cm(.10,1,0));CF=frame(ax,up);c0=V(0,42.6,0)+cm(-4.5,0,9.6);T=lambda x,y,z=0:c0+CF@V(x,y,z)
    P_+=[C(T(0,-9,-.6),T(0,2,0),1.55,1.25,m('wood')),C(T(0,2,0),T(0,19,0),1.25,1.1,m('wood')),plate(T(0,-9.5,-.4),frame(-ax,CF[:,0]),[(-1.1,0),(1.2,0),(1.5,4.5),(-2.6,5.2)],1.0,'wood'),B(T(0,17.4,.1),(1.9,1.5,1.5),.4,m('steelD'),CF),B(T(0,1.0,1.3),(1.1,1.6,.7),.3,m('steelD'),CF)]
    for k in(-1,1):P_+=tube([T(0,18.0,.2),T(k*6.5,17.4,.2),T(k*12.5,13.4,.2),T(k*14.5,10.6,.2)],[1.35,1.2,.8,.5],'bone',12)+[C(T(k*14.3,10.9,.4),T(0,2.4,1.6),.2,.2,m('string')),E(T(k*14.5,10.6,.2),(.75,.75,.75),m('steelD'))]
    P_+=[C(T(0,2.4,1.75),T(0,21.5,1.6),.42,.42,m('wood')),shard(T(0,20.8,1.6),ax,5.2,1.15,'vsteel',up,.6)]
    for k,h,b in((-1,T(0,-1.6,-1.6),10.4),(1,T(0,10.4,-1.4),10.4)):
        S=V(k*7.0,48.0,0);A,el,u=arm(S,h,b,(k*.7,-1,-.4),2.3,'pale',1.9);P_+=[A,K(el+u*3.6,h-u*1.4,2.5,2.9,m('paleD')),torus(h-u*1.6,2.7,.42,'strap',u)]+hand(h,ax,-up if k>0 else cm(0,-.4,1),'dark',1.4)
    fx=[]
    for i in range(3):p=T(0,34+i*13,1.6);fx+=[C(p,p-ax*7,.42,.42,m('wood')),shard(p,ax,5,1.2,'vglow',up,.6),C(p-ax*8.5,p-ax*13,.55,.1,m('g_vio'))]
    for i in range(5):p=cm(-12-i*8.5,0,24+(-1)**i*2.2)*V(1,0,1)+V(0,.3,0);fx+=[E(p,(1.6,.25,2.6),m('g_vio'),rot(yaw+60)),E(p+cm(-2.6,0,0)*V(1,0,1),(1.1,.25,1.2),m('g_vio'),rot(yaw))]
    return P_,fx,dict(yaw=yaw,W=260,H=250,ox=-10,fox=30,post=copies([(-150,-22),(-76,-34)],MATS['vglow'][:4],150))
def regent():
    yaw=36;cm=cam(yaw);P_=[]
    # robe of night and a long patched mantle
    def hem(L):return lambda q:WH(q[...,1]<-L/2+1.3,m('vglow'),WH(q[...,1]<-L/2+3.0,m('vsteelD'),m('night')))
    P_.append(K((0,41,0),(0,1.5,0),5.2,17.0,hem(39.5),11,1.0,.9,.3,1.1))
    P_.append(cape(V(0,61,-4.6),V(-4,2.0,-21),9.0,22.5,'vcape','vsteel',(0,.25,-1),3.4,8,4,1.7,seed=21,tw=1.2,curl=4.2,th=.45))
    for k in(-1,1):P_.append(cape(V(k*7.6,60.0,1.5),V(k*13.2,8.0,8.5),4.6,6.6,'vcape','vsteel',(k*.8,.15,.6),2.6,3,2,.8,seed=22+k,tw=1.0,curl=1.6))
    P_.append(plate(V(-12.6,19.5,10.9),frame((0.05,1,-.18),V(-.8,.15,.6)),[(-2.6,-2.6),(2.4,-2.9),(2.8,2.3),(-2.3,2.7)],.5,lambda q,d:WH(d>-.55,m('strap'),m('vsteelD'))))
    P_.append(blob([E((0,52,0),(8.4,9.0,5.8),0),E((0,43.5,0),(5.9,4.8,4.8),0)],2.5,'night'));P_+=[K((0,44.0,0),(0,41.0,0),6.1,6.4,m('strap'),0,0,.82),B((0,42.5,5.3),(1.7,1.5,.6),.3,m('steelD')),C((0,56,5.8),(0,45,5.2),.6,.6,m('vglow'))]
    for x,l in((-3.4,6.2),(-2.0,7.6),(-4.8,5.2)):P_+=[C(V(x,41,5.0),V(x-.1,41-l,5.9),.36,.32,m('steel')),B(V(x-.1,41-l,5.9)+V(.7,.2,0),(.7,.35,.3),.1,m('steel'))]
    # tall broken collar
    for an,l in((-128,10),(-98,12.5),(-68,10.5),(150,9)):
        t=np.radians(an);o=V(np.sin(t),0,np.cos(t));P_.append(plate(V(0,58.4,-1.4)+o*V(6.6,0,5.0),frame(nrm(o*.55+V(0,1,-.12)),o),[(-2.7,-1),(2.7,-1),(3.2,l*.55),(.4,l),(-2.8,l*.7)],.6,lambda q,d:WH(d>-.6,m('vglow'),m('vsteel')),lambda x,y:-.05*x*x))
    P_.append(K((0,62.6,.2),(0,55.0,.6),4.0,10.2,lambda q:WH(q[...,1]<-2.7,m('vsteel'),m('vcape')),9,.45,.78,.5,.75));
    # a tired, gentle old face
    H=V(0,69.4,1.6);P_.append(C((0,61,0),H,2.4,2.3,m('skin')));P_.append(blob([E(H,(5.6,6.5,5.5),0),E(H+V(0,-4.0,2.0),(3.4,3.2,3.2),0)],2.2,'face'));P_+=eyes(H,4.95,5.05,-.5,'irisG',1.15,.72);P_.append(C(H+V(0,-.6,5.5),H+V(0,-2.3,6.1),.45,.62,m('face')))
    for k in(-1,1):P_+=[C(H+V(k*3.3,1.65,4.75),H+V(k*1.2,1.95,5.55),.36,.3,m('hairS')),C(H+V(k*2.9,-1.9,4.75),H+V(k*1.6,-2.15,5.15),.16,.16,m('skin'))]
    P_.append(blob([E(H+V(0,2.6,-1.4),(6.3,5.4,6.0),0)],1,'hairS'))
    for k in(-1,1):
        P_+=tube([H+V(k*1.4,6.6,3.0),H+V(k*4.8,4.2,4.0),H+V(k*6.0,-3,2.6),H+V(k*5.4,-10.5,4.0)],[1.1,1.7,1.6,.2],'hairS',12)+tube([H+V(k*4.4,3,-2),H+V(k*6.6,-5,-2.6),H+V(k*6.8,-13,-3)],[2.4,2.6,.25],'hairS',10)
        P_+=tube([H+V(k*4.2,-3.0,3.5),H+V(k*2.7,-6.4,4.8),H+V(k*1.0,-9.8,5.2)],[1.0,1.5,.2],'hairS',8)+tube([H+V(k*.3,-3.0,5.7),H+V(k*2.4,-4.0,5.0),H+V(k*3.2,-5.8,4.4)],[.6,.7,.12],'hairS',6)
    P_+=tube([H+V(0,-5.0,4.6),H+V(0,-8.4,5.6),H+V(0,-12.2,5.4)],[1.5,1.7,.2],'hairS',8)+tube([H+V(-1.6,7.4,1.8),H+V(-1.4,5.4,5.3),H+V(-3.0,3.0,5.6)],[1.0,1.1,.15],'hairS',7)+[C(H+V(-.8,-4.35,5.35),H+V(.8,-4.35,5.35),.24,.24,m('lip'))]
    # broken crown: pieces of a ring that float around his head
    cc=H+V(0,9.4,-1.0);ca=nrm(V(-.10,1,.12))
    for a0,a1 in((-38,38),(62,118),(140,205),(232,292)):P_+=ring(cc,8.4,.95,'vsteel',ca,12,a0,a1)
    X=nrm(np.cross(ca,V(.13,.2,1)));Z=np.cross(X,ca)
    for an,l in((0,9.5),(30,6.0),(-30,6.0),(90,7.5),(172,8.0),(262,7.5)):t=np.radians(an);P_.append(shard(cc+(X*np.cos(t)+Z*np.sin(t))*8.4,ca,l,1.7,'vsteel',X*np.cos(t)+Z*np.sin(t),.6))
    # the star he is holding shut, in a cage between his hands
    s=V(0,48.0,0)+cm(4.5,0,16.5);P_+=[E(s,(3.0,3.0,3.0),m('starg'))]
    P_.append(plate(s,frame(cm(0,1,0),cm(0,0,1)),star_poly(5,5.6,2.4),1.3,'starg',edge=2.4))
    for ax in((0,1,0),(1,0,.15),(.15,.1,1)):P_.append(torus(s,7.6,.62,'vsteel',cm(*ax)))
    P_+=[E(s+V(0,7.6,0),(1.3,1.3,1.3),m('vsteel')),E(s-V(0,7.6,0),(1.3,1.3,1.3),m('vsteel'))]
    for k in(-1,1):
        S=V(k*9.0,57.4,.4);h=s+cm(k*8.6 if k<0 else 8.4,-2.2,-.6);A,el,u=arm(S,h,10.8,(k*.9,-.9,-.5),2.7,'night');e=h-u*2.2
        P_+=[A,K(el-u*.4,e,2.9,5.2,lambda q:WH(q[...,1]<-2.9,m('vglow'),m('night')),7,.5),C(e-u*1.0,h,1.6,1.4,m('dark')),torus(h-u*1.5,1.9,.5,'steel',u),E(h,(1.7,1.7,1.7),m('dark'))]
        for y in(-1.8,-.3,1.2,2.6):b=h+cm(0,y*.55,.6);P_+=[C(b,b+cm(-k*1.7,.75+y*.1,1.0),.56,.5,m('dark')),C(b+cm(-k*1.7,.75+y*.1,1.0),b+cm(-k*3.0,1.5+y*.2,.6),.48,.38,m('skin'))]
        P_+=chain([h-u*1.7+V(0,-1.6,0),h+cm(-k*2.0,-9.5,1.5),s+V(0,-8.4,0)],'steelD',1.35,.42)
    # stars caught in the mantle
    for x,y,z,r in((-14.6,28,8.0,1.9),(-15.0,12.5,9.6,1.6)):P_.append(plate(V(x,y,z)+V(np.sign(x)*.5,0,.55),frame((0,1,-.12),V(np.sign(x)*.8,.12,.6)),star_poly(4,r*1.35,r*.42),.7,'g_vio2'))
    fx=[]
    n=26
    for r,w in((44,2.2),):
        t=np.linspace(np.radians(-60),np.radians(60),n+1);pt=[V(0,42,0)+cm(np.cos(a)*r*.75+4,np.sin(a)*r,6) for a in t];f=lambda j:.12+w*np.cos((j/n-.5)*np.pi);fx+=[C(pt[i],pt[i+1],f(i),f(i+1),m('vglow')) for i in range(n)]
    return P_,fx,dict(yaw=yaw,W=300,H=310,ox=4,fox=60,post=copies([(-206,-16),(-106,-30)],MATS['vglow'][:4],150))
B_={'captain-nullblade':nullblade,'pale-hunter':hunter,'void-regent':regent}
