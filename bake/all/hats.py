from mob import *
def hat(hb,Rm,rr,droop,mat,rim,wave=.8,ph=.6,thick=.55,edge=.8):
    """a soft wide brim that hangs down evenly, with a rolled edge of its own"""
    def surf(x,z):
        r=np.hypot(x,z)/rr;t=np.arctan2(x,z);r=np.minimum(r,1.3);return -droop*r**2.3+wave*np.sin(2*t+ph)*r**2+.3*wave*np.sin(3*t+1.7*ph)*r**3
    f=lambda q:np.maximum(np.hypot(q[...,0],q[...,2])-rr,np.abs(q[...,1]-surf(q[...,0],q[...,2]))-thick)*.72
    i=m(mat);o=P(hb,Rm,rr+2.5,f,lambda q:np.full(q.shape[:-1],i),.7);o.nocast=True;n=52;pt=[]
    for j in range(n+1):t=2*np.pi*j/n;x,z=np.sin(t)*rr,np.cos(t)*rr;pt.append(hb+Rm@V(x,surf(x,z),z))
    return [o]+[C(pt[j],pt[j+1],edge,edge,m(rim)) for j in range(n)]
def bow(c,Rm,s,mat):
    """a flat ribbon bow with two hanging ends"""
    o=[E(c,(1.0*s,1.1*s,.8*s),m(mat),Rm)]
    for k in(-1,1):
        o.append(plate(c,Rm@frame(nrm(V(k*1,.28,-.1)),V(0,.1,1)),leaf_poly(4.6*s,1.9*s),.9*s,mat,lambda x,y:-.03*y*y))
        o.append(plate(c,Rm@frame(nrm(V(k*.42,-1,.05)),V(0,.1,1)),[(-.8*s,0),(.8*s,0),(1.1*s,4.6*s),(0,3.7*s),(-1.1*s,4.8*s)],.5*s,mat,lambda x,y:-.02*y*y))
    return o
