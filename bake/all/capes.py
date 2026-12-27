# six capes, one per tier: capeof(f,t) hangs one on a figure, alone(t) shows it flat from the back
import sys,json
from ui3d import *
import am,ar,ag,base,hero
from am import furring
reg({'voidk':['#030206','#07050d','#0d0917','#161025','#2a2044'],'voidp':['#12082a','#25104c','#43207e','#6e3cb8','#b088f0'],'gal0':['#05061a','#0b0e30','#151a4c','#262c70','#4a54a8'],'gal1':['#1a0f40','#32206e','#57389e','#8860cc','#c4a4f0'],'gal2':['#4a1650','#862c80','#c4509e','#ec8cbc','#ffd6e2'],'gal3':['#5a3a6a','#a8709a','#eab8b4','#ffe6c8','#fffaf0'],
'fl0':['#2a0608','#560e0e','#8e1f12','#bf3a1a','#e87038'],'fl1':['#6a1a0a','#a83410','#e05a16','#f98a2c','#ffc070'],'fl2':['#a8500c','#dc8414','#fcb826','#ffdc58','#fff2a8'],'fl3':['#d8a030','#f6d458','#fff0a0','#fffbd8','#ffffff'],
'lf0':['#0c2418','#184028','#2a6434','#4c8c40','#86bc58'],'lf1':['#14361e','#26602c','#46883a','#76b048','#b4dc74'],'lf2':['#4a2a10','#8a4a18','#c8782a','#eca84a','#ffdc90'],'fogc':['#5a6478','#8490a4','#b0bcca','#d6dee6','#f6fafc'],'fogs':['#20283a','#364256','#526078','#74849c','#a4b4c6'],'fogm':['#2c3548','#465268','#667790','#8c9eb2','#bccad6'],
'webs':['#4a5670','#8494ac','#bccadc','#e4ecf6','#ffffff'],'webt':['#0c2a3a','#164a5e','#247488','#48a4b0','#90dcdc'],'webd':['#0a1a2c','#122e46','#1d4a66','#30708c','#64a8bc']})
NAMES=['Leaf of Absence','Mist Opportunity','Thread Lightly','Null and Void','Hot Pursuit','Milky Wear']
L=25.
def sheet(R,o,wt,wb,mat,hem,amp=.9,curl=2.6,folds=3,th=.38,wave=0.):   # one sheet of cloth: hem = (side -1..1, extra length)
    def W_(y):h=np.clip(-y/L,0,1);return wt+(wb-wt)*h**.8
    side=[-L*k for k in(.15,.35,.55,.78)];hm=[(u*wb,-L-d) for u,d in hem];poly=[(-wt,0),(wt,0)]+[(W_(y),y) for y in side]+hm+[(-W_(y),y) for y in side[::-1]]
    def bend(x,y):h=np.clip(-y/L,0,1.2);w=W_(y);return amp*h*np.cos(folds*np.pi*x/w+wave*h*3)-curl*(x/w)**2*(1+.5*h)-1.6*np.sin(h*np.pi)*.6
    return P(np.asarray(o,float),R,L*1.7,None,0) if False else plate(o,R,poly,th,mat,bend,.5),bend
LIN=['leafD','fogm','webt','voidp','fl1','gal1']
def shapes(t):
    box={};inner=lambda q:q[...,2]<box['bend'](q[...,0],q[...,1])
    def lining(q):   # the inside of the cape
        o=m(LIN[t])*np.ones(q.shape[:-1],int)
        if t in(3,5):
            for i in range(26):
                g=np.random.default_rng(100+i);px,py=g.uniform(-10,10),g.uniform(-26,0);o=WH((np.abs(q[...,0]-px)<.26)&(np.abs(q[...,1]-py)<.26),m('g_vio' if t==3 else 'g_white'),o)
        if t==4:o=WH(q[...,1]<-L*.72+2.2*np.sin(q[...,0]*1.7),m('fl2'),o)
        return o
    if t==0:   # leaves laid like shingles, a leaf-point hem
        def mat(q,d):
            x,y=q[...,0],-q[...,1]+1.2;H_,W_=3.4,4.0;o=m('lf0')*np.ones(x.shape,int);rw=np.floor(y/H_)
            for k in(0,1):   # rows of pointed leaves, each row lying over the one below
                r=rw-k;off=(r%2)*W_/2;ii=np.floor((x+off)/W_);gx=(x+off)-(ii+.5)*W_;gy=(y-r*H_)/6.4;w=2.15*np.clip(1-gy**2.2,0,1)**.8;on=(np.abs(gx)<w)&(gy<1)
                h=np.sin(ii*12.9+r*78.2)*43758.5;h=h-np.floor(h);c=WH(h<.45,m('lf1'),WH(h<.93,m('leaf'),m('lf2')));c=WH((np.abs(gx)<.22)&(gy<.86),m('moss'),c);c=WH(np.abs(gx)>w-.38,m('leafD'),c);o=WH(on,c,o) if k==0 else WH(on,c,o)
            out=o
            return WH(inner(q),lining(q),out)
        hem=[(1-2*i/14,(2.6 if i%2 else -.2)+.5*np.sin(i*2.3)) for i in range(15)];return dict(box=box,wt=6.2,wb=11.2,mat=mat,hem=hem,curl=2.6)
    if t==1:   # knitted mountains with fog rolling up from the hem
        def mat(q,d):
            x,y=q[...,0],-q[...,1];z=np.abs(((x/2.2)%2)-1)
            r1=11.0+1.5*np.abs(((x+3)/6.0%2)-1)*4.2-3.2+.5*np.sin(x*2.1);r2=15.0+np.abs(((x-1.5)/4.6%2)-1)*4.6-2.0
            o=m('fogs')*np.ones(x.shape,int);o=WH(y>r1,m('fogm'),o);o=WH((y>r1)&(y<r1+1.5+.7*np.sin(x*3.1)),m('page'),o);o=WH(y>r2,m('slate'),o);o=WH((y>r2)&(y<r2+1.2+.6*np.sin(x*3.7)),m('page'),o)
            f=20.4+1.0*np.sin(x*.8)+.7*np.sin(x*1.9+1);o=WH(y>f,m('fogc'),o);o=WH((y>f-2.0)&(y<f-1.2+.4*np.sin(x*1.3))&(np.sin(x*.6+1)>.1),m('fogc'),o)
            b=np.abs(y-6.3-1.0*z);o=WH((b<.42)|(np.abs(y-8.1-1.0*z)<.3),m('must'),o);o=WH((np.abs(y-3.6)<.3),m('page'),o);return WH(inner(q),lining(q),o)
        return dict(box=box,wt=6.4,wb=10.8,mat=mat,hem=[(u,.5*np.sin(u*9)) for u in np.linspace(1,-1,21)],curl=2.8,amp=1.0)
    if t==2:   # silk web over deep teal, scalloped where the threads meet the hem
        n=8;an=np.linspace(-1,1,n+1)
        def mat(q,d):
            x,y=q[...,0],q[...,1]+10.5;r=np.hypot(x,y)+.01;N=14;a=np.arctan2(y,x)/(2*np.pi)*N;fr=a-np.floor(a);k=np.abs(a-np.round(a))/N*2*np.pi*r;rr=(r+1.9*4*fr*(1-fr)*np.clip(r/9,.25,1.6))/2.75;e=np.abs(rr-np.round(rr))*2.75
            o=WH(np.sin(r*.55-1)>0,m('webt'),m('webd'));o=WH((k<.24)|((e<.25)&(rr>.6)),m('webs'),o);kn=(k<.55)&(e<.55)&(rr>1.4)&((np.round(a)*3+np.round(rr)*2)%5<1.5);o=WH(kn,m('g_blue'),o)
            return WH(inner(q),lining(q),WH(d>-.5,m('webs'),o))
        hem=[]
        for i in range(n):
            for v in np.linspace(0,1,6)[:-1]:hem.append((1-2*(i+v)/n,1.6-4*v*(1-v)*2.2))
        hem.append((-1,1.6));return dict(box=box,wt=6.2,wb=11.0,mat=mat,hem=hem,curl=2.6)
    if t==3:   # a black hole in torn purple-black cloth
        def mat(q,d):
            x,y=q[...,0],q[...,1]+13.2;r=np.hypot(x,y*.92)+.01;a=np.arctan2(y,x);sw_=np.sin(2*a+7.2*np.log(r+.6)+.5*np.sin(a*3));o=m('voidk')*np.ones(x.shape,int)
            o=WH((sw_>.15)&(r<13.5),m('voidp'),o);o=WH((sw_>.80)&(r<11),m('vcape'),o);o=WH(np.abs(r-3.9-.3*np.sin(a*5))<.62,m('g_vio'),o);o=WH(np.abs(r-3.2)<.34,m('g_white'),o);o=WH(r<3.0,m('voidk'),o)
            for i in range(22):
                g=np.random.default_rng(i);px,py=g.uniform(-9,9),g.uniform(-13,11);o=WH((np.abs(x-px)<.26)&(np.abs(y-py)<.26)&(r>5),m('g_vio'),o)
            return WH(inner(q),lining(q),WH(d>-.42,m('voidp'),o))
        g=np.random.default_rng(5);hem=[(1-2*i/22,(g.uniform(2.4,4.8) if i%2 else g.uniform(-3.4,-.6))) for i in range(23)];return dict(box=box,wt=6.0,wb=11.4,mat=mat,hem=hem,curl=2.4,amp=1.1,wave=.8)
    if t==4:   # flames climbing from a burning hem
        def fl(x,y,s,h,k):
            n=np.floor(x/s+.5*k);c=(n+.5-.5*k)*s;hh=np.sin(n*37.7+k*11.3)*4375.5;hh=hh-np.floor(hh);tp=h*(.62+.55*hh);v=np.clip(1-y/tp,0,1);lean=.9*np.sin(y*.55+n*1.7);return (y<tp)&(np.abs(x-c-lean*(1-v))<s*.62*np.sqrt(v)*(.75+.35*np.sin(v*3)))
        def mat(q,d):
            x,y=q[...,0],q[...,1]+L+3.;o=m('fl0')*np.ones(x.shape,int);o=WH(fl(x,y,4.6,25,0)|fl(x,y,4.6,21,1),m('fl1'),o);o=WH(fl(x,y,3.6,17,0)|fl(x,y,3.6,14,1),m('fl2'),o);o=WH(fl(x,y,2.8,10,1)|fl(x,y,2.8,8,0),m('fl3'),o)
            for i in range(16):
                g=np.random.default_rng(40+i);px,py=g.uniform(-7,7),g.uniform(15,27);o=WH((np.abs(x-px)+np.abs(y-py)<.42),m('g_sun'),o) if 'g_sun' in ID else o
            return WH(inner(q),lining(q),WH((d>-.5)&(y>9),m('fl2'),o))
        g=np.random.default_rng(9);hem=[]
        for i in range(8):
            a=1-2*i/8;l=g.uniform(2.6,4.8);hem+=[(a,-1.2),(a-.05,l*.45),(a-.155,l),(a-.17,l*.5),(a-.215,-.2)]
        hem.append((-1,-1.2));return dict(box=box,wt=6.2,wb=11.2,mat=mat,hem=hem,curl=2.5,amp=1.1,wave=.5)
    if t==5:   # a spiral galaxy turning in deep space
        g=np.random.default_rng(3);S_=[(g.uniform(-11,11),g.uniform(-27,0),g.uniform(.2,.34)) for _ in range(70)];Bg=[(g.uniform(-8.6,8.6),g.uniform(-26,-1.5)) for _ in range(7)]
        def mat(q,d):
            x0,y0=q[...,0],q[...,1]+13.4;c,s=np.cos(.45),np.sin(.45);x,y=x0*c+y0*s,(-x0*s+y0*c)*1.45;r=np.hypot(x,y)+.01;a=np.arctan2(y,x);arm=np.cos(2*(a-1.9*np.log(r+.35)))+.30*np.sin(x0*1.7+y0*2.3)
            cl=np.sin(x0*.42+1.2*np.sin(y0*.31))+np.sin(y0*.5+1.1*np.sin(x0*.37+2));o=WH(cl>.55,m('gal1'),m('gal0'));f=1-r/11.5
            o=WH((arm>.10-.2*f)&(f>0),m('gal1'),o);o=WH((arm>.52-.35*f)&(f>.06),m('gal2'),o);o=WH((arm>.86-.45*f)&(f>.26),m('gal3'),o);o=WH(r<2.6,m('gal3'),o);o=WH(r<1.5,m('g_white'),o)
            for px,py,w in S_:o=WH((np.abs(q[...,0]-px)<w)&(np.abs(q[...,1]-py)<w)&(r>3),m('g_white'),o)
            for px,py in Bg:o=WH((np.abs(q[...,0]-px)*np.abs(q[...,1]-py)<.09)&(np.abs(q[...,0]-px)<1.0)&(np.abs(q[...,1]-py)<1.0),m('g_star') if 'g_star' in ID else m('starg'),o)
            return WH(inner(q),lining(q),WH(d>-.55,m('starg'),o))
        hem=[(1-2*i/12,(2.4 if i%2 else -.4)*(1.25-.5*abs(1-2*i/12))+.6) for i in range(13)];return dict(box=box,wt=6.2,wb=11.2,mat=mat,hem=hem,curl=2.6)
def extras(t,at,R,top,FC):   # collars, clasps, sparks: at(x,y,out) is a point on the cape, FC(x,y,z) a point near the neck
    o=[];nb=lambda v:R@nrm(V(*v))
    if t==0:
        for i,x in enumerate(np.linspace(-6.4,6.4,8)):o.append(leaf(at(x,.7,.7),nb((x*.10,-1,.35)),nb((x*.05,.35,1)),5.6,2.1,['lf1','leaf','lf0'][i%3],'moss',.03))
        for x,y in((-3.0,-2.2),(-2.0,-3.2),(4.4,-2.6)):o.append(E(at(x,y,1.0),.85,m('rose')))
    if t==1:o+=[tube([at(x,.9,.4),at(x*1.05,-.6,1.7),at(x*1.12,-2.6-.5*(i%2),1.2)],[1.5,1.25,.15],'page' if i%2 else 'wool',4) for i,x in enumerate(np.linspace(-6.8,6.8,13))]
    if t==2:
        for i in range(9):u=1-2*i/8;p=at(u*10.8,-L-1.7,.2);o+=[C(p,p+V(0,-1.0,0),.16,.16,m('webs')),E(p+V(0,-1.7,0),(.62,.85,.62),m('crystal'))]
        o+=[at_ for at_ in [E(at(x,.4,.7),(.75,.75,.6),m('crystal')) for x in(-5.4,-2.7,0,2.7,5.4)]]
    if t==3:
        g=np.random.default_rng(8)
        for i in range(11):
            x=g.uniform(-10.5,10.5);p=at(x,-L-g.uniform(3.2,6.2),g.uniform(0,1.2));r=g.uniform(.45,.95);o.append(plate(p,R@rot(0,0,g.uniform(0,90)),[(-r,-r*.7),(r*.8,-r),(r,r*.6),(-r*.5,r)],.3,'voidp' if i%3 else 'vglow'))
        for x in(-6.6,-3.4,3.4,6.6):o.append(spike(at(x,-.2,.2),nb((x*.10,1,.55)),3.6,.85,'voidp',(0,0,0)))
    if t==4:
        g=np.random.default_rng(6)
        for i in range(9):x=g.uniform(-11,11);p=at(x,-g.uniform(3,L),g.uniform(1.0,2.4));o.append(plate(p,R@rot(0,0,45),[(-.42,-.42),(.42,-.42),(.42,.42),(-.42,.42)],.3,'g_sun' if 'g_sun' in ID else 'fl2'))
        for i,x in enumerate(np.linspace(-6.2,6.2,7)):o+=tube([at(x,-.8,.5),at(x*1.04,1.0,1.1),at(x*1.08+(.5 if i%2 else -.4),2.6+.8*(i%2),1.4)],[1.15,.85,.08],'fl1' if i%2 else 'fl2',5)
    if t==5:
        g=np.random.default_rng(2)
        for i in range(8):x=g.uniform(-11,11);p=at(x,-L-g.uniform(2.6,5.2),.5);r=g.uniform(.8,1.5);o.append(plate(p,R,star_poly(4,r,r*.34),.3,'starg'))
        o+=[plate(at(x,.4,.8),R@rot(0,0,x*4),star_poly(5,1.5,.66),.4,'starg') for x in(-5.2,-2.6,0,2.6,5.2)]
    cm={0:'rose',1:'steel',2:'crystal',3:'vglow',4:'sun',5:'starg'}[t];cd={0:'lf1',1:'steelD' if 'steelD' in ID else 'steel',2:'brass',3:'vtrim',4:'gold',5:'gold'}[t]
    if FC:
        a,b=FC(-1),FC(1);o+=[E(a,(1.25,1.25,.9),m(cd)),E(b,(1.25,1.25,.9),m(cd)),E(a+V(0,0,.7),(.75,.75,.6),m(cm)),E(b+V(0,0,.7),(.75,.75,.6),m(cm))];mid=(a+b)/2+V(0,-1.1,.5);o+=[C(a,mid,.36,.36,m(cd)),C(mid,b,.36,.36,m(cd))]
    return o
def hang(t,top,R,FC=None):
    s=shapes(t);pl_,bend=sheet(R,top,s['wt'],s['wb'],s['mat'],s['hem'],s.get('amp',.9),s['curl'],wave=s.get('wave',0));s['box']['bend']=bend
    at=lambda x,y,out=0:top+R@V(x,y,float(bend(np.array(float(x)),np.array(float(y))))+out)
    return flat_([pl_]+extras(t,at,R,top,FC))
def capeof(f,t,flare=8.,z0=-4.2,side=5.):
    f.cur='cape';top=f.top+V(0,-1.0,z0);d=nrm(V(.0,L*.96,flare)-f.cam((-1,0,0))*side);R=frame(d,V(0,0,-1));fc=lambda k:f.top+V(k*2.9,-1.9,4.6);f.a(hang(t,top,R,fc))
def job(a):
    cls,t,kind,yaw,ss=a;md={'melee':am,'ranged':ar,'magic':ag}[cls];RAMP[m('hp')]=MATS[['copper','dam','tung','vsteel','aeth','starm'][t] if kind=='sword' else WOOD[t]]
    def w(f):hero.held(f,kind,t);capeof(f,t)
    w.sh=kind not in hero.NOSH;f=md.make(t,False,weapon=w);W,H=340,290
    if yaw!=f.yaw:f.yaw=yaw
    im=base.finish(f,None,W=W,H=H,ss=ss);bx=im.getbbox();n=f'cape-{cls}-{t+1}-{kind}'+('' if yaw==38 else '-back');im.crop(bx).save(f'out/{n}.png');return f'{cls}-{t+1}-{kind}'+('' if yaw==38 else '-back'),W//2-bx[0]
def icon(t):
    R=frame(V(0,1,0),V(0,0,1));(im,),_=shoot(hang(t,V(0,13,0),R),yaw=-10,W=150,H=150,ss=4,scale=2.05,tilt=4);im.crop(im.getbbox()).save(f'out/capeicon-{t+1}.png')
def alone(a):
    t,ss=a;R=frame(V(0,1,0),V(0,0,1));(im,),_=shoot(hang(t,V(0,13,0),R),yaw=-14,W=230,H=230,ss=ss,scale=4.2,tilt=4);im.crop(im.getbbox()).save(f'out/cape-alone-{t+1}.png')
if __name__=='__main__':
    T=[int(c)-1 for c in sys.argv[1]];ss=int(sys.argv[2]);what=sys.argv[3] if len(sys.argv)>3 else 'test'
    with Pool(4) as p:
        if what=='main':p.map(alone,[(t,ss) for t in T],chunksize=1);p.map(icon,T,chunksize=1)
        if what=='test':J=[('melee',t,'sword',y,ss) for t in T for y in(38,205)]
        elif what=='main':J=[(c,t,hero.KIND[c][0],38,ss) for t in T for c in hero.KIND]+[(c,t,hero.KIND[c][0],205,ss) for t in T for c in hero.KIND]
        else:J=[(c,t,k,38,ss) for t in T for c in hero.KIND for k in hero.KIND[c][1:]]
        r=dict(p.map(job,J,chunksize=1))
    fn='out/cape-ax.json';old=json.load(open(fn)) if os.path.exists(fn) else {};old.update(r);json.dump(old,open(fn,'w'))
