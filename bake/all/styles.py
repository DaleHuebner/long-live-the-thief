"""The 14 hair styles from Dale's picture, built from single locks (locks.py) that fall the way the hair in the picture does.
Places are given in head sizes, measured from the middle of the head: x to the figure's left, y up, z to the front. th: degrees around from the front."""
import numpy as np
import locks
from eng import V,nrm,E,C,K,F
from hd import skull,rh,ry
from locks import lock,rope,ball,cap,plait,ring,curve,m
RAD=np.radians;R_=np.random.RandomState
def at(th,ph,R=1.):   # a place around the head: degrees around from the front, degrees up, distance
    t,q=RAD(th),RAD(ph);return V(np.sin(t)*np.cos(q)*.9,np.sin(q),np.cos(t)*np.cos(q)*.9)*R
at_=at
def out(th):return V(np.sin(RAD(th))*.9,0,np.cos(RAD(th))*.9)
def crop(f,sc,cz,cy,mat,low=-.42):   # very short hair: a clean line around the face, over the ear and down to the neck, lying tight on the skin
    def fn(q):
        x,y,z=q[...,0],q[...,1],q[...,2];lim=ry*np.interp(z/rh,[-.95,-.62,-.30,.0,.3],[low,low*.85,.10,.14,.16]);w=.35*np.sin(x*1.9)*np.clip(z/rh,0,1);return np.maximum(np.maximum(skull(q)-.24,-np.maximum(cz-z,y-cy-w*.4)),(lim-y)*.7)
    i=m(mat);f.a(F(f.H,None,ry*1.2,fn,lambda q:np.full(q.shape[:-1],i),.6))
def wrap(th):return abs((th+180)%360-180)
FR=((-50,-64,-.44),(-38,-50,-.06),(-26,-37,.20),(-14,-24,.0),(-4,-9,.24),(6,5,.02),(16,20,.26),(27,34,.04),(39,50,-.10),(51,65,-.46))   # start, end and height of the locks on the forehead
def face_locks(f,mt,L_,start,w=.160,bulge=1.20,seed=1):   # locks over the forehead: start(th) gives where each begins
    g=R_(seed)
    for i,(a,b,y) in enumerate(L_):s=np.sqrt(max(.05,1-y*y*.8));k=.05*(i%2);lock(f,mt,[start(a),at(a*.7+b*.3,58,bulge+k),at(a*.2+b*.8,32,bulge+.03+k),out(b)*(min(1.13,bulge+.02)+k*.6)*s+V(0,y,0)],w*g.uniform(.82,1.08),.7,wob=.035,tone=g.uniform(-.15,.12))
def side(th):return 1 if (th+180)%360-180>0 else -1
def messy(f,mt,k_=1.):   # a big shaggy mane from a crown on top, tips to the outside
    at=lambda th,ph,R=1.:at_(th,ph,1+(R-1)*k_)
    cap(f,mt,1+.16*k_,.20,.42,low=-.95);g=R_(4);C0=V(0,1.10,-.16);s=lambda th,r=.08:C0+out(th)*r
    for i in range(14):   # down to the neck
        th=68+i*17.2+g.uniform(-5,5);d=9*side(th);R=1.24+.10*(i%2);lock(f,mt,[at(th,26,1.04),at(th,2,1.22),at(th+d*.5,-20,R+.06),at(th+d,-38+6*g.rand(),R+.26+.10*g.rand())],.175,tone=-.45+g.uniform(-.1,.1))
    for i in range(14):
        th=64+i*17.8+g.uniform(-5,5);d=11*side(th);k=.08*(i%2);lock(f,mt,[at(th,58,1.10),at(th,34,1.40+k),at(th+d*.4,8,1.50+k),at(th+d,-14+8*g.rand(),1.72+k+.10*g.rand())],.185,tone=-.15+g.uniform(-.1,.1))
    for i in range(13):
        th=60+i*20+g.uniform(-5,5);d=12*side(th);k=.10*(i%2);lock(f,mt,[s(th,.2),at(th,60,1.38+k),at(th+d*.3,37,1.56+k),at(th+d,16+8*g.rand(),1.78+k+.10*g.rand())],.185,tone=g.uniform(-.15,.08))
    for i in range(10):
        th=i*36+12;d=17*side(th);k=.12 if wrap(th)<50 else 0;lock(f,mt,[s(th),at(th,75,1.40),at(th+d*.4,60,1.58-k),at(th+d,43+7*g.rand(),1.74-k*1.6+.10*g.rand())],.175,tone=g.uniform(-.05,.15))
    for a,b,c in((-70,.16,1.50),(25,.12,1.62),(150,.22,1.46)):lock(f,mt,[s(a,.05),s(a,.08)+V(0,.20,0),s(a,.18)+V(0,.38,0),V(0,c,-.16)+out(a+25)*(b+.28)],.11,.8)
    face_locks(f,mt,((-60,-66,-.46),(-46,-54,-.10),(-32,-40,.14),(-19,-25,-.08),(-6,-10,.22),(7,6,-.02),(19,22,.22),(32,37,.02),(45,51,-.14),(57,62,-.40)),lambda a:s(a,.16),.180,1.27)
def short(f,mt):   # short and full of texture, a whirl on the crown, turned up at the front, faded sides
    crop(f,1.035,rh*.12,ry*.46,'fade',-.46);cap(f,mt,1.10,-.9,.36,tone=-1.);g=R_(2)
    for i in range(14):   # around the sides and back
        th=50+i*20+g.uniform(-4,4);d=9*side(th);lock(f,mt,[at(th-d,38,1.05),at(th-d*.4,24,1.24),at(th+d*.4,9,1.30),at(th+d*1.2,-3+9*g.rand(),1.35+.06*g.rand())],.160,.75,tone=-.2+g.uniform(-.1,.1))
    for i in range(14):   # second row
        th=i*25.7+8+g.uniform(-4,4);lock(f,mt,[at(th,60,1.12),at(th+4,46,1.33),at(th+11,32,1.43),at(th+21,20+9*g.rand(),1.52+.08*g.rand())],.160,.75,tone=g.uniform(-.15,.10))
    for i in range(8):th=i*45+14;lock(f,mt,[at(th,82,1.18),at(th+6,72,1.36),at(th+18,58,1.46),at(th+34,43+8*g.rand(),1.55+.08*g.rand())],.160,.75,tone=g.uniform(0,.15))
    for th,p,k in((-58,20,1.42),(-44,33,1.52),(-29,41,1.60),(-14,47,1.64),(2,49,1.68),(18,46,1.66),(34,39,1.60),(50,28,1.48)):lock(f,mt,[at(th*.8,64,1.12),at(th*.95,45,1.28),at(th+2,34,1.40),at(th+5,(p+34)/2,(k+1.42)/2),at(th+9,p,k)],.140,.75,tone=g.uniform(-.05,.12))
    for th,y in((-50,.30),(-36,.40),(-21,.28),(-6,.42),(9,.30),(24,.40),(39,.28),(53,.36)):lock(f,mt,[at(th*.9,56,1.06),at(th,42,1.20),out(th+3)*1.08+V(0,y,0)],.125,.8,tone=-.15)
def swept(f,mt):   # combed over: a parting on one side, long on top, tips in the air on the other side
    crop(f,1.035,rh*.12,ry*.46,'fade',-.46);cap(f,mt,1.08,-.9,.36,tone=-.8);g=R_(5)
    for i,z in enumerate(np.linspace(.66,-.74,9)):
        c=np.sqrt(max(.1,1-z*z*1.05));j=g.uniform(-1,1);u=(i%2)
        lock(f,mt,[(-.40*c,.93*c+.04,z),(-.06,1.18*c+.10+.03*u,z*1.04+.03),(.46,1.16*c+.14,z*1.06+.05),(.96*c+.10+.10*u,.90*c+.22+.05*j,z*1.04+.10),(1.16*c+.18+.12*u,.94*c+.26+.10*j,z+.16)],.180,.8,n=13,wob=.03,tone=g.uniform(-.05,.14))
        lock(f,mt,[(.10,1.02*c+.04,z),(.62*c,.92*c+.08,z*1.05+.03),(1.02*c+.02,.56*c+.06,z*1.05+.06),(1.18*c+.04+.06*u,.22*c+.10+.08*j,z+.08)],.170,.8,wob=.03,tone=-.25+g.uniform(-.08,.08))
        if z>-.7:lock(f,mt,[(-.36*c,.94*c+.04,z-.02),(-.74*c-.02,.86*c+.02,z-.04),(-1.03*c-.03,.50*c+.02,z-.07),(-1.10*c-.04-.05*u,.16*c+.06*j,z-.12)],.165,.8,wob=.03,tone=-.05+g.uniform(-.1,.1))
    for lay,(p0,t0) in enumerate(((44,-.3),(64,-.1))):
        for i in range(7):th=126+i*18+9*lay;lock(f,mt,[at(th,p0,1.06),at(th-2,p0-22,1.24+.04*lay),at(th-5,p0-44,1.26+.05*lay),at(th-9,p0-56-7*(i%2),1.22+.08*lay)],.170,.8,wob=.03,tone=t0+g.uniform(-.1,.1))
    for p,q,e in(((-.36,.90,.52),(-20,46),(-4,.34)),((-.30,.94,.50),(-6,48),(12,.40)),((-.20,.97,.48),(10,48),(28,.36)),((-.06,1.0,.48),(26,46),(44,.24)),((-.42,.86,.54),(-38,40),(-34,.28)),((-.46,.80,.52),(-52,34),(-52,.10))):lock(f,mt,[p,at(*q,1.20),at((q[0]+e[0])/2,34,1.23),out(e[0])*1.10+V(0,e[1],0)],.115,.8)
def mohawk(f,mt):   # a tall fan of locks from the forehead to the neck
    crop(f,1.03,rh*.12,ry*.46,'fade',-.5);g=R_(8);d=lambda t,r,x:V(x,np.sin(t)*r,np.cos(t)*r*.95)
    for j,a_ in enumerate(np.linspace(40,192,17)):
        a=RAD(a_);u=(a_-40)/152;R=1.66+.26*np.sin(np.pi*min(1,u*1.35))-.50*max(0,u-.55)/.45
        for s in((-1,1) if j%2 else (0,)):
            r=R+g.uniform(-.09,.05)-(.04 if s else 0);lock(f,mt,[d(a,.92,s*.06),d(a+.03,1.2,s*.15),d(a+.07,r-.22,s*.19),d(a+.12,r,s*.15)],.150,.7,.30,n=10,pw=6.,tone=.1+g.uniform(-.08,.1),flat=.95,out=(1,0,0),both=True)
    for j,a_ in enumerate(np.linspace(46,186,12)):
        a=RAD(a_)
        for s in(-1,1):lock(f,mt,[d(a,.95,s*.12),d(a+.03,1.14,s*.26),d(a+.08,1.34-.15*max(0,a_-120)/66,s*.27)],.13,.8,tone=-.15,flat=.9,out=(s,.0,0))
def afro(f,mt):   # a big round head of small curls
    cap(f,mt,1.26,.12,.34,low=-.85);g=R_(7)
    for R,r0,t0 in((1.36,.26,-.35),(1.60,.235,0.)):
        for ph in np.arange(88,-52,-15.5):
            n=max(1,int(round(2*np.pi*R*np.cos(RAD(ph))*.9/(r0*1.62))))
            for i in range(n):
                th=360*(i+.5*(int(round(ph/15.5))%2))/n+g.uniform(-4,4);a=wrap(th);q=ph+g.uniform(-3,3);y=np.sin(RAD(q))*R
                if a<62 and y<.62-.14*(a>40) or a<78 and y<-.05:continue
                k=1-.12*(q<-20)-.10*max(0,1-a/50)*(q<60);r=rh*r0*(1+.18*g.uniform(-1,1));ball(f,mt,at(th,q,R*k)+V(0,.04,-.06),(r,r*.96,r),t0+g.uniform(-.1,.1))
    for i in range(11):th=-55+i*11;ball(f,mt,at(th,36+5*(i%2),1.20),rh*(.17+.03*g.rand()),-.1)
    for i in range(8):th=-48+i*13.7;y=.46+.08*(i%2)-.16*(wrap(th)>40);c=out(th)*1.08+V(0,y,0);ball(f,mt,c,rh*.125,.05)
    for th,ph in((-118,-34),(-150,-46),(110,-36),(170,-48),(140,-44)):c=at(th,ph,1.52);lock(f,mt,[c,at(th-4,ph-10,1.62),at(th-10,ph-11,1.80),at(th-15,ph-3,1.84)],.085,.9)
def viking(f,mt):   # shaved sides, the long top combed back into a braid
    crop(f,1.03,rh*.10,ry*.46,'fade',-.46);T_=V(-.20,.42,-1.10);g=R_(6);cap(f,mt,1.05,-.9,.62,tone=-.9)
    for lay,(k0,w,t0) in enumerate(((1.0,.150,-.3),(1.08,.145,.05))):
        for i,x in enumerate(np.linspace(-.66,.66,9 if lay==0 else 8)+(0 if lay==0 else .03)):
            k=1-.55*x*x;lock(f,mt,[(x*.95,.62*k+.02,.80*k),(x*1.08,1.02*k*k0,.52),(x*1.06,1.20*k*k0,.0),(x*.92-.04,1.06*k*k0,-.56),(x*.45-.14,.74*k0,-.96),tuple(T_+V(x*.10,.02,0))],w,.75,.3,n=14,pw=9.,tone=t0+g.uniform(-.1,.1))
    for x,e,y in((-.50,-52,.12),(-.36,-40,.40),(-.20,-28,.18),(-.05,-12,.42),(.12,3,.24),(.30,22,.44),(.46,40,.16)):lock(f,mt,[(x,.74-.3*x*x,.66),at(e,52,1.16),at(e,34,1.20),out(e)*1.12+V(0,y,0)],.135,.8,wob=.03)
    ring(f,T_+V(-.03,-.06,-.06),1.75,.72,(.35,.25,1));plait(f,mt,(T_+V(-.05,-.08,-.12),(-.62,.10,-1.34),(-.96,-.38,-1.16),(-1.04,-.95,-.72)),2.0,8,'gold',3.0)
def crown_part(px=0.):   # where the locks begin along a parting in the middle
    return lambda th:V(px+.07*np.sin(RAD(th)),1.02-.05*abs(np.cos(RAD(th))),np.cos(RAD(th))*.34-.10)
def fall(f,mt,g,n,th0,end,R=1.27,w=.125,px=0.,tone=0.,flare=.06,rag=.16):   # a curtain of locks from the parting: end(a) gives how far down at a degrees from the front
    st=crown_part(px);step=(360-2*th0)/(n-1)
    for i in range(n):
        th=th0+i*step+g.uniform(-2,2);a=wrap(th);o=.11*(i%2);e=end(a)-rag*g.rand();s=out(th);k=R+o
        lock(f,mt,[st(th),at(th,60,1.17+o),at(th,30,k),s*(k+.03)+V(0,-.22,0),s*(k+.02+flare*.4)+V(0,(e-.22)*.55,0),s*(k+flare+.05*g.rand())+V(0,e,0)],w,.7,n=14,pw=3.2,wob=.055,tone=tone+g.uniform(-.12,.12))
def bob(f,mt):   # to the jaw, full, parted in the middle, uneven tips
    cap(f,mt,1.12,.22,.40,low=-.7);g=R_(5)
    fall(f,mt,g,17,70,lambda a:-.86,1.15,.175,tone=-.45,flare=-.04);fall(f,mt,g,17,58,lambda a:-.66-.06*(a>90),1.29,.170)
    face_locks(f,mt,FR,crown_part(),.160,1.21,2)
def long_(f,mt,fr=None):   # over the shoulders and down the back
    cap(f,mt,1.12,.22,.40,low=-.7);g=R_(9);b=lambda a:np.clip((a-80)/50,0,1);st=crown_part()
    for n,th0,R,w,t0,sh in((15,68,1.17,.185,-.45,.10),(17,56,1.30,.170,0.,0.)):
        for i in range(n):
            th=th0+i*(360-2*th0)/(n-1)+g.uniform(-2,2);a=wrap(th);q=b(a);o=.11*(i%2);s=out(th);k=R+o;e=-1.16-.26*g.rand()-.95*q-sh;z=V(0,0,-1)
            lock(f,mt,[st(th),at(th,60,1.17+o),at(th,30,k),s*(k+.05)+V(0,-.25,0),V(s[0]*(k+.10-.15*q),-.80,s[2]*(k+.06)-.22*q),V(s[0]*(k+.28-.30*q)+.10*g.uniform(-1,1),e,s[2]*(k+.02)-.50*q+.12*g.uniform(-1,1))],w,.7,n=17,pw=3.4,wob=.10,tone=t0+g.uniform(-.12,.12))
    face_locks(f,mt,fr or ((-52,-66,-.66),(-40,-54,-.24),(-27,-40,.14),(-15,-27,-.06),(-4,-11,.24),(6,5,.0),(16,21,.26),(27,36,.0),(39,52,-.20),(51,67,-.60)),st,.165,1.22,2)
def braids(f,mt,tie='gold',path=None):   # parted, a braid over each shoulder
    cap(f,mt,1.10,.22,.40,low=-.55);g=R_(3);st=crown_part()
    for k in(-1,1):
        G_=V(.96*k,-.52,-.10)
        for lay,(n,w,R,t0) in enumerate(((8,.170,1.11,-.35),(9,.155,1.21,0.))):
            for i in range(n):th=(52+i*(126/(n-1)))*k;lock(f,mt,[st(th),at(th,58,R-.03+.04*(i%2)),at(th*.98,26,R+.03+.05*(i%2)),at(th*.93+6*k,-6,R+.02),G_+V(.06*k*np.sin(RAD(wrap(th))),.08,.10*np.cos(RAD(th)))],w,.75,.35,n=13,pw=7.,tone=t0+g.uniform(-.12,.1))
        ring(f,G_+V(.02*k,-.03,.02),1.5,.72,(.15*k,-1,.2),tie);plait(f,mt,(G_+V(.03*k,-.12,.03),*(path(k) if path else ((1.10*k,-.88,.24),(.90*k,-1.28,.80),(.72*k,-1.80,1.00)))),1.85,8,tie,2.8)
        lock(f,mt,[st(48*k),at(50*k,54,1.20),at(55*k,20,1.24),out(58*k)*1.18+V(0,-.30,0),out(62*k)*1.16+V(0,-.70,0)],.10,.7)
    face_locks(f,mt,FR[1:-1],st,.155,1.20,4)
def dreads(f,mt):   # ropes from the parting to the shoulders, a few gold rings
    cap(f,mt,1.12,.22,.40,low=-.7);g=R_(3);st=crown_part()
    for n,th0,R,t0,b in((17,64,1.17,-.35,{}),(22,54,1.36,0.,{1:.84,3:.72,6:.86,9:.78,13:.84,16:.72,18:.86,20:.76})):
        for i in range(n):
            th=th0+i*(360-2*th0)/(n-1)+g.uniform(-2,2);o=.09*(i%2);s=out(th);k=R+o;e=-1.02-.26*g.rand()
            rope(f,mt,[st(th),at(th,60,1.18+o),at(th,30,k),s*(k+.03)+V(0,-.30,0),s*(k+.05+.06*g.rand())+V(0,e,0)],.118,30,bead=b.get(i,0),tone=t0+g.uniform(-.1,.12))
    for a,b,y in((-56,-56,-.34),(-46,-46,-.02),(-35,-37,.22),(-23,-26,.08),(-11,-14,.32),(1,-2,.18),(13,13,.34),(25,27,.14),(37,40,.26),(49,50,-.06)):rope(f,mt,[st(a),at((a+b)/2,58,1.20),at(b,32,1.24),out(b)*1.14*np.sqrt(max(.05,1-y*y*.8))+V(0,y,0)],.100,18)
def gather(f,mt,T_,n,g,lim=130,w=.13,R=1.13,tone=0.,spread=.10):   # combed from all around into one knot
    for i in range(n):
        th=360*(i+.5)/n;a=wrap(th);p0=at(th,44 if a<45 else 44-(a-45)*.62,1.02) if a<lim else at(th,-36,1.02);e=T_+V(np.sin(RAD(th))*spread,-.0+spread*np.cos(RAD(th))*.6,np.cos(RAD(th))*spread);mid=(p0+e)/2;mid=mid/np.linalg.norm(mid/V(.9,1,.9))*(R+.04*(i%2));q1=p0*.7+mid*.3;q1=q1/np.linalg.norm(q1/V(.9,1,.9))*(R-.02+.03*(i%2));q2=mid*.45+e*.55;q2=q2/np.linalg.norm(q2/V(.9,1,.9))*max(R+.01,np.linalg.norm(e/V(.9,1,.9))*.93)
        lock(f,mt,[p0,q1,mid,q2,e],w,.85,.4,n=13,pw=9.,tone=tone+g.uniform(-.12,.12))
def tail(f,mt):   # a high ponytail of many thin locks, a loose fringe
    cap(f,mt,1.07,.16,.38,low=-.62);T_=V(-.22,.62,-1.02);g=R_(6);gather(f,mt,T_,19,g,w=.165)
    ring(f,T_+V(-.03,.03,-.05),2.0,.85,(-.25,.35,-1))
    for i in range(17):
        a=RAD(i*137.5);r=.05+.17*np.sqrt((i+.5)/17);x,y=np.sin(a)*r,np.cos(a)*r;e=-1.02-.36*g.rand()+(y>0)*.12;lock(f,mt,[T_+V(x*.6,y*.6,.02),T_+V(x*1.4-.06,.14+y*1.3,-.30),V(-.34+x*2.2,.12+y*1.2,-1.62-y*.4),V(-.40+x*2.6,-.42+y*.6,-1.64-y*.6),V(-.40+x*2.9,e,-1.46-y*.8)],.145,.7,n=14,wob=.05,out=(x,.05,-y),tone=(.45 if r>.12 else 0)+g.uniform(-.1,.1))
    for a,b,y in((-58,-60,-.34),(-46,-50,.0),(-34,-40,.22),(-22,-28,.08),(-10,-14,.32),(4,0,.18),(18,20,.34),(32,37,.14),(45,49,.02),(57,59,-.30)):lock(f,mt,[at(a*.6,74,1.06),at(a,54,1.17),at(b,30,1.20),out(b)*1.12*np.sqrt(max(.05,1-y*y*.8))+V(0,y,0)],.110,.75)
def knot(f,mt,c,k=1.):   # hair wound into a knot, c in head sizes
    for j in range(7):
        a0=j*51.4;lock(f,mt,[c+k*V(np.sin(RAD(a0+a))*(.24+.13*np.sin(u*np.pi))*1.05,-.26+.56*u,np.cos(RAD(a0+a))*(.24+.13*np.sin(u*np.pi))*1.05) for a,u in((0,0),(45,.25),(95,.5),(145,.75),(200,1.))],.150*k,.85,.3,n=12,pw=6.,tone=.2)
    ball(f,mt,c,rh*.27*k,-1.)
def bun(f,mt):   # a knot on top, loose strands around the face
    cap(f,mt,1.07,.16,.38,low=-.62);T_=V(-.06,1.10,-.44);g=R_(4);gather(f,mt,T_,18,g,125,.165)
    c=T_+V(0,.36,-.04)
    knot(f,mt,c)
    for th,p,r in((62,1.60,.56),(200,1.52,.52),(306,1.58,.50),(250,1.34,.60)):lock(f,mt,[c+V(0,.16,0),c+V(np.sin(RAD(th))*.22,.26,np.cos(RAD(th))*.22),V(T_[0]+np.sin(RAD(th))*r,p,T_[2]+np.cos(RAD(th))*r)],.075,.9)
    for a,b,y in((-58,-60,-.62),(-46,-52,-.20),(-34,-42,.12),(-22,-31,.0),(-10,-14,.30),(4,2,.16),(18,22,.32),(32,38,.08),(45,50,-.14),(57,60,-.58)):lock(f,mt,[at(a*.55,74,1.08),at(a,54,1.19),at(b,28,1.23),out(b)*1.18*np.sqrt(max(.35,1-y*y*.6))+V(0,y,0)],.112,.75)
    for th in(150,180,212):lock(f,mt,[at(th,-22,1.02),at(th+3,-44,1.10),at(th+6,-60,1.24)],.09,.8,tone=-.1)
    return f.H+c*V(rh,ry,rh)
def longbeard(f,mt,end=-1.78,cheeks=False):   # a long beard of many strands with a moustache over it
    for lay,(n_,z_,t_) in enumerate(((6,.68,-.3),(7,.80,0.))):
        for i in range(n_):x=(i-(n_-1)/2)/((n_-1)/2)*(.52-.05*lay);y=end+1.1*x*x+.09*(i%2);lock(f,mt,[(x*1.02,-.66+.30*x*x,z_-.28*x*x),(x*1.12,-1.0,z_+.16-.30*x*x),(x*.95,(y-1.02)/2,z_+.22-.25*x*x),(x*.55,y,z_+.16)],.165,.75,wob=.03,tone=t_+.12*((i*7)%3-1))
    if cheeks:
        for k in(-1,1):
            for x0,y0,z0,x1,y1,z1 in((.80,-.10,.46,.62,-.78,.60),(.72,-.34,.60,.46,-1.02,.72)):lock(f,mt,[(x0*k,y0,z0),((x0+x1)/2*1.12*k,(y0+y1)/2,(z0+z1)/2*1.12),(x1*k,y1,z1)],.15,.75)
    for k in(-1,1):lock(f,mt,[(k*.02,-.44,1.10),(k*.26,-.54,1.08),(k*.48,-.60,.98),(k*.70,-.50,.84)],.115,.7)
def slick(f,mt):   # combed back from a parting on one side
    cap(f,mt,1.07,-.05,.44,low=-.62);g=R_(5)
    for lay,(n,k0,w,t0) in enumerate(((9,1.06,.165,-.3),(8,1.13,.155,0.))):
        for i in range(n):
            x=(i-(n-1)/2)/((n-1)/2)*.80;x=x+(.03 if x>-.34 else -.05);k=np.sqrt(1-.62*x*x)
            lock(f,mt,[(x*.96,.64*k+.02,.74*k),(x*1.06,.98*k*k0,.52),(x*1.08,1.03*k*k0,-.06),(x*1.02,.72*k*k0+.03,-.72*k0),(x*.86,.12,-1.04*k0),(x*.70,-.52-.08*(i%2),-1.00*k0)],w,.8,.2,n=15,pw=5.,tone=t0+g.uniform(-.1,.1))
    for k in(-1,1):
        for i,(y0,t0) in enumerate(((.42,0.),(.18,-.1),(-.04,-.2))):lock(f,mt,[(.86*k,y0,.40-.12*i),(.99*k,y0-.02,-.02),(.92*k,y0-.16,-.52),(.60*k,y0-.36,-.96)],.155,.75,.2,n=11,tone=t0)
        lock(f,mt,[(.86*k,.40,.36),(.95*k,.10,.30),(.93*k,-.20,.28),(.89*k,-.42,.30)],.12,.8)
def fringe(f,mt,L_=FR,bulge=1.09,y0=62,w=.150,seed=1):   # only the hair on the forehead, for heads that wear a helmet or a cloth
    face_locks(f,mt,L_,lambda a:at(a,y0,1.03),w,bulge,seed)
def hide(ps,above):   # leave out what a hat covers: above(points in the world) says which points are covered
    for p in ps:p.clip=above
