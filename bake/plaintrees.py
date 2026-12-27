# plaintrees.py AREA [0-6]: the trees that are only there for the looks (tree<i>_0 to _6), into art/flora.
# The special tree of each area (cut<i>, moretrees.py) is the only one of its kind, because it gives the wood.
import sys,json,os;sys.path.insert(0,'/home/user/bake/all');sys.argv,ARG=[sys.argv[0],sys.argv[1],'none'],sys.argv[1:]
import numpy as np
from trees import *
import flora,blib;flora.BOT[0]=52;flora.bigger(3);flora.LEAF[0]=3
from flora import make,addm,hexr,RL
i=int(ARG[0]);O=os.environ.get('OUT','/home/user/game/art/flora/')
RL.update({'oak':hexr(['#12301f','#1d4a2a','#326b35','#4f8c3e','#7fb04c','#b9d672']),'birch':hexr(['#34501f','#547a2c','#7da33c','#a5c653','#cbe07a','#edf5b0']),
'fir':hexr(['#1b2a30','#2b4145','#446260','#66857b','#95ac9c','#ccd8c8']),'heath':hexr(['#2c3530','#46543f','#677652','#8c9868','#b4bb88','#dcdcb4']),
'deep':hexr(['#06121e','#0c2434','#14404e','#206070','#3f8c92','#7cc2be']),'dusk':hexr(['#130e24','#221a3c','#362a58','#4f4078','#70609c','#a294c4']),
'cyp':hexr(['#1a3222','#28492a','#3c6634','#578440','#7ea654','#b2cc7c']),'olive':hexr(['#3c4a32','#566a42','#788c58','#9cad74','#c2cd9a','#e8ecc8']),
'night':hexr(['#0f1440','#1b2660','#2d3f8a','#4a62b4','#7e99da','#c6d8fc']),'indigo':hexr(['#14123c','#221f5c','#363380','#514da6','#7a78cc','#b4b4f0'])})
addm({'oakb':['#241812','#45301f','#6b4d30','#917048','#c0a06c'],'oakbD':['#170f0c','#302116','#4e3823','#6f5435','#967a50'],
'whb':['#8c8a84','#b9b7ae','#dddbd0','#f4f2e8','#ffffff'],'whbD':['#2a2826','#3c3a36','#54504a','#6e6a60','#8c887c'],
'grb':['#23272e','#3e454e','#5f6870','#868f94','#b4bab8'],'grbD':['#171a20','#2b3038','#444b54','#646c74','#8a9194'],
'dpb':['#0a1420','#15283a','#254258','#3f6480','#6e96ae'],'dpbD':['#060c15','#0e1a28','#192e40','#2c485e','#4c6e86'],
'dkb':['#120e1c','#251d36','#3d3254','#5a4c76','#8878a4'],'dkbD':['#0b0812','#191326','#2b223e','#41355a','#64547e'],
'olb':['#2c2620','#544a3c','#80725a','#aa9a7a','#d4c6a2'],'olbD':['#1e1a16','#3b342a','#5d5241','#807258','#a69676'],
'nib':['#0e1030','#1e2252','#343a7a','#525aa4','#868ed2'],'nibD':['#080a20','#13163a','#232859','#383f7e','#5c64a6'],
'scap':['#0e2438','#1b4660','#2f7488','#5caab0','#a8e0d8'],'sgill':['#7fd8e0','#a4ecf0','#c8f8f8'],'sstem':['#2a3a58','#465c80','#6c86a8','#9cb4cc','#d0e0ea']})
B=''
def bark(seed,a='oakb',s=1.2):
    if a=='whb':
        def f(q):   # birch: white, with short dark dashes across
            an=np.arctan2(q[...,2],q[...,0]);r=np.floor(q[...,1]/3.1+.6*np.sin(an*2+seed));k=np.sin(r*12.9898+np.floor(an*2.2+r*1.7)*78.233+seed)*43758.5453;k=k-np.floor(k);b=(q[...,1]/3.1+.6*np.sin(an*2+seed))%1.
            return WH((k>.66)&(b<.40),m('whbD'),m('whb'))
        return f
    return barkmat(a,a+'D',s,seed)
def broad(seed,h,R,lean,crown,low,n,leaf,bk,flat=.68,size=2.4,shape='oval',half=1.,up=.5):   # trunk height, thickness, lean, crown radius, lowest branch, branches
    g=g_(seed);top=V(lean,h,0);mid=V(lean*.35+g.uniform(-3,3),h*.5,g.uniform(-2,2))
    B_=limb([(0,-1,0),tuple(mid*.5+V(g.uniform(-2,2),0,0)),tuple(mid),tuple(top)],[R*1.25,R,R*.86,R*.62],12)+roots(R,5+seed%3,R*1.3,R*.36,g.uniform(0,60),seed);cl=[];T_=[]
    for k in range(n):
        a=np.radians(k*360/n+g.uniform(-22,22)+20);d=V(np.cos(a),0,np.sin(a));y0=h*(low+(1-low)*g.uniform(.0,.8));f=y0/h;o=V(*(mid*2*f if f<.5 else mid+(top-mid)*(f-.5)*2));L=crown*g.uniform(.62,1.0);e=o+d*L*V(1,0,.8)+V(0,crown*g.uniform(up*.6,up*1.5),0)
        B_+=limb([tuple(o),tuple((o+e)*.5+V(0,-crown*.06,0)),tuple(e)],[R*.52,R*.36,R*.14],7);T_.append((e,crown*g.uniform(.38,.52)))
    if up>.3:T_+=[(top+V(g.uniform(-3,3),crown*.75,0),crown*.55),(top+V(0,crown*.35,crown*.45),crown*.52)]
    else:T_+=[(top+V(g.uniform(-3,3),crown*.22,0),crown*.60)]
    P_=[rblob(B_,2.0,bark(seed,bk))]
    for k,(e,s) in enumerate(T_):
        if g.uniform()>half:continue
        cl.append((tuple(e),(s,s*flat,s),leaf,shape,size))
        if g.uniform()<.6:q=nrm(V(g.uniform(-1,1),g.uniform(-.2,.5),g.uniform(-.3,1)));cl.append((tuple(e+q*s*.8),(s*.6,s*.62*flat,s*.6),leaf,shape,size))
    if half<1:   # twigs without leaves
        for k,(e,s) in enumerate(T_):
            for _ in range(3):q=nrm(V(g.uniform(-1,1),g.uniform(.1,1),g.uniform(-.6,.6)));c0=e if k<n else top;P_+=[C(c0,c0+q*s*g.uniform(.7,1.2),R*.13,.25,m(bk))]
    X=abs(lean)+crown*1.8;return P_,cl,dict(W=int(X*2.2*1.36)+90,H=int((h+crown*1.9)*2.72)+40,yaw=0,ox=-lean*1.36,crown=(lean,h+crown*.4,0))
def fir(seed,H,R0,rows,wide,leaf,bk,bend=0.,low=.20):   # slim, with rows of boughs that hang a little
    g=g_(seed);P_=[rblob([C((0,-1,0),(bend*.3,H*.4,0),R0,R0*.75,0),C((bend*.3,H*.4,0),(bend,H*.86,0),R0*.72,.9,0)]+roots(R0*.95,5,R0*1.2,R0*.36,20,seed),2.2,bark(seed,bk))];cl=[]
    for j in range(rows):
        f=j/(rows-1);y=H*(low+.10+(.80-low)*f);R=H*wide*(1-f*.82)*g.uniform(.86,1.12);bx=bend*(y/H)**1.5;n=max(5,int(8-3*f));c0=V(bx,y+1,0);cl.append((c0,(R*.56,R*.50,R*.56),leaf,'needle',2.4,{'lift':-.05}))
        for q in range(n):
            a=2*np.pi*(q+.5*(j%2)+g.uniform(-.2,.2))/n;d=V(np.cos(a),0,np.sin(a));L=R*g.uniform(.72,1.16)
            for t_,rr,dy in((.40,.29,-.05),(.66,.23,-.30),(.94,.14,-.62)):cl.append((c0+V(0,dy*R-1,0)+d*L*t_,(R*rr,R*rr*.95,R*rr),leaf,'needle',2.0,{'lift':.03-.05*(t_<.5)}))
    cl+=[(V(bend,H*.95,0),(2.6,6.4,2.6),leaf,'needle',2.8,{'lift':.06}),(V(bend,H,0),(1.4,4.6,1.4),leaf,'needles',6,{'lift':.10})]
    return P_,cl,dict(W=int(H*wide*6.4)+70,H=int(H*2.9)+30,yaw=0,crown=(0,H*.55,0))
def column(seed,H,R,leaf,bk,lean=0.,low=.12):   # a cypress: a tall flame
    g=g_(seed);P_=[rblob([C((0,-1,0),(lean*.4,H*.5,0),R*.42,R*.25,0)]+roots(R*.40,5,R*.62,R*.17,30,seed),2.0,bark(seed,bk))];cl=[];n=9
    for j in range(n):
        f=j/(n-1);y=H*(low+(1-low)*f*.93);r=R*(np.sin(np.pi*min(1.,(f*.86+.13))**.80)**.75*.95+.07);bx=lean*f*f
        cl.append((V(bx,y,0),(r*.80,H*.082,r*.80),leaf,'long',1.9,{'lift':-.04}))
        for q in range(5):a=q*1.2566+j*.8+g.uniform(-.3,.3);cl.append((V(bx+np.cos(a)*r*.46,y+g.uniform(-2,3),np.sin(a)*r*.46),(r*.50,H*.075*g.uniform(.9,1.25),r*.50),leaf,'long',2.0,{'lift':.02}))
    cl.append((V(lean,H*.985,0),(R*.16,H*.05,R*.16),leaf,'long',2.2,{'lift':.06}))
    return P_,cl,dict(W=int(R*8)+80,H=int(H*2.9)+30,yaw=0,crown=(0,H*.5,0))
def shroom(seed,L):   # tall mushrooms: height, cap, lean, x, z
    P_=[];mx=0
    for k,(h,c,lean,x,z) in enumerate(L):
        top=V(x+lean,h,z);P_+=[rblob(limb([(x,-1,z),(x-lean*.2,h*.5,z),tuple(top)],[c*.27,c*.17,c*.13],9),1.6,barkmat('sstem','sstem',1.,seed))]
        R_=c*1.02
        cm=lambda q,k=k,c=c:WH(nz(q,c*.34,seed+k)>.62,m('sgill'),m('scap'))
        P_+=[E(top+V(0,c*.10,0),(R_*.93,c*.50,R_*.93),cm),E(top+V(0,c*.02,0),(R_,c*.20,R_),cm),E(top-V(0,c*.09,0),(R_*.90,c*.12,R_*.90),m('sgill'))]
        mx=max(mx,h+c,abs(x)+c+abs(lean))
    return P_,[],dict(W=int(mx*4)+90,H=int(max(h_+c_ for h_,c_,*_ in L)*2.9)+60,yaw=0)
o_=lambda *a,**k:lambda:broad(*a,**k)
S={1:[o_(11,58,7.6,4,29,.55,6,'oak','oakb'),o_(12,66,8.2,-7,27,.55,6,'oak','oakb'),o_(13,50,8.6,6,31,.5,7,'oak','oakb'),o_(14,44,3.4,3,14,.5,4,'birch','whb',.9,2.2),o_(15,86,4.6,-6,18,.5,6,'birch','whb',.95,2.2),o_(33,46,7.2,5,27,.55,5,'birch','oakb'),o_(17,60,6.4,-7,20,.45,6,'oak','oakb',half=.3)],
2:[lambda:fir(21,104,5.4,8,.19,'fir','grb',4.),lambda:fir(22,120,5.8,9,.17,'fir','grb',-5.),lambda:fir(23,90,5.6,7,.23,'fir','grb',9.),lambda:fir(24,64,4.0,6,.22,'fir','grb',-3.),lambda:fir(25,134,6.2,10,.165,'fir','grb',7.),o_(26,52,6.2,16,30,.62,5,'heath','grb',.42,2.3,up=.25),o_(27,64,5.6,10,20,.45,6,'heath','grb',.5,2.3,half=.15)],
3:[lambda:column(31,112,17,'deep','dpb',3.),lambda:column(32,96,18.5,'deep','dpb',-4.),lambda:shroom(33,[(74,27,5,0,0),(40,16,-4,-19,8)]),lambda:column(34,66,13,'deep','dpb',2.),lambda:column(35,132,18,'deep','dpb',5.),lambda:shroom(36,[(58,31,-6,4,0),(30,14,4,38,12),(22,10,-3,-20,12)]),o_(37,62,6.4,-9,22,.4,6,'deep','dpb',half=.12)],
4:[o_(41,64,6.6,-8,25,.5,7,'dusk','dkb',.46,2.3,half=.8),o_(42,74,7.0,9,24,.5,7,'dusk','dkb',.46,2.3,half=.7),o_(43,54,7.6,12,29,.45,7,'dusk','dkb',.44,2.3,half=.8),o_(44,40,4.6,-5,17,.5,5,'dusk','dkb',.5,2.3,half=.8),o_(45,88,6.8,7,21,.55,7,'dusk','dkb',.5,2.3,half=.75),o_(46,50,8.2,-10,31,.45,8,'dusk','dkb',.42,2.3,half=.8),o_(47,64,7.0,9,26,.35,8,'dusk','dkb',half=.02)],
5:[lambda:column(51,110,15,'cyp','olb',2.),o_(52,44,6.8,-7,26,.45,7,'olive','olb',.62,2.2),lambda:column(53,94,14,'cyp','olb',-3.),o_(54,32,4.4,4,17,.5,5,'olive','olb',.62,2.2),lambda:column(55,128,15.5,'cyp','olb',3.),o_(56,74,6.2,8,31,.8,7,'cyp','olb',.36,2.4,up=.25),o_(57,46,6.8,-8,25,.4,7,'olive','olb',half=.25)],
6:[lambda:fir(61,108,5.6,8,.20,'night','nib',-4.),lambda:fir(62,122,5.8,9,.18,'night','nib',5.),o_(63,56,7.2,7,27,.55,6,'indigo','nib'),lambda:fir(64,66,4.2,6,.23,'night','nib',3.),lambda:fir(65,134,6.2,10,.17,'night','nib',-6.),o_(66,48,8.4,-9,30,.5,7,'indigo','nib'),o_(67,62,6.6,9,22,.42,7,'indigo','nib',half=.12)]}[i]
w=ARG[1:] or list('0123456');o={}
for n in w:
    sp=S[int(n)]();im,ft=make(sp,3.0,tilt=36,yaw=0,seed=int(n)+1);nm=f'tree{i}_{n}';im.save(O+nm+'.png');o[nm]=[im.size[0],im.size[1],int(ft[0]),int(ft[1])];print(nm,im.size,ft,flush=True)
import fcntl
f=open(O+f'info{i}.json','r+') if os.path.exists(O+f'info{i}.json') else open(O+f'info{i}.json','w+');fcntl.flock(f,2);t=f.read();J=json.loads(t) if t else {};J.update(o);f.seek(0);f.truncate();json.dump(J,f);f.close()
