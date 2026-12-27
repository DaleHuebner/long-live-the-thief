import sys,re,time;what=sys.argv[1:]
from pal import *
from bakelib import *
import am,ar,ag,hd,base,kit,capes,hero,wp,wp2,wp3,icons as ic
from base import *
from multiprocessing import Pool
NM=dict(NAMES)
APOSE=lambda k:V(k*.42,-.90,.10)
def bfig(*a,**k):return G(0,crouch=.15,lean=0,step=1.0,stance=3.7)
def barms(f,pose=None,sx=sw,sy=1.6):
    f.arm={}
    for k in(-1,1):S=V(k*sx,f.shY-sy,0);h=S+nrm(APOSE(k))*AL*2*.985;el=ik(S,h,AL*1.02,(k*.6,-.4,-.7));f.arm[k]=(S,el,h,nrm(h-el))
def grip(s,h,ax,out,mat='skin',r=1.45,mitt=False):
    """a closed hand around a handle that runs along ax: palm behind it, four fingers around the front and back to the palm, the thumb over them"""
    ax=nrm(ax);out=np.asarray(out,float);out=nrm(out-ax*(out@ax));pal=np.cross(ax,out)*(1. if h[0]<0 else -1.);z=r/1.45;mt=m(mat) if isinstance(mat,str) else mat;at=lambda a,d,y:h+(-pal*np.cos(np.radians(a))+out*np.sin(np.radians(a)))*d*z+ax*y*z;T_=np.stack([pal,ax,out],1)
    L=[E(h-pal*1.42*z-out*.62*z,(.92*z,1.86*z,1.78*z),mt,T_),E(h-out*1.55*z,(1.36*z,1.62*z,1.05*z),mt,T_),C(h-ax*1.15*z,h+ax*1.15*z,.90*z,.90*z,mt)]   # back of the hand, heel, what lies in the fist
    if mitt:
        for y in(-1.0,0.,1.0):q=[at(a,1.55,y) for a in(38,92,146,200,236)];L+=[C(q[i],q[i+1],.95*z,.95*z,mt) for i in range(4)]
    else:
        for i in range(4):
            y=(i-1.5)*.90;d=(1.50,1.60,1.60,1.52)[i];w=(.52,.58,.60,.56)[i];q=[at(a,d,y*(1.03 if a<120 else .97)) for a in(34,96,160,226)];L+=[C(q[0],q[1],w*1.12*z,w*1.06*z,mt),C(q[1],q[2],w*1.06*z,w*z,mt),C(q[2],q[3],w*z,w*.86*z,mt),E(q[1],(w*1.14*z,)*3,mt)]
    th=[at(-72,1.55,1.0),at(-128,1.86,1.62),at(172,2.06,1.72),at(118,2.10,1.55)];L+=[C(th[0],th[1],.80*z,.70*z,mt),C(th[1],th[2],.70*z,.62*z,mt),C(th[2],th[3],.62*z,.52*z,mt)]
    for q in L:q.hk='grip'
    O=relaxed(h,ax,out,pal,mt,z,mitt,mat)
    for q in O:q.hk='rest'
    s.a(*L,*O)
def relaxed(h,ax,out,pal,mt,z,mitt,mat):
    """the same hand with nothing in it: palm toward the leg, fingers together and bent a little, the thumb in front. Shown instead of the closed one (bones grip, rest)"""
    T_=np.stack([pal,ax,out],1);at=lambda p,a,o:h+(pal*p+ax*a+out*o)*z
    L=[E(at(-.05,0,-1.35),(1.12*z,1.40*z,1.05*z),mt,T_),B(at(-.10,.05,.10),(.80*z,1.62*z,1.55*z),.72*z,mt,T_)]
    if mitt:q=[at(-.10,-.05,1.0),at(.05,-.05,2.3),at(.62,-.05,3.4)];L+=[blob([E(q[0],(1.0*z,1.7*z,1.2*z),0,T_),E(q[1],(.98*z,1.62*z,1.1*z),0,T_),E(q[2],(.86*z,1.36*z,.9*z),0,T_)],1.,mat)]
    else:
        for i in range(4):   # from the index finger, in front, to the little one, which bends the most
            y=1.27-.86*i;w=(.52,.55,.53,.46)[i];l=(1.0,1.08,1.02,.80)[i];b=(10,14,19,26)[i];p,o,g=-.05-.02*i,(1.32,1.42,1.36,1.14)[i],b;q=[at(p,y,o)]
            for d,t in((1.02,22),(.80,28),(.62,0)):p+=np.sin(np.radians(g))*d*l;o+=np.cos(np.radians(g))*d*l;g+=t;y+=(.02,.0,-.02,-.04)[i];q.append(at(p,y,o))
            L+=[C(q[0],q[1],w*1.04*z,w*z,mt),C(q[1],q[2],w*z,w*.92*z,mt),C(q[2],q[3],w*.92*z,w*.76*z,mt)];L[-1].tip=(q[2]*.25+q[3]*.75,w*.90*z,nrm(q[3]-q[2]))
    th=[at(.10,1.05,-.95),at(.42,1.85,.15),at(.66,2.12,1.15),at(.86,1.98,1.95)];L+=[C(th[0],th[1],.82*z,.68*z,mt),C(th[1],th[2],.68*z,.58*z,mt),C(th[2],th[3],.58*z,.46*z,mt)];L[-1].tip=(th[2]*.2+th[3]*.8,.56*z,nrm(th[3]-th[2]))
    return L
hd.Fig.hand=grip
def bfist(f,k,mat,r=1.5):
    S,el,h,u=f.arm[k];cu=f.cur;f.cur='gloves%d'%k;f.hand(h+u*.4,V(0,0,1),u,mat,r);f.cur=cu
for M_ in(am,ar,ag):M_.fig=bfig;M_.arms=barms;M_.fist=bfist
REF=bfig();barms(REF)
J={'hips':REF.wa,'chest':REF.wa+V(0,2.0,0),'head':REF.top+V(0,.2,0)}
B_=['root','hips','chest','head','shR','armR','foreR','handR','shL','armL','foreL','handL','thR','shinR','footR','thL','shinL','footL','loin','tasR','tasL']+['robe%d'%i for i in range(12)]+['cape%d'%i for i in range(15)]+['shield','gripR','gripL','restR','restL','bea0','bea1','bea2']   # new bones only at the end: the models keep the numbers
BI={n:i for i,n in enumerate(B_)};PO={n:V(0,0,0) for n in B_};PO.update(J)
for k,s in((-1,'R'),(1,'L')):
    S,el,h,u=REF.arm[k];PO['sh'+s]=S;PO['arm'+s]=S;PO['fore'+s]=el;PO['hand'+s]=PO['grip'+s]=PO['rest'+s]=h+u*.4;hip,kn,an=REF.foot[k];PO['th'+s]=hip;PO['shin'+s]=kn;PO['foot'+s]=an;PO['tas'+s]=REF.wa+V(k*ws*.8,-.2,.2)
PO['loin']=REF.wa+V(0,-.3,ws*.9)
for i in range(12):a=2*np.pi*i/12;PO['robe%d'%i]=REF.wa+V(np.sin(a)*3.6,.2,np.cos(a)*3.2)
CAPEX=(-1,0,1)
for r in range(5):
    for c in range(3):PO['cape%d'%(r*3+c)]=REF.top+V(CAPEX[c]*(6.0+r*1.1),-1.0-r*5.0,-4.6-r*1.0)
PAR=dict(root=-1,hips=0,chest=1,head=2)
BEA=(-1.12,-1.52,-1.94,-2.36)   # a long beard hangs from three joints under the chin (hero_rig.gd _beard): heights as parts of ry
for i in range(3):PO['bea%d'%i]=REF.H+V(0,BEA[i]*ry,.93*rh)
SEG={}
for s in 'RL':SEG['arm'+s]=(PO['arm'+s],PO['fore'+s]);SEG['fore'+s]=(PO['fore'+s],PO['hand'+s]);SEG['th'+s]=(PO['th'+s],PO['shin'+s]);SEG['shin'+s]=(PO['shin'+s],PO['foot'+s])
def dseg(p,n):a,b=SEG[n];d=b-a;t=np.clip((p-a)@d/(d@d),0,1);return np.linalg.norm(p-a-t*d),t
def one(n,v):b=np.zeros((len(v),4),int);b[:,0]=BI[n];w=np.zeros((len(v),4));w[:,0]=1;return b,w,n
def mix(A,v,key=None):   # A: {bone: weights per vertex}
    ks=list(A);W=np.zeros((len(v),len(ks)))
    for i,k in enumerate(ks):W[:,i]=A[k]
    if len(ks)<4:W=np.c_[W,np.zeros((len(v),4-len(ks)))];ks+=['root']*(4-len(ks))
    o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w=w/np.maximum(w.sum(1,keepdims=True),1e-9);return np.array([BI[k] for k in ks])[o],w,key
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
wy=float(REF.wa[1]);LONG=[False]
def bone(p,v):
    part=p.part;c=v.mean(0);ext=v.max(0)-v.min(0);side='R' if c[0]<0 else 'L'
    if part.startswith(('beard_viking','beard_long')):
        y=(v[:,1]-REF.H[1])/ry;a=sm(-y,.94,1.24);b=sm(-y,1.38,1.66);c_=sm(-y,1.80,2.08);return mix({'head':1-a,'bea0':a*(1-b),'bea1':a*b*(1-c_),'bea2':a*b*c_},v,None)
    if part in('helm','fringe','mask','helm_0','helm_1','helm_2') or part.startswith(('face','hair_','beard_','hood')):return one('head',v)
    if part=='neck':w=sm(v[:,1],PO['head'][1]-1.2,PO['head'][1]+1.6);return mix({'chest':1-w,'head':w},v,'neck')
    if part[:6]=='shield':return one('shield',v)
    if part[:4] in('grip','rest'):return one(part[:4]+('R' if part.endswith('-1') else 'L'),v)
    if part.startswith('gloves'):
        s='R' if part.endswith('-1') else 'L'
        d=np.linalg.norm(c-PO['hand'+s])
        if d<3.0 and ext.max()<5.4:return one('hand'+s,v)
        return one('fore'+s,v)
    if part.startswith('boots'):
        s='R' if part.endswith('-1') else 'L'
        if c[1]<PO['foot'+s][1]+1.1:return one('foot'+s,v)
        return one('shin'+s,v)
    if part=='legs':
        if getattr(p,'robe',False):
            y=v[:,1];h=sm(y,wy+.6,wy-3.4);a=np.arctan2(v[:,0],v[:,2]/.9)/(2*np.pi)*12;i=np.floor(a).astype(int);f=a-i;W=np.zeros((len(v),13));W[:,12]=1-h;n=np.arange(len(v));W[n,i%12]+=h*(1-f);W[n,(i+1)%12]+=h*f
            return mix({**{'robe%d'%j:W[:,j] for j in range(12)},'hips':W[:,12]},v,None)
        cand=[(dseg(c,n)[0],n) for n in('thR','thL','shinR','shinL')];d,n=min(cand);s=n[-1]
        if c[1]<PO['shin'+s][1]+1.6 and np.linalg.norm(c-PO['shin'+s]-V(0,0,1.2))<3.6 and ext[1]<7:return mix({'th'+s:np.full(len(v),.5),'shin'+s:np.full(len(v),.5)},v,'knee'+s)
        t=dseg(c,n)[1]
        if d<1.5 and (t>.2 or ext[1]>6):return one(n,v)
        if abs(c[0])<2.0 and c[2]>ws*.55 and c[1]<wy:
            return mix({'loin':sm(v[:,1],wy+.2,wy-1.4),'hips':1-sm(v[:,1],wy+.2,wy-1.4)},v,None) if ext[1]>3 else one('loin',v)
        if c[1]>wy-1.0:return one('hips',v)
        if abs(c[0])>1.6:return one('tas'+s,v)
        return one('hips',v)
    if part=='cape0' or part=='cape':
        y=v[:,1];top=PO['cape0'][1];u=np.clip((top-y)/5.0,0,4);i=np.minimum(u.astype(int),3);f=u-i;x=v[:,0]/(6.0+u*1.1);W=np.zeros((len(v),15));n=np.arange(len(v));xL=np.clip(-x,0,1);xR=np.clip(x,0,1);xc=1-xL-xR
        for q,wx in((0,xL),(1,xc),(2,xR)):W[n,i*3+q]+=wx*(1-f);W[n,(i+1)*3+q]+=wx*f
        return mix({'cape%d'%j:W[:,j] for j in range(15)},v,None)
    # chest and the clothes under it
    for s in 'RL':
        k=-1 if s=='R' else 1
        da,ta=dseg(c,'arm'+s);df,tf=dseg(c,'fore'+s)
        if np.linalg.norm(c-PO['fore'+s])<1.5 and ext.max()<6:return mix({'arm'+s:np.full(len(v),.5),'fore'+s:np.full(len(v),.5)},v,'elbow'+s)
        if df<1.9 and tf>.02 and tf<=1:return one('fore'+s,v)
        if da<1.5 and ta>.12 and k*c[0]>5.0 and ext.max()<13:return one('arm'+s,v)
        if k*c[0]>4.9 and c[1]>PO['arm'+s][1]-2.6 and ext[0]<13:return one('sh'+s,v)
    if c[1]>PO['head'][1]-5 and ext[1]<9:return one('chest',v)
    w=sm(v[:,1],wy+.4,wy+5.2);return mix({'hips':1-w,'chest':w},v,'torso')
HM={ID[n] for n in('hairM','hairR','hairG','xhair','tacheM','beardM')};MK={ID['mask']}
def strip(p):return p.mat if not callable(p.mat) else -1
HY=float(REF.H[1]);NY=float(REF.top[1])
def noface():Fig.face=lambda s,*a,**k:None
def noear():
    for M_ in(am,ar,ag):M_.ears=lambda f:None
def shield_local(ps,k=1):
    S,el,h,u=REF.arm[k];n=nrm(V(.22,.10,1));R=frame((0,1,0),n);return kit.xf(ps,(0,0,0),R.T,-R.T@h)
def extra():
    return {'names':B_,'pos':[[round(float(x),4) for x in PO[n]] for n in B_]}
def save(M,name):M.bones=extra();return M.save(name,PAL,{'H':[float(x) for x in REF.H]} if name=='player/heads' else None)
def hands(M,groups):   # the closed and the open hands become parts of their own
    H={'grip':[],'rest':[]};rest=[p for g in groups.values() for p in g if not hasattr(p,'hk')]
    for q in list(groups):
        for p in groups[q]:
            if hasattr(p,'hk'):p.part=p.hk+('-1' if p.c[0]<0 else '1');H[p.hk].append(p)
        groups[q]=[p for p in groups[q] if not hasattr(p,'hk')]
        if not groups[q]:del groups[q]
    for k,g in H.items():
        if g:M.add(k,g,bone,occl=g+rest)
def bake_set(a):
    ag.SP[0]=(0,1,2);cls,t=a;t0=time.time();noface();noear();Fig.beard=lambda *a,**k:None
    md={'melee':am,'ranged':ar,'magic':ag}[cls];mk=md.make if hasattr(md,'make') else None
    f=md.make(t,False);ps=f.P;groups={}
    for p in ps:
        q=p.part
        if q=='body' and strip(p) in HM:q='fringe'
        elif q=='body':
            if p.c[1]>NY+1.8:
                q='fringe' if strip(p) in HM else ('mask' if strip(p) in MK or callable(p.mat) else 'neck')
            elif strip(p) in MK or (abs(p.c[0])<1.5 and p.c[1]>NY-2):q='neck'
            else:
                q='legs' if p.c[1]<wy-1 else ('skinarm' if strip(p)==ID['skin'] else 'under')
        p.part=q
        if q=='legs' and cls=='magic' and p.rad>8 and abs(p.c[0])<1:p.robe=True
        groups.setdefault(q,[]).append(p)
    M=Model(NM);rep=[]
    for q in('helm','shield'):   # the little weaver of tier 3: a spider, a cat or a blob, each a part of its own (helm_0, helm_1, helm_2)
        for p in [p for p in groups.get(q,[]) if hasattr(p,'sp')]:groups[q].remove(p);p.part='%s_%d'%(q,p.sp);groups.setdefault(p.part,[]).append(p)
    sh=groups.pop('shield',[]);shs=[groups.pop('shield_%d'%i,[]) for i in range(3)]
    allp=[p for g in groups.values() for p in g]
    hands(M,groups)
    for q,g in groups.items():
        part={'gloves-1':'gloves','gloves1':'gloves','boots-1':'boots','boots1':'boots'}.get(q,q);M.add(part,g,bone,occl=[p for p in allp if getattr(p,'hk','')!='rest'] if q not in('helm','fringe','helm_0','helm_1','helm_2') else g+[p for p in allp if p.part=='helm'])
    if sh:
        al=shield_local(sh+sum(shs,[]));k=0
        for nm,g in [('shield',sh)]+[('shield_%d'%i,g) for i,g in enumerate(shs)]:
            g2=al[k:k+len(g)];k+=len(g)
            for p in g2:p.part=nm
            if g2:M.add(nm,g2,bone)
    r=save(M,f'player/{cls}_{t+1}');return cls,t+1,r,round(time.time()-t0,1),{k:sum(len(x[6]) for x in v) for k,v in M.parts.items()}
def bake_outfit(cls):   # the clothes each class starts in
    t0=time.time();src=open('/home/user/bake/all/hd.py').read()
    for a,b in(("Fig(yaw,crouch=1.6)","FIGX()"),("Fig(yaw,crouch=2.0,lean=.9,step=4.4)","FIGX()"),("Fig(yaw,crouch=.6)","FIGX()"),("(-1,(-.62,-.6,.35),","(-1,AP(-1),"),("(1,(.5,-.38,.7),","(1,AP(1),"),("((-1,(-.5,-.74,.35)),(1,(.92,-.2,.3)))","((-1,AP(-1)),(1,AP(1)))"),("((-1,(-.8,.0,.4)),(1,(.42,-.42,.7)))","((-1,AP(-1)),(1,AP(1)))"),("f.cam(pose)*al*2","pose*al*2*.985")):
        assert a in src,a;src=src.replace(a,b)
    ns={'__name__':'hd0','__file__':'/home/user/bake/all/hd.py','AP':lambda k:nrm(APOSE(k))}
    class F2(G):
        def hand(s,h,ax,out,mat='skin',r=1.45):
            s.cur='hand';super().hand(h,V(0,0,1),nrm(APOSE(-1 if h[0]<0 else 1)),mat,r);s.cur='after%d'%(-1 if h[0]<0 else 1);s.cnt=0
        def face(s,*a,**k):s.cur='head'
        def beard(s,*a,**k):pass
        def mop(s,*a,**k):pass
    box={}
    def FIGX():f=F2(0,crouch=.15,lean=0,step=1.0,stance=3.7);box['f']=f;return f
    # P lists are extended through f.a and f.P: tag through a list that knows the current part
    class L_(list):
        def __iadd__(s,o):s.extend(o);return s
    ns['FIGX']=FIGX;src=src.replace("LAST['H']=s.H","pass");exec(compile(src,'hd0','exec'),ns)
    # keep the shared ids
    ns['MATS'].update({});
    idmap={v:k for k,v in ns['ID'].items()}
    f0=ns[cls]();f=box['f'];ps=f.P;groups={};an={-1:0,1:0}
    dropc={'melee':{-1:(0,8),1:(0,0)},'ranged':{-1:(1,5),1:(1,31)},'magic':{-1:(0,99),1:(0,0)}}[cls]
    out=[]
    for i,p in enumerate(ps):
        q=getattr(p,'part','body');c=p.c
        if q.startswith('after'):
            k=int(q[5:]);n=an[k];an[k]+=1;lo,hi=dropc[k]
            if cls=='magic':
                if k==-1:
                    if c[0]>2 and c[1]>12 and c[2]<3.2:q='x'      # the other arm follows
                    else:continue
                else:continue
            elif cls=='magic' and k==1 and c[0]>3 and c[2]>5:continue
            elif cls=='melee' and k==1:
                if n<8:q='shield'
                elif n==8:q='cape0'
                else:q='x'
            elif lo<=n<hi:continue
            else:q='x'
        p.part=q;out.append(p)
    BL=lambda *c:0
    res=[]
    for p in out:
        q=p.part;c=p.c;mt=strip(p)
        if q in('shield','cape0'):pass
        elif q=='head' :
            nm=idmap.get(mt,'')
            if nm.startswith(('hair','face','tache')):continue
            q='mask' if nm=='mask' else 'helm'
        elif q=='hand':q='gloves%d'%(-1 if c[0]<0 else 1)
        else:
            if cls=='ranged' and idmap.get(mt) is None and c[2]<-5 and c[1]<20:q='cape0'
            elif c[1]>NY-1.2 and abs(c[0])<1.5 and p.rad<8 and mt!=-1 and idmap.get(mt) in('skin','mask'):q='neck'
            else:
                bs=[(dseg(c,n)[0],n,dseg(c,n)[1]) for n in SEG];d,n,t=min(bs)
                if d<2.4 and n[:4]=='shin' and t>.12:q='boots%d'%(-1 if n[-1]=='R' else 1)
                elif c[1]<4.6 and abs(c[0])>1:q='boots%d'%(-1 if c[0]<0 else 1)
                elif d<1.6 and n[:4]=='fore' and t>.1 and cls!='magic':q='gloves%d'%(-1 if n[-1]=='R' else 1)
                elif c[1]<wy-1.6 or (cls=='magic' and p.rad>8 and c[1]<wy and c[2]>-3):q='legs'
                else:q='chest'
            if cls=='magic' and p.rad>12 and c[2]<-4:q='cape0'
        if q=='cape0':continue
        p.part=q
        if q=='legs' and cls=='magic' and (p.rad>8 or abs(c[0])<1.5):p.robe=True
        groups.setdefault(q,[]).append(p)
    NMx={i:n for n,i in ns['ID'].items()}
    cmap={'melee':{'red':'cloth','redD':'clothD'},'ranged':{'green':'cloth','greenD':'clothD'},'magic':{'purple':'cloth','purpleD':'clothD'}}[cls];NMx={i:cmap.get(n,n) for i,n in NMx.items()}
    M=Model(NMx);sh=groups.pop('shield',[]);allp=[p for g in groups.values() for p in g]
    hands(M,groups)
    for q,g in groups.items():
        part={'gloves-1':'gloves','gloves1':'gloves','boots-1':'boots','boots1':'boots'}.get(q,q);M.add(part,g,bone,occl=[p for p in allp if getattr(p,'hk','')!='rest'] if q not in('cape0','helm') else g)
    if sh:
        sh=shield_local(sh)
        for p in sh:p.part='shield'
        M.add('shield',sh,bone)
    r=save(M,f'player/{cls}_0');return cls,0,r,round(time.time()-t0,1),{k:sum(len(x[6]) for x in v) for k,v in M.parts.items()}
def bake_base(_):   # plain shirt, trousers and shoes for the first day
    f=bfig();f.P=[];barms(f);a=f.a;top,wa=f.top,f.wa
    for k in(-1,1):
        hip,kn,an=f.foot[k];u=nrm(an-kn);f.cur='legs';a(C(hip,kn,lb*1.36,lb*1.12,m('hideD')),C(kn,an,lb*1.06,lb*.92,m('hideD')));f.cur='boots%d'%k;f.boot(k,'hide','dark','hide',None,.30);a(K(an-u*2.2,an-u*1.3,lb*1.3,lb*1.26,m('strap')))
        S,el,h,u=f.arm[k];f.cur='chest';a(C(S,el,lb*1.15,lb*1.12,m('cloth')),K(S+(el-S)*.45,S+(el-S)*.98,lb*1.18,lb*1.5,lambda q:WH(q[...,1]<-1.0,m('clothD'),m('cloth')),6,.12));f.cur='gloves%d'%k;a(C(el,h-u*.4,lb*.92,lb*.68,m('skin')));f.hand(h+u*.4,V(0,0,1),u,'skin',1.42)
    f.cur='chest';a(K(top+V(0,-T*.22,0),wa+V(0,.5,0),ch*.9,ws*1.02,m('cloth'),0,0,.76),E(top+V(0,-T*.3,0),(ch*.97,T*.41,ch*.73),m('cloth')),K(top+V(0,1.4,.2),top+V(0,-1.0,.4),lb*1.35,sw*.62,m('clothD'),0,0,.85))
    a(C(top+V(0,-1.6,ch*.74),top+V(0,-4.4,ch*.76),.3,.3,m('strap')))
    f.cur='legs';a(K(wa+V(0,1.0,0),wa+V(0,-.8,0),ws*1.12,ws*1.15,m('strap'),0,0,.82),B(wa+V(0,.1,ws*.97),(1.2,1.0,.4),.3,m('steelD')));sk=K(wa+V(0,-.4,0),wa+V(0,-5.4,.1),ws*1.12,ws*1.55,lambda q:WH(q[...,1]<-1.7,m('clothD'),m('cloth')),8,.35,.86);sk.robe=True;a(sk)
    M=Model(NM);g={}
    for p in f.P:g.setdefault(p.part,[]).append(p)
    hands(M,g)
    for q,ps in g.items():M.add({'gloves-1':'gloves','gloves1':'gloves','boots-1':'boots','boots1':'boots'}.get(q,q),ps,bone,occl=[p for p in f.P if getattr(p,'hk','')!='rest'])
    return 'base',save(M,'player/base_0'),{k:sum(len(x[6]) for x in v) for k,v in M.parts.items()}
# the magic gloves: a weapon, so they look like one. Dark cloth, gold on the back of the hand with a rune of light, light in the palm and on every fingertip
GLV=[('greenD','gold','g_leaf',3,.30),('navy','steel','g_fog',4,.34),('vsilkD','brass','g_blue',6,.52),('shadeD','vtrim','g_vio',4,.60),('redD','sun','g_em',8,.62),('ssilkD','starg','g_star',5,.44)]
def magic_hand(t,h,ax,out,pal,z=1.03):
    base,tr_,gl,n,q_=GLV[t];mt=m(base);T_=np.stack([pal,ax,out],1);at=lambda p,a,o:h+(pal*p+ax*a+out*o)*z;L=relaxed(h,ax,out,pal,mt,z,False,base);tips=[p.tip for p in L if hasattr(p,'tip')]
    for c,w,d in tips:L+=[E(c+d*w*.25,(w*1.10,w*1.10,w*1.45),m(gl),frame(ax,d))]   # light on the fingertips
    F_=frame(out,-pal);L+=[E(at(-1.02,.0,.05),(1.62*z,1.62*z,.42*z),m(tr_),F_),E(at(-1.20,.0,.05),(1.26*z,1.26*z,.42*z),mt,F_),plate(at(-1.62,.0,.05),F_,star_poly(n,1.14*z,1.14*z*q_),.16,gl)]   # the rune on the back
    F2_=frame(out,pal);L+=[E(at(.62,.0,.35),(1.22*z,1.30*z,.34*z),m(gl),F2_),E(at(.80,.0,.35),(.66*z,.70*z,.30*z),m('g_white'),F2_)]   # the light in the palm
    return flat_(L)
def magic_cuff(t,el,h,u):
    base,tr_,gl,n,q_=GLV[t];e=lambda x:el+(h-el)*x
    return [C(e(.42),h-u*.6,lb*1.0,lb*.84,m(base)),K(e(.40),e(.47),lb*1.22,lb*1.18,m(tr_)),K(e(.54),e(.58),lb*1.10,lb*1.08,m(gl)),K(e(.66),e(.70),lb*1.06,lb*1.04,m(gl)),K(h-u*2.3,h-u*.75,lb*1.0,lb*1.36,(lambda l:lambda q:WH(q[...,1]<-l/2+.45,m(tr_),m(base)))(1.55)),K(h-u*.95,h-u*.70,lb*1.12,lb*1.12,m('inside'))]
def bake_glv(t):
    f=bfig();f.P=[];barms(f)
    for k in(-1,1):
        S,el,h,u=f.arm[k];f.cur='gloves%d'%k;f.a(*magic_cuff(t,el,h,u));n0=len(f.P);f.hand(h+u*.4,V(0,0,1),u,GLV[t][0],1.5)
        f.P=[p for p in f.P if getattr(p,'hk','')!='rest'];ax=V(0,0,1);out=nrm(u-ax*(u@ax));q=magic_hand(t,h+u*.4,ax,out,np.cross(ax,out)*(1. if h[0]<0 else -1.))
        for p in q:p.hk='rest'
        f.a(*q)
    M=Model(NM);g={}
    for p in f.P:g.setdefault(p.part,[]).append(p)
    hands(M,g)
    for q,ps in g.items():M.add('gloves',ps,bone,occl=[p for p in f.P if getattr(p,'hk','')!='rest'])
    return 'glv',t+1,save(M,f'player/glv_{t+1}'),{k:sum(len(x[6]) for x in v) for k,v in M.parts.items()}
def bake_glvlight(t):   # what floats around the fingers: weapon/gloves_1 to 6, one half for each hand
    gl=GLV[t][2];M=Model(dict(NM))
    for part,k in(('main',1),('off',-1)):   # the palm of the right hand looks to +x, the left one's to -x; the fingers point to z
        c=V(k*2.5,.1,1.0);g=[E(c,(.78,)*3,m(gl)),E(c,(.42,)*3,m('g_white'))]
        g+=[C(c+V(k*.2*np.sin(a),np.cos(a)*1.45,np.sin(a)*1.45),c+V(k*.2*np.sin(a+.55),np.cos(a+.55)*1.45,np.sin(a+.55)*1.45),.13,.13,m(gl)) for a in np.arange(0,2*np.pi-.6,.79)]
        g+=[plate(V(k*x,y,z),frame((0,1,0),(0,0,1)),star_poly(4,r,.30*r),.16,'g_white' if i%2 else gl) for i,(x,y,z,r) in enumerate(((-.9,2.7,2.6,.85),(1.3,-2.3,3.4,.7),(.4,3.3,5.3,.6),(-1.2,-1.9,5.2,.55)))]
        for p in flat_(g):p.nocast=True;p.part=part
        M.add(part,flat_(g),rigid(0))
    v=np.concatenate([x[0] for x in M.parts['main']]);M.bones={'names':['w'],'pos':[[0,0,0]]};return 'light',t+1,M.save(f'weapon/gloves_{t+1}',PAL,{'lo':v.min(0).round(2).tolist(),'hi':v.max(0).round(2).tolist()})
def bake_heads(_):
    t0=time.time();import custom as cu
    M=Model({**NM,**{i:n for n,i in kit.ID.items() if i not in NM}});N0=dict(M.names)
    for n in('brow','xhair','iris','fade','buzzm'):M.names[kit.ID[n]]=n
    def mk(part,fn):
        f=G(0,crouch=.15,lean=0,step=1.0,stance=3.7);f.P=[];f.cur=part;fn(f)
        for p in f.P:p.part=part
        return f.P
    for k in('neither','man','woman'):   # face, face_man, face_woman, and each with stubble
        n='face' if k=='neither' else 'face_'+k;g=mk(n,lambda f:(cu.face_of(f,k),base.ears(f)));M.add(n,g,bone);M.add(n+'_stub',mk(n+'_stub',lambda f:(cu.face_of(f,k,True),base.ears(f))),bone)
        if k=='neither':face=g
    M.add('neck',mk('neck',lambda f:f.a(C(f.top+V(0,-1,0),f.H,lb*.95,lb*.9,m('skin')))),bone)
    import hairs
    for n in hairs.STYLE:
        _,L,_=hairs.one_style(n)
        if L:M.parts['hair_'+n]=L
    for n,fn in cu.BEARD.items():
        if not callable(fn):continue
        for k in('neither','man','woman'):   # a beard follows the jaw it grows on
            t_=hd.taper;hd.taper=lambda y,j=cu.JAW[k]:1-j*np.clip((-y/ry-.3)/.7,0,1)**1.5;q='beard_'+n+('' if k=='neither' else '_'+k)
            try:g=mk(q,lambda f:fn(f));M.add(q,g,bone,occl=g+face)
            finally:hd.taper=t_
    r=save(M,'player/heads');return 'heads',r,round(time.time()-t0,1),{k:sum(len(x[6]) for x in v) for k,v in M.parts.items()}
def bake_cape(t):
    t0=time.time();f=bfig();f.P=[];f.cur='cape';top=f.top+V(0,-1.0,-4.6);d=nrm(V(0,25*.96,5.0));R=frame(d,V(0,0,-1));fc=lambda k:f.top+V(k*2.9,-1.9,4.6)
    if t<6:   # only the collar and the clasp: the cloth itself is the board picture (capetex.py, shaders/cape.gdshader)
        s_=capes.shapes(t);_,bd=capes.sheet(R,top,s_['wt'],s_['wb'],s_['mat'],s_['hem'],s_.get('amp',.9),s_['curl'],wave=s_.get('wave',0))
        at=lambda x,y,out=0:top+R@V(x,y,float(bd(np.array(float(x)),np.array(float(y))))+out)
        f.a([p for p in capes.flat_(capes.extras(t,at,R,top,fc)) if p.c[2]>=1 or p.c[1]>top[1]-4])
    else:   # the plain cape everyone starts with
        L=25.;box={}
        def mat(q,d):return WH(q[...,2]<box['b'](q[...,0],q[...,1]),m('clothD'),WH(d>-1.0,m('gold'),WH(d>-1.6,m('clothD'),m('cloth'))))
        pl_,b=capes.sheet(R,top,6.0,10.6,mat,[(u,.3*np.sin(u*7)) for u in np.linspace(1,-1,15)],1.0,2.6);box['b']=b;f.a([pl_,E(fc(-1),(1.25,1.25,.9),m('gold')),E(fc(1),(1.25,1.25,.9),m('gold')),C(fc(-1),fc(1)+V(-2.9,-.9,.4),.34,.34,m('gold')),C(fc(1)+V(-2.9,-.9,.4),fc(1),.34,.34,m('gold'))])
    M=Model(NM);a=[p for p in f.P if p.c[2]<1];b=[p for p in f.P if p.c[2]>=1]
    for p in b:p.part='chestx'
    M.add('collar' if t<6 else 'cape',a,bone,cull=False);M.add('clasp',b,lambda p,v:one('chest',v))
    r=save(M,f'player/cape_{t+1}');return 'cape',t+1,r,round(time.time()-t0,1)
def weapon_list():
    L_=[]
    for cls,ks in hero.KIND.items():
        for k in ks:
            for t in range(6):L_.append((k,t))
    return L_+[('scythe',5),('crossbow',5),('staff',5),('scythe',6),('crossbow',6),('staff',6)]
def bake_weapon(a):
    kind,t=a;t0=time.time();nm=dict(NM);box={}
    if kind=='gloves':return bake_glvlight(t)
    class H_:   # stands in for the figure: hand at the origin, weapon along y, facing z
        cur='weapon'
        def __init__(s):s.P=[];s.arm={-1:(None,None,V(0,0,0),V(0,-1,0)),1:(None,None,V(1000,0,0),V(0,-1,0))}
        def cam(s,v):return V(*v)
        def a(s,*p):s.P+=flat_(p)
    if kind in('hatchet','pickaxe'):
        import tools_
        main=getattr(tools_,kind)(['copper','dam','tung','vsteel','aeth','starm'][t],['wood','mahog','ebony','ghostw','glowb','starb'][t]);off=[]
    elif kind=='ak':import tools_;main=tools_.ak(t);off=[]
    elif t<5 or kind not in('scythe','crossbow','staff'):
        f=H_();pl0=hero.place;hero.place=lambda ps,o,d,n,s:pl0(ps,V(1000,0,0)*(o[0]>500)+box_off(o,d,n),(0,1,0),(0,0,1),s)
        # the offset is measured in the weapon's own frame
        def box_off(o,d,n):
            R=frame(nrm(d),n);h=V(1000,0,0) if o[0]>500 else V(0,0,0);return R.T@(np.asarray(o,float)-h)
        hero.held(f,kind,t);hero.place=pl0;ps=f.P
        nm[ID['hp']]=['copper','dam','tung','vsteel','aeth','starm'][t] if kind=='sword' else ['wood','mahog','ebony','ghostw','glowb','starb'][t]
        main=[p for p in ps if p.c[0]<500];off=kit.xf([p for p in ps if p.c[0]>=500],(0,0,0),None,(-1000,0,0))
    else:
        ps=({'scythe':wp.scythe,'crossbow':wp.crossbow,'staff':wp.staff} if t==5 else {'scythe':wp3.scythe3,'crossbow':wp3.crossbow3,'staff':wp3.staff3})[kind]();s={'scythe':.92,'crossbow':.80,'staff':.88}[kind];y0={'scythe':1.5,'crossbow':-8.,'staff':0.}[kind]
        main=wp.place(flat_(ps),V(0,-y0*s,0),(0,1,0),(0,0,1),s);off=[]
    M=Model(nm)
    for part,g in(('main',main),('off',off)):
        if not g:continue
        for p in g:p.part=part
        M.add(part,g,rigid(0))
    if kind in('bow','blowgun','slingshot','staff','scythe','hatchet','pickaxe'):   # the handle is slim where the hand closes around it
        for x in M.parts['main']:
            v=x[0];d=np.hypot(v[:,0],v[:,2]);w=1-sm(np.abs(v[:,1]),1.7,3.0);thin=np.minimum(d,np.where(d<4.2,1.0+.02*d,d));f_=(d+(thin-d)*w)/np.maximum(d,1e-6);v[:,0]*=f_;v[:,2]*=f_
    v=np.concatenate([x[0] for x in M.parts['main']]);M.bones={'names':['w'],'pos':[[0,0,0]]};r=M.save(f'weapon/{kind}_{t+1}',PAL,{'lo':v.min(0).round(2).tolist(),'hi':v.max(0).round(2).tolist()});return kind,t+1,r,v.min(0).round(1).tolist(),v.max(0).round(1).tolist(),round(time.time()-t0,1)
def job(j):
    try:return j[0](j[1])
    except Exception:
        import traceback;return 'ERROR',j[0].__name__,j[1],traceback.format_exc()[-900:]
if __name__=='__main__':
    J_=[]
    if 'sets' in what:J_+=[(bake_set,(c,t)) for c in('melee','ranged','magic') for t in range(6)]
    J_+=[(bake_set,(w.split(':')[1],int(w.split(':')[2])-1)) for w in what if w.startswith('set:')]   # one set, such as set:ranged:6
    if 'mage' in what:J_+=[(bake_set,('magic',t)) for t in range(6)]
    if 'two' in what:J_+=[(bake_set,(c,t)) for c in('melee','ranged') for t in range(6)]
    if 'one' in what:J_+=[(bake_set,('melee',0)),(bake_outfit,'melee')]
    if 'outfit' in what:J_+=[(bake_outfit,c) for c in('melee','ranged','magic')]
    if 'heads' in what:J_+=[(bake_heads,0),(bake_base,0)]
    if 'glv' in what:J_+=[(b_,t) for t in range(6) for b_ in(bake_glv,bake_glvlight)]
    if 'base' in what:J_+=[(bake_base,0)]
    if 'capes' in what:J_+=[(bake_cape,t) for t in range(7)]
    if 'tools' in what:J_+=[(bake_weapon,(k,t)) for k in('hatchet','pickaxe') for t in range(6)]
    if 'boss' in what:J_+=[(bake_weapon,(k,6)) for k in('scythe','crossbow','staff')]
    J_+=[(bake_weapon,(w.split(':')[1],t)) for w in what if w.startswith('weapon:') for t in ([int(w.split(':')[2])-1] if w.count(':')>1 else range(6))]   # one weapon, such as weapon:staff:6
    if 'weapons' in what:J_+=[(bake_weapon,w) for w in weapon_list()]
    with Pool(2) as p:
        for r in p.imap_unordered(job,J_,chunksize=1):print(*r,flush=True)
