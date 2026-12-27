# builds every map: where you can walk, paths, water, shade, trees, objects, enemies and named places. Meters, x right, z toward the viewer.
import sys,json,math,os
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as ND
from skimage import measure
OUT='/home/user/game/data/maps/';FL='/home/user/game/art/flora/'
G=np.random.RandomState
MS={};R4=4   # mask points per meter
E_={1:(['briar-boar','thorn-slinger','candle-wisp'],['goldhorn-ram','mossback-toad']),2:(['ridge-bear','crag-spitter','fog-caller'],['bloodmane-wolf','quillback']),3:(['tungsten-golem','cave-wyvern','silkweaver'],['boulderback','twinfang-serpent']),4:(['voidsteel-knight','shadow-stalker','ghostwood-witch'],['blinkshade','soul-leech']),5:(['aether-sentinel','sunscale-drake','ember-oracle'],['glowbark-titan','dawn-phoenix']),6:(['starmetal-colossus','comet-archer','nebula-seer'],['supernova-hawk','starscale-wyrm'])}
DEC={1:['log','snag','boulder1','boulder1','shroomr'],2:['boulder2','boulder2','snag','post'],3:['crystals','shrooms','shrooms','boulder3','cocoon','crystals'],4:['grave0','grave2','grave5','candles','crystalv','snag'],5:['flowerpot','flowerpot','boulder5','fencew'],6:['crystalp','crystalp','boulder6','boulder6','boulder6','stonehs']}
def curb(F,X,Z,L=1.1,five=5):
    """Where along the edge of the paving each point lies, as the cosine and sine of a turn over five edge stones, so that the stones follow every bend."""
    from skimage.measure import find_contours
    from scipy.spatial import cKDTree
    x0,z0,dx,dz=X[0,0],Z[0,0],X[0,1]-X[0,0],Z[1,0]-Z[0,0];P=[];A=[]
    for c in find_contours(F,-.15):
        q=np.stack([x0+c[:,1]*dx,z0+c[:,0]*dz],1);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
        if d[-1]<.8:continue
        t=np.arange(0,d[-1],.04);q=np.stack([np.interp(t,d,q[:,0]),np.interp(t,d,q[:,1])],1)
        shut=np.hypot(*(c[0]-c[-1]))<.01;turns=max(1,round(d[-1]/(L*five))) if shut else d[-1]/(L*five)   # a closed edge ends where it began
        P.append(q);A.append(t/d[-1]*turns*2*np.pi)
    if not P:return np.zeros(F.shape),np.full(F.shape,255.)
    _,k=cKDTree(np.concatenate(P)).query(np.stack([X.ravel(),Z.ravel()],1));a=np.concatenate(A)[k].reshape(F.shape)
    return 127.5+127*np.cos(a),127.5+127*np.sin(a)

def vn(seed,x,y):
    g=G(seed).rand(64,64);ix,iy=np.floor(x).astype(int),np.floor(y).astype(int);tx,ty=x-ix,y-iy;tx,ty=tx*tx*(3-2*tx),ty*ty*(3-2*ty);q=lambda a,b:g[a%64,b%64];return (q(iy,ix)*(1-tx)+q(iy,ix+1)*tx)*(1-ty)+(q(iy+1,ix)*(1-tx)+q(iy+1,ix+1)*tx)*ty
def seg(X,Z,a,b):
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=max(d@d,1e-9);t=np.clip(((X-a[0])*d[0]+(Z-a[1])*d[1])/L,0,1);return np.hypot(X-a[0]-t*d[0],Z-a[1]-t*d[1])
def curve(a,b,seed,amp=.16,n=9):   # a winding way from a to b
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.hypot(*d);p=np.array([-d[1],d[0]])/max(L,1e-6);g=G(seed);k1,k2=g.uniform(-1,1)*amp*L,g.uniform(-1,1)*amp*L*.6
    return [tuple(a+d*t+p*(k1*math.sin(math.pi*t)+k2*math.sin(2*math.pi*t))) for t in np.linspace(0,1,n)]
def soft(pts,seed,amp=1.1,sig=4.2,step=1.):   # one smooth line through the points: no corners, and only long gentle bends
    P=np.array([p[:2] for p in pts],float);d=np.hypot(*np.diff(P,axis=0).T);sl=np.r_[0,np.cumsum(d)];n=max(int(sl[-1]/step),2);t=np.linspace(0,sl[-1],n+1);Q=np.stack([np.interp(t,sl,P[:,i]) for i in(0,1)],1)
    k=int(sig*3/step);w=np.exp(-.5*(np.arange(-k,k+1)*step/sig)**2);w/=w.sum()
    E=np.vstack([2*Q[0]-Q[k:0:-1] if n>=k else np.repeat(Q[:1],k,0),Q,2*Q[-1]-Q[-2:-k-2:-1] if n>=k else np.repeat(Q[-1:],k,0)]);A=np.stack([np.convolve(E[:,i],w,'valid') for i in(0,1)],1)
    if amp>0:
        g=G(seed);T=np.gradient(A,axis=0);T/=np.maximum(np.hypot(*T.T),1e-6)[:,None];f=np.sin(t/sl[-1]*math.pi)**.6*amp*(np.sin(t/11.+g.uniform(0,6))+.5*np.sin(t/6.3+g.uniform(0,6)));A=A+np.stack([-T[:,1],T[:,0]],1)*f[:,None]
    return [tuple(q) for q in A]
def nearest(net,b,joints,holes,others=()):   # the best place on the roads to turn off to b
    best=None
    for L in net:
        for i,p in enumerate(L):
            d=np.hypot(p[0]-b[0],p[1]-b[1]);c=d
            j=min([np.hypot(p[0]-q[0],p[1]-q[1]) for q in joints]+[99]);c+=max(0,14-j)*.8
            if i<4 or i>len(L)-5:c+=5
            for cx,cz,r in holes:
                if seg(np.array(cx),np.array(cz),p[:2],b[:2])<r+2:c+=60
            if best is not None and c>=best[0]:continue
            for u in(.35,.55,.75,.95):   # never side by side with another road
                x,z=p[0]+(b[0]-p[0])*u,p[1]+(b[1]-p[1])*u
                if d*u<6:continue
                m_=min(np.hypot(x-q[0],z-q[1]) for K in net for q in K[::2])
                if m_<7:c+=(7-m_)*3
            i0,i1=max(i-3,0),min(i+3,len(L)-1);t=np.array(L[i1])-np.array(L[i0]);v=np.array(b[:2])-np.array(p);cs=abs(t@v)/max(np.hypot(*t)*np.hypot(*v),1e-6);c+=max(0,cs-.55)*22   # turn off at a clear angle
            if best is None or c<best[0]:best=(c,p)
    return best[1]
class Map:
    def __init__(s,id,area,name,w,h,kind='wild',border=None,seed=None,mus=None):
        s.id=id;s.area=area;s.name=name;s.w=w;s.h=h;s.kind=kind;s.border=border or {1:'trees',2:'drop',3:'wall',4:'trees',5:'trees',6:'drop'}[area];s.seed=seed if seed is not None else abs(hash_(id))%9999;s.g=G(s.seed);s.nodes={};s.ways=[];s.paths=[];s.water=[];s.bridges=[];s.exits=[];s.props=[];s.trees=[];s.gather=[];s.groups=[];s.spots={};s.lights=[];s.npcs=[];s.boxes=[];s.rects=[];s.fill=[];s.holes=[];s.noise=1.6 if kind!='inside' else 0;s.dens=1.;s.deco=True;s.pw=1.7;s.objs=[];s.alt=[];s.pads=[];s.homes=[];s.trails=[];s.links=[];s.linkw=3.;s.islands=False;s.signs=[];s.wob=1.1;s.walls=[];s.leafs=[];s.floors=[];s.streets=[];s.discs=[];s.square=None;s.rings=0   # leafs: doors that swing: id, prop, x, z, yaw, scale, the quest after which they stay open, how far. walls: x0, x1, z0, z1, ground that is taken away, so that nobody walks around a boss door
        MS[id]=s
    def node(s,t):
        for q in t.split(';'):
            n,x,z,r=q.split();s.nodes[n]=(float(x),float(z),float(r));s.spots[n]=[float(x),float(z)]
        return s
    def way(s,t,w=3.,path=True,amp=.16):
        if path and s.net():
            s.links+=t.split();s.linkw=w;return s
        for q in t.split():
            a,b=q.split('-');s.ways.append((curve(s.pt(a),s.pt(b),s.seed+len(s.ways)*7,amp),w));
            if path:s.paths.append(s.ways[-1][0])
        return s
    def net(s):return s.kind=='wild' and s.id not in('thorn_garden','broken_pit') or s.kind=='dungeon' and s.area in(1,2,3,6)
    def pt(s,n):
        if n in s.nodes:return s.nodes[n][:2]
        for e in s.exits:
            if e['to']==n or e.get('id')==n:return (e['x'],e['z'])
        raise KeyError(n)
    def exit(s,t):   # "map side offset"
        for q in t.split(';'):
            to,side,o=q.split();o=float(o);W,H=s.w/2,s.h/2;x,z,dx,dz={'n':(o,-H,0,-1),'s':(o,H,0,1),'w':(-W,o,-1,0),'e':(W,o,1,0)}[side];s.exits.append({'to':to,'x':x,'z':z,'dx':dx,'dz':dz})
        return s
    def prop(s,n,x,z,yaw=0,sc=1.,**k):s.props.append([n,round(float(x),2),round(float(z),2),yaw,sc]);return s
    def lit(s,x,z,r=4.,c='ffd890'):s.lights.append([round(float(x),2),round(float(z),2),r,c]);return s
    def home(s,n,x,z,r=5.4):   # a house beside the road, with ground of its own and a short path from the door to the road. The front looks south
        s.prop(n,x,z);s.pads.append((x,z+.6,r));s.homes.append((x+(.84 if n.startswith('shop') else -.98),z+2.2,x,z));s.notree=getattr(s,'notree',[])+[(x,z+2.4,3.6,5.4)];s.clear=getattr(s,'clear',[])+[(x+q,z+4.6,3.2) for q in(-1.5,1.5)];return s
    def lamp(s,x,z,yaw=0):
        s.prop('lamp%d'%s.area,x,z,yaw);s.lit(x+.42,z+.2,4.2,{1:'ffd070',2:'ffd890',3:'70d8ff',4:'b880ff',5:'ffe08a',6:'fff0b0'}[s.area]);s.lamps=getattr(s,'lamps',[])+[(s.props[-1],s.lights[-1])];return s
TW={1:.8,2:1.0,3:1.75,4:.8,5:.8,6:1.2}   # half as wide as the plants of an area are
def hash_(t):
    v=7
    for c in t:v=(v*131+ord(c))%1000003
    return v
def roads(m):   # one road through the place, everything else turns off it at a clear angle and is narrower
    isx={e['to']:e for e in m.exits}
    def pts(n):   # an exit is entered straight
        if n in isx and n not in m.nodes:e=isx[n];return [(e['x']-e['dx']*7,e['z']-e['dz']*7),(e['x']+e['dx']*2,e['z']+e['dz']*2)]
        return [m.pt(n)]
    ch=[]
    for q in m.links:
        a,b=q.replace('+','-').split('-');f='+' in q
        if ch and ch[-1][0][-1]==a and not f and not ch[-1][1]:ch[-1][0].append(b)
        else:ch.append([[a,b],f])
    net=[];on=set();joints=[];mains=[];w=m.linkw
    def line(ns):
        L=[]
        for i,n in enumerate(ns):
            q=[n] if isinstance(n,tuple) else pts(n);L+=q if i or len(q)<2 else q[::-1]
        return L
    def add(ns,main,k,branch=False):
        L=soft(line(ns),m.seed+k*13,m.wob if main else m.wob*.6,4.6 if m.kind=='wild' else 4.);net.append(L);m.ways.append((L,w if main else w*.86))
        (mains if main else m.trails).append(L if main else (L,.95))
        for n in ns:
            if not isinstance(n,tuple):on.add(n)
    if m.id in LAIRS:   # the road to the boss door belongs to the roads
        x,z=LAIRS[m.id]
        for c,f in ch:
            if c[-1]=='gate':c+=[(x,z+3.),(x,z-.4)];break
        else:ch.append([['gate',(x,z+3.),(x,z-.4)],False])
    todo=[]
    for k,(c,f) in enumerate(ch):
        if not net or f:add(c,True,k);continue
        known=[n in on for n in c];
        if all(known):continue
        i=0
        while i<len(c) and known[i]:i+=1
        j=len(c)
        while j>i and known[j-1]:j-=1
        s=c[i:j]
        if i>0 or j<len(c):
            if i>0:p=nearest(net,pts(s[0])[0] if not isinstance(s[0],tuple) else s[0],joints,m.holes);joints.append(p);add([p]+s,True,k,True);m.signs.append(p)
            else:p=nearest(net,pts(s[-1])[0] if not isinstance(s[-1],tuple) else s[-1],joints,m.holes);joints.append(p);add(s+[p],True,k,True);m.signs.append(p)
        else:p=nearest(net,pts(s[0])[0],joints,m.holes);joints.append(p);add([p]+s,True,k,True);m.signs.append(p)
    left=[n for n in m.nodes if n not in on and not getattr(m,'loose',()).__contains__(n)]+[e['to'] for e in m.exits if e['to'] not in on and not e.get('spawn')]
    al=lambda p:np.array(p)
    while left:   # the nearest first
        d,n=min((min(np.hypot(pts(n)[0][0]-q[0],pts(n)[0][1]-q[1]) for L in net for q in L[::2]),n) for n in left);left.remove(n);on.add(n)
        if n in m.nodes and d<m.nodes[n][2]+3.2:   # the road runs past it anyway: open ground is enough
            q=min((q for L in net for q in L[::2]),key=lambda q:np.hypot(pts(n)[0][0]-q[0],pts(n)[0][1]-q[1]));m.ways.append(([q,pts(n)[0]],w));continue
        b=pts(n)[0];p=nearest(net,b,joints,m.holes);joints.append(p)
        if n in m.nodes and not any(isinstance(q,str) and q==n for q in ()):
            r=m.nodes[n][2];l=np.hypot(b[0]-p[0],b[1]-p[1]);
            m.ways.append(([p,b],w*.86));e=(b[0]+(p[0]-b[0])*min(r*.3,l*.4)/l,b[1]+(p[1]-b[1])*min(r*.3,l*.4)/l);L=soft([p,e],m.seed+len(net)*7,.7,3.);net.append(L);m.trails.append((L,.85))
        else:add([p,n],True,len(net))
    m.paths+=mains;m.net_=net
LAIRS={}
def info(a):return json.load(open(FL+f'info{a}.json'))
def build(m):
    M=12;W,H=m.w+2*M,m.h+2*M;nx,nz=int(W*2)+1,int(H*2)+1;x=np.linspace(-W/2,W/2,nx);z=np.linspace(-H/2,H/2,nz);X,Z=np.meshgrid(x,z);g=m.g
    # groups that were not placed by hand
    if m.kind=='wild' and not m.islands and not any(n[0]=='g' and n[1:].isdigit() for n in m.nodes):
        tries=0;pl=[]
        while len(pl)<5 and tries<4000:
            tries+=1;p=(g.uniform(-m.w/2+11,m.w/2-11),g.uniform(-m.h/2+10,m.h/2-10));md=min([np.hypot(p[0]-q[0],p[1]-q[1])-q[2] for q in m.nodes.values()]+[np.hypot(p[0]-e['x'],p[1]-e['z'])-7 for e in m.exits]+[np.hypot(p[0]-q[0],p[1]-q[1])-8 for q in pl]+[99])
            wd=min([seg(np.array(p[0]),np.array(p[1]),a,b) for L,ww in m.water for a,b in zip(L,L[1:])]+[99])
            if md>7-tries/900 and wd>8 and all(np.hypot(p[0]-c_[0],p[1]-c_[1])>c_[2]+7 for c_ in m.holes):pl.append(p)
        for i,p in enumerate(pl):m.nodes[f'g{i+1}']=(p[0],p[1],g.uniform(6.5,8.5));m.spots[f'g{i+1}']=[p[0],p[1]]
    # link every place to its nearest neighbor until all hang together
    P=[(n,q[0],q[1]) for n,q in m.nodes.items()]+[(e['to'],e['x']-e['dx']*2,e['z']-e['dz']*2) for e in m.exits]
    if m.net() and not m.islands:roads(m)
    elif m.kind in('wild','town') and len(P)>1 and not getattr(m,'streets',None) and not m.islands:
        near=lambda c:[i for i,p in enumerate(P) if np.hypot(p[1]-c[0],p[2]-c[1])<4.]
        par=list(range(len(P)))
        def f(i):
            while par[i]!=i:i=par[i]
            return i
        for L,w in m.ways:
            q=[i for c in(L[0],L[-1]) for i in near(c)]
            for i in q[1:]:par[f(i)]=f(q[0])
        ed=sorted((np.hypot(P[i][1]-P[j][1],P[i][2]-P[j][2]),i,j) for i in range(len(P)) for j in range(i))
        extra=0
        for d,i,j in ed:
            if f(i)!=f(j) or (extra<3 and d<34 and g.rand()<.25):
                if f(i)==f(j):extra+=1
                par[f(i)]=f(j);L=curve(P[i][1:],P[j][1:],m.seed+i*31+j,.12);m.ways.append((L,g.uniform(3.4,4.4)));
                if P[i][0][0]!='s' :m.paths.append(L)
    if m.id=='thorn_garden':
        A=m.paths[0];J_=A[len(A)//2];m.paths=[A];k_=0
        for n,q in m.nodes.items():
            if min(np.hypot(q[0]-p[0],q[1]-p[1]) for p in A)>5 and q[0]<-24:
                l=np.hypot(q[0]-J_[0],q[1]-J_[1]);e_=(q[0]+(J_[0]-q[0])*min(q[2]*.4,l*.4)/l,q[1]+(J_[1]-q[1])*min(q[2]*.4,l*.4)/l);m.ways.append(([J_,q[:2]],3.4));m.trails.append((curve(J_,e_,m.seed+k_*5+1,.07),.95));k_+=1
    if m.kind=='wild' and m.id!='thorn_garden':m.ways=[(L,w*1.22) for L,w in m.ways]
    ns=(vn(m.seed,X/5,Z/5)-.5)*m.noise*2+(vn(m.seed+1,X/1.7,Z/1.7)-.5)*m.noise*.7
    D=np.full(X.shape,99.)
    sm=lambda a,b,k:(lambda h:b+(a-b)*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
    for n,(cx,cz,r) in m.nodes.items():D=sm(D,np.hypot(X-cx,Z-cz)-r,2.)
    for cx,cz,r in m.pads:D=sm(D,np.hypot(X-cx,Z-cz)-r,2.)
    DW=np.full(X.shape,99.);soft=m.kind in('wild','dungeon') and not m.rects
    for L,w in m.ways:
        D1=np.full(X.shape,99.)
        for a,b in zip(L,L[1:]):D1=np.minimum(D1,seg(X,Z,a,b)-w)
        DW=sm(DW,D1,3.) if soft else np.minimum(DW,D1)
    D=sm(D,DW,5.) if soft else np.minimum(D,DW)   # soft corners where a way meets a clearing
    for dx_,dz_,hx_,hz_ in m.homes:   # from the door to the nearest piece of road that is not behind the house
        q=[(np.hypot(px-dx_,pz-dz_)+(9 if pz<dz_-.5 and abs(px-hx_)<3.4 else 0),px,pz) for L in m.paths for a,b in zip(L,L[1:]) for u in(0,.25,.5,.75) for px,pz in[(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)]];_,px,pz=min(q);z1=dz_+.9
        L=[(dx_,dz_-.4),(dx_,z1),((dx_*2+px)/3+(.3 if px>dx_ else -.3),(z1*2+pz)/3+.25),((dx_+px*2)/3,(z1+pz*2)/3),(px,pz)];m.trails.append((L,.8))
        for a,b in zip(L[1:],L[2:]):D=np.minimum(D,seg(X,Z,a,b)-2.4)
    D=D+ns*(1 if m.kind!='town' else .8)
    for e in ([] if m.kind=='inside' else [e for e in m.exits if not e.get('flat')]):D=np.minimum(D,seg(X,Z,(e['x']-e['dx']*6,e['z']-e['dz']*6),(e['x']+e['dx']*5,e['z']+e['dz']*5))-2.4)
    for cx,cz,w,h,r_ in getattr(m,'blocks',[]):   # one wide piece of ground, so that no pits are left between the houses
        qx,qz=np.abs(X-cx)-w/2+r_,np.abs(Z-cz)-h/2+r_;D=np.minimum(D,np.hypot(np.maximum(qx,0),np.maximum(qz,0))+np.minimum(np.maximum(qx,qz),0)-r_+ns*1.1)
    for cx,cz,w,h in m.rects:D=np.minimum(D,np.maximum(np.abs(X-cx)-w/2,np.abs(Z-cz)-h/2))
    for cx,cz,r in m.holes:D=np.maximum(D,-(np.hypot(X-cx,Z-cz)-r)+ns*.5)
    if m.kind!='inside':D=np.maximum(D,np.maximum(np.abs(X)-m.w/2-3,np.abs(Z)-m.h/2-3)) if not m.exits else D
    for x0,x1,z0,z1 in m.walls:D=np.maximum(D,np.minimum(np.minimum(X-x0,x1-X),np.minimum(Z-z0,z1-Z)))
    # water keeps you out, bridges let you over
    wd=np.full(X.shape,99.)
    for L,w in m.water:
        for a,b in zip(L,L[1:]):wd=np.minimum(wd,seg(X,Z,a,b)-w)
    wn=wd+(vn(m.seed+5,X/3,Z/3)-.5)*1.2;br=np.full(X.shape,99.)
    for bx,bz,yaw,ln in m.bridges:
        c,s=abs(math.cos(math.radians(yaw))),abs(math.sin(math.radians(yaw)));hx,hz=(ln/2,1.25) if c>s else (1.25,ln/2);br=np.minimum(br,np.maximum(np.abs(X-bx)-hx,np.abs(Z-bz)-hz))
    if m.water:D=np.minimum(D,br-3.5*(wn>1.2));D=np.maximum(D,-(wn+.1));D=np.minimum(D,br)
    if soft and not m.walls and not m.water and m.border!='trees':D=np.minimum(ND.gaussian_filter(np.clip(D,-5,5),3.),DW+.8)   # an even outline without square corners
    ins=D<0
    # keep only the part that hangs together
    lab,n=ND.label(ins)
    if n>1 and not m.id.startswith('d') and not m.islands:
        c=np.bincount(lab.ravel());c[0]=0;ins=lab==c.argmax()
    sd=np.where(ins,-ND.distance_transform_edt(ins),ND.distance_transform_edt(~ins))*.5;m.D=D;S=lambda px,pz,F=sd:float(ND.map_coordinates(F,[[(pz+H/2)*2],[(px+W/2)*2]],order=1,mode='nearest')[0]);m.S=S
    lab,n=ND.label(ins);m.parts=n
    # mask picture: red path, green water or second floor, blue light (255) to shade (0), alpha how far inside
    mw,mh=int(W*R4),int(H*R4);xx=(np.arange(mw)+.5)/R4-W/2;zz=(np.arange(mh)+.5)/R4-H/2;XX,ZZ=np.meshgrid(xx,zz);up=lambda F:ND.map_coordinates(F,[(ZZ+H/2)*2,(XX+W/2)*2],order=1,mode='nearest');pd=np.full(XX.shape,99.)
    for L in m.paths:
        for a,b in zip(L,L[1:]):
            lo=min(a[0],b[0])-6,min(a[1],b[1])-6;hi=max(a[0],b[0])+6,max(a[1],b[1])+6;i0,i1=np.searchsorted(xx,(lo[0],hi[0]));j0,j1=np.searchsorted(zz,(lo[1],hi[1]))
            if i1>i0 and j1>j0:pd[j0:j1,i0:i1]=np.minimum(pd[j0:j1,i0:i1],seg(XX[j0:j1,i0:i1],ZZ[j0:j1,i0:i1],a,b))
    for L,w in m.trails:
        for a,b in zip(L,L[1:]):pd=np.minimum(pd,seg(XX,ZZ,a,b)-w+m.pw)
    for cx,cz,r in m.fill:pd=np.minimum(pd,np.hypot(XX-cx,ZZ-cz)-r+m.pw)
    if m.streets or m.floors or m.square:   # streets and a square in stone, and stone floors: middle, width, depth
        F=np.full(XX.shape,99.);k_=1.3;sq=np.full(XX.shape,99.);smn=lambda a,b:(lambda h:b+(a-b)*h-k_*h*(1-h))(np.clip(.5+.5*(b-a)/k_,0,1))
        for cx,cz,w_,h_ in m.floors:F=smn(F,np.maximum(np.abs(XX-cx)-w_/2,np.abs(ZZ-cz)-h_/2)) if 0 else np.minimum(F,np.maximum(np.abs(XX-cx)-w_/2,np.abs(ZZ-cz)-h_/2))
        for L,hw in m.streets:
            f_=np.full(XX.shape,99.)
            for a,b in zip(L,L[1:]):f_=np.minimum(f_,seg(XX,ZZ,a,b)-hw)
            F=smn(F,f_)
        for cx,cz,r_ in m.discs:F=smn(F,np.hypot(XX-cx,ZZ-cz)-r_)
        cx,cz,*q_=m.square or (900,900,1.)
        if len(q_)==1:sq=np.hypot(XX-cx,ZZ-cz)-q_[0]
        else:
            qx,qz=np.abs(XX-cx)-q_[0]+1.6,np.abs(ZZ-cz)-q_[1]+1.6;sq=np.hypot(np.maximum(qx,0),np.maximum(qz,0))+np.minimum(np.maximum(qx,qz),0)-1.6
        F=smn(F,sq) if m.square else F;F=np.maximum(F,-(up(np.minimum(wn,99))-.5)) if m.water else F;pd=np.minimum(pd,F+m.pw)
        Image.fromarray(np.stack([np.clip(128-48*F,0,255),np.clip(128-48*sq,0,255),*curb(F,XX,ZZ)],-1).astype(np.uint8)).save(OUT+m.id+'_pave.png')
    path=np.clip(.5-(pd-m.pw)/3.,0,1);wat=np.clip(.5-up(np.minimum(wn,99))/3.,0,1) if m.water else np.zeros(XX.shape)
    for cx,cz,r in m.alt:wat=np.maximum(wat,np.clip(.5-(np.hypot(XX-cx,ZZ-cz)-r)/3.,0,1))
    SD=up(sd);shade=np.ones(XX.shape)
    def dark(cx,cz,rx,rz,k):
        i0,i1=np.searchsorted(xx,(cx-rx,cx+rx));j0,j1=np.searchsorted(zz,(cz-rz,cz+rz))
        if i1>i0 and j1>j0:q=np.hypot((XX[j0:j1,i0:i1]-cx)/rx,(ZZ[j0:j1,i0:i1]-cz)/rz);shade[j0:j1,i0:i1]*=1-k*np.clip((1-q)*2.2,0,1)
    # lamps stand at the side of the road and lean in over it
    def road(px,pz):   # distance to the middle of the nearest road (or to the edge of a square) and the way there
        b=(99.,0.,0.)
        for L,lw in [(L,m.pw) for L in m.paths]+m.trails:
            for a_,b_ in zip(L,L[1:]):
                a_,b_=np.array(a_[:2],float),np.array(b_[:2],float);ab=b_-a_;t=np.clip(((px-a_[0])*ab[0]+(pz-a_[1])*ab[1])/max(ab@ab,1e-9),0,1);q=a_+ab*t;d=np.hypot(px-q[0],pz-q[1])-lw+m.pw
                if d<b[0]:b=(d,q[0]-px,q[1]-pz)
        for cx,cz,r_ in m.fill:
            d=np.hypot(px-cx,pz-cz)
            if d-r_+m.pw<b[0]:b=(d-r_+m.pw,cx-px,cz-pz)
        l_=max(np.hypot(b[1],b[2]),1e-6);return b[0],b[1]/l_,b[2]/l_
    def lean(l_):
        P_,G_=l_;x_,z_=P_[1],P_[2];d,ux,uz=road(x_,z_)
        if d>8:return
        for _ in range(12):
            d,ux,uz=road(x_,z_)
            if d>=m.pw+.75:break
            x_-=ux*(m.pw+.8-d);z_-=uz*(m.pw+.8-d)
        if abs(uz)>.8:ux,uz=(.55 if ux>=0 else -.55),.835*np.sign(uz)   # a road that runs across: turned a little, so that the lantern shows beside its post
        P_[1],P_[2]=round(float(x_),2),round(float(z_),2);P_[3]=int(round(math.degrees(math.atan2(-uz,ux))));G_[0],G_[1]=round(float(x_+ux*.42),2),round(float(z_+uz*.42+.2),2)
    if m.kind in('wild','town'):
        for l_ in ([] if getattr(m,'streets',None) else getattr(m,'lamps',[])):lean(l_)
    # nothing large stands on a road: what was put there steps aside, and its light goes with it
    if m.kind in('wild','dungeon'):
        PJ_=PROPJ()
        for q in m.props:
            if any(abs(q[1]-b[0])<b[2] and abs(q[2]-b[1])<b[3] for b in getattr(m,'fixed',())):continue   # built rooms stay as they are
            if q[0].startswith(('gate','bridge','arch','seal','web','fountain','bars','hedge','house','shop','keepw','tower','greatloom','throne','stairs','lamp','castle','libfront','cellr','namewall')):continue
            c=PJ_.get(q[0],{}).get('col',0);c=max(c) if isinstance(c,(list,tuple)) else c;e_=max(c*.04*q[4],.3);x0,z0=q[1],q[2];ok_=True
            for _ in range(30):
                d,ux,uz=road(q[1],q[2]);w_=m.pw+e_+.55-d
                if w_<=.02:break
                x1,z1=q[1]-ux*min(w_,.5),q[2]-uz*min(w_,.5)
                if d<.05:x1+=.4
                if S(x1,z1)>-.55 and S(x1,z1)>S(q[1],q[2]):   # the wall is there: along it instead
                    x1,z1=q[1]+uz*.5,q[2]-ux*.5
                    if S(x1,z1)>-.5:break
                q[1],q[2]=round(float(x1),2),round(float(z1),2)
            if abs(q[1]-x0)+abs(q[2]-z0)>.05:
                for l_ in m.lights:
                    if abs(l_[0]-x0)<.6 and abs(l_[1]-z0)<.6:l_[0],l_[1]=round(l_[0]+q[1]-x0,2),round(l_[1]+q[2]-z0,2)
    big=[]
    # objects take room
    solid=[]
    def free(px,pz,r):
        if S(px,pz)>-r:return False
        for q in solid:
            if abs(px-q[0])<q[2]+r and abs(pz-q[1])<q[3]+r:return False
        return True
    PJ=PROPJ()
    for n,px,pz,yaw,sc in m.props:
        c=PJ.get(n,{}).get('col',0);
        if isinstance(c,(int,float)):c=[c,c]
        a=math.radians(yaw);ex=(abs(math.cos(a))*c[0]+abs(math.sin(a))*c[1])*.04*sc;ez=(abs(math.sin(a))*c[0]+abs(math.cos(a))*c[1])*.04*sc
        if ex>1.6 and not n.startswith('hedge'):big.append((px,pz,ex,ez))
        if ex>0:solid.append((px,pz,ex,ez));dark(px+ex*.5,pz-ez*.2,ex*1.5+.5,ez*1.3+.4,.45)
    for k_ in('chest','secret'):
        if k_ in m.spots:q=m.spots[k_];solid.append((q[0],q[1],1.,.8))
    keep=[(q[0],q[1],2.2) for q in m.spots.values()]+[(n_[1],n_[2],1.4) for n_ in m.npcs]+getattr(m,'clear',[])
    ok=lambda px,pz,r:free(px,pz,r) and all(np.hypot(px-q[0],pz-q[1])>q[2]+r*.4 for q in keep) and float(ND.map_coordinates(pd,[[(pz+H/2)*R4],[(px+W/2)*R4]],order=1,mode='nearest')[0])>m.pw+r+(.35 if m.kind!='town' else -r*.5)
    if m.kind in('wild','town'):
        for i,L in enumerate(m.paths if m.kind=='wild' and m.area!=2 else []):   # lamps along the way, now on one side, now on the other
            A_=np.array([q[:2] for q in L],float);sl=np.r_[0,np.cumsum(np.hypot(*np.diff(A_,axis=0).T))]
            for k_,at_ in enumerate(np.arange(9.,sl[-1]-6,20.)):
                px,pz=np.interp(at_,sl,A_[:,0]),np.interp(at_,sl,A_[:,1]);j_=min(np.searchsorted(sl,at_),len(A_)-1);t_=A_[j_]-A_[j_-1];t_=t_/max(np.hypot(*t_),1e-6);sd_=1 if (i+k_)%2 else -1
                for s_ in ((sd_,-sd_) if abs(t_[0])<.8 else (np.sign(-t_[0]) or 1.,)):   # beside a road that runs across, the lamp stands behind it
                    qx,qz=px-t_[1]*s_*(m.pw+.85),pz+t_[0]*s_*(m.pw+.85)
                    if road(qx,qz)[0]>m.pw+.5 and free(qx,qz,.3) and all(np.hypot(qx-q[0],qz-q[1])>1.5 for q in keep) and all(np.hypot(qx-l_[0][1],qz-l_[0][2])>9 for l_ in getattr(m,'lamps',[])):
                        m.lamp(qx,qz);lean(m.lamps[-1]);solid.append((qx,qz,.3,.3));break
    if m.kind=='wild' or m.kind=='town':
        k=[('tree',4),('rock',4)] if m.kind=='wild' else [('tree',2),('rock',1)] if not m.gather else []
        for kd,px,pz in m.gather:solid.append((px,pz,.55 if kd=='tree' else 1.0,.4 if kd=='tree' else .6));dark(px+.9,pz-.2,2.4 if kd=='tree' else 1.5,1.3,.42)
        for _k,px,pz,_f in m.trees:solid.append((px,pz,.45,.35));dark(px+1.0,pz-.2,2.6,1.5,.34)
        for kd,cnt in k:
            t=0
            while cnt and t<4000:
                t+=1;px,pz=g.uniform(-m.w/2,m.w/2),g.uniform(-m.h/2,m.h/2);sdv=S(px,pz)
                if -4.2<sdv<-1.5 and ok(px,pz,1.1) and not any(abs(px-b[0])<b[2]+.5 and abs(pz-b[1])<b[3]+.5 for b in getattr(m,'fixed',())) and all(np.hypot(px-q[1],pz-q[2])>13-t/500 for q in m.gather if q[0]==kd) and all(np.hypot(px-e['x'],pz-e['z'])>6 for e in m.exits):
                    m.gather.append([kd,round(px,2),round(pz,2)]);solid.append((px,pz,.55 if kd=='tree' else 1.0,.4 if kd=='tree' else .6));cnt-=1;dark(px+.9,pz-.2,2.4 if kd=='tree' else 1.5,1.3,.42)
        # a small secret: a chest off the way
        if m.kind=='wild':
            best=None
            for _ in range(3000):
                px,pz=g.uniform(-m.w/2,m.w/2),g.uniform(-m.h/2,m.h/2)
                if -2.6<S(px,pz)<-1.3 and ok(px,pz,.8):
                    v=min([np.hypot(px-c[0],pz-c[1]) for L in m.paths for c in L]+[60])
                    if best is None or v>best[0]:best=(v,px,pz)
            if best:m.spots['secret']=[round(best[1],2),round(best[2],2)];solid.append((best[1],best[2],1,.8))
        cnt=0
        if m.deco:
            for _ in range(1500):
                if cnt>=(26 if m.kind=='wild' else 9):break
                px,pz=g.uniform(-m.w/2,m.w/2),g.uniform(-m.h/2,m.h/2)
                if -3.4<S(px,pz)<-1.2 and ok(px,pz,1.0) and not any(abs(px-b[0])<b[2]+.5 and abs(pz-b[1])<b[3]+.5 for b in getattr(m,'fixed',())):
                    n=DEC[m.area][g.randint(len(DEC[m.area]))]
                    if n=='shroomr':n='boulder1'
                    if n not in('cocoon','candles','crystals','shrooms'):   # what is wide moves off the road
                        for _t in range(4):
                            rd,ux,uz=road(px,pz);w_=m.pw+(1.45 if n=='log' else 1.05)-rd
                            if w_<=0 or not free(px-ux*w_,pz-uz*w_,.7):break
                            px,pz=px-ux*w_,pz-uz*w_
                        if road(px,pz)[0]<m.pw+.85 or m.border=='drop' and n[:7]=='boulder' and S(px,pz)>-1.5:continue
                    m.props.append([n,round(px,2),round(pz,2),int(g.uniform(-30,30)) if n not in('cocoon',) else 0,round(g.uniform(.85,1.15),2)]);solid.append((px,pz,.9,.7));cnt+=1;dark(px+.4,pz-.1,1.5,.9,.4)
                    if n in('crystals','shrooms'):m.lit(px,pz,2.6,'60c8ff')
                    if n=='candles':m.lit(px,pz,2.4,'b070ff')
                    if n=='crystalp':m.lit(px,pz,2.4,'e080ff')
    # trees outside the walkable part (or along its edges on rock and in caves), kept apart by a grid
    inf=info(m.area) if m.kind!='inside' else {}
    if m.kind in('wild','town') or m.dens>0 and m.kind=='open':
        if getattr(m,'sand',0):m.dens=.01
        st={'trees':2.5,'drop':4.6,'wall':4.6}[m.border]/max(m.dens,.01);
        for pz in np.arange(-H/2+1,H/2,st*.72):
            for px in np.arange(-W/2+1,W/2,st):
                a,b=px+g.uniform(-.45,.45)*st,pz+g.uniform(-.3,.3)*st;v=S(a,b)
                inn=(m.border=='trees' and .9<v<13) or (m.border!='trees' and -2.6<v<-1.0 and ok(a,b,.9) and g.rand()<.5)
                if inn and (any(abs(a-q[1])<2.3 and 0<b-q[2]<6.8 for q in m.gather) or any(abs(a-q[0])<q[2]+1.6 and -1.<b-q[1]<q[3]+5.4 for q in big)):continue   # nothing tall in front of what you should see
                if inn and m.border!='trees' and (v>-1.5 or any(abs(a-q[0])<q[2]+TW[m.area] and abs(b-q[1])<q[3]+TW[m.area]*.75 for q in solid)):continue   # the whole plant needs room, not only its foot
                if inn and not any(abs(a-q[0])<q[2] and abs(b-q[1])<q[3] for q in getattr(m,'notree',[])) and all(abs(a-q[0])>q[2]+.5 or abs(b-q[1])>q[3]+.8 for q in solid) and not (m.water and float(ND.map_coordinates(wn,[[(b+H/2)*2],[(a+W/2)*2]],order=1,mode='nearest')[0])<.8):
                    if any(abs(a-e['x'])<3.4 and abs(b-e['z'])<4.4 or abs((a-e['x'])*e['dz']+(b-e['z'])*e['dx'])<2.9 and abs((a-e['x'])*e['dx']+(b-e['z'])*e['dz'])<7 for e in m.exits):continue
                    m.trees.append([int(g.randint(3)),round(a,2),round(b,2),int(g.randint(2))]);dark(a+1.0,b-.2,2.6,1.5,.34)
                    if m.border!='trees':solid.append((a,b,.45,.35))
        # the edge of the woods has to look like an edge: where no tree could stand, thick bushes close the gap
        if m.border=='trees':
            gb=G(m.seed+77);T_=[(q[1],q[2],1.9 if q[0]<10 else 1.0) for q in m.trees];lk=[(e['x'],e['z'],e['dx'],e['dz']) for e in m.exits]
            for pz in np.arange(-H/2+2,H/2-2,.8):
                for px in np.arange(-W/2+2,W/2-2,.8):
                    v=S(px,pz)
                    if not .45<v<2.6 or any(np.hypot(px-q[0],pz-q[1])<q[2] for q in T_):continue
                    if any(abs((px-x)*dz-(pz-z)*dx)<2.7 and (px-x)*dx+(pz-z)*dz>-7 for x,z,dx,dz in lk) or any(abs(px-q[0])<q[2] and abs(pz-q[1])<q[3] for q in getattr(m,'notree',[])) or any(x0<px<x1 and z0<pz<z1 for x0,x1,z0,z1 in m.walls):continue
                    if m.water and float(ND.map_coordinates(wn,[[(pz+H/2)*2],[(px+W/2)*2]],order=1,mode='nearest')[0])<1.2 or any(abs(px-q[0])<q[2]+.5 and abs(pz-q[1])<q[3]+.5 for q in solid):continue
                    a,b=px+gb.uniform(-.2,.2),pz+gb.uniform(-.2,.2);T_.append((a,b,1.15));m.trees.append([10+int(gb.randint(2)),round(a,2),round(b,2),int(gb.randint(2))]);dark(a+.2,b,1.0,.6,.4);m.gaps=getattr(m,'gaps',0)+1
        # bushes, tufts and flowers
        nb=int(m.w*m.h/ (26 if m.border=='trees' else 34)) if not getattr(m,'sand',0) else 0
        for _ in range(nb):
            a,b=g.uniform(-m.w/2-6,m.w/2+6),g.uniform(-m.h/2-6,m.h/2+6);v=S(a,b);pv=float(ND.map_coordinates(pd,[[(b+H/2)*R4],[(a+W/2)*R4]],order=1,mode='nearest')[0])
            if pv<m.pw+.9 or (m.water and float(ND.map_coordinates(wn,[[(b+H/2)*2],[(a+W/2)*2]],order=1,mode='nearest')[0])<.9):continue
            if m.border=='trees' and .1<v<1.6 and g.rand()<.8 and not any(abs(a-q[0])<q[2] and abs(b-q[1])<q[3] for q in getattr(m,'notree',[])):m.trees.append([10+int(g.randint(2)),round(a,2),round(b,2),int(g.randint(2))]);dark(a+.2,b,1.0,.6,.4)
            elif v<-.4 and all(abs(a-q[0])>q[2]+.3 or abs(b-q[1])>q[3]+.3 for q in solid):m.trees.append([20+int(g.randint(6)),round(a,2),round(b,2),int(g.randint(2))])
    lm=ins if m.islands else lab==np.bincount(lab[ins]).argmax() if ins.any() else ins;good=lm&(sd<-.8)
    for k_,v in list(m.spots.items()):
        if m.kind in('town','wild') and not good[int(round((v[1]+H/2)*2)),int(round((v[0]+W/2)*2))]:
            zz_,xx_=np.where(good);q=np.argmin((xx_/2-W/2-v[0])**2+(zz_/2-H/2-v[1])**2);m.spots[k_]=[float(xx_[q]/2-W/2),float(zz_[q]/2-H/2)]
    # enemies
    if m.kind=='wild' and not m.groups:
        nm,un=E_[m.area];gs=sorted([n for n in m.nodes if n[0]=='g' and n[1:].isdigit()]);ui=g.randint(len(gs)) if gs else 0
        for i,n in enumerate(gs):
            q=m.nodes[n]
            if i==ui:L=[un[(m.seed+i)%2]]+([nm[g.randint(3)]] if g.rand()<.5 else [])
            else:L=[nm[(i+j*(1+i%2)+m.seed)%3] for j in range(1+g.randint(3) if i else 2)]
            m.groups.append([round(q[0],1),round(q[1],1),L])
    # distance to everything solid, for walking: half meter grid, one byte = 1/16 m
    cd=sd.copy()
    js={'id':m.id,'area':m.area,'name':m.name,'kind':m.kind,'border':m.border,'w':m.w,'h':m.h,'gw':W,'gh':H,'nx':nx,'nz':nz,'exits':[{**e,'x':round(e['x'],2),'z':round(e['z'],2)} for e in m.exits],'props':m.props,'gather':m.gather,'groups':m.groups,'npcs':m.npcs,'spots':{k_:[round(v[0],2),round(v[1],2)] for k_,v in m.spots.items()},'lights':m.lights,'boxes':m.boxes,'bridges':m.bridges,'water':[[[round(p[0],1),round(p[1],1)] for p in L]+[[w,0]] for L,w in m.water],'objs':m.objs,'nodes':{k_:[round(q,1) for q in v] for k_,v in m.nodes.items()}}
    js['paths']=[[[round(float(q[0]),1),round(float(q[1]),1)] for q in list(L)[::2]+[L[-1]]] for L in list(m.paths)+[t_[0] for t_ in m.trails]] if m.kind!='inside' else []
    if m.signs and m.kind=='wild':js['signs']=[[round(float(q[0]),1),round(float(q[1]),1)] for q in m.signs]
    if m.border!='trees' or m.kind=='inside':
        cs=[]
        for c in measure.find_contours(np.pad(sd,1,constant_values=5.),0.):
            c=c-1
            if len(c)<8:continue
            p=np.stack([c[:,1]/2-W/2,c[:,0]/2-H/2],1)
            if m.kind!='inside':
                n=len(p);k=np.ones(3)/3;cl=np.allclose(p[0],p[-1]);
                if cl:q=np.vstack([p[-2],p,p[1]]);p=np.stack([np.convolve(q[:,i],k,'valid') for i in(0,1)],1)
            p=measure.approximate_polygon(p,(.035 if m.kind=='dungeon' else .06) if m.kind!='inside' else .02);cs.append([[round(float(a),2),round(float(b),2)] for a,b in p])
        js['edge']=cs
    if m.streets or m.floors or m.square:js['pave']=[*(m.square or (900,900))[:2],m.rings]
    if hasattr(m,'pk'):js['pavek']=m.pk
    if m.leafs:js['leafs']=m.leafs
    open(OUT+m.id+'.json','w').write(json.dumps(js,separators=(',',':')))
    np.clip(128+cd*16,0,255).astype(np.uint8).tofile(OUT+m.id+'.sdf')
    t=np.array([[k_,a,b,f_] for k_,a,b,f_ in m.trees],np.float32) if m.trees else np.zeros((0,4),np.float32);t.tofile(OUT+m.id+'.trees')
    al=np.clip(128-SD*20,0,255);im=np.stack([path*255,wat*255,shade*255,al],-1).astype(np.uint8);Image.fromarray(im).save(OUT+m.id+'_mask.png')
    # small picture for the map screen
    pc={1:('#2c6a3a','#bd965c'),2:('#8a9a98','#d8dce0'),3:('#22406e','#7a8cc0'),4:('#3e2a66','#9a86c0'),5:('#9a9a4a','#f0e2c0'),6:('#262a66','#8a80d8')}[m.area];hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)])
    mn=np.zeros((mh,mw,4),np.uint8);i_=SD<0;mn[i_]=[*hx(pc[0]),255];mn[(path>.5)&i_]=[*hx(pc[1]),255];mn[(wat>.5)&(SD<4)]=[63,156,180,255]
    ed=ND.binary_dilation(i_,iterations=4)&~i_;mn[ed]=[24,18,34,255];Image.fromarray(mn).resize((mw//2,mh//2),0).save(OUT+m.id+'_mini.png')
    # checks: every place and exit can be reached
    bad=[k_ for k_,v in m.spots.items() if S(*v)>-.3]
    if m.exits and m.kind!='d':
        l0=lab[int(round((m.exits[0]['z']-m.exits[0]['dz']*3+H/2)*2)),int(round((m.exits[0]['x']-m.exits[0]['dx']*3+W/2)*2))]
        bad+=['!'+k_ for k_,v in m.spots.items() if lab[int(round((v[1]+H/2)*2)),int(round((v[0]+W/2)*2))]!=l0]
    if getattr(m,'gaps',0):print('  bushes in gaps:',m.id,m.gaps)
    return m.id,len(m.trees),len(m.props),len(m.groups),len(m.gather),m.parts,bad
_PJ=None
def PROPJ():
    global _PJ
    if _PJ is None:
        import struct,glob;_PJ={}
        for f in glob.glob('/home/user/game/data/mesh/prop/*.msh'):b=open(f,'rb').read(200000);n=struct.unpack('<I',b[:4])[0];_PJ[os.path.basename(f)[:-4]]=json.loads(b[4:4+n])
    return _PJ
if __name__=='__main__':
    import mapdefs
    from multiprocessing import Pool
    MS.update(mapdefs.MS);w=sys.argv[1:] or list(MS)
    with Pool(4) as p:
        for r in p.imap_unordered(_b:=mapdefs.bld,w):print(*r,flush=True)
