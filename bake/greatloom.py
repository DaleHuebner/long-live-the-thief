"""greatloom.py: the Great Loom of the Loomdeep, its row of spools and the weaver's bench. The picture on it is drawn here, one stitch per cell. Units: 1 = 4 cm, a person is 45 tall."""
import sys;W_=sys.argv[1:];sys.argv=sys.argv[:1]
import props,gates   # gates empties the list of things to bake
from props import *
from gates import job as job_
from PIL import Image,ImageDraw
CW,CH,ST_=124,56,1.95   # stitches across and up, and how large one is
COL={0:None,1:'navy',2:'night',3:'purple',4:'moss',5:'leafD',6:'redD',7:'red',8:'xhair',9:'sand',10:'starg',11:'g_star',12:'white',13:'plankD',14:'g_lamp',15:'teal',16:'thread',17:'gold',18:'roofB',19:'furD'}
def picture():   # a thief runs over the hills at night and holds a star up; the right side is not woven yet
    k_=8;im=Image.new('P',(CW*k_,CH*k_),1);d=ImageDraw.Draw(im);R=lambda L:[(x*k_,(CH-y)*k_) for x,y in L]
    d.rectangle((0,0,CW*k_,CH*k_),fill=1);d.polygon(R([(0,56),(0,40),(30,44),(70,36),(124,42),(124,56)]),fill=2)
    ci=lambda x,y,r,c:d.ellipse(((x-r)*k_,(CH-y-r)*k_,(x+r)*k_,(CH-y+r)*k_),fill=c)
    ci(16,44,6.5,9);ci(19,45.6,5.6,2)   # the moon
    for x,y in((30,50),(40,41),(8,30),(27,33),(68,50),(86,46),(100,38),(47,51),(94,52),(76,30),(6,50),(110,30)):d.rectangle((x*k_,(CH-y)*k_,(x+1)*k_-1,(CH-y+1)*k_-1),fill=12)
    d.polygon(R([(0,0),(0,17),(16,22),(34,16),(56,11),(80,15),(104,21),(124,17),(124,0)]),fill=3)
    for x,y,w,h in((6,17,9,8),(17,19,7,7),(88,15,10,8),(101,18,8,7)):   # houses with light in the window
        d.rectangle((x*k_,(CH-y-h)*k_,(x+w)*k_,(CH-y+3)*k_),fill=13);d.polygon(R([(x-1.5,y+h),(x+w/2,y+h+5),(x+w+1.5,y+h)]),fill=18);d.rectangle(((x+w/2-1)*k_,(CH-y-5)*k_,(x+w/2+1)*k_,(CH-y-2)*k_),fill=14)
    d.polygon(R([(0,0),(0,9),(24,12),(52,8),(80,9),(100,12),(124,9),(124,0)]),fill=5);d.polygon(R([(0,0),(0,4),(40,7),(80,5),(124,7),(124,0)]),fill=4)
    L=lambda pts,w,c:(d.line(R(pts),fill=c,width=int(w*k_),joint='curve'),[ci(x,y,w/2,c) for x,y in pts])
    d.polygon(R([(56,34),(50,33),(40,36),(29,33),(34,29),(27,25),(37,24),(34,19),(46,21),(54,22)]),fill=6)   # the cape flies behind
    d.polygon(R([(56,33),(49,31),(40,33),(36,30),(44,28),(40,24),(52,24)]),fill=7)
    L([(53,22),(47,17),(40,17.5),(37,14)],3.6,19);L([(37,14),(35,15.4)],3.,13)   # legs
    L([(55,22),(63,19),(63,12)],3.8,19);L([(63,12),(66.5,11.6)],3.,13)
    d.polygon(R([(51,34),(60,34),(59,21),(50,21)]),fill=15);d.rectangle((50.5*k_,(CH-24.4)*k_,59.4*k_,(CH-22.6)*k_),fill=17)
    L([(52,31),(46,28),(47,23.6)],3.,7);ci(47,23,1.7,9)   # the arm behind
    L([(58,32),(64,35),(69,39)],3.2,7);ci(69.8,40,2.,9)   # the arm that holds the star
    ci(57,39.5,5.6,6);d.polygon(R([(52,43),(46,40),(53,36)]),fill=6);ci(59,39,3.7,9);d.rectangle((60*k_,(CH-40.4)*k_,61.2*k_,(CH-38.8)*k_),fill=2)   # hood and face
    a=star_poly(5,8.2,3.7);d.polygon(R([(73+x,45.6+y*.98) for x,y in star_poly(5,8.6,4.)]),fill=10);d.polygon(R([(73+x,45.6+y) for x,y in star_poly(5,5.4,2.6)]),fill=11)
    a=np.array(im);o=np.zeros((CH,CW),int)
    for y in range(CH):
        for x in range(CW):q=a[y*k_:(y+1)*k_,x*k_:(x+1)*k_].ravel();o[CH-1-y,x]=np.bincount(q).argmax()
    o[:2]=17;o[2]=6;o[:,:2]=17;o[:,2]=6;o[3:5,3::6]=17
    g=G(5)
    for x in range(CW):   # how far each part is woven: all of the thief, then lower and lower
        h=CH if x<84 else int(CH-(x-84)*1.02-3*(x%9<4)+g.randint(2))
        o[max(h,7):,x]=0
    return o
def cloth(z):
    o=picture();P_=[];by={}
    for y in range(CH):
        x=0
        while x<CW:
            c_=o[y,x];x1=x
            while x1<CW and o[y,x1]==c_ and x1-x<14:x1+=1
            if c_:by.setdefault(c_,[]).append((x,x1,y))
            x=x1
    for c_,L_ in by.items():
        v=[];n=[];f=[];sh=[]
        for x0,x1,y in L_:
            X0,X1,Y0,Y1=[q*ST_ for q in(x0-CW/2,x1-CW/2,y,y+1)];i=len(v);w=.5*np.sin(y*.9);v+=[V(X0,Y0,w),V(X1,Y0,w),V(X1,Y1,w+.25),V(X0,Y1,w+.25)];n+=[V(0,.35+.25*(y%2),1)]*4;f+=[[i,i+2,i+1],[i,i+3,i+2]];sh+=[.86+.14*(y%2)]*4
        n=[nrm(q) for q in n];P_.append(raw(V(0,36,z),np.array(v),np.array(n),np.array(f),COL[c_],np.array(sh)))
    return P_,o
def web(cx,cy,z,R,seed):
    g=G(seed);n=9;A=[2*np.pi*(j+g.uniform(-.2,.2))/n for j in range(n)];rr=[R*g.uniform(.85,1.1) for _ in A];P_=[c((cx,cy,z),(cx+r*np.cos(a),cy+r*np.sin(a),z),.9,'thread') for a,r in zip(A,rr)]
    for q in(.28,.52,.78):
        for j in range(n):a,b_=A[j],A[(j+1)%n];ra,rb=rr[j]*q,rr[(j+1)%n]*q;m_=((np.cos(a)*ra+np.cos(b_)*rb)*.46,(np.sin(a)*ra+np.sin(b_)*rb)*.46);P_+=[c((cx+ra*np.cos(a),cy+ra*np.sin(a),z),(cx+m_[0],cy+m_[1],z),.6,'thread'),c((cx+m_[0],cy+m_[1],z),(cx+rb*np.cos(b_),cy+rb*np.sin(b_),z),.6,'thread')]
    return P_
def wheel(x,y,z,R,n=8):return [torus(V(x,y,z),R,2.6,'brass',(1,0,0))]+[c((x,y,z),(x,y+R*np.cos(t),z+R*np.sin(t)),1.5,'brass') for t in np.arange(n)*2*np.pi/n]+[E(V(x,y,z),(4,5,5),m('gold'))]+[b(x,y+(R+3)*np.cos(t),z+(R+3)*np.sin(t),4,4.6,4.6,'brass',.8,RX(-np.degrees(t))) for t in np.arange(n)*2*np.pi/n+.39]
def loom():
    P_,o=cloth(4);HX=CW/2*ST_
    for s in(-1,1):
        P_+=[b(s*138,82,0,17,164,20,'plankD',2),b(s*138,4,4,26,9,62,'plankD',2),b(s*138,164,0,24,12,27,'plank',2),b(s*138,22,0,21,6,24,'brass',1),b(s*138,142,0,21,6,24,'brass',1)]
        P_+=[C(V(s*138,10,30),V(s*138,60,8),4.4,3.6,m('plank')),shard(V(s*138,169,0),V(0,1,0),24,8,'crystal'),P(V(s*138,96,10.6),RZ(45),14,lambda q:np.max(np.abs(q)-np.array([6,6,1.4]),-1),m('brass'),.8),E(V(s*138,96,12.2),(3.6,3.6,1.6),m('g_blue'))]
        P_+=wheel(s*153,40,2,20)+wheel(s*152,150,0,13,6)
    P_+=[c((-131,154,0),(131,154,0),7,'plank'),k((0,0,0),(0,1,0),1,1,'plank')][:1]+[c((-HX,154,0),(HX,154,0),10.5,'silkD')]+[P(V(x,154,0),None,13,lambda q:np.hypot(np.hypot(q[...,1],q[...,2])-10.4,q[...,0])-1.2,m('thread' if j%2 else 'silk'),.8) for j,x in enumerate(np.arange(-HX+4,HX,13))]
    P_+=[c((-131,28,3),(131,28,3),7,'plank'),c((-HX,28,3),(HX,28,3),9.5,'redD'),c((-HX,28,8),(HX,28,8),6.4,'gold')]
    top=lambda x:36+ST_*max([y+1 for y in range(CH) if o[y,min(CW-1,max(0,int(x/ST_+CW/2)))]]+[0])
    for x in np.arange(-HX+2,HX,4.6):P_.append(c((x,top(x)-1,3.2),(x,150,6),.62,'silk' if int(x)%3 else 'thread'))
    # the bar with the loops, the comb that hangs over the weave, and the shuttle, still in the threads
    P_+=[b(0,132 if 0 else 147,9,2*HX+6,4,4,'plank',1)]
    P_+=[b((84-CW/2)*ST_+45,100,9,92,5,5,'plank',1.2)]+[c((x,100,9),(x,88,8),.7,'bone') for x in np.arange((84-CW/2)*ST_+3,(84-CW/2)*ST_+88,4.6)]+[c((x,102,9),(x*.98,146,9),.9,'ropeC') for x in((84-CW/2)*ST_+6,(84-CW/2)*ST_+84)]
    sx,sy=(100-CW/2)*ST_,top((100-CW/2)*ST_)+5;P_+=[E(V(sx,sy,9),(13,3.6,3.4),m('gold')),E(V(sx,sy,11.6),(7,2,1.8),m('thread'))]+tube([(sx-12,sy,9),(sx-24,sy+2,10),(sx-34,sy-7,7)],[.8,.8],'thread',6)
    # threads that run off into the webs on the walls
    for s,cx,cy,R in((-1,-238,58,46),(1,226,92,40)):
        P_+=web(cx,cy,-2,R,int(5+s))
        for j,(y0,dx,dy) in enumerate(((168,0,0),(154,-14*s,18),(150,10*s,30),(100,-20*s,-6),(62,-30*s,-20))):P_+=tube([(s*146,y0,2),(s*(146+abs(cx+dx-s*146)*.5),(y0+cy+dy)/2-10-j,1),(cx+dx,cy+dy,-1)],[.95,.95],'thread',7)
    P_+=[b(0,166,-1,262,6,14,'plankD',1.6)]
    return P_
def spoolrow():   # five colors in a row on a low shelf
    P_=[b(0,9,0,112,4,25,'plank',1),b(0,2.4,0,112,3,25,'plankD',1)]+[b(x,6,0,5,12,24,'plankD',1) for x in(-52,0,52)]
    for j,q in enumerate(('red','gold','thread','silk','purple')):
        x=-44+j*22;P_+=[k((x,13.4,1),(x,11,1),9.4,9.4,'plank'),k((x,38,1),(x,35.6,1),9.4,9.4,'plank'),k((x,35.6,1),(x,13.4,1),7.4,7.4,q)]+[torus(V(x,y,1),7.4,.9,q) for y in(17,22,27,32)]+[c((x,38,1),(x,42,1),2.,'brass')]
    return P_
def loombench():return [b(0,17,0,88,4.4,20,'plank',1.6),b(0,20.6,0,76,4,17,'purple',1.8)]+[b(s*36,8,0,6,16,17,'plankD',1.2) for s in(-1,1)]+[b(0,6,0,70,3.4,3.4,'plankD',.8)]+[e(20,25,1,5,'red'),e(29,24.4,3,4,'thread')]+tube([(20,24,5),(30,20,12),(33,8,13),(40,1,18)],[.7,.7],'red',8)
J.clear();J.update(greatloom=(loom,(),(158,15)),spoolrow=(spoolrow,(),(57,13)),loombench=(loombench,(),(45,10)))
if __name__=='__main__':
    o=picture();sc=8;Image.fromarray(np.kron(o,np.ones((sc,sc))).astype(np.uint8)[::-1]*13).save('/tmp/pic.png')
    for n in J:print(*job_(n),flush=True)
