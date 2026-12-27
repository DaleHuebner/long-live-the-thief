# the six boss lairs: a walled ring with a locked gate, drawn as a back half and a front half so the boss stands inside
from build import *
import build
from kit import xf,candle
P2=lambda t,rx,rz:V(np.cos(np.radians(t))*rx,0,np.sin(np.radians(t))*rz)
def gate(z,pm='iron',cap='goldR',leaf='iron',h=20,w=17):   # two leaves, each with half of the keyhole
    q=[]
    for k in(-1,1):
        q+=[box(k*(w+3)-3.2,k*(w+3)+3.2,0,h+8,z-3.2,z+3.2,pm),box(k*(w+3)-4.2,k*(w+3)+4.2,h+7.6,h+10,z-4.2,z+4.2,cap),E((k*(w+3),h+13,z),(2.6,3.2,2.6),m('g_seal'))]
        x0,x1=sorted((k*.5,k*w));q+=[box(x0,x1,0,h,z-1.2,z+1.2,leaf),box(x0+1.2,x1-1.2,h-3.4,h-1.8,z+1.,z+1.7,cap),box(x0+1.2,x1-1.2,2.,3.6,z+1.,z+1.7,cap)]
    return q+[E((0,h*.55,z+1.6),(4.2,4.6,.8),m(cap)),E((-1.5,h*.55,z+2.4),(1.3,2.7,.5),m('g_seal')),E((1.5,h*.55,z+2.4),(1.3,2.7,.5),m('g_seal'))]
RX,RZ=62,52;OP=(300,170,60)
def ring(lo,hi,st):return np.arange(lo,hi+.1,st)
def turned(ps,t,rx=RX,rz=RZ):   # face a piece toward the middle of the ring
    p=P2(t,rx,rz);n=np.degrees(np.arctan2(np.cos(np.radians(t))*rz,np.sin(np.radians(t))*rx));return xf(ps,(0,0,0),rot(n),(p[0],0,p[2]))
BACK=lambda st:ring(168,372,st)
FRONT=lambda st:np.r_[ring(12,64,st),ring(116,168,st)]
def reg(k,b,f):
    MODEL[f'lair{k}_b']=lambda:(b(),O(*OP,yaw=0));MODEL[f'lair{k}_f']=lambda:(f(),O(*OP,yaw=0))
# 1 the Stag's Hollow: mossy standing stones bound with thorny roots
def bw(ts,hh):
    r=np.random.default_rng(3+len(ts));o=[];pr=None
    for i,t in enumerate(ts):
        h=hh*(1.0 if i%2 else .68)*r.uniform(.9,1.1);p=P2(t,RX,RZ);o.append(stone(tuple(p+V(0,h*.42,0)),h*.42,two('stoneW','cstone',6,i,.3,'mossr',h*.62),40+i,(.62,1.5,.55),12))
        if pr is not None and abs(t-pr[0])<30:
            a,b=P2(pr[0],RX,RZ),p;c=(a+b)/2;d=nrm(V(c[0],0,c[2]))
            for y,s in((5,1.),(12,-1.)):
                q=c+V(0,y+r.uniform(2,5),0)+d*s*2.2;o+=[C(a+V(0,y,0),q,1.5,1.7,m('pbark')),C(q,b+V(0,y,0),1.7,1.4,m('pbark')),shard(q,V(0,1,0)+d*.4,5,1.1,'pwood')]
            if i%2:o+=[E(c+V(0,13,0)+d*2,1.8,m('rose') if 'rose' in blib.ID else m('g_em')),E(c+V(0,3,0),(6,4,4),m('hedge'))]
        pr=(t,)
    return o
def antlers():   # the gate wears antlers
    o=[]
    for k in(-1,1):
        a=V(k*20,31,RZ+1);b=a+V(k*7,9,0);c=b+V(k*1,11,0);o+=[C(a,b,1.6,1.3,m('pwood')),C(b,c,1.3,.4,m('pwood')),C(b,b+V(k*8,5,0),1.1,.3,m('pwood')),C(a+V(k*3,4,0),a+V(-k*2,12,0),1.1,.3,m('pwood'))]
    return o
reg(1,lambda:bw(BACK(13.6),30),lambda:bw(FRONT(13),17)+gate(RZ,'pbark','goldR')+antlers())
# 2 the Ridge King's Den: snowy crags
def rg(ts,hh):
    r=np.random.default_rng(8+len(ts));return [stone(tuple(P2(t,RX+2,RZ+2)+V(0,h*.3,0)),h*.52,two('mtn','mtnD',7,int(i),.4,'snow',h*.62+2),60+i,(.95,1.35,.8),lo=.58,hi=.84) for i,t in enumerate(ts) for h in(hh*r.uniform(.75,1.15),)]
reg(2,lambda:rg(ring(180,215,12),22)+rg(ring(325,360,12),22),lambda:rg(FRONT(13),13)+gate(RZ,'mtn','goldR'))
# 3 Skyrend's Roost: stalagmites with great chains between them
def ld(ts,hh):
    r=np.random.default_rng(5+len(ts));o=[];pr=None
    for i,t in enumerate(ts):
        p=P2(t,RX,RZ);h=hh*(1.1 if i%2==0 else .55)*r.uniform(.9,1.1);o+=[cone(p,h*.24+2.2,h,two('tstone','mtnD',5,i,.4)),cone(p+V(5,0,3),h*.14+1.6,h*.5,'tstone')]
        if i%2==0:
            if pr is not None and abs(t-pr[0])<40:a=pr[1];b=p+V(0,h*.62,0);o+=chain([a,(a+b)/2-V(0,h*.24,0),b],'iron',2.3,.95)
            pr=(t,p+V(0,h*.62,0))
    return o
reg(3,lambda:[q for q in ld(np.r_[ring(168,256,11)],40)]+ld(np.r_[ring(302,372,11)],40),lambda:ld(FRONT(12),20)+gate(RZ,'mtnD','goldR'))
# 4 the Regent's Throne: a broken hall of columns round a tall chair
def col(p,h,broken=False,w='keepW'):
    p=np.asarray(p,float);o=[box(p[0]-4,p[0]+4,0,2.6,p[2]-4,p[2]+4,w),cyl(p,2.9,h,w,2.5)]
    return o+([box(p[0]-4,p[0]+4,h,h+2.4,p[2]-4,p[2]+4,w)] if not broken else [shard(p+V(0,h-1,0),V(.2,1,.1),4,2.4,w)])
def gw_b():
    o=[];ts=ring(170,370,14.3)
    for i,t in enumerate(ts):
        p=P2(t,RX,RZ);br=i in(1,4,10,13);o+=col(p,18 if br else 34,br)
        if i and not br and (i-1) not in(1,4,10,13):a=P2(ts[i-1],RX,RZ);o+=[C(a+V(0,38,0),p+V(0,38,0),2.4,2.4,m('keepW'))]
    z=-RZ+18;o+=[box(-20,20,0,3,z-10,z+14,'keepW'),box(-15,15,3,6,z-10,z+9,'keepW')]+[box(-9,9,6,15,z-7,z+4,'keepR'),box(-10,10,6,48,z-10,z-6,'keepR'),gable((0,48,z-8),10,13,2,'keepR'),box(-7,7,17,43,z-6.2,z-5.5,'keepW'),E((0,36,z-5.4),(3.6,5,.5),m('g_seal'))]
    o+=[box(k*11-2,k*11+2,6,22,z-7,z+5,'keepR') for k in(-1,1)]+[E((k*11,24,z+3),2.6,m('g_winP')) for k in(-1,1)]
    for k in(-1,1):o+=[cyl((k*33,0,z+8),3.4,9,'iron'),cyl((k*33,9,z+8),5.2,2,'iron')]+[E((k*33,14,z+8),(3.4,5,3.4),m('g_winP'))]
    return o
def gw_f():
    o=[]
    for i,t in enumerate(FRONT(14)):o+=col(P2(t,RX,RZ),(8,13,6,10)[i%4],True)
    return o+gate(RZ,'keepW','goldR')
reg(4,gw_b,gw_f)
# 5 the Last Vault: a white and gold ring of arches
def arc(t,h,w=15,win='g_dark'):
    q=[box(-w/2,w/2,0,h,-2.6,2.6,'whiteW'),box(-w/2-.4,w/2+.4,h-.4,h+2.,-3.4,3.4,'goldR')]
    for s in(-1,1):q+=[box(-3.4,3.4,2 if h<16 else h*.42,h*.62 if h<16 else h*.70,s*2.7-.3,s*2.7+.3,win),E((0,h*.62 if h<16 else h*.70,s*2.7),(3.4,3.,.4),m(win))]
    return turned(q,t)
def sh_b():
    o=[]
    for i,t in enumerate(ring(174,366,12)):
        o+=arc(t,34,14.5,'g_ring')
        if i%4==0:p=P2(t,RX+1,RZ+1);o+=[cyl(p,5.4,40,'whiteW',5),torus((p[0],40,p[2]),5.2,1.1,'goldR')]+dome((p[0],40,p[2]),5.4,'goldR',1.05)
    for x,z,s in((-34,-24,1.2),(34,-24,1.2),(-25,-31,1.),(25,-31,1.),(-42,-14,1.),(42,-14,1.)):o+=[cyl((x,0,z),4*s,8*s,'g_winB',3.4*s),cyl((x,8*s,z),2.8*s,2*s,'goldR')]
    return o
def sh_f():
    o=[]
    for t in np.r_[ring(14,62,12),ring(118,166,12)]:o+=arc(t,13,14.5,'g_ring')
    return o+gate(RZ,'whiteW','goldR','sandW')
reg(5,sh_b,sh_f)
# 6 the Star's Cage: golden ribs that once held the Last Star
def rib(t,k=1.,broke=False,rx=56,rz=46):
    a=P2(t,rx,rz);pts=[a*s+V(0,y*k,0) for s,y in((1.,0),(1.10,18),(1.06,38),(.86,58),(.52,74),(.2,82))];n=3 if broke else 6
    o=[C(pts[i],pts[i+1],2.6-.3*i,2.3-.3*i,m('goldR')) for i in range(n-1)]+[E(pts[i],2.9-.3*i,m('iron')) for i in range(1,n-1)]+[box(a[0]-4,a[0]+4,0,4,a[2]-4,a[2]+4,'longW')]
    return o+([shard(pts[n-1],pts[n-1]-pts[n-2],5,1.9,'goldR')] if broke else [])
def sf_b():
    o=[]
    for i,t in enumerate(ring(180,360,22.5)):o+=rib(t,1.,i in(1,5,7))
    return o+[torus((0,3,0),50,1.3,'longW',sq=1.)]*0+[E((0,83,0),(9,3.4,8),m('goldR')),E((0,88,0),3.4,m('g_ring'))]
def sf_f():
    o=[]
    for t in(20,48,132,160):o+=rib(t,.42,True)
    return o+gate(46,'longW','goldR')
reg(6,sf_b,sf_f)
@model
def lair_seal():return seal(16,stones=0),O(120,60)
@model
def sh_fount():   # the fountain on the palace square
    return [cyl((0,0,0),17,4,'whiteW'),cyl((0,3.6,0),14.6,.8,'g_winB'),cyl((0,0,0),4,12,'whiteW',3),cyl((0,12,0),8.6,2.4,'whiteW'),cyl((0,14,0),7.2,.7,'g_winB'),cyl((0,14,0),1.8,6,'goldR'),E((0,23,0),(4.4,4.4,4.4),m('g_ring'))]+[C(V(np.cos(a)*6,14.6,np.sin(a)*6),V(np.cos(a)*11,4,np.sin(a)*11),.7,.9,m('g_winB')) for a in np.arange(6)*np.pi/3+.3],O(130,90)
if __name__=='__main__':
    import mk;from mk import job
    SC=1.35;ft=json.load(open('out/foot.json'));N=[n for n in MODEL if n.startswith('lair')]+['sh_fount']
    if sys.argv[1:]:N=[n for n in N if any(n.startswith(w) for w in sys.argv[1:])]
    with Pool(4) as p:
        for r in p.imap_unordered(job,[(n,SC,None,30,False) for n in N],1):ft[r[0]]=r[2];print(r,end=' ')
    json.dump(ft,open('out/foot.json','w'))
    S=Image.new('RGBA',(1560,1500),(92,112,104,255));y=0
    for i in range(1,7):
        b,f=(Image.open(f'out/lair{i}_{c}.png') for c in 'bf');T=Image.new('RGBA',(260,250),(0,0,0,0));bx,by=ft[f'lair{i}_b'];gx,gy=ft[f'lair{i}_f'];T.alpha_composite(b,(int(130-bx),int(170-by)))
        n=['hollow-stag','gravelmane','skyrend','void-regent','solmarch','himothy'][i-1];B_=Image.open(f'out/boss_{n}.png');q=ft.get(f'boss_{n}',(B_.width//2,B_.height));T.alpha_composite(B_,(int(130-q[0]),int(172-q[1])));T.alpha_composite(f,(int(130-gx),int(170-gy)))
        T=T.resize((520,500),0);S.alpha_composite(T,((i-1)%3*520,(i-1)//3*500))
    S.crop((0,0,1560,1000)).convert('RGB').save('/tmp/l.png')
