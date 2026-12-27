# new shapes for Bloodshot, the level 50 staff
import sys;sys.path.insert(0,'/home/user/bake/all')
from wp import *
TAU=2*np.pi
def cord(y0,y1,r=.72,R=.8,turn=13,cols=('ebon','ebon','blood'),n=44):
    o=[]
    for i,c in enumerate(cols):
        ph=i*TAU/len(cols);t=np.linspace(0,1,n+1);q=[V(np.cos(ph+u*turn)*R,y0+(y1-y0)*u,np.sin(ph+u*turn)*R) for u in t];rr=r if c=='ebon' else r*.8;o+=[C(q[i],q[i+1],rr,rr,m(c)) for i in range(n)]
    return o
def foot(y=-22.5):return [E((0,y,0),(2.3,2.5,2.3),m('ebon')),torus((0,y+2.0,0),1.75,.5,'blood'),E((0,y-2.6,0),(1.0,1.1,1.0),m('blood'))]
def veins(x,y,r,seed=1,n=9,r0=4.9):   # red veins that run from the rim of the eye toward the iris
    a=np.arctan2(y,x);d=np.full(x.shape,9.)
    rs=np.random.RandomState(seed)
    for i in range(n):
        a0=(i+rs.uniform(-.25,.25))*TAU/n;w=rs.uniform(.10,.17);l=rs.uniform(0,1.6);ph=rs.uniform(0,6)
        c=a0+w*np.sin(r*1.7+ph);e=np.abs((a-c+np.pi)%TAU-np.pi)*r-(.10+.06*(r-r0));e=np.where(r<r0+l,9.,e);d=np.minimum(d,e)
        c2=a0+w*np.sin((r0+l+1.6)*1.7+ph)+(.16*(1 if i%2 else -1))*(r-(r0+l+1.6));e=np.abs((a-c2+np.pi)%TAU-np.pi)*r-.16;d=np.minimum(d,np.where(r<r0+l+1.6,9.,e))
    return d<.12
def eyeball(c,R,look=(0,0),iris=4.1,pup=1.75):
    def mt(q):
        x,y=q[...,0]-look[0],q[...,1]-look[1];r=np.hypot(x,y);f=q[...,2]>0
        o=WH(veins(x,y,r,r0=iris+.8),m('blood'),m('marble'));o=WH(r<iris+.55,m('bloodD'),o);o=WH(r<iris-.1,m('blood'),o);a=np.arctan2(y,x);o=WH((r<iris-.9+.35*np.sin(a*9)),m('g_red'),o);o=WH(r<pup,m('black'),o)
        o=WH(np.hypot(x+iris*.42,y-iris*.30)<iris*.24,m('white'),o)
        return WH(f,o,m('marble'))
    return E(c,(R,R,R),mt)
def tired():   # A: one big tired eye. The handle is the nerve it hangs on to
    c=V(0,27.2,0);R=8.7;S=R+.75
    yu=lambda x:2.3-.034*x*x;yl=lambda x:-5.2+.054*x*x
    def op(q):   # below zero in the gap between the lids
        x,y=q[...,0],q[...,1];return np.maximum(np.maximum(y-yu(x),yl(x)-y),1.2-q[...,2])
    def mt(q):
        x,y,z=q[...,0],q[...,1],q[...,2];e=op(q);f=z>0;o=np.full(x.shape,m('ebon'))
        o=WH(f&(np.abs(y-(yu(x)*.75+4.4))<.30),m('shadeD'),o)                       # fold of the upper lid
        o=WH(f&(y<yl(x))&(y>yl(x)-2.5),m('bloodD'),o);o=WH(f&(np.abs(y-(yl(x)-2.7))<.28),m('shadeD'),o)   # bag under the eye
        return WH(e<.7,m('blood'),o)
    lid=F(c,None,S+.4,lambda q:np.maximum(np.maximum(np.linalg.norm(q,axis=-1)-S,R-.5-np.linalg.norm(q,axis=-1)),-op(q)),mt,.7)
    o=cord(-21.5,16.5)+foot()+wrap(-5,5,1.75)+[eyeball(c,R,(0,-.7),3.3,1.45),lid]
    for x,l,lean in((-6.6,3.6,-.9),(-3.6,4.4,-.42),(0,4.8,0),(3.6,4.4,.42),(6.6,3.6,.9)):   # lashes, soft and curved
        y=yu(x)+.5;z=np.sqrt(max(S*S-x*x-y*y,1));p=c+V(x,y,z-.2);o+=tube([p,p+V(lean*1.6,.5,2.0),p+V(lean*2.6,l*.75,2.6)],[.62,.5,.12],'ebon',7)
    for az,up in((25,-3.6),(-25,-3.6),(80,1.5),(-80,1.5),(128,4.5),(-128,4.5),(180,6.0)):   # the nerve spreads out and holds the eye
        a=np.radians(az);P_=[V(0,14.5,0)]+[c+V(np.sin(a)*np.sqrt(max(S*S-h*h,0)),h,np.cos(a)*np.sqrt(max(S*S-h*h,0)))*1.02 for h in np.linspace(-8.6,up,5)];o+=tube(P_,[1.5,1.25,.95,.7,.3],'ebon' if abs(az)!=80 else 'blood',22)
    p=c+V(3.4,yl(3.4)-.4,np.sqrt(S*S-3.4**2-yl(3.4)**2)+.25);o+=[C(p,p+V(.1,-2.6,.1),.35,.85,m('blood')),E(p+V(.1,-3.0,.15),(1.05,1.15,1.0),m('blood')),E(p+V(-.25,-2.8,1.0),(.3,.38,.2),m('g_red2'))]
    return flat_(o)
def lantern_():   # B: a shepherd's crook with an eye burning in a lantern
    o=[C((0,-21,0),(0,16,0),1.05,1.05,m('ebon'))]+foot()+wrap(-5,5,1.45)+[torus((0,y,0),1.25,.42,'blood') for y in(-13,10.5,13)]
    o+=tube([(0,15,0),(-1.4,24,0),(-.6,33,0),(4.5,39.4,0),(11.2,38.2,0),(13.2,32.6,0),(9.8,30.0,0),(8.2,32.6,0)],[1.1,1.25,1.35,1.45,1.3,1.05,.8,.5],'ebon',40)
    o+=[torus((-.9,30,0),1.55,.42,'blood',(.1,1,0)),torus((4.2,39.0,0),1.65,.42,'blood',(1,.7,0))]
    T=V(12.6,30.0,0);o+=[torus(T+V(.2,.2,0),1.1,.32,'gold',(0,0,1)),K(T+V(0,-.8,0),T+V(0,-4.2,0),.8,5.2,m('ebon')),torus(T+V(0,-4.4,0),5.0,.5,'gold')]
    b=T+V(0,-10.4,0);o+=[E(b,(4.0,5.4,4.0),m('g_red')),E(b+V(0,-1.2,0),(4.25,4.4,3.9),m('blood')),E(b+V(0,.2,3.6),(.75,2.8,.75),m('black')),E(b+V(-1.6,2.4,3.0),(.7,.9,.5),m('g_red2'))]
    for a in range(6):
        a=np.radians(30+a*60);u=V(np.sin(a),0,np.cos(a));o+=tube([T+V(0,-4.2,0)+u*4.7,b+u*5.6,T+V(0,-16.6,0)+u*3.9],[.42,.42,.42],'gold',8)
    o+=[torus(T+V(0,-16.6,0),4.0,.55,'gold'),K(T+V(0,-16.4,0),T+V(0,-18.6,0),4.0,1.2,m('ebon')),E(T+V(0,-19.6,0),(.8,1.2,.8),m('blood'))]
    return flat_(o)
def hour():   # C: an hourglass that drips
    o=[C((0,-21,0),(0,15,0),1.05,1.05,lambda q:WH(np.abs((np.arctan2(q[...,2],q[...,0])-q[...,1]*.35+np.pi)%TAU-np.pi)<.4,m('blood'),m('ebon')))]+foot()+wrap(-5,5,1.45)
    y0,y1=18.,38.;ym=(y0+y1)/2
    rf=lambda y:.95+4.7*np.abs(np.sin(np.clip((y-ym)/(y1-ym),-1,1)*np.pi*.62))**.9
    def mt(q):
        y=q[...,1]+ym;x=q[...,0];o=np.full(x.shape,m('ghost'));o=WH(y<y0+6.6+.5*np.sin(x*1.1),m('blood'),o);o=WH((y>ym)&(y<ym+4.6-.10*x*x*0),m('blood'),o);o=WH(np.abs(y-(y0+6.6+.5*np.sin(x*1.1)))<.35,m('g_red'),o);o=WH(np.abs(y-(ym+4.6))<.3,m('g_red'),o)
        return WH((np.abs(x+2.7)<.42)&(q[...,2]>0)&(np.abs(np.abs(y-ym)-5.6)<2.0),m('g_white'),o)
    o.append(F(V(0,ym,0),None,13,lambda q:np.maximum(np.hypot(q[...,0],q[...,2])-rf(q[...,1]+ym),np.abs(q[...,1])-(y1-ym))*.7,mt,.6))
    for y,s in((y0,-1),(y1,1)):o+=[K((0,y-.9,0),(0,y+.9,0),7.4,7.4,m('ebon')),torus((0,y,0),7.3,.5,'gold'),K((0,y+s*.8,0),(0,y+s*2.4,0),5.4,3.4,m('ebon'))]
    for a in(45,135,225,315):
        a=np.radians(a);u=V(np.sin(a),0,np.cos(a))*6.3;o+=[C(V(0,y0,0)+u,V(0,y1,0)+u,.55,.55,m('gold')),E(V(0,ym,0)+u,(.95,1.2,.95),m('gold'))]
    o+=[K((0,13.0,0),(0,16.4,0),1.3,4.6,m('ebon')),E((0,y1+3.0,0),(1.9,2.0,1.9),m('blood'))]
    return flat_(o)
def rose():   # D: a black stem and a red rose with an eye for a heart
    c=V(0,27.5,0);o=[]
    q=[V(.8*np.sin(u*5),-21+42*u,.5*np.cos(u*6)) for u in np.linspace(0,1,40)];o+=[C(q[i],q[i+1],1.0,1.0,m('ebon')) for i in range(39)]+foot()+wrap(-5,5,1.6)
    for r,n,l,w,z,tl,mm,ph in((7.4,6,5.4,5.2,-1.6,18,'bloodD',0),(5.4,5,4.6,4.4,.2,34,'blood',.5),(3.7,5,3.4,3.3,1.9,52,'bloodD',.2),(2.7,4,2.3,2.4,3.2,66,'blood',.6)):
        for i in range(n):
            a=(i+ph)*TAU/n+.5;u=V(np.cos(a),np.sin(a),0);nn=nrm(V(0,0,1)*np.cos(np.radians(tl))-u*np.sin(np.radians(tl)));Rm=frame(nrm(np.cross(nn,np.cross(u,nn))),nn)
            def mt(q,l=l,w=w,mm=mm):e=(q[...,0]/(w*(1+.16*q[...,1]/l)))**2+(q[...,1]/l)**2;return WH((e>.80)&(q[...,1]>-l*.3),m('g_red') if mm=='blood' else m('blood'),m(mm))
            o.append(F(c+u*r+V(0,0,z),Rm,max(l,w)+2,lambda q,l=l,w=w:(np.sqrt((q[...,0]/(w*(1+.16*np.clip(q[...,1]/l,-1,1))))**2+(q[...,1]/l)**2+((q[...,2]-.10*(q[...,1]**2)/l*-1)/.75)**2)-1)*.7,mt,.6))
    o+=eye(c+V(0,0,3.6),2.5)
    for a in(59,119,179,-1,-61,-121):a=np.radians(a);u=V(np.cos(a),np.sin(a),0);o.append(leaf_(c+V(0,0,-3.4)+u*4.5,u+V(0,0,-.10),11.4,3.0))
    o+=tube([(0,19,0),(0,22,-2.4),(0,26.6,-3.2)],[1.0,1.3,2.2],'ebon',8)
    for y,k in((12,1),(8.5,-1),(-9,1),(-13,-1)):o.append(spike((k*.8,y,0),V(k,.5,0),2.6,.7,'ebon',(0,.5,0)))
    o+=[leaf_(V(.6,14,0),V(1,.5,.3),7.5,2.4),leaf_(V(-.6,-10.5,0),V(-1,.35,.3),6.,2.)]
    return flat_(o)
def leaf_(p,d,l,w):
    import mob;return mob.leaf(p,d,(0,0,1),l,w,'ebon','blood')
D={'tired':tired,'lantern':lantern_,'hour':hour,'rose':rose,'old':staff_old,'new':staff}
def job(a):
    n,yaw=a;im=paint(D[n](),yaw=yaw,W=280,H=280,ss=2,ox=0,oy=112,H0=(0,40,0));im.save(f'/home/user/bs/out/{n}_{yaw}.png');return n,yaw,im.getbbox()
if __name__=='__main__':
    from multiprocessing import Pool
    N=sys.argv[1].split(',');Y=[int(x) for x in sys.argv[2].split(',')]
    with Pool(4) as p:print(p.map(job,[(n,y) for n in N for y in Y],chunksize=1))
    z=int(sys.argv[3]) if len(sys.argv)>3 else 3;I=[Image.open(f'/home/user/bs/out/{n}_{y}.png') for n in N for y in Y];I=[i.crop(i.getbbox()) for i in I]
    S=Image.new('RGB',(sum(i.width for i in I)*z+20*len(I),max(i.height for i in I)*z+20),(150,154,172));x=10
    for i in I:b=i.resize((i.width*z,i.height*z),0);S.paste(b,(x,10),b);x+=b.width+20
    S.save('/home/user/bs/sheet.png');print(S.size)
