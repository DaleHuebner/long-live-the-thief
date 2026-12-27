# shared pieces for the normal and unique enemies
from blib import *
from a1 import tufts,vine,leg
def scale(P_,s,o=(0,0,0)):   # the same model at another size
    out=[]
    for p in P_:
        fs=(lambda f:lambda x:f(x/s)*s)(p.f)
        kd=getattr(p.f,'kind',None)
        if kd:fs.kind={'E':lambda:('E',kd[1]*s,*kd[2:]),'I':lambda:('I',kd[1]*s,kd[2]*s,kd[3]*s,kd[4]*s),'C':lambda:('C',kd[1]*s,kd[2]*s,kd[3]*s,kd[4]*s),'T':lambda:('T',kd[1]*s,*kd[2:]),'B':lambda:('B',kd[1]*s,kd[2]*s),'K':lambda:('K',kd[1]*s,kd[2]*s,kd[3]*s,kd[4],kd[5]*s,*kd[6:])}[kd[0]]()
        q=P(p.c*s+V(*o),p.R,p.rad*s+.3,fs,p.mat if not callable(p.mat) else (lambda g:lambda x:g(x/s))(p.mat),p.k);q.nocast=getattr(p,'nocast',False);q.tag=getattr(p,'tag',());q.bn=getattr(p,'bn',None)
        for k in('tone','round_','axis','locks'):
            if hasattr(p,k):setattr(q,k,getattr(p,k))
        if hasattr(p,'clip'):q.clip=(lambda g:lambda x:g((x-V(*o))/s))(p.clip)
        if hasattr(p,'tonefn'):q.tonefn=(lambda g:lambda x:g(x/s))(p.tonefn)
        out.append(q)
    return out
def body(pts,mat,k=1.4,n=None):   # smooth tapering body along a curve; pts=(x,y,z,r)
    a=np.array(pts,float);n=n or 4*(len(a)-1);q=bez([p[:3] for p in a],n);r=np.interp(np.linspace(0,1,n+1),np.linspace(0,1,len(a)),a[:,3]);return blob([C(q[i],q[i+1],r[i],r[i+1],0) for i in range(n)],k,mat)
def paw(p,r,mat,cl='hoof',d=(0,0,1),n=3,l=1.6):   # soft foot with short claws
    p=np.asarray(p,float);d=nrm(d);s=np.cross(V(0,1,0),d);o=[blob([E(p+V(0,r*.75,0)+d*r*.3,(r*1.05,r*.8,r*1.35),0,frame((0,1,0),d))]+[E(p+V(0,r*.55,0)+d*r*1.25+s*(i-(n-1)/2)*r*.72,r*.5,0) for i in range(n)],r*.3,mat)]
    if cl:o+=[C(p+V(0,r*.5,0)+d*r*1.55+s*(i-(n-1)/2)*r*.74,p+V(0,r*.12,0)+d*(r*1.7+l)+s*(i-(n-1)/2)*r*.8,r*.24,.08,m(cl)) for i in range(n)]
    return o
def fore(k,x,z,h,r,mat,step=0,cl='hoof',pr=1.25,sx=0):   # front leg of a four-legged beast
    a=[V(k*x,h,z),V(k*(x+.6),h*.52,z-1.6+step*.35),V(k*(x+sx),h*.2,z+step*.9),V(k*(x+sx),r*.7,z+step+.6)];return [blob([C(a[0],a[1],r*1.5,r,0),C(a[1],a[2],r,r*.78,0),C(a[2],a[3],r*.78,r*.8,0)],r*.5,mat)]+paw(V(a[3][0],0,a[3][2]),r*pr,mat,cl)
def hind(k,x,z,h,r,mat,step=0,cl='hoof',pr=1.25,sx=0):
    a=[V(k*x,h,z),V(k*(x+1),h*.58,z+h*.22+step*.4),V(k*(x+.6+sx),h*.3,z-h*.2+step*.8),V(k*(x+.6+sx),r*.7,z-h*.08+step)];return [blob([C(a[0],a[1],r*1.95,r*1.25,0),C(a[1],a[2],r*1.15,r*.75,0),C(a[2],a[3],r*.75,r*.8,0)],r*.6,mat)]+paw(V(a[3][0],0,a[3][2]),r*pr,mat,cl)
def swoosh(c,cm,R,a0,a1,w,mat,sx=1.,z=0,n=24,sy=1.):   # tapered arc facing the viewer
    t=np.radians(np.linspace(a0,a1,n+1));q=[np.asarray(c)+cm(np.cos(a)*R*sx,np.sin(a)*R*sy,z) for a in t];f=lambda j:.1+w*np.sin(np.pi*j/n)**.9;return [C(q[i],q[i+1],f(i),f(i+1),m(mat)) for i in range(n)]
def burst(c,cm,n,r0,r1,w,mat,ph=0,z=0,sel=None):   # short lines pointing out from a point
    o=[]
    for i in range(n):
        t=2*np.pi*(i+ph)/n
        if sel and not sel(np.degrees(t)%360):continue
        d=cm(np.cos(t),np.sin(t),0);l=(r1-r0)*(1 if i%2==0 else .6);o.append(C(np.asarray(c)+d*r0+cm(0,0,z),np.asarray(c)+d*(r0+l)+cm(0,0,z),w,.12,m(mat)))
    return o
def gring(c,R,r=.75,mat='g_fog'):c=np.asarray(c,float);return torus(V(c[0],.6,c[2]),R,r,mat,(0,1,0))
def dash(p,d,l,w,mat):p=np.asarray(p,float);d=nrm(d);return C(p,p-d*l,w,.1,m(mat))   # bright at the front, thin behind
def spark(c,cm,r,mat='g_vio2',n=4,ph=90):return plate(c,frame(cm(0,1,0),cm(0,0,1)),star_poly(n,r,r*(.3 if n==4 else .45),ph),.45,mat)
def flat(p):return np.asarray(p)*V(1,0,1)
def leaf(c,d,n,l,w,mat='leaf',vein=None,bend=.03,th=.4):
    return plate(np.asarray(c,float),frame(nrm(d),np.asarray(n,float)),leaf_poly(l,w),th,mat if vein is None else (lambda q,e:WH(np.abs(q[...,0])<w*.1+.12,m(vein),m(mat))),lambda x,y:-bend*x*x*2-bend*.25*y*y)
def boot(an,k,mat,sole='dark',s=1.,yaw=9):   # foot of a person
    return [B(V(an[0]+k*.4*s,.6*s,an[2]+1.4*s),(2.2*s,.6*s,4.7*s),.4*s,m(sole),rot(k*yaw)),blob([E((an[0]+k*.2*s,2.3*s,an[2]+.4*s),(2.3*s,2.1*s,3.0*s),0),E((an[0]+k*.7*s,1.7*s,an[2]+4.0*s),(1.8*s,1.5*s,2.9*s),0)],1*s,mat)]
def pleg(k,hip,an,bl,r,mat,shin=None,pole=None):   # leg of a person, with an optional shin cover
    hip,an=V(*hip),V(*an);kn=ik(hip,an,bl,pole or (k*.35,0,1));u=nrm(an-kn);o=[blob([C(hip,kn,r*1.25,r,0),C(kn,an,r*.95,r*.8,0)],r*.4,mat)]
    if shin:o+=[K(kn+u*r*.8,an-u*.2,r*1.22,r*1.12,m(shin))]
    return o,kn,u
def flame(c,h,r,cols=('ember','g_em2'),lean=(0,0,0)):   # one clean flame: a drop with a bright heart
    c=np.asarray(c,float);L=V(*lean);o=[body([(*c,r),(*(c+V(0,h*.32,0)+L*.2),r*.92),(*(c+V(0,h*.68,0)+L*.6),r*.45),(*(c+V(0,h,0)+L),.12)],cols[0],r*.3,9)]
    return o
def hug(b,c,u,v,ang,off=0.,R=40):   # points on the skin of shape b, around center c in the plane of u and v
    c=np.asarray(c,float);u=np.asarray(u,float);v=np.asarray(v,float);o=[];z=np.linspace(R,0,1200)
    for a in np.radians(ang):
        d=nrm(u*np.cos(a)+v*np.sin(a));q=c+z[:,None]*d;i=np.argmax(b.d(q)<0);o.append(q[i]+d*off)
    return o
