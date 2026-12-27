# the cloth roofs of the market stalls: sewn stripes that sag between the poles, a wooden frame under them and a scalloped hem
import numpy as np
def canopy(surf,c,e,c1,c2,kind,wood='plankD',W=68.,n=8,seed=0):
    P_=[];w=W/n;bil=lambda u:abs(np.sin(u*3*np.pi))   # three beams carry the cloth, it hangs down between them
    if kind=='lean':   # one slope, high at the back
        zb,zf,yb,yf=-16.,23.,55.,42.
        def top(u,v):
            s=np.sin(np.pi*min(v/.96,1.));return ((u-.5)*W*(1+.012*np.sin(v*9+seed)),yb+(yf-yb)*v-(1.2+2.6*bil(u))*s+.35*np.sin(u*n*2*np.pi)*v,zb+(zf-zb)*v)
        parts=[(top,0.,1.)];hems=[(lambda u:top(u,1.),1)]
        beams=[((-W/2,yf-1.4,zf-1),(W/2,yf-1.4,zf-1)),((-W/2,yb-1.4,zb+1),(W/2,yb-1.4,zb+1))]
    else:   # a ridge in the middle
        zr,zf,zb,yr,ye=1.,24.,-20.,60.,43.
        def front(u,v):
            s=np.sin(np.pi*min(v/.96,1.));return ((u-.5)*W,yr-(yr-ye)*v**.86-(.8+2.4*bil(u))*s-1.6*bil(u)*(1-v)*.6+.35*np.sin(u*n*2*np.pi)*v,zr+(zf-zr)*v)
        def back(u,v):
            x,y,z=front(u,v);return (x,y,zr+(zb-zr)*v)
        parts=[(front,0.,1.),(back,0.,1.)];hems=[(lambda u:front(u,1.),1)]
        beams=[((-W/2-2,yr+.5,zr),(W/2+2,yr+.5,zr)),((-W/2,ye-1.4,zf-1),(W/2,ye-1.4,zf-1))]
    for i in range(n):
        q=c1 if i%2==0 else c2
        for f,_,_ in parts:
            P_+=surf(lambda u,v,i=i,f=f:f((i+u)/n,v),6,12,q,lambda u,v,i=i:(1.04-.20*bil((i+u)/n)*np.sin(np.pi*v)-.09*(v>.95)-(.10 if u<.08 or u>.92 else 0)),inner=q)
        for h,_ in hems:   # the hem: a round flap under every stripe, moving a little out and in
            def fl(u,v,i=i,h=h):
                x,y,z=h((i+u)/n);r=np.sqrt(max(0.,1-(2*u-1)**2));return (x,y-v*(2.4+4.2*r),z+.4+1.1*np.sin(v*2.2)*(1 if i%2 else .55))
            P_+=surf(fl,9,4,c2 if i%2==0 else c1,lambda u,v:1.0-.16*(1-v)+.04*(v>.8))
    for a,b in beams:P_.append(c(a,b,1.05,wood))
    if kind!='lean':P_+=[e(s*(W/2+2.6),yr+.5,zr,1.9,'gold') for s in(1,-1)]
    return P_
