# item icons: materials, weapons, accessories, key halves, leg armor
from ui3d import *
import am,ar,ag
from am import waves
def metal(t):return {1:waves('dam','damD')}.get(t,['copper','dam','tung','vsteel','aeth','starm'][t])
def ingot(t):
    M=metal(t);f=lambda c,R=I3:P(np.asarray(c,float),R,12,lambda q:np.maximum(np.maximum(np.abs(q[...,1])-2.6,np.abs(q[...,0])-(7.6-(q[...,1]+2.6)*.32)),np.abs(q[...,2])-(3.9-(q[...,1]+2.6)*.32))*.85,MT(M),.8)
    return [f((-5.4,-3,0)),f((6.8,-3,-1.5)),f((.8,2.4,0)),B((.8,5.0,0),(3.6,.25,1.5),.1,m(TRIM[t]))]
def hidei(t):
    p=[(0,9.5),(2.6,7.6),(7.4,9.6),(9.4,7.4),(6.6,3.4),(6.2,-2.6),(9.8,-6.6),(7.6,-9.0),(3.4,-6.8),(1.2,-10.4)];p=p+[(-x,y) for x,y in p[1:]][::-1]
    M=[HIDE[0],'furD',scales('scale','stars',2.2),'shade',scales('sscale','sscaleD',2.2),spots(scales('stars','starsD',2.2),'g_white',16,3,.3,8)][t]
    return [plate((0,0,0),I3,p,.9,lambda q,d:WH(d>-1.0,m(HIDET[t]),mx(M,q)),lambda x,y:.6*np.cos(x*.5)*np.cos(y*.3))]
def cloth(t):
    M=[MT('linen'),MT('woolD'),MT('silk'),MT('vsilk'),MT('emcloth'),spots('ssilk','g_white',18,3,.3,9)][t];o=[C((-8.5,0,0),(8.5,0,0),4.6,4.6,M)]+[K((8.6,0,0),(8.3,0,0),4.55,4.55,m(CLOT[t])),torus((8.7,0,0),2.9,.4,CLO[t],(1,0,0)),torus((8.7,0,0),1.2,.4,CLO[t],(1,0,0))]
    o+=[plate((0,-5.4,3.4),I3,[(-8.4,3.6),(8.4,3.6),(8.4,-3.8),(-8.4,-3.8)],.45,lambda q,d:WH(q[...,1]<-2.6,m(CLOT[t]),mx(M,q)),lambda x,y:.35*np.cos(x*1.1)),K((-3.2,0,0),(-1.9,0,0),4.95,4.95,m(CLOT[t])),K((3.2,0,0),(1.9,0,0),4.95,4.95,m(CLOT[t]))];return o
ENDC=['page','snout','brass','page','page','stars']
def log(t):   # three cut logs, cut ends with rings facing the viewer
    Wd=WOOD[t];o=[];end='page' if t in(0,4) else 'snout' if t==1 else 'bone' if t==3 else 'straw' if t==2 else 'starg'
    for x,y,z in((-4.7,-3.6,0),(4.7,-3.6,0),(0,4.2,0)):
        o+=[K((x,y,8.0),(x,y,-9),4.7,4.7,lambda q:WH(np.abs(((np.arctan2(q[...,2],q[...,0])*5/np.pi+.4*np.sin(q[...,1]*.9))%1)-.5)<.09,m('strap') if t!=3 else m('fog'),m(Wd)),hint=(0,1,0))]
        o+=[K((x,y,8.5),(x,y,8.0),4.0,4.0,m(end),hint=(0,1,0)),torus((x,y,8.6),2.5,.33,Wd,Z),E((x,y,8.6),(.8,.8,.3),m(Wd))]
    return o
def dagger(t):
    M=metal(t);T_=TRIM[t];return [plate((0,5,0),I3,[(-2.7,-6),(-2.9,4),(0,12.5),(2.9,4),(2.7,-6)],.8,lambda q,d:WH(np.abs(q[...,0])<.5,m(T_),mx(M,q)),lambda x,y:-.05*x*x),B((0,-1.6,0),(5.2,1.0,1.2),.5,m(T_)),C((0,-2.5,0),(0,-8.4,0),1.25,1.25,lambda q:WH(np.sin(q[...,1]*3.2+q[...,0])>0,m('strap'),m('hide'))),E((0,-9.6,0),1.8,m(T_))]
def knucks(t):
    M=metal(t);T_=TRIM[t];o=[B((0,-5.6,0),(8.6,1.7,1.7),1.0,m('strap'))]
    for i in range(4):x=(i-1.5)*4.5;o+=[torus((x,0,0),2.5,1.05,M if not callable(M) else 'dam',Z),spike((x,2.8,0),V(x*.02,1,0),4.6,1.35,T_)]
    return o
def slingshot(t):
    Wd=WOOD[t];o=[C((0,-10,0),(0,-1,0),1.9,1.6,m(Wd)),K((0,-3.4,0),(0,-8.6,0),2.1,2.2,lambda q:WH(np.sin(q[...,1]*3.4)>0,m('strap'),m('hide')))]
    for k in(-1,1):o+=tube([(0,-1.5,0),(k*3.6,1.8,0),(k*5.6,5.6,0),(k*5.2,9.0,0)],[1.7,1.6,1.4,1.2],Wd,9)+[K((k*5.2,8.7,0),(k*5.3,7.3,0),1.75,1.75,m(TRIM[t])),C((k*5.2,8.2,.6),(k*1.9,3.4,3.4),.45,.45,m('red'))]
    return o+[B((0,3.0,3.4),(2.3,1.5,.8),.6,m('hideD')),E((0,3.3,4.3),1.65,MT(metal(t)))]
def bow(t):
    Wd=WOOD[t];pts=[(-3.4,12.5,0),(-1.2,10.4,0),(3.2,6.0,0),(3.0,0,0),(3.2,-6.0,0),(-1.2,-10.4,0),(-3.4,-12.5,0)];o=tube(pts,[.35,.9,1.3,1.35,1.3,.9,.35],Wd,28)+[C((-2.4,11.6,0),(-2.4,-11.6,0),.28,.28,m('string')),C((3.0,1.9,0),(3.0,-1.9,0),1.75,1.75,lambda q:WH(np.sin(q[...,1]*3.4)>0,m('strap'),m('hide')))]
    return o+[E((3.4,k*6.0,.6),(1.2,1.5,1.2),m(TRIM[t])) for k in(-1,1)]
def blowgun(t):
    o=[C((0,-12.5,0),(0,12.5,0),1.35,1.35,m(WOOD[t]))]+[K((0,y+.8,0),(0,y-.8,0),1.75,1.75,m(TRIM[t])) for y in(-12,-7,7,12)]+[K((0,3,0),(0,-3,0),1.7,1.7,lambda q:WH(np.sin(q[...,1]*3)>0,m('strap'),m(HIDET[t])))]
    for x in(4.4,-4.2):o+=[C((x,-5.5,0),(x,2.5,0),.36,.36,m('pale')),spike((x,2.5,0),(0,1,0),2.6,.75,TRIM[t]),blob([E((x,-6.4,0),(1.3,1.9,1.3),0),E((x,-7.8,0),(1.7,.9,1.7),0)],.5,'red')]
    return o
def tome(t):
    c=CLO[t] if t not in(0,2) else ('teal','membrane')[t//2];T_=TRIM[t];o=[B((0,0,0),(6.8,8.6,2.0),.5,lambda q:WH((np.abs(q[...,2])<1.3)&(q[...,0]>-5.6),m('page'),WH((np.abs(q[...,0])+np.abs(q[...,1])>12.2)|(q[...,0]<-5.4),m(T_),m(c)))),E((.6,0,2.0),(3.0,3.0,.7),m(T_)),E((.6,0,2.5),(2.0,2.0,.7),m(GEMM[t]) if t!=1 else m('fog')),B((7.0,0,0),(.8,1.5,2.2),.3,m(T_)),B((-1.6,-10.0,0),(.8,2.2,.2),.1,m('red'))]
    return o
def keyhalf(s):   # a black key with a purple eye, snapped in two: the handle half and the teeth half
    cut=lambda p:(lambda q:(lambda w:np.maximum(p.f(q),-(s*(w[...,1]+.6-1.3*np.sign(np.sin(w[...,0]*2.4+.4))*.6)-.2)*.8))(q@p.R.T+p.c))
    o=[torus((0,7.4,0),4.6,1.5,'vsteel',Z),plate((0,7.4,0),I3,star_poly(4,3.0,1.2),.7,'vglow'),B((0,2.0,0),(2.9,1.0,2.0),.4,m('vtrim')),C((0,2,0),(0,-11,0),1.7,1.7,m('vsteel')),B((0,-3.6,0),(2.4,.7,1.9),.3,m('vtrim')),B((3.2,-9.6,0),(2.6,1.3,1.1),.2,m('vsteel')),B((2.7,-6.4,0),(2.1,1.1,1.1),.2,m('vsteel'))]
    r=[]
    for p in o:q=P(p.c,p.R,p.rad,cut(p),p.mat,min(p.k,.55));r.append(q)
    return r+[E((x,-.6+s*.5,.9),.55,m('g_vio')) for x in(-.9,.7)]
def ringi(g,mt='gold'):return [torus((0,-1.6,0),5.0,1.15,mt,(0,.35,1)),K((0,4.2,.8),(0,2.6,.8),2.2,1.6,m(mt)),P(V(0,5.8,1.0),None,4,lambda q:(np.abs(q[...,0])/2.9+np.abs(q[...,1])/2.3+np.abs(q[...,2])/2.4-1)*1.4,m(g),.7)]
def neck():
    q=bez([(-6.6,9,0),(-6.4,3,0),(-3.4,-2.2,0),(0,-4,0),(3.4,-2.2,0),(6.4,3,0),(6.6,9,0)],22);return [E(p,(.85,.85,.7),m('gold')) for p in q]+[plate((0,-7.4,.6),I3,star_poly(5,4.4,2.0),.9,'starg'),E((0,-7.4,1.8),(1.5,1.5,.7),m('thread'))]
def capei(c):return [cape((0,10,0),(0,-10,0),4.6,9.0,{'melee':'red','ranged':'green','magic':'purple'}[c],'gold',(0,0,1),0,5,3,1.1,.5,1,1.2,1.4),E((-3.2,9.9,1.0),1.5,m('gold')),E((3.2,9.9,1.0),1.5,m('gold')),C((-3.2,9.9,1.4),(3.2,9.9,1.4),.5,.5,m('gold'))]
R45=lambda a:rot(0,0,a)
def job(a):
    k,x,t=a;Z_=1.3;HPS['x']=(MATS[['copper','dam','tung','vsteel','aeth','starm'][t]] if k=='sword' else MATS[WOOD[t]]) if t is not None else None;hp=None;sc=1.72;yaw,tl=-24,16
    if k=='mat':ps=[ingot,hidei,cloth,log][x](t);n=f'mat-{x}-{t+1}';yaw,tl=[(-28,22),(0,0),(24,14),(-38,20)][x]
    elif k in('sword','wand'):ps=xf(flat_({'sword':sword,'wand':wand}[k](t)),(0,0,0),R45(45));n=f'{k}-{t+1}';hp=['x'];sc=.92;yaw=tl=0
    elif k=='wpn':ps=xf(flat_({'dagger':dagger,'knucks':knucks,'slingshot':slingshot,'bow':bow,'blowgun':blowgun,'tome':tome}[x](t)),(0,0,0),R45({'dagger':-45,'knucks':0,'slingshot':-16,'bow':-38,'blowgun':-45,'tome':0}[x]));n=f'{x}-{t+1}';yaw,tl={'tome':(-26,10),'knucks':(-14,8)}.get(x,(0,0))
    elif k=='big':ps=xf({'scythe':scythe,'crossbow':crossbow,'staff':staff}[x](),(0,0,0),R45({'scythe':0,'crossbow':-34,'staff':-24}[x]));n='big-'+x;sc=1.0;Z_=1.12;yaw=tl=0
    elif k=='tall':ps=xf(flat_({'slingshot':lambda t:slingshot(t),'bow':lambda t:bow(t),'blowgun':lambda t:blowgun(t),'crossbow':lambda t:crossbow()}[x](t)),(0,0,0),R45({'slingshot':-6,'bow':-8,'blowgun':-8,'crossbow':-12}[x]));n=f'tall-{x}-{t+1}';yaw=tl=0;Z_={'slingshot':2.35,'bow':2.0,'blowgun':1.95,'crossbow':1.0}[x]
    elif k=='key':ps=xf(keyhalf(x),(0,0,0),R45(-28));n='key-'+('l' if x>0 else 'r');yaw=tl=0
    elif k=='acc':ps={'ring1':lambda:ringi('gem'),'ring2':lambda:ringi('thread','steel'),'neck':neck,'melee':lambda:capei('melee'),'ranged':lambda:capei('ranged'),'magic':lambda:capei('magic')}[x]();n='cape-'+x if x in('melee','ranged','magic') else x;yaw,tl=(-18,8) if 'ring' in x else (0,0)
    elif k=='legs':
        f={'melee':am,'ranged':ar,'magic':ag}[x].make(t,True);im=finish(f,('legs',),W=264,H=232,ss=2);im=im.crop(im.getbbox());im.save(f'out/{x}-{t+1}-legs.png');return
    (im,),_=shoot(flat_(ps),yaw=yaw,W=150,H=150,scale=sc*Z_*(1.12 if k=='acc' or k=='key' else .93 if k=='wpn' and x in('bow',) else 1),tilt=tl,hp=hp);im.crop(im.getbbox()).save(f'out/{n}.png')
JOBS=[('mat',x,t) for x in range(4) for t in range(6)]+[(k,None,t) for k in('sword','wand') for t in range(6)]+[('wpn',w,t) for w in('dagger','knucks','slingshot','bow','blowgun','tome') for t in range(6)]+[('big',w,None) for w in('scythe','crossbow','staff')]+[('key',s,None) for s in(-1,1)]+[('acc',x,None) for x in('ring1','ring2','neck','melee','ranged','magic')]+[('legs',c,t) for c in('melee','ranged','magic') for t in range(6)]
if __name__=='__main__':
    if len(sys.argv)>1:JOBS=[('tall',w,t) for w in('slingshot','bow','blowgun') for t in range(6)]+[('tall','crossbow',5)]+[j for j in JOBS if j[0]=='big']
    with Pool(4) as p:p.map(job,JOBS,chunksize=1)
    names=[f'mat-{x}-{t}' for x in range(4) for t in range(1,7)]+[f'{w}-{t}' for w in('sword','dagger','knucks','slingshot','bow','blowgun','wand','tome') for t in range(1,7)]+['big-scythe','big-crossbow','big-staff','key-l','key-r','ring1','ring2','neck','cape-melee','cape-ranged','cape-magic']+[f'{c}-{t}-legs' for c in('melee','ranged','magic') for t in range(1,7)]
    S=Image.new('RGB',(15*132,((len(names)+14)//15)*150),(150,140,130))
    for i,n in enumerate(names):im=Image.open(f'out/{n}.png');b=im.resize((im.width*2,im.height*2),0);S.paste(b,(i%15*132+66-b.width//2,i//15*150+75-b.height//2),b)
    S.save('out/icons.png');print(S.size)
