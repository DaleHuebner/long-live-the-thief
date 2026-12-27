# third set of the big two-handed weapons: midnight metal, moon silver and star gold. Same lengths and grips as the first set
import sys
from wp import *
reg({'nitA':['#080a22','#121a48','#22347c','#4562b8','#93b0ee'],'nitB':['#05061a','#0c1034','#182356','#2d4088','#5f7cc4'],'nitC':['#05061a','#0b0f34','#152052','#243a80','#4a68b8'],'moonW':['#56618e','#8f9fc8','#c6d3ee','#eef4ff','#ffffff'],
 'gildW':['#6a4418','#b67e2a','#eec052','#ffe69a','#fffbe0'],'g_w1':['#fff3b8'],'g_w2':['#ffffff'],'g_w3':['#8fdcff'],'g_w4':['#a48cff']},('nitA','nitB','nitC','moonW','gildW'))
def stars_on(x,y,s=2.7,big=.24):   # little lights scattered over the metal
    i,j=np.floor(x/s),np.floor(y/s);h=np.abs(np.sin(i*127.1+j*311.7)*43758.5)%1;h2=np.abs(np.sin(i*269.5+j*183.3)*43758.5)%1
    dx,dy=np.abs(x-(i+.25+.5*h)*s),np.abs(y-(j+.25+.5*h2)*s);r=big*(.7+1.2*h2)
    return (h>.42)&((dx+dy<r*1.5)|((dx<.13)&(dy<r*2.6))|((dy<.13)&(dx<r*2.6)))
def star(c,R,r=None,n=4,mat='gildW',th=.55,ph=90,N_=None,gem=None):   # a pointed star with a raised middle
    r=r or R*.30;c=np.asarray(c,float);Rm=I3 if N_ is None else frame((0,1,0),N_)
    o=[plate(c,Rm,star_poly(n,R,r,ph),th,mat),E(c+Rm[:,2]*th*.5,(r*1.05,r*1.05,th*1.5),m(mat),Rm)]
    if gem:o.append(E(c+Rm[:,2]*th*1.5,(r*.72,r*.72,r*.6),m(gem),Rm))
    return o
def hang(a,l,R=1.7):   # a small star on a thread
    a=np.asarray(a,float);b=a+V(0,-l,0);return [C(a,b,.17,.17,m('gildW'))]+star(b+V(0,-R,0),R,R*.42,5,'g_w1',.4)
def pole(y0,y1,r=1.0,a0=0.):   # midnight wood with a thread of gold that winds round it
    o=[C((0,y0,0),(0,y1,0),r,r,lambda q:WH(np.abs((np.arctan2(q[...,2],q[...,0])-q[...,1]*.40+a0+np.pi)%(2*np.pi)-np.pi)<.34,m('gildW'),m('nitB')))]
    return o
def band(y,r=1.55,h=.7,mat='gildW'):return [C((0,y-h,0),(0,y+h,0),r,r,m(mat))]
def foot(y):return band(y+1.4,1.65,.55)+[shard((0,y+.8,0),(0,-1,0),7.4,1.7,'moonW',Z)]+[spike((k*1.1,y+1.2,0),V(k,-.5,0),2.6,.6,'gildW',(0,-.6,0)) for k in(-1,1)]
def grip_(y0,y1,r):return [C((0,y0,0),(0,y1,0),r,r,lambda q:WH(np.sin(q[...,1]*3.6)>-.55,m('nitA'),m('moonW')))]
def scythe3():
    o=pole(-24,23)+grip_(-14,5,1.08)+band(-6.6)+band(5.6)+band(14)+foot(-23.4)
    out=curve([(-2.6,21.6),(-2.0,31.6),(8.0,37.6),(20.5,36.4),(31.5,28.4),(37.0,17.0),(36.4,4.0)],44);inn=curve([(36.4,4.0),(32.4,14.6),(25.4,21.4),(16.6,23.6),(8.6,22.0),(2.8,17.6)],32)
    cons=[(4.0,27.6),(9.6,31.6),(14.6,28.6),(20.8,31.2),(26.4,26.0),(30.6,20.6)]   # a constellation over the blade
    def mt(q,d):
        x,y=q[...,0]+15,q[...,1]+22;e=poly_dist(x,y,inn);s=poly_dist(x,y,out);l=poly_dist(x,y,cons);p=np.min([np.hypot(x-a,y-b) for a,b in cons],0)
        return WH(e<.60,m('g_w2'),WH(e<2.3,m('moonW'),WH(e<2.8,m('gildW'),WH(s<1.0,m('gildW'),WH(p<.62,m('g_w2'),WH(l<.17,m('g_w3'),WH(stars_on(x,y),m('g_w1'),WH(s<4.6,m('nitB'),m('nitA')))))))))
    zb=lambda x:-.0035*x*x;o.append(plate((15,22,0),I3,[(x-15,y-22) for x,y in out[:-1]+inn[:-1]],.7,mt,lambda x,y:-.0035*(x+15)**2+0*y))
    b=curve([(-1.0,28.0),(-7.4,30.6),(-13.4,26.6),(-15.0,18.4)],14)+curve([(-15.0,18.4),(-11.0,22.6),(-6.6,22.8),(-2.0,19.6)],12)   # a small moon on the other side
    o.append(plate((-7,24,0),I3,[(x+7,y-24) for x,y in b[:-1]],.6,lambda q,d:(lambda t_,l_:WH(t_<.9,m('gildW'),WH(l_<1.3,m('moonW'),m('nitA'))))(poly_dist(q[...,0]-7,q[...,1]+24,b[:15]),poly_dist(q[...,0]-7,q[...,1]+24,b[15:]))))
    for x,y,R in((8.8,38.6,2.9),(21.2,37.6,2.4),(31.8,29.4,1.9)):o+=star((x,y+.6,zb(x)),R,R*.28,4,'gildW',.4)
    o+=star((0,23.2,1.5),5.4,1.7,8,'gildW',.7)+star((0,23.2,2.2),3.5,1.2,4,'moonW',.6,45)+[E((0,23.2,3.0),(1.5,1.5,1.0),m('g_w3')),E((-.4,23.7,3.9),(.42,)*3,m('g_w2'))]
    return flat_(o+hang((11.4,22.6,zb(11.4)+.3),4.4,1.5)+hang((19.4,22.8,zb(19.4)+.3),7.4,1.9)+hang((26.6,20.4,zb(26.6)+.3),3.4,1.3))
def crossbow3():
    o=[C((0,-15,0),(0,12,0),1.75,1.55,m('nitB')),B((0,-1,1.15),(1.45,11.5,.75),.4,m('nitA')),B((0,0,1.85),(.36,11.5,.22),.1,m('g_w3')),C((0,-10,-.6),(0,-17,-2.0),2.0,2.6,m('nitB')),plate((0,-18.8,-1.6),I3,[(-4.8,-3.0),(-3.0,.6),(0,1.6),(3.0,.6),(4.8,-3.0),(0,-1.0)],1.3,'gildW'),C((0,-6.6,-1.0),(0,-9.2,-5.8),1.05,1.25,m('nitA'))]
    o+=[C((0,-13.6,-1.4),(0,-10.4,-.8),2.4,2.2,lambda q:WH(np.sin(q[...,1]*3.6)>-.4,m('nitA'),m('moonW'))),B((0,4.2,-1.4),(1.7,3.2,1.0),.5,m('gildW'))]
    for k in(-1,1):   # each half of the bow is a wing of three comets
        for (p,w,t0) in(([(0,12.8),(7,16.8),(15.4,15.4),(21.6,9.4),(24.4,.2)],2.5,0),([(1,10.2),(7,12.2),(13.0,10.4),(17.4,5.4),(19.0,-1.2)],1.8,1),([(1.4,7.8),(5.6,8.6),(10.0,6.8),(12.8,3.0),(13.6,-1.8)],1.3,2)):
            c=curve(p,20);n=len(c);nx=[]
            for i in range(n):a=np.array(c[min(i+1,n-1)])-np.array(c[max(i-1,0)]);a=a/np.linalg.norm(a);nx.append((-a[1],a[0]))
            W=[w*np.sin(np.pi*min(1,(.12+.88*i/(n-1))))**.7*(1 if i<n-1 else 0)+.12 for i in range(n)];up=[(c[i][0]+nx[i][0]*W[i]*.75,c[i][1]+nx[i][1]*W[i]*.75) for i in range(n)];lo=[(c[i][0]-nx[i][0]*W[i]*.6,c[i][1]-nx[i][1]*W[i]*.6) for i in range(n)]
            def mt(q,d,up=up,lo=lo,k=k):
                x,y=np.abs(q[...,0]+k*11),q[...,1]+7;e=poly_dist(x,y,up);l=poly_dist(x,y,lo);return WH(e<.62,m('gildW'),WH(l<.62,m('moonW'),WH(stars_on(x,y,2.2,.2),m('g_w1'),m('nitC'))))
            o.append(plate((k*11,7,-.35*t0),I3,[(k*x-k*11,y-7) for x,y in up+lo[::-1]],.55,mt))
            if t0:o+=star((k*(c[-1][0]),c[-1][1]-.8,.1-.35*t0),1.5-.2*t0,None,4,'gildW',.4)
        o+=star((k*24.6,-.6,.2),3.3,1.0,4,'gildW',.55,90,None,'g_w2')+[C((k*24.2,0,.3),(0,-5.4,2.2),.22,.22,m('g_w2'))]+hang((k*24.6,-3.4,.2),2.2,1.2)
    o+=[C((0,-5.0,2.5),(0,15.5,2.5),.46,.46,m('moonW')),C((0,2,2.7),(0,17,2.7),.2,.95,m('g_w3'))]+star((0,18.6,2.7),4.7,1.5,5,'g_w1',.6)+[E((0,18.6,3.3),(1.2,1.2,.7),m('g_w2'))]   # the bolt is a falling star
    o+=[plate((0,-3.2,2.6),frame((0,1,0),n),[(-1.7,-2.0),(0,-.6),(1.7,-2.0),(1.7,1.0),(0,2.4),(-1.7,1.0)],.24,'moonW') for n in((0,0,1),(1,0,0))]
    mo=star_poly(20,3.1,3.0);o+=[plate((0,10.2,2.0),I3,mo,.7,lambda q,d:WH(np.hypot(q[...,0],q[...,1])>2.35,m('gildW'),WH(np.hypot(q[...,0]-1.0,q[...,1]-.5)<1.75,m('nitB'),m('moonW'))))]
    return flat_(o)
def staff3():
    t=np.linspace(0,1,41);o=[]
    for ph,mt in((0,'nitB'),(np.pi,'nitB'),(np.pi/2,'gildW')):
        rr=.42 if mt=='gildW' else .8;q=[V(np.cos(ph+u*13)*.78,-24+40*u,np.sin(ph+u*13)*.78) for u in t];o+=[C(q[i],q[i+1],rr,rr,m(mt)) for i in range(40)]
    o+=grip_(-12,4.6,1.16)+band(-5.6,2.0)+band(5.6,2.0)+foot(-23.4)+[K((0,14.0,0),(0,17.4,0),1.4,2.6,m('gildW'))];c=V(0,29.0,0)
    ro=12.2;ang=np.radians(np.linspace(62,-242,46));ot=[(np.cos(a)*ro,np.sin(a)*ro) for a in ang];ci=(0,3.3);ri=np.hypot(ot[0][0]-ci[0],ot[0][1]-ci[1]);a0=np.arctan2(ot[-1][1]-ci[1],ot[-1][0]-ci[0]);a1=np.arctan2(ot[0][1]-ci[1],ot[0][0]-ci[0])
    a0=a0-2*np.pi if a0>a1 else a0;ii=[(ci[0]+np.cos(a)*ri,ci[1]+np.sin(a)*ri) for a in np.linspace(a0+2*np.pi,a1,40)] if False else [(ci[0]+np.cos(a)*ri,ci[1]+np.sin(a)*ri) for a in np.linspace(np.pi-a1,2*np.pi+a1,40)]
    def mt(q,d):
        x,y=q[...,0],q[...,1];e=np.abs(np.hypot(x-ci[0],y-ci[1])-ri);s=np.abs(np.hypot(x,y)-ro);return WH(e<.5,m('g_w2'),WH(e<1.5,m('moonW'),WH(s<.8,m('gildW'),WH(stars_on(x,y,2.4,.22),m('g_w1'),WH(s<2.6,m('nitB'),m('nitA'))))))
    o.append(plate(c,I3,ot+ii[1:-1],.85,mt))
    o+=star(c+V(0,2.6,.6),6.2,1.9,4,'g_w1',.8)+star(c+V(0,2.6,.5),4.2,1.6,4,'gildW',.7,45)+[E(c+V(0,2.6,1.7),(1.9,1.9,1.2),m('g_w2'))]
    ax=nrm(V(.34,1,.42));o+=ring(c+V(0,2.6,0),15.4,.26,'moonW',ax,54)   # the path of three small worlds
    x_=nrm(np.cross(ax,V(.13,.2,1)));z_=np.cross(x_,ax)
    for a,r,mm in((20,1.7,'g_w3'),(150,1.35,'gildW'),(262,1.9,'nitA')):a=np.radians(a);p=c+V(0,2.6,0)+(x_*np.cos(a)+z_*np.sin(a))*15.4;o.append(E(p,(r,)*3,m(mm)))
    o+=star(V(0,17.0,2.2),2.6,.8,4,'moonW',.5)+hang((-9.0,20.6,.2),3.2,1.4)+hang((9.0,20.6,.2),5.0,1.7)
    return flat_(o)
SET={'scythe':(scythe3,-14,-26),'crossbow':(crossbow3,-16,0),'staff':(staff3,0,0)}
def job(n,ss=2,W=300):
    f,yaw,ox=SET[n];ps=f()
    if n=='crossbow':ps=xf(ps,(0,0,0),rot(0,-24,-34))
    im=paint(ps,yaw=yaw,W=W,H=W,ss=ss,ox=ox,oy=118,H0=(0,40,0));im=im.crop(im.getbbox());im.save(f'out/w3-{n}.png');return n,im.size
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as p:print(p.map(job,list(SET)))
    I=[Image.open(f'out/w3-{n}.png') for n in SET];z=3;S=Image.new('RGB',(sum(i.width for i in I)*z+80,max(i.height for i in I)*z+20),(150,154,172));x=10
    for i in I:b=i.resize((i.width*z,i.height*z),0);S.paste(b,(x,10),b);x+=b.width+30
    S.save('/tmp/w3.png');print(S.size)
