"""props23.py: what version 2.3 added or drew anew: tents, stumps, graves, the prison, the kitchen, the library, the desert town, the last cage. Units: 1 = 4 cm, a person is 45 tall.
python3 props23.py NAME ... bakes those, without a name all of them"""
import sys;W23=sys.argv[1:];sys.argv=sys.argv[:1]
import decor
from decor import *
import props as PR
from PIL import Image,ImageDraw,ImageFont
J3={}
# ---- building with sheets, slabs and letters
def surf(f,nu,nv,mat,shade=None,inner=None,off=.0,c0=None,wrap=False):
    """a sheet of cloth or stone: f(u,v) gives a point, u and v from 0 to 1. Seen from both sides"""
    U,W=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv));p=np.array([[f(u,w) for u in U[0]] for w in W[:,0]],float);du=np.gradient(p,axis=1);dv=np.gradient(p,axis=0)
    if wrap:du[:,0]=du[:,-1]=p[:,1]-p[:,-2]
    n=np.cross(du,dv);n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-9);v=p.reshape(-1,3);n=n.reshape(-1,3);c_=v.mean(0) if c0 is None else V(*c0)
    if inner is not None and ((v-V(v[:,0].mean(),v[:,1].min()-4,v[:,2].mean()))*n).sum()<0:n=-n   # the outside is the side away from the middle
    s=np.ones(len(v)) if shade is None else np.array([shade(u,w) for u,w in zip(U.ravel(),W.ravel())],float);F=[]
    for j in range(nv-1):
        for i in range(nu-1):a=j*nu+i;F+=[(a,a+1,a+nu),(a+1,a+nu+1,a+nu)]
    F=np.array(F);fn=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]);fl=(fn*n[F].sum(1)).sum(1)>0;A=np.where(fl[:,None],F[:,[0,2,1]],F)
    return [raw(c_,v-c_,n,A,mat,s),raw(c_,v-c_-n*max(off,.05),-n,A[:,[0,2,1]],inner or mat,s*(.62 if inner is None else .8))]
def slab(at,pts,t,mat,R=None,bev=.8,back=True,rough=0.,seed=1,sh=1.):
    """a flat stone with any outline (seen from its middle), with a bevelled edge. pts: x,y"""
    q=np.array(pts,float);g=G(seed);n=len(q);ce=q.mean(0);ins=ce+(q-ce)*(1-bev/np.maximum(np.linalg.norm(q-ce,axis=1),1.)[:,None]);v=[];nn=[];F=[];s=[];R=np.eye(3) if R is None else R
    def ring_(a,za,b_,zb,sh_):
        for i in range(n):
            j=(i+1)%n;P4=[V(*a[i],za),V(*a[j],za),V(*b_[j],zb),V(*b_[i],zb)];nm=nrm(np.cross(P4[1]-P4[0],P4[3]-P4[0]))
            out=V(*((q[i]+q[j])/2-ce),0);nm=nm if nm@(out+V(0,0,np.sign(za+zb)*3))>0 else -nm;o=len(v);v.extend(P4);nn.extend([nm]*4);s.extend(sh_);F.extend([(o,o+1,o+2),(o,o+2,o+3)])
    ring_(ins,t/2,q,t/2-bev,[1.12,1.12,1.,1.]);ring_(q,t/2-bev,q,-t/2,[.95,.95,.72,.72])
    for z,d in((t/2,1),(-t/2,-1)):
        if d<0 and not back:continue
        o=len(v);v.append(V(*ce,z));nn.append(V(0,0,d));s.append(.98);base=ins if d>0 else q
        for i in range(n):v.append(V(*base[i],z));nn.append(V(0,0,d));s.append(.92+.12*np.sin(i*2.3+seed))
        F+=[(o,o+1+i,o+1+(i+1)%n) for i in range(n)]
    v=np.array(v);nn=np.array(nn);F=np.array(F);fn=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]);F=np.where(((fn*nn[F].sum(1)).sum(1)>0)[:,None],F[:,[0,2,1]],F)
    return raw(V(*at),v@R.T,nn@R.T,F,mat,np.array(s)*sh)
def ink(img,at,w,h,mat,R=None,sh=1.):
    """a picture of true and false as thin paint on a wall, row 0 on top"""
    H,W=img.shape;sx,sy=w/W,h/H;used=~img;v=[];F=[];R=np.eye(3) if R is None else R
    for y in range(H):
        x=0
        while x<W:
            if used[y,x]:x+=1;continue
            x1=x
            while x1<W and not used[y,x1]:x1+=1
            y1=y+1
            while y1<H and not used[y1,x:x1].any() and (x==0 or used[y1,x-1]) and (x1==W or used[y1,x1]):y1+=1
            used[y:y1,x:x1]=True;o=len(v);X0,X1,Y0,Y1=x*sx-w/2,x1*sx-w/2,h/2-y*sy,h/2-y1*sy;v+=[V(X0,Y1,0),V(X1,Y1,0),V(X1,Y0,0),V(X0,Y0,0)];F+=[(o,o+2,o+1),(o,o+3,o+2)];x=x1
    v=np.array(v);return raw(V(*at),v@R.T,np.tile(R@V(0,0,1),(len(v),1)),np.array(F),mat,np.full(len(v),sh))
FT='/home/user/game/art/title.ttf';FX='/home/user/game/art/text.ttf'
def plate(c_,R,pts,t,mat,*a):return slab(c_,pts,t,mat,R,min(.35,t*.3),False)   # signs and stars: cheap ones
def disc_(y,r,mat,y0=None,n=72,x=0,z=0):   # a wide flat round floor
    q=[(np.cos(a)*r,np.sin(a)*r) for a in np.arange(n)/n*6.2832];t=2. if y0 is None else y-y0;return slab((x,y-t/2,z),q,t,mat,RX(-90),min(1.,t*.3),False)
def ringf(y,r,w,mat,n=96,x=0,z=0):   # a thin flat ring in a floor
    return surf(lambda u,v:(x+np.cos(u*6.2832)*(r+(v-.5)*w),y,z+np.sin(u*6.2832)*(r+(v-.5)*w)),n+1,2,mat,c0=(x,y,z),wrap=True)
def dome(x,y,z,r,h,mat,n=36,m_=9,stripe=0):
    return surf(lambda u,v:(x+np.cos(u*6.2832)*r*np.sin(v*1.5708),y+h*np.cos(v*1.5708),z+np.sin(u*6.2832)*r*np.sin(v*1.5708)),n+1,m_,mat,lambda u,v:.98+(.1*np.cos(u*6.2832*stripe) if stripe else 0)-.1*v,c0=(x,y,z),wrap=True,inner=mat)[:1]
def shaft(x,z,y0,y1,r0,r1,mat,fl=12):   # a fluted column
    return surf(lambda u,v:(x+np.cos(u*6.2832)*(r1+(r0-r1)*v)*(1+.035*np.cos(u*fl*6.2832)),y1+(y0-y1)*v,z+np.sin(u*6.2832)*(r1+(r0-r1)*v)*(1+.035*np.cos(u*fl*6.2832))),fl*4+1,3,mat,lambda u,v:.9+.12*np.cos(u*fl*6.2832),c0=(x,(y0+y1)/2,z),wrap=True,inner=mat)[:1]
def words(L,W,H,seed=1,jig=.0,wear=0.):
    """scratched letters: L of (text, x, y middle, size, tilt, font). Gives a bitmap"""
    im=Image.new('L',(W,H),0);g=G(seed)
    for t,x,y,s,a,f in L:
        fo=ImageFont.truetype(f,s);w=int(fo.getlength(t))+s;p=Image.new('L',(w,int(s*2)),0);ImageDraw.Draw(p).text((s//2,s//2),t,font=fo,fill=255);p=p.rotate(a,resample=Image.BICUBIC,expand=True);im.paste(255,(int(x-p.width/2),int(y-p.height/2)),p)
    a=np.array(im).astype(float)
    if jig:
        yy,xx=np.mgrid[0:H,0:W];xx=np.clip(xx+jig*np.sin(yy*.9+np.sin(xx*.13)*3),0,W-1).astype(int);yy=np.clip(yy+jig*.8*np.sin(xx*.7+yy*.2),0,H-1).astype(int);a=a[yy,xx]
    if wear:a=a-(g.rand(H//3+1,W//3+1).repeat(3,0).repeat(3,1)[:H,:W]<wear)*255
    return a>110
def lines(L,W,H,w=2):   # drawings by hand
    im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im)
    for p in L:d.line([(float(x),float(y)) for x,y in p],fill=255,width=w,joint='curve')
    return np.array(im)>110
def gem_(at,d,l,w,mat,seed=0,tip=None):   # a clear crystal: six flat sides and a point
    g=G(seed);d=nrm(V(*d));x=nrm(np.cross(d,V(.31,.17,.93)));z=np.cross(d,x);an=np.arange(6)/6*6.283+g.uniform(0,1);k0=g.uniform(.86,1.14,6);b0=[x*np.cos(a)+z*np.sin(a) for a in an];lo=[o*w*.72*q for o,q in zip(b0,k0)];hi=[o*w*q+d*l*(.62+.06*np.sin(i*2.6+seed)) for i,(o,q) in enumerate(zip(b0,k0))];top=d*l+x*w*.12;v=[];n=[];s=[];F=[]
    for i in range(6):
        j=(i+1)%6;q=[lo[i],lo[j],hi[j],hi[i]];nm=nrm(np.cross(q[1]-q[0],q[3]-q[0]));nm=nm if nm@(b0[i]+b0[j])>0 else -nm;f=.86+.2*(i%2);o=len(v);v+=q;n+=[nm]*4;s+=[.55*f,.55*f,1.05*f,1.05*f];F+=[(o,o+1,o+2),(o,o+2,o+3)]
        q=[hi[i],hi[j],top];nm=nrm(np.cross(q[1]-q[0],q[2]-q[0]));nm=nm if nm@(b0[i]+b0[j]+d)>0 else -nm;o=len(v);v+=q;n+=[nm]*3;s+=[1.*f,1.*f,1.3];F+=[(o,o+1,o+2)]
    v=np.array(v);n=np.array(n);F=np.array(F);fn=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]);F=np.where(((fn*n[F].sum(1)).sum(1)>0)[:,None],F[:,[0,2,1]],F);return raw(V(*at),v,n,F,mat,np.array(s))
def star3(c_,R_,mat,mid=None):   # a star that is round: twelve points, good from every side
    t=(1+5**.5)/2;P_=[E(V(*c_),(R_*.42,)*3,m(mid or mat))]
    for q in((0,1,t),(0,-1,t),(0,1,-t),(0,-1,-t),(1,t,0),(-1,t,0),(1,-t,0),(-1,-t,0),(t,0,1),(t,0,-1),(-t,0,1),(-t,0,-1)):d=nrm(V(*q));P_.append(K(V(*c_)+d*R_,V(*c_)+d*R_*.2,.15,R_*.3,m(mat)))
    return P_
def mound(x,z,w,d,h,mat,seed=1,n=12):
    g=G(seed);ph=g.uniform(0,6,4);return surf(lambda u,v:(x+np.cos(u*6.2832)*w/2*v*(1+.08*np.sin(3*u*6.28+ph[0])),h*(1-v**2.2)*(1+.12*np.sin(5*u*6.28+ph[1])*v)-.3*(v>.99),z+np.sin(u*6.2832)*d/2*v*(1+.08*np.sin(2*u*6.28+ph[2]))),n*2+1,6,mat,lambda u,v:.82+.2*(1-v)+.08*np.sin(u*40+v*9),c0=(x,0,z),wrap=True)[:1]
def mb(p,r,mat):   # a round cushion of moss, with enough corners
    q=E(V(*p),r,m(mat));q.f.kind=('E',r,.8);return q
def tuft(x,z,s,seed,mat='leaf',y=0.):return blades(x,z,s,seed,mat,5,y)
# ---- crystals for the first two caves
def crystal23(mat,gl):return [gem_((x,-1.5,z),(dx,1,dz),l,w,mat,int(l*3)) for x,z,dx,dz,l,w in((0,0,.04,0,36,6.2),(-6.4,2,-.34,.1,24,4.8),(7,1,.36,.08,27,5.),(3,7,.18,.36,15,3.6),(-3.4,-5,-.2,-.2,20,4.2),(12.6,4,.62,.2,13,3.2),(-11,6,-.6,.3,11,2.8))]+pebbles(4,11,16,'stoneK',4)
J3.update(crystalg=(crystal23,('mint','g_mint'),12),crystalw=(crystal23,('icew','g_ice'),12))
# ---- tents: sagging cloth on poles, seams, an open flap, ropes and pegs, a bed inside
def tent23(kind,seed=0,big=1.):
    g=G(seed+3);col,trim,inn,pole=('canR','gold','redD','plankD') if kind!='v' else ('canV','vsteel','dark_v','ironK');P_=[];R0=25*big;H=(46 if kind!='v' else 58)*big;eave=21*big;op=np.radians(30 if kind!='k' else 38)
    if kind!='v':   # the Collectors: a round pavilion
        def wall(u,v):
            a=op+u*(2*np.pi-2*op);r=R0*(1+.03*np.cos(a*9))*(1-.05*np.sin(v*3.14));return (np.sin(a)*r,eave*(1-v),np.cos(a)*r*.92)
        P_+=surf(wall,56,5,col,lambda u,v:.86+.16*np.cos((op+u*(6.283-2*op))*9)-.12*v,inn)
        def roof_(u,v):
            a=u*6.2832;sag=1-.30*np.sin(np.pi*v**.8);w=1+.035*np.cos(a*12)*v;r=(R0*1.13)*(v*(1-.12*np.sin(np.pi*v)))*w+.6;return (np.sin(a)*r,eave+1+(H-eave)*(1-v)**1.28,np.cos(a)*r*.92)
        P_+=surf(roof_,73,9,col,lambda u,v:(1.06 if int(u*12)%2 else .86)+.06*np.cos(u*6.283*12),inn,wrap=True)
        def val(u,v):   # the scalloped hem
            a=u*6.2832;r=R0*1.135*(1+.02*np.cos(a*24));return (np.sin(a)*r,eave+1.2-v*(3.4+2.2*abs(np.sin(a*12))),np.cos(a)*r*.92)
        P_+=surf(val,121,3,trim if kind=='c' else 'gold',lambda u,v:1.-.2*v)
        P_+=[c((0,0,0),(0,H+9*big,0),1.3,pole),e(0,H+10*big,0,2.2,'gold'),k((0,H+2,0),(0,H-3,0),1.4,3.4,'gold')]
        P_+=surf(lambda u,v:(1+u*15,H+8*big-v*7*(1-u*.5)-u*1.5+1.1*np.sin(u*6),1.2*np.sin(u*7+seed)),8,3,'red',lambda u,v:.9+.15*np.sin(u*7))
    else:   # the Voidguard: a pointed tent with a torn hem
        def cone_(u,v):
            a=op+u*(2*np.pi-2*op);r=R0*1.12*(v*(1-.16*np.sin(np.pi*v)))*(1+.05*np.cos(a*8)*v)+1.;return (np.sin(a)*r,H*(1-v)**1.12+(1.8*max(0,np.sin(a*13+seed))*(v>.98)),np.cos(a)*r*.95)
        P_+=surf(cone_,65,11,col,lambda u,v:.88+.17*np.cos((op+u*(6.283-2*op))*8)-.08*v+(.18 if .60<v<.66 else 0),inn)
        P_+=[c((0,0,0),(0,H+13,0),1.2,pole),gem_((0,H+9,0),(0,1,0),13,2.2,'vsteel',3)]
        for s in(1,-1):   # two bent poles cross at the top
            P_+=[tube([V(s*R0*1.0,0,8),V(s*R0*.55,H*.46,8),V(s*3,H*.98,1)],[1.2,1.1,1.],pole,7)]
        P_+=[c((0,H*.62,R0*.44),(0,H*.5,R0*.62),.4,'ironK'),k((0,H*.5,R0*.62),(0,H*.4,R0*.62),2.8,2.,'g_vio'),k((0,H*.54,R0*.62),(0,H*.5,R0*.62),.3,3.4,'ironK')]
        ang=np.radians(62);nrm_=V(np.sin(ang),.52,np.cos(ang)*.95);nrm_/=np.linalg.norm(nrm_);x_=nrm(np.cross(V(0,1,0),nrm_));P_+=[plate(V(np.sin(ang)*R0*.80,H*.27,np.cos(ang)*R0*.80*.95),np.stack([x_,np.cross(nrm_,x_),nrm_],1),star_poly(4,7.5,2.4),.6,'chalk')]
    for s in(1,-1):   # the flaps are tied back, in soft folds
        def flap(u,v,s=s):
            a=op-.02;r=R0*(1.0 if kind!='v' else .60+.44*v);y0=eave if kind!='v' else H*.44;x=np.sin(a)*r;z=np.cos(a)*r*.93;p=1-.72*np.sin(np.pi*min(v*1.35,1))**1.3 if v<.74 else 1-.72*np.sin(np.pi*min(v*1.35,1))**1.3
            return (s*(x-u*7.4*p),y0*(1-v),z+1.6*np.sin(u*9)*(1-.4*v)+1.2)
        P_+=surf(flap,12,9,col,lambda u,v:.86+.2*np.sin(u*9+1),inn);P_+=[torus(V(s*(np.sin(op)*R0*(1. if kind!='v' else .8)-2.6),eave*.46 if kind!='v' else H*.21,np.cos(op)*R0*(.94 if kind!='v' else .78)+1.4),2.7,.7,trim,(0,1,0))]
    for a in ((52,100,150,210,260,308) if kind!='v' else (48,95,140,220,265,312)):   # ropes and pegs
        a=np.radians(a);o=V(np.sin(a),0,np.cos(a)*.93);y=eave if kind!='v' else H*.34;r=R0*1.12 if kind!='v' else R0*.80;P_+=[c(o*r+V(0,y,0),o*(R0+12)+V(0,1.4,0),.4,'ropeC'),c(o*(R0+13.4)+V(0,-1,0),o*(R0+11.4)+V(0,3.4,0),.9,'plank')]
    # inside
    P_+=[k((0,.5,0),(0,0,0),R0*.93,R0*.95,'rugr' if False else ('redD' if kind!='v' else 'purpleD'),sq=.93)]
    if kind=='k':
        P_+=[b(-9,5,-7,17,6,30,'plankD',1),b(-9,9,-6,16,4,28,'linen',1.8),b(-9,10.6,-15,13,3.4,7,'white',1.6),b(-9,10.2,2,16.6,3,13,'must',1.4),b(10,13,-8,16,2,12,'plank',.6)]+[b(10+x,6.4,-8+z,1.8,12.8,1.8,'plankD',.4) for x in(-7,7) for z in(-5,5)]+[b(8,14.6,-7,7,.8,5,'page',.2,RY(12)),b(12,14.8,-9,5,1.2,6,'page',.2,RY(-20)),c((15,14,-10),(15,18,-10),.8,'page'),c((5,14,-10),(6.6,20,-11),.4,'white')]+flame(15,18,-10,.5,'g_em','g_em2')+[torus(V(0,.9,0),R0*.8,.6,'gold')]
    else:P_+=[b(-7,3,-5,12,5,27,'hideD' if kind=='v' else 'must',2.2),C(V(-12.5,6,-16),V(-1.5,6,-16),3.4,3.4,m('linen')),b(9,5,-8,11,9,9,'plank',.8),b(9,9.8,-8,12,1.4,10,'plankD',.4),e(9,12.6,-8,2.4,'g_vio' if kind=='v' else 'g_lamp'),k((9,16,-8),(9,14.6,-8),.6,2.8,'ironK')]
    if kind=='c':P_+=[c((R0+4,0,10),(R0+4,46,10),1.,pole),e(R0+4,47,10,1.8,'gold')]+surf(lambda u,v:(R0+5+u*13,43-v*(24-5*abs(u-.5)*2),10+1.4*np.sin(u*5+v*3)),9,8,'red',lambda u,v:.92+.14*np.sin(u*5+v*3))+[plate(V(R0+11.4,33,12.),np.eye(3),star_poly(8,4.6,2.8),.8,'gold')]
    return P_
J3.update(tentc0=(tent23,('c',0),27),tentc1=(tent23,('c',5,.9),25),tentv0=(tent23,('v',0),27),tentv1=(tent23,('v',4,.88),25),tentk=(tent23,('k',2,1.3),35))
# ---- wood: stumps that grow out of the ground
def trunk23(at,H,r,flare,mat,seed,nl=6,top=1.,lean=(0,0),step=2.4,nu=64,snap=0.):
    """one skin from the roots to the cut. Lobes at the foot run out into roots"""
    g=G(seed);la=np.sort(np.arange(nl)/nl*6.283+g.uniform(-.34,.34,nl));lw=g.uniform(.6,1.25,nl);ph=g.uniform(0,6,6);nv=int(H/step)+5;hs=np.r_[-2.,0,1.2,2.8,np.linspace(4.6,H,nv-4)];an=np.arange(nu)/nu*6.2832;v=[];s=[]
    for y in hs:
        d=np.abs((an[:,None]-la+np.pi)%6.2832-np.pi);lobe=(lw*np.exp(-(d/.30)**2)).sum(1);f=np.exp(-max(y,0)/(H*.24+2.2));fur=np.sin(an*9+ph[0]+.7*np.sin(y*.18+ph[1]))*.55+np.sin(an*17+ph[2]+.9*np.sin(y*.3))*.45
        rr=r*(1+(top-1)*max(y,0)/H)*(1+.05*np.sin(an*2+ph[3]+y*.05)+.04*np.sin(an*3+ph[4]))+flare*f*(.25+.95*lobe)+r*.065*fur;yy=np.full(nu,y)
        if snap and y>=hs[-1]-1e-6:yy=y+snap*(.5+.5*np.sin(an*2+ph[5]))+snap*.35*np.sin(an*7+ph[1])
        v.append(np.stack([lean[0]*max(y,0)/H+rr*np.cos(an),yy,lean[1]*max(y,0)/H+rr*np.sin(an)],-1));s.append(.78+.24*fur+.06*np.sin(an*5+y*.6)-.2*f*(1-np.clip(lobe,0,1))+(-.18 if y<=0 else 0))
    nv=len(hs);v=np.concatenate(v);s=np.concatenate(s);F=[]
    for j in range(nv-1):a=j*nu+np.arange(nu);b_=j*nu+(np.arange(nu)+1)%nu;F+=[np.stack([a,b_,a+nu],-1),np.stack([b_,b_+nu,a+nu],-1)]
    F=np.concatenate(F);fn=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]);n=np.zeros_like(v)
    for i in range(3):np.add.at(n,F[:,i],fn)
    n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);ax=np.stack([v[:,0]*0+np.interp(v[:,1],[0,H],[0,lean[0]]),v[:,1],np.interp(v[:,1],[0,H],[0,lean[1]])],-1)
    if ((v-ax)*n).sum()<0:n=-n
    F=np.where(((fn*n[F].sum(1)).sum(1)>0)[:,None],F[:,[0,2,1]],F);return raw(V(*at),v,n,F,mat,np.clip(s,.3,1.15)),v[-nu:],la
def cutface(at,rim,mat='cutw',hrt='heart',seed=1,d=V(0,1,0),crack=3):
    g=G(seed);ce=rim.mean(0);nu=len(rim);R_=[.985,.93,.90,.8,.77,.66,.63,.5,.47,.34,.31,.18,.04];sh=[.62,.66,1.,.98,.8,1.02,.84,1.05,.86,1.,.8,.92,.7];q=g.uniform(-.06,.06,2)*np.linalg.norm(rim[0]-ce);v=[];s=[];ca=g.uniform(0,6.28,crack);an=np.arange(nu)/nu*6.2832
    for u,h in zip(R_,sh):
        w=1+.02*np.sin(an*3+u*9);p=ce+V(q[0],0,q[1])*(1-u)+(rim-ce)*(u*w)[:,None]+d*(.35-.5*(1-u)*(u<.99));v.append(p);k_=np.zeros(nu)
        for a in ca:k_+=np.exp(-(((an-a+np.pi)%6.283-np.pi)/(.035+.05*u))**2)*(u>.12)
        s.append(np.full(nu,h)+.05*np.sin(an*5+u*20)-.42*np.clip(k_,0,1))
    v=np.concatenate(v);s=np.concatenate(s);F=[]
    for j in range(len(R_)-1):a=j*nu+np.arange(nu);b_=j*nu+(np.arange(nu)+1)%nu;F+=[np.stack([a,b_,a+nu],-1),np.stack([b_,b_+nu,a+nu],-1)]
    F=np.concatenate(F);fn=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]);F=np.where((fn@d>0)[:,None],F[:,[0,2,1]],F);j=9*nu*2;return [raw(V(*at),v,np.tile(d,(len(v),1)),F[:j],mat,np.clip(s,.3,1.1)),raw(V(*at),v,np.tile(d,(len(v),1)),F[j:],hrt,np.clip(s,.3,1.1))]
def rootl(at,a,r0,L,r,mat,seed):   # a root that bends and goes under
    g=G(seed);o=V(np.cos(a),0,np.sin(a));sd=V(-o[2],0,o[0]);b1,b2=g.uniform(-.35,.35,2)*L;q=[V(*at)+o*(r0-8)+V(0,2.4,0),V(*at)+o*(r0-2)+V(0,2.3,0),V(*at)+o*(r0+L*.35)+sd*b1*.5+V(0,1.9,0),V(*at)+o*(r0+L*.7)+sd*b1+V(0,.7,0),V(*at)+o*(r0+L)+sd*(b1+b2)+V(0,-1.8,0)];return bark(q,[r*.8,r*.95,r*.8,r*.55,r*.3],mat,seed,12,ridge=.07,ends=(None,None),step=3.)
def mosscap(at,rim,y0,top,seed,a0,a1,drop):   # soft moss that hangs over the edge
    ce=rim.mean(0);nu=len(rim);g=G(seed);ph=g.uniform(0,6,3)
    def f(u,v):
        a=a0+(a1-a0)*u;i=a/6.2832*nu;i0=int(np.floor(i))%nu;t=i-np.floor(i);e_=rim[i0]*(1-t)+rim[(i0+1)%nu]*t;ed=np.sin(np.pi*np.clip(u,.02,.98))**.6
        if v<.5:q=ce+(e_-ce)*(1.04-(1-v*2)*(.62*ed*(1+.2*np.sin(u*11+ph[0]))));return q+V(0,1.3+.5*np.sin(u*17+v*9)*(v>.05)-(1.4 if v<.05 else 0),0)
        w=(v-.5)*2;return ce+(e_-ce)*(1.04+.07*np.sin(w*3.1))+V(0,1.3-w*drop*ed*(.55+.45*np.sin(u*13+ph[1])**2),0)
    return surf(f,26,11,top,lambda u,v:.8+.2*np.sin(u*31+v*17)*np.sin(v*23+u*7)+(.12 if v<.5 else -.04*v),c0=(0,0,0))[:1] if False else [shift(p,at) for p in surf(f,26,11,top,lambda u,v:.86+.16*np.sin(u*31+v*17)*np.sin(v*23+u*7)+(.08 if v<.5 else -.08*v))[:1]]
def shift(p,at):p.c=p.c+V(*at);return p
WB={1:('bark','barkD'),2:('bark','barkD'),4:('ebark','ebarkD')}
def S23(ar,i):
    AR[0]=ar;a,b_=WB[ar];ms='mossS' if ar<4 else 'purpleD';P_=[];se=ar*7+i;gr='leaf' if ar<4 else 'purpleD'
    def foot(la,r0,L,r,k_=5):
        o=[]
        for j,q in enumerate(la[:k_]):o+=rootl((0,0,0),q,r0,L*(1+.25*np.sin(j*2.7+se)),r,a,se+j)
        for j in range(6):q=j*1.05+se;o+=tuft(np.cos(q)*(r0+3),np.sin(q)*(r0+3),.62,se+j,gr)
        return o+pebbles(se,r0+4,r0+9,'dirtC',5)
    if i==0:   # sawn off, not long ago
        t,rim,la=trunk23((0,0,0),12.5,9.4,8.5,a,se,6);P_=[t]+cutface((0,0,0),rim,seed=se)+foot(la,14,9,2.6)+mosscap((0,0,0),rim,12,ms,se,1.9,3.9,6.5)+shelf_f(6.4,6.4,9.6,2.6,(.5,.1,.8),'cutw')+shelf_f(3.4,9.,10.2,2.,(.3,.1,.9),'cutw')+grown(ar,-13,11,se,.72)
    if i==1:   # broken by the wind
        t,rim,la=trunk23((0,0,0),25,7.8,7.5,a,se,5,.84,(2.4,-1),snap=6.);P_=[t]+foot(la,12,9,2.3);g=G(se);ce=rim.mean(0)
        P_+=[raw(V(0,0,0),np.vstack([ce-V(0,7,0),rim]),np.tile(V(0,1,0),(len(rim)+1,1)),np.array([(0,j+1,(j+1)%len(rim)+1) if np.cross(rim[j]-ce,rim[(j+1)%len(rim)]-ce)[1]<0 else (0,(j+1)%len(rim)+1,j+1) for j in range(len(rim))]),'cutw',np.r_[.45,np.full(len(rim),.95)])]
        for j in range(15):q=j/15*6.283;k_=int(q/6.283*len(rim));P_.append(prick(ce+(rim[k_]-ce)*.86-V(0,2.5,0),nrm(V(np.cos(q)*.16,1,np.sin(q)*.16)),g.uniform(4,8)+7*max(0,np.sin(q*2+1)),1.7,'cutw' if j%3 else a,.8))
        P_+=bark([(1,17,2),(7,22,5),(10,28,6)],[2.4,1.7,1.],a,se,10,ends=(None,'cutw'))+mosscap((0,0,0),trunk23((0,0,0),25,7.8,7.5,a,se,5,.84,(2.4,-1))[1]*V(1,0,1)+V(0,9,0),9,ms,se,3.4,5.2,7.)[:0]+grown(ar,-12,9,se,.8)
    if i==2:   # low and old, a small garden
        t,rim,la=trunk23((0,0,0),7.5,11.5,9.5,b_,se,7);P_=[t]+cutface((0,0,0),rim,seed=se,crack=5)+foot(la,17,8,2.6)+mosscap((0,0,0),rim,7,ms,se,.4,3.3,4.6)+mosscap((0,0,0),rim,7,ms,se+1,4.1,5.4,3.6)+(toad(5,8,2,4.6,2.3,'cutw')+toad(8.2,7.6,-1,3.,1.6,'cutw') if ar<4 else toad(5,8,2,5,2.4,'g_vio','page',False))+blades(-4,-3,.7,4,gr,7,8)
    if i==3:   # for chopping
        t,rim,la=trunk23((0,0,0),14.5,9.,6.5,b_,se,6);P_=[t]+cutface((0,0,0),rim,seed=se,crack=2)+foot(la,12,7,2.2)+[b(x,14.6,z,l,.35,.7,'heart',.1,RY(q)) for x,z,l,q in((-1,1,9,20),(1,-2,7,-30),(2,3,6,70))]
        for x,z,q in((17,9,20),(-15,10,-35),(18,-6,75)):R_=RY(q);ix_,nn_,_=WEDGE;P_+=[raw(V(x,2.6,z),(np.array([[-7,-2.6,-3],[-7,-2.6,3],[-7,2.8,0],[7,-2.6,-3],[7,-2.6,3],[7,2.8,0]])@R_.T)[ix_],np.repeat(((nn_/np.linalg.norm(nn_,axis=1,keepdims=True))@R_.T),3,0),np.arange(24).reshape(8,3),'cutw',np.full(24,.92))]
    return P_
def limb(pts,rs,mat,se,moss_=None,ends=(True,True)):
    P_=bark(pts,rs,mat,se,30,ridge=.10,ends=('cutw' if ends[0] else None,'cutw' if ends[1] else None),step=2.4,moss=moss_);return P_
def L23(ar,i):
    AR[0]=ar;a,b_=WB[ar];P_=[];TOP[ar]=('mossS',TOP[ar][1])
    if i==0:P_=limb([(-26,6.6,1),(-12,7.6,-1.5),(4,7.,-.5),(16,6.6,2.4),(27,6.,3)],[7.4,7.,6.7,6.2,5.6],a,1,[(.2,.55,1.15),(.68,.88,.9)])+limb([(8,10,0),(11,16,4),(11,22,6)],[2.5,1.8,1.2],a,2,None,(False,True))+shelf_f(-5,6,6.8,2.8,(0,.1,1),'cutw')+shelf_f(0,8.6,6.6,2.2,(0,.1,1),'cutw')+grown(ar,-22,11,3,.75)+tuft(12,9,.8,4)+tuft(-6,10,.7,6)
    if i==1:
        P_=limb([(-15,11,0),(-4,9.6,1.6),(12,7.6,1),(29,5.4,3)],[8.6,7.2,6.2,4.6],a,4,[(.3,.72,1.05)],(False,True));g=G(5);P_+=stone((-19,10.5,0),11,'dirtC' if ar!=4 else b_,9,(.42,1.05,1.),8)
        for j in range(8):q=j/8*6.28+.2;l=g.uniform(8,13);P_+=bark([V(-17,10.5,0),V(-21.5,10.5+np.sin(q)*8,np.cos(q)*8),V(-23+g.uniform(-3,2),max(.6,10.5+np.sin(q+.3)*(8+l*.6)),np.cos(q+.3)*(8+l*.6))],[2.4,1.5,.5],a,j,8,ends=(None,None))
        P_+=limb([(10,11,2),(14,17,-2),(13,23,-4)],[2.,1.4,.9],a,6,None,(False,True))+grown(ar,8,13,2,.85)+tuft(-10,11,.8,8)
    if i==2:
        g=G(8)
        for x,y in((-13,5.4),(-2,5.4),(9,5.4),(-7.6,14.4),(3.4,14.4),(-2.2,23)):q=g.uniform(4.7,5.6);dz=g.uniform(-1.6,1.6);P_+=limb([(x,y,-13+dz),(x+.3,y,13+dz)],[q,q*.96],a if g.rand()<.6 else b_,int(g.randint(99)))
        P_+=[b(-20,7,0,2.6,15,2.6,b_,.6,RZ(6)),b(16,7,0,2.6,15,2.6,b_,.6,RZ(-6))]+grown(ar,21,8,6,.7)
    if i==3:
        P_=limb([(-28,5.4,4),(-14,6,1.6),(-1,6.6,0)],[5.6,6.3,6.6],a,11,[(.25,.8,1.05)],(True,False))+limb([(3,7,-1),(15,11,-3),(27,15,-4)],[6.4,5.5,4.7],a,12,None,(False,True))+stone((22,5,-3),9,STONE[ar][0],33,(1.1,.8,1),9,top='mossS');g=G(3)
        for j in range(16):q=j/16*6.283*2;P_+=[prick(V(-2,6.6+np.sin(q)*4.6,np.cos(q)*4.6),nrm(V(1,.2*np.sin(q),.2*np.cos(q))),g.uniform(4,10),1.5,'cutw'),prick(V(4,7+np.sin(q)*4.4,-1+np.cos(q)*4.4),nrm(V(-1,.2*np.sin(q)-.2,.2*np.cos(q))),g.uniform(3,7),1.5,'cutw')]
        P_+=grown(ar,6,10,4,.8)
    return P_
for a in(1,2,4):
    for i in range(4):J3[f'snag{a}_{i}']=(S23,(a,i),14)
for a in(1,2):
    for i in range(4):J3[f'log{a}_{i}']=(L23,(a,i),(33,8))
# ---- the arch: two old trees grown together, with ivy and flowers
def arch23():
    P_=[];g=G(4);A=[(-46,-2,0),(-47,16,1),(-41,34,-1),(-30,50,1.5),(-15,60,0),(2,63,1)];B_=[(46,-2,0),(48,18,-1),(42,36,1),(30,53,-1),(14,63,1),(-6,66,-1)]
    for L,se,mt in((A,1,'bark'),(B_,2,'barkD')):
        P_+=bark(L,[9.4,7.6,6.8,6.,4.9,3.2],mt,se,28,ridge=.12,ends=(None,None),step=2.6)
        x=L[0][0];t,rim,la=trunk23((x,0,0),9,8.6,6.,mt,se+3,5);P_+=[t]
        for j,q in enumerate(la):P_+=rootl((x,0,0),q,12,8,2.2,mt,se*9+j)
    q_=lambda L,u:V(*[np.interp(u*(len(L)-1),range(len(L)),[p[i] for p in L]) for i in range(3)])
    for L,s in((A,-1),(B_,1)):   # twigs and leaves
        for u in(.34,.5,.62,.74,.88):
            p=q_(L,u);d=nrm(V(s*g.uniform(.2,.8),g.uniform(.5,1.),g.uniform(-.5,.6)));l=g.uniform(8,14);P_+=bark([p,p+d*l*.6,p+d*l+V(s*2,2,0)],[1.6,1.1,.5],'bark',int(u*50),7,ends=(None,None))
            for j in range(9):r_=p+d*l*g.uniform(.5,1.1)+g.uniform(-4,4,3);P_.append(prick(r_,nrm(g.uniform(-1,1,3)+V(0,.3,.4)),g.uniform(4,6),1.7,'leaf' if j%2 else 'moss',.7))
        for u in np.linspace(.04,.96,34):   # ivy that winds around
            p=q_(L,u);a=u*22;P_.append(prick(p+V(np.cos(a)*1.,0,0)*6+V(0,np.sin(a)*2,abs(np.sin(a))*6.6),nrm(V(np.cos(a),.2,1)),3.9,1.9,'leafD' if int(u*99)%3 else 'leaf',.72))
    for x,l in((-27,17),(-19,12),(-8,20),(3,13),(12,19),(22,12),(31,16)):   # hanging ivy
        y=np.interp(abs(x),[0,15,30,42],[62,61,50,36])-3;z=g.uniform(1,4);P_.append(tube([V(x,y,z),V(x+1,y-l*.5,z+1),V(x-.5,y-l,z)],[.5,.45,.3],m('leafD'),5))
        for j in range(int(l/2.2)):P_.append(prick(V(x+(1 if j%2 else -1)*.6,y-j*2.2,z+.6),nrm(V((1 if j%2 else -1),-.5,.6)),3.4,1.5,'leaf' if j%2 else 'moss',.75))
        if l>14:P_+=bloom(x,y-l-1,z,.95,'white')
    for x,y,z in((-40,30,6),(-33,45,6),(-20,57,6),(38,40,6),(24,58,6),(4,67,5)):P_+=bloom(x,y,z,1.05,'rose')
    for x in(-52,-40,41,53):P_+=fern(x,8,.7,int(x+60))
    return P_
J3['arch']=(arch23,(),(50,6))
# ---- graves
def outline(kind,w,h):
    if kind=='round':return [(-w/2,0),(w/2,0),(w/2,h*.72)]+[(np.cos(a)*w/2,h*.72+np.sin(a)*h*.28) for a in np.linspace(0,np.pi,13)[1:-1]]+[(-w/2,h*.72)]
    if kind=='point':return [(-w/2,0),(w/2,0),(w/2,h*.66),(w*.3,h*.84),(0,h),(-w*.3,h*.84),(-w/2,h*.66)]
    if kind=='should':return [(-w/2,0),(w/2,0),(w/2,h*.68),(w*.36,h*.72)]+[(np.cos(a)*w*.34,h*.74+np.sin(a)*h*.26) for a in np.linspace(.2,np.pi-.2,9)]+[(-w*.36,h*.72),(-w/2,h*.68)]
    if kind=='broke':return [(-w/2,0),(w/2,0),(w/2,h*.44),(w*.3,h*.56),(w*.12,h*.5),(-w*.1,h*.72),(-w*.3,h*.68),(-w/2,h*.8)]
def chip(p,seed,k_=.45):
    g=G(seed);q=[];n=len(p)
    for i in range(n):
        a,b2=V(*p[i],0),V(*p[(i+1)%n],0);q.append(a[:2]);l=np.linalg.norm(b2-a)
        if l>5 and i>0:
            for u in np.sort(g.uniform(.15,.85,2)):q.append((a+(b2-a)*u)[:2]+g.uniform(-k_,k_,2))
    return q
def grave23(n=0,star=False):
    kind=['round','point','should','broke','cross','round'][n];mt,dk='stoneA','ink2';w,h=[(18,27),(16,31),(19,26),(17,30),(0,0),(14,20)][n];tilt=[0,3,-5,5,-3,7][n];R=RZ(tilt)@RX([-2,-4,2,-5,-3,4][n]);mt=['stoneA','pale','stoneB','stoneA','stoneB','pale'][n];P_=[]
    if star:mt,dk='pitR','silv'
    T=lambda x,y,z:R@V(x,y,z)+V(0,-1.5,-2)
    if kind!='cross':
        P_.append(slab((0,-1.5,-2),chip(outline(kind,w,h),n+3),4.6,mt,R,.9));sc=[(x*.80,1.6+y*.84) for x,y in outline(kind,w,h)]
        for i in range(1,len(sc)):   # the carved frame
            a_,b2=sc[i],sc[(i+1)%len(sc)]
            if a_[1]>2 and b2[1]>2 or i==len(sc)-1 or i==1:P_.append(C(T(a_[0],max(a_[1],7),2.25),T(b2[0],max(b2[1],7),2.25),.34,.34,m(dk)))
        g=G(n+9)
        if not star:
            for j in range(3 if kind!='broke' else 2):
                x=-w*.27;y=h*.52-j*3.2
                while x<w*.27:l=g.uniform(1.,3.4);P_.append(b(*T(min(x+l/2,w*.27),y,2.2),l,.7,.5,dk,.1,R));x+=l+.9
            if kind!='broke':P_+=[C(T(-1.8,h*.74,2.2),T(1.8,h*.74,2.2),.36,.36,m(dk)),C(T(0,h*.80,2.2),T(0,h*.64,2.2),.36,.36,m(dk))] if n!=1 else [plate(T(0,h*.74,2.2),R,star_poly(4,3,1.),.5,dk)]
        else:P_+=[plate(T(0,h*(.70 if kind!='broke' else .42),2.2),R,star_poly(5,3.6,1.5),.6,'silv')]+[C(T(x0*w,y0*h,2.3),T(x1*w,y1*h,2.3),.22,.22,m('silv')) for x0,y0,x1,y1 in((-.3,.1,-.12,.3),(-.12,.3,-.2,.5),(-.12,.3,.1,.36),(.3,.2,.2,.44))]
        P_+=[C(T(w*.2,h*.62,2.3),T(w*.33,h*.44,2.3),.24,.24,m('stoneK')),C(T(w*.33,h*.44,2.3),T(w*.28,h*.30,2.3),.2,.2,m('stoneK'))]
    else:
        P_+=[slab((0,-1.5,-2),[(-3.4,0),(3.4,0),(3.,17),(10,17.4),(10,23),(3.,22.8),(2.6,31),(-2.6,31),(-3,22.8),(-10,23),(-10,17.4),(-3.,17)],4.4,mt,R,.7),torus(T(0,20,0),6.4,1.1,mt,tuple(R@V(0,0,1))),plate(T(0,20,2.4),R,star_poly(4,2.8,1.),.7,dk)]
    if star:P_+=mound(0,4,23,18,3.4,'pitD',n+2)+pebbles(n+4,9,13,'pitR',5)+([e(6,4.5,8,1.1,'g_star')] if n%2 else flowers(-7,8,.6,n,'silv',2,'g_star'))
    else:
        P_+=mound(0,6,22,24,4.,'dirtC',n+2)+pebbles(n+4,10,14,'dirtC',4)+tuft(-9,3,.75,n)+tuft(9,0,.8,n+2)+tuft(-4,16,.6,n+5)
        P_+=[mb(T(-w*.3 if kind!='cross' else -6,h*.9 if kind in('round','should') else 6,.5),(3.4,1.8,3.),'mossS'),mb(T(w*.34 if kind!='cross' else 2,3,1.6),(3.,3.,1.6),'mossS')]
        if n in(0,4):P_+=[c((6,3.4,10),(6,8,10),1.1,'page')]+flame(6,8,10,.45)
        if n in(1,2):P_+=flowers(4,12,.7,n+1,'rose' if n==1 else 'white',3)
    return P_
for i in range(6):J3[f'grave{i}']=(grave23,(i,),(9,7))
for i in range(4):J3[f'gravest{i}']=(grave23,(i,True),(9,7))
def graveme():   # your own, where your things wait
    P_=[slab((0,-1,-2),outline('should',20,28),5,'stoneW',RX(-3),1.),plate(V(0,18,1.4),RX(-3),star_poly(5,5.4,2.4),1.,'g_lamp'),torus(V(0,18,.7),7.,.6,'gold',(0,0,1))]+mound(0,6,24,24,4.4,'dirtC',3)+[b(0,8,1.2,12,1.2,.6,'ink2',.2),b(0,5.4,1.3,8,1.2,.6,'ink2',.2)]+tuft(-10,4,.8,1)+tuft(10,3,.8,2)
    return P_+[k((8,5,11),(8,0,11),2.6,2.2,'ironK'),e(8,6.6,11,1.7,'g_lamp'),b(-7,4.4,10,9,6,7,'plank',1.2),C(V(-10,7.4,10),V(-4,7.4,10),3.2,3.2,m('plankD')),b(-7,7,13.6,2,2.4,1,'gold',.3)]
J3['graveme']=(graveme,(),10)
# ---- the pit: broken rock, and standing stones with a carved star
def pit23(i):
    AR[0]=6;se=200+i;P_=[]
    if i==0:P_=stone((-1,9,-1),16,'pitR',se,(1.05,1.15,.85),15,rough=.02,lean=.1)+stone((12,4,7),8,'pitD',se+1,(1.1,.8,1),12,rough=.02)
    if i==1:P_=stone((-6,12,-2),13,'pitR',se,(.8,1.7,.75),14,rough=.02,lean=-.18)+stone((7,8,1),12,'pitD',se+1,(.85,1.2,.8),14,rough=.02,lean=.22)
    if i==2:P_=stone((0,4,0),18,'pitD',se,(1.1,.42,.85),15,rough=.02)+stone((4,10,-2),12,'pitR',se+3,(1.1,.6,.9),14,rough=.02)
    if i==3:P_=stone((0,17,0),14,'pitR',se,(.62,1.9,.55),13,rough=.015,lean=.08)+stone((-9,4,5),8,'pitD',se+2,(1,.8,1),12,rough=.02)
    base=[q for q in P_ if q.f.kind[0]=='T'];g=G(se);h=[17,24,10,34][i]
    for j in range(3):   # thin cracks that shine a little
        a=[g.uniform(-9,9),h*g.uniform(.15,.4),0]
        q=[]
        for u in range(4):q.append(V(a[0],a[1],30));a[0]+=g.uniform(-3,3);a[1]+=g.uniform(2,h*.16)
        for u,w in zip(q,q[1:]):
            pu=[hitz(base,p) for p in(u,w)]
            if pu[0] is not None and pu[1] is not None:P_.append(C(pu[0],pu[1],.26,.26,m('g_vio')))
    P_+=[gem_((x,-1,z),(dx,1,.2),l,w,'silv',int(l)) for x,z,dx,l,w in([(-13,8,-.4,12,2.4),(-10,10,-.1,8,1.9)] if i%2 else [(11,11,.3,10,2.2)])]
    return P_+pebbles(se,16,21,'pitR',4)
def hitz(P_,p):   # the front of the stones at a point on the picture plane
    best=None
    for q in P_:
        kd=q.f.kind;v=kd[1]+q.c;f=kd[3];A,B_,D=v[f[:,0]],v[f[:,1]],v[f[:,2]];ar=(B_[:,0]-A[:,0])*(D[:,1]-A[:,1])-(D[:,0]-A[:,0])*(B_[:,1]-A[:,1]);ar=np.where(abs(ar)<1e-9,1e-9,ar)
        u=((p[0]-A[:,0])*(D[:,1]-A[:,1])-(D[:,0]-A[:,0])*(p[1]-A[:,1]))/ar;w=((B_[:,0]-A[:,0])*(p[1]-A[:,1])-(p[0]-A[:,0])*(B_[:,1]-A[:,1]))/ar;k_=(u>=0)&(w>=0)&(u+w<=1)
        if k_.any():z=(A[:,2]+u*(B_[:,2]-A[:,2])+w*(D[:,2]-A[:,2]))[k_].max();best=z if best is None else max(best,z)
    return None if best is None else V(p[0],p[1],best+.05)
for i in range(4):J3[f'pitrock{i}']=(pit23,(i,),(17,11))
def standing(i=0):   # a standing stone with a finely carved star
    pts=[(-8,0),(8,0),(8.6,16),(6.4,31),(1.6,36),(-4.6,33),(-8.4,19)];R=RZ([4,-5,2][i])@RX(-4);mt=['stoneA','stoneB','pitR'][i];T=lambda x,y,z=3.6:R@V(x,y,z)+V(0,-1.5,0);P_=[slab((0,-1.5,0),chip(pts,i+2,.7),7,mt,R,1.5)]
    a=star_poly(5,5.2,2.2);ln='chalk' if i<2 else 'silv'
    for j in range(len(a)):p,q=a[j],a[(j+1)%len(a)];P_.append(C(T(p[0],20+p[1]),T(q[0],20+q[1]),.36,.36,m(ln)))
    for j in range(10):t0,t1=[(j+u)/10*6.283 for u in(0,.7)];P_.append(C(T(np.cos(t0)*7,20+np.sin(t0)*7.4),T(np.cos(t1)*7,20+np.sin(t1)*7.4),.26,.26,m(ln)))
    P_+=[b(*T(0,8.6-u*2.4),7-u*2,.5,.4,ln,.1,R) for u in range(2)]
    return P_+([mb(T(-5,30,.0),(4.4,2.4,4.6),'mossS'),mb(T(6,3,3),(3.4,3,2),'mossS')]+tuft(-9,5,.8,i)+tuft(9,3,.7,i+4) if i<2 else [gem_((9,-1,4),(.3,1,.2),9,2,'silv',2)])+pebbles(i+30,10,15,mt,4)
J3.update(stoneh=(standing,(0,),(9,5)),stonehb=(standing,(1,),(9,5)),stonehs=(standing,(2,),(9,5)))
def lamp6():return [b(0,1.4,0,11,3,11,'stoneK',1),b(0,3.6,0,7,2,7,'gold',.7),tube([V(0,0,0),V(-1,30,0),V(2,50,0),V(13,48,0)],[1.9,1.6,1.4,1.0],'starm',9),c((13,48,0),(13,42,0),.4,'starm'),torus(V(13,33.4,0),8.8,.45,'gold'),torus(V(13,33.4,0),8.8,.45,'gold',(1,0,0))]+star3((13,33.4,0),7.8,'g_star')
J3['lamp6']=(lamp6,(),5)
# ---- the smithy fire with a hood of brick
HOOD={1:('stoneA','stoneB'),2:('stoneB','stoneA'),3:('stoneK','tung'),4:('stoneK','stoneK'),5:('clayW','clayD'),6:('stoneK','starmD')}
def forge23(ar=1):
    a,b_=HOOD[ar];br='brickR' if ar in(1,2,4) else 'clayD' if ar==5 else 'stoneK';P_=[b(4,8,-4,42,16,22,b_,1.4)]
    for y in range(2):
        for j in range(4):P_.append(b(-11.6+j*10.4+(y%2)*2,4.6+y*7,7.4,9.4,6,1.4,a if (j+y)%2 else b_,.8))
    P_+=[b(4,17.4,-4,45,4,25,a,1.2),b(4,19.6,-4,32,1.6,15,'soot',.6),e(4,20,-4,(14,2.8,6.4),'g_em')]+[rock(V(x,20.8,z),2.3,'soot',int(x+30)) for x,z in((-6,-2),(0,-7),(6,0),(12,-5),(9,-8),(-2,1))]+flame(1,20.4,-4,1.1)+flame(7,20.4,-5,.85)+flame(-4,20.4,-5,.6)
    P_+=[b(4,34,-14.4,38,34,3,'soot',1.)]
    for s in(-1,1):   # two stone posts carry it
        for y in range(4):P_.append(b(4+s*20.4,22.4+y*6.2,-6+(y%2)*.6,5.4,5.8,15-(y%2),a if y%2 else b_,1.))
        P_.append(b(4+s*20.4,46,-6,7,3.4,17,a,.9))
    P_+=[b(4,49.4,4.2,52,4.2,4.2,'plankD',.8),b(4,53,4.4,50,1.6,4.4,'ironK',.4)]+[e(4+x,49.4,6.6,1.,'ironK') for x in(-22,0,22)]
    n=7
    for j in range(n):   # four sloping sides, laid brick by brick
        u=(j+.5)/n;y=54+u*25;w=46*(1-u)+16*u;zf=4*(1-u)+0*u;zb=-16;d_=zf-zb;c_=7-int(u*3)
        P_.append(b(4,y,(zf+zb)/2-.6,w-1.4,25/n+.3,d_-1.4,'soot' if j<1 else b_,.3))
        for i in range(c_):P_.append(b(4-w/2+(i+.5)*w/c_+(.8 if j%2 else -.8)*(0<i<c_-1),y,zf-.4,w/c_-.7,25/n-.6,1.6,br if (i*3+j)%4 else a,.4,RX(-10)))
        for s in(-1,1):
            for i in range(3):P_.append(b(4+s*(w/2-.4),y,zb+(i+.5)*d_/3,1.6,25/n-.6,d_/3-.7,br if (i+j)%3 else a,.4))
    for j in range(3):P_.append(b(4,82+j*6.4,-8,15.4-(j%2)*.8,6,14.4-(j%2)*.8,a if j%2 else b_,1.1))
    P_+=[b(4,101,-8,20,4,19,a,1.),b(4,103.6,-8,11,1.6,10,'soot',.4)]
    P_+=[k((-20,14,13),(-20,0,13),6.4,7.2,'bark'),k((-20,14.4,13),(-20,13.4,13),5.6,5.6,'cutw'),b(-20,16,13,8,3.4,6,'ironK',1),b(-20,20.4,13,16,4.4,7.4,'steel',1.2),k((-32,21,13),(-28,21,13),.4,2.4,'ironK'),c((-24,23.6,14),(-13,23.6,11),.8,'plank'),b(-25,24.2,14.3,4.4,3.4,6,'ironK',.6,RY(15))]
    return P_+[k((22,11,13),(22,0,13),6,4.6,'plank'),torus(V(22,8.4,13),5.8,.7,'ironK'),k((22,10.4,13),(22,9.4,13),5.2,5.2,'waterD'),c((20,10,13),(26,22,11),.7,'steel')]
for i in range(1,7):J3[f'forge{i}']=(forge23,(i,),(29,16))
J3['forge']=(forge23,(1,),(29,16))
def floorsm(i):   # worn stone under the workshop
    g=G(i+60);mt={1:'stoneA',2:'stoneB',3:'stoneK',4:'stoneK',5:'clayW',6:'stoneK'}[i];P_=[b(0,-.6,0,262,1.4,92,'dirtC' if i!=5 else 'clayD',.5)]
    for r_ in range(7):
        x=-128+g.uniform(0,6)
        while x<120:w=g.uniform(13,22);P_.append(b(x+w/2,.1,-39+r_*13,w-1.2,1.,11.8,mt if g.rand()<.86 else 'stoneB',.4)) if g.rand()<.93 else 0;x+=w
    return P_
for i in range(1,7):J3[f'sfloor{i}']=(floorsm,(i,),0)
if __name__=='__main__':
    import props23c as props23b
    PR.J.update(props23b.J3);w=[n for n in props23b.J3 if not W23 or any(n==q or (q.endswith('*') and n.startswith(q[:-1])) for q in W23)]
    with Pool(4) as p:
        for r in p.imap_unordered(job,w,chunksize=1):print(*r,flush=True)
