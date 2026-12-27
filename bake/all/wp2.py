# second version of the scythe: gnarled dead wood, deeper reds, blood crystals. Our own design, only the mood follows the reference
import sys
from wp import *
import wp
DARK={'blood':['#22050c','#560c18','#921a28','#c83a40','#f09a88'],'bloodD':['#14040a','#2e0810','#54101c','#7e2430','#b8484a'],'ebon':['#08070a','#151217','#29242a','#494249','#7d7378']}
def recolor():
    for n,r in DARK.items():
        MATS[n]=r;RAMP[m(n)]=r
def cx(y):return np.where(y>7,-2.7*np.sin(np.pi*np.clip((y-7)/17,0,1))**1.3,np.where(y<-8,2.4*np.sin(np.pi*np.clip((-8-y)/15,0,1))**1.2,0))
def gap(y):return .52+1.75*np.exp(-((y-13.6)/2.6)**2)+1.9*np.exp(-((y+14.6)/2.8)**2)
def root():   # two strands that twist round each other and part twice
    n=60;Y=np.linspace(-24,23,n+1);o=[];tw=lambda y:np.where(np.abs(y-13.6)<4,0,1)
    for s in(-1,1):
        a=np.pi*np.round((Y-0)/9.4)*0+Y*.36;g=gap(Y);flat=np.clip((g-.6)/1.0,0,1);xo=s*(np.cos(a)*(1-flat)*.62+flat*g);zo=s*np.sin(a)*(1-flat)*.62
        q=np.stack([cx(Y)+xo,Y,zo],1);r=.98-.18*flat+.10*np.sin(Y*1.7+s);o+=[C(q[i],q[i+1],r[i],r[i+1],m('ebon')) for i in range(n)]
        if s>0:v=q+np.stack([np.zeros(n+1),np.zeros(n+1),r*.82],1);o+=[C(v[i],v[i+1],.24,.24,m('blood')) for i in range(n) if i%9<6]
    return o
def scythe2():
    c=lambda y:float(cx(np.array(float(y))));o=root()+wrap(-6.4,5.6,1.85)
    o+=[E((c(y),y,0),(1.75,1.5,1.6),m('ebon')) for y in(8.4,18.6,-9.6,-19.6)]                      # burls where the strands meet
    o+=tube([V(c(-23),-23,0),V(.6,-26.6,0),V(-2.6,-28.6,0),V(-5.8,-27.4,0),V(-6.4,-24.6,0)],[1.35,1.5,1.25,.8,.12],'ebon',14)   # the root curls up at the foot
    o+=[shard(p,d,l,w,'blood',Z) for p,d,l,w in(((.2,-27.2,.3),(.75,-1,.1),5.4,1.25),((-2.4,-28.4,.3),(-.1,-1,.1),4.2,1.0),((2.0,8.6,.4),(1,.55,.3),4.6,1.15),((1.6,10.2,.5),(.8,1,.2),3.4,.85),((-1.7,7.6,.5),(-1,.45,.3),3.8,1.0),((1.5,-9.2,.5),(1,-.35,.3),4.2,1.05),((-1.4,-10.2,.5),(-1,-.6,.3),3.4,.9),((3.4,-19.4,.4),(1,.3,.3),3.2,.85))]
    out=curve([(-3.4,22.6),(-1.0,30.4),(6.5,34.6),(17.0,34.6),(27.0,29.8),(34.2,20.4),(37.2,7.0)],40);inn=curve([(37.2,7.0),(31.0,16.8),(23.6,22.4),(15.4,24.2),(8.0,22.4),(2.4,18.6)],30)
    notch=[(.30,(.8,3.6)),(.48,(3.0,3.4)),(.66,(3.6,1.8))]
    P_=[]
    for i,(x,y) in enumerate(out):
        P_.append((x,y))
        for t,(dx,dy) in notch:
            if i==int(t*40):P_+= [(x+dx,y+dy),(x+1.7*(1 if t<.6 else .6),y-1.2)]
    def mt(q,d):
        x,y=q[...,0]+15,q[...,1]+22;e=poly_dist(x,y,inn);s=poly_dist(x,y,out);v=np.min([poly_dist(x,y,curve(p,10)) for p in(((6.0,31.0),(8.0,27.6),(7.4,24.6)),((18.0,33.4),(19.8,29.8),(18.6,26.8),(19.4,24.6)),((28.6,27.4),(28.0,24.0),(29.2,21.4)))],0)
        return WH(e<.55,m('g_red2'),WH(e<1.15,m('g_red'),WH((s<2.1+.7*np.sin(x*1.1+y*.6))|(d>-.9)&(e>2.5),m('ebon'),WH(v<.28,m('g_red'),WH(e<4.4,m('blood'),m('bloodD'))))))
    P_=out;o+=[spike((x,y,-.0035*x*x),V(dx,dy,0),l,1.5,'ebon',(bx,0,0)) for x,y,dx,dy,l,bx in((8.6,34.0,.1,1,4.4,-1.6),(19.6,33.4,.45,1,4.8,-1.8),(30.4,25.6,.9,.6,4.2,-1.0))];o.append(plate((15,22,0),I3,[(x-15,y-22) for x,y in P_[:-1]+inn[:-1]],.66,mt,lambda x,y:-.0035*(x+15)**2+0*y))
    b=curve([(-1.0,28.2),(-5.6,30.2),(-10.2,28.0),(-13.4,22.2)],14)+curve([(-13.4,22.2),(-9.4,24.6),(-5.6,23.8),(-2.2,20.4)],12)
    o.append(plate((-7,25,0),I3,[(x+7,y-25) for x,y in b[:-1]],.6,lambda q,d:(lambda t_,l_:WH(t_<1.5,m('ebon'),WH(l_<.7,m('g_red'),m('blood'))))(poly_dist(q[...,0]-7,q[...,1]+25,b[:15]),poly_dist(q[...,0]-7,q[...,1]+25,b[15:]))))
    zb=lambda x:-.0035*x*x
    for p in ([(.5,23.6),(6.0,27.8),(12.0,31.4)],[(1.4,22),(13.0,26.8),(23.8,28.0)]):
        q=curve(p,9);L_=len(q);w=[1.35*(1-.9*i/(L_-1))+.05 for i in range(L_)];o+=[C((q[i][0],q[i][1],zb(q[i][0])+.35),(q[i+1][0],q[i+1][1],zb(q[i+1][0])+.35),w[i],w[i+1],m('ebon')) for i in range(L_-1)]
    o+=eye((-.2,23.4,1.2),2.6)+drop(36.6,2.0,1.2)+drop(31.0,10.0,.95)+drop(22.8,16.0,.8)
    return flat_(o)
if __name__=='__main__':
    recolor();im=paint(scythe2(),yaw=-14,W=300,H=290,ss=int(sys.argv[1]),ox=-26,oy=124,H0=(0,40,0));im=im.crop(im.getbbox());im.save('out/w-scythe2.png')
    a=Image.open('/mnt/project-files/design/armor-sets/game-size/scythe.png');z=5;S=Image.new('RGB',((a.width+im.width)*z+60,max(a.height,im.height)*z+20),(132,134,142));x=10
    for i in(a,im):b=i.resize((i.width*z,i.height*z),0);S.paste(b,(x,10),b);x+=b.width+30
    S.save('out/scythe-cmp.png');print(S.size)
