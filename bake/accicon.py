# accicon.py: a ring and a necklace for each of the six materials (art/ui/icons/ring-1.png to ring-6.png, neck-1.png to neck-6.png, and their sharp copies in art/ui4)
# Each ring is a band of the tier's metal with a line of its wood. Each necklace hangs on the tier's cloth and has a pendant of its metal.
# python3 accicon.py [look.png] [names such as ring-3]
import sys,os;HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE+'/all',HERE];ARGS=sys.argv[1:];sys.argv=['x']
from icons import *
from am import sunface
from ag import planet,flower
import smooth
ART=os.path.dirname(HERE)+'/game/art/'
TW=.16   # how far the band is turned up, so that its inner side shows
class Bag:   # gathers the pieces of helpers that expect a figure
    def __init__(s):s.o=[]
    def a(s,*p):s.o.extend(flat_(p))
def take(fn,*a,**k):b=Bag();fn(b,*a,**k);return b.o
def band(t,R=6.6,r=1.55,wood=.40,y=-3.2):   # a ring of the tier's metal, with a line of its wood set into the front
    M=metal(t);o=[torus((0,y,0),R,r,MT(M),(0,TW,1),1.25)]
    return o+([torus((0,y+.2,r*1.12),R,wood,WOOD[t],(0,TW,1),.8)] if wood else [])
def ring1():   # Ring a Rosie: a wreath of roses on copper
    o=band(0);T_=[(0,4.3,2.4,3.5),(-4.6,2.3,2.0,2.5),(4.6,2.3,2.0,2.5)]
    for x,y,z,r in T_:o+=[E((x,y,z),(r,r,r*.7),m('rose')),torus((x,y,z+r*.42),r*.60,r*.20,'bloom' if 0 else 'rose',Z),E((x+r*.05,y+r*.05,z+r*.62),(r*.30,r*.30,r*.2),m('rose'))]
    for p,d,l in(((-2.6,6.4,1.2),(-.7,1,0),4.2),((2.6,6.4,1.2),(.7,1,0),4.2),((-6.9,1.2,1.0),(-1,-.5,0),3.8),((6.9,1.2,1.0),(1,-.5,0),3.8)):o+=[leaf(p,V(*d),Z,l,1.5,'leaf','moss',0)]
    return o
def ring2():   # Clear as a Bell: a bell of clear glass on banded steel
    gl=lambda q:WH((np.abs(q[...,0]+1.5-.10*q[...,1])<.55)&(q[...,1]<2.4)&(q[...,1]>-2.2),m('g_white'),m('thread'))
    prof=lambda y:np.interp(y,[-4.4,-3.6,-2.2,0,2.2,3.6,4.4],[5.0,4.6,3.5,2.9,2.7,1.9,.4])
    bell=P(V(0,8.0,.6),None,7,lambda q:np.maximum((np.hypot(q[...,0],q[...,2])-prof(q[...,1]))*.72,np.abs(q[...,1])-4.4),gl,.7)
    return band(1)+[bell,torus((0,3.8,.6),4.7,.55,'steel',(0,1,0)),E((0,2.7,1.2),(1.3,1.3,1.3),m('steel')),torus((0,13.0,.6),1.3,.5,'steel',Z)]
def ring3():   # Wrapped Around Your Finger: tungsten with a glowing thread wound around it and tied in a bow
    o=band(2,6.6,1.65);y=-3.2
    for k in(-1,1):   # three close turns on each side of the knot, the rest of the band stays bare
        for i in range(3):a=np.radians(90+k*(55+13*i));d=V(np.cos(a),np.sin(a),0);o.append(torus(V(0,y,0)+d*6.6,2.1,.74,'thread',(-d[1],d[0],.10*k),1.))
    for k in(-1,1):o+=tube([(0,4.9,2.4),(k*3.8,9.4,2.6),(k*7.4,8.4,2.6),(k*5.4,5.0,2.6),(0,4.9,2.4)],[.8]*5,'thread',20)+tube([(0,4.9,2.6),(k*2.0,2.4,3.4),(k*3.0,-.6,3.6),(k*2.3,-2.4,3.6)],[.6,.6,.55,.3],'thread',9)
    return o+[E((0,4.9,3.2),(1.5,1.4,1.2),m('thread'))]
def ring4():   # Dead Ringer: a skull carved from ghostwood, with the void looking out of it
    W_='ghostw';o=band(3,wood=.62)
    for k in(-1,1):o+=[spike((k*4.3,2.2,.4),V(k*1,.75,0),4.4,1.25,'vsteel',(-k*.8,1.0,0))]
    o+=[blob([E((0,7.4,1.4),(4.7,4.3,3.9),0),B((0,3.3,2.0),(2.6,1.7,2.2),.8,0)],1.1,W_)]
    for k in(-1,1):o+=[E((k*1.95,6.8,4.75),(1.35,1.5,.9),m('night')),E((k*1.95,6.7,5.5),(.72,.8,.5),m('g_vio'))]
    o+=[E((0,4.75,5.0),(.55,.8,.5),m('night'))]+[B((x,2.6,4.15),(.16,.95,.3),.05,m('night')) for x in(-1.2,0,1.2)]
    return o
def flame(c,d,l,w,mat,sway=1.):   # a tongue of fire that starts at c and leans to one side
    d=nrm(d);s=V(-d[1],d[0],0);c=np.asarray(c,float);return tube([c,c+d*l*.35+s*w*.35*sway,c+d*l*.72-s*w*.25*sway,c+d*l+s*w*.35*sway],[w*.85,w,w*.55,.12],mat,9)
def ring5():   # Ring of Fire: pale aetherium that burns all the way around
    o=band(4,5.9,1.5,y=-1.2);c=V(0,-1.2,-1.0)
    for i in range(14):
        a=np.radians(90+360/14*i);d=V(np.cos(a),np.sin(a),0);l=(6.6 if i%2==0 else 4.4)*(1.25 if i in(0,) else 1);d2=nrm(d+V(0,.45,0))
        o+=flame(c+d*6.4,d2,l,1.55,'pouch',1 if i%2 else -1)+flame(c+d*6.4+V(0,0,1.0),d2,l*.62,1.0,'ember',1 if i%2 else -1)
    return o+take(sunface,V(0,5.0,2.2),I3,3.6,10,'g_em2','sun')
def ring6():   # Saturn Return: a planet with its own ring, on starmetal
    P_=lambda q:WH(np.abs(q[...,1]*.96+q[...,0]*.28-.9)<.62,m('nebula'),WH(np.abs(q[...,1]*.96+q[...,0]*.28+1.6)<.5,m('starg'),m('stars')))
    ax=nrm(V(.30,1,.34));o=band(5)+[E((0,7.0,1.2),(4.4,4.4,4.4),P_),torus((0,7.0,1.2),7.0,.62,'starg',ax,.5),torus((0,7.0,1.2),5.7,.34,'nebula',ax,.5),K((0,3.2,.6),(0,1.8,.6),2.4,1.9,m('starm'))]
    return o+[plate((x,y,2.2),rot(0,0,18*x),star_poly(4,r,r*.34),.4,'g_white') for x,y,r in((-6.0,12.4,1.8),)]
RINGS=[ring1,ring2,ring3,ring4,ring5,ring6]
def loop(w=7.6,top=10.4,low=-3.0):   # the cord of a necklace, from the clasp at the top around to the pendant
    return [(0,top,0),(-w*.66,top-1.2,0),(-w*1.0,top-5,0),(-w*.78,low+4,0),(0,low,0),(w*.78,low+4,0),(w*1.0,top-5,0),(w*.66,top-1.2,0),(0,top,0)]
def cord(t,r=.95,col=None,twist=True,**k):   # twisted cloth of the tier
    a,b=col or [('linen','leaf'),('woolD','must'),('silk','thread'),('vtrim','vsilk'),('emcloth','sun'),('ssilk','starg')][t];q=bez([V(*p) for p in loop(**k)],64)
    return [C(q[i],q[i+1],r,r,m(b if twist and i%4==3 else a)) for i in range(64)]
def clasp(t,top=10.4):return [K((-1.5,top,0),(1.5,top,0),1.5,1.5,MT(metal(t)),hint=(0,1,0))]
def daisy(c,r,core='sun',k=8,ph=0):
    c=np.asarray(c,float);o=[]
    for i in range(k):a=2*np.pi*(i+ph)/k;d=V(np.cos(a),np.sin(a),0);o+=[E(c+d*r*.60,(r*.42,r*.21,r*.16),m('page') if 0 else m('silk'),rot(0,0,np.degrees(a)))]
    return o+[E(c+V(0,0,r*.12),(r*.32,r*.32,r*.26),m(core))]
def neck1():   # Daisy Chain: daisies on a green stem, the biggest one with a heart of copper
    q=bez([V(*p) for p in loop(8.2,10.4,-3)],64);o=[C(q[i],q[i+1],.62,.62,m('leaf')) for i in range(64)]
    for i in(3,11,19,27,37,45,53,61):o+=daisy(q[i]+V(0,0,1.0),2.45,'sun',7,i*.3)
    for i,s in((7,1),(23,1),(41,1),(57,1)):o+=[leaf(q[i],nrm(q[i]-V(0,4,0)),Z,2.9,1.0,'leaf','moss',0)]
    return o+[leaf((k*1.6,-6.2,.2),V(k*1,-.35,0),Z,5.6,1.7,'leaf','moss',0) for k in(-1,1)]+daisy((0,-6.2,1.4),5.6,'copper',9,.25)+[torus((0,-6.2,2.3),1.9,.42,'copper',Z)]
def neck2():   # Stick Your Neck Out: a little turtle with a shell of banded steel that looks far out of it
    S_='moss';c=V(-1.0,-9.2,.4);o=cord(1,1.15,low=-1.2)+clasp(1)+[torus((-1.0,-2.6,.4),1.2,.45,'steel',Z)]
    dome=P(c,None,8,lambda q:np.maximum((np.sqrt((q[...,0]/6.0)**2+(q[...,1]/6.0)**2+(q[...,2]/4.2)**2)-1)*4.2,-q[...,1]),lambda q:WH((np.abs(np.hypot(q[...,0],q[...,1]*1.1)-3.1)<.34)|((np.hypot(q[...,0],q[...,1]*1.1)>3.1)&(np.abs(((np.arctan2(q[...,1],q[...,0])*4/np.pi+.5)%1)-.5)<.09)),m('damD'),mx(metal(1),q)),.7)
    for x,z in((-3.6,1.6),(2.8,1.6)):o+=[C(c+V(x,-.4,z),c+V(x-.2,-3.0,z),1.45,1.5,m(S_)),E(c+V(x+.4,-3.3,z+.2),(1.9,.95,1.5),m(S_))]
    o+=tube([c+V(4.4,.4,.6),c+V(7.4,.8,.8),c+V(9.2,3.6,.9),c+V(9.4,6.2,1.0)],[1.6,1.45,1.4,1.4],S_,10)+[E(c+V(10.2,7.3,1.2),(2.7,2.1,2.0),m(S_)),E(c+V(10.5,7.7,3.0),(.6,.72,.4),m('black')),spike(c+V(-5.6,-.2,.3),V(-1,-.35,0),2.8,1.0,S_)]
    return o+[dome,K(c+V(0,.55,0),c+V(0,-.75,0),6.4,6.4,m('steel'),0,0,1,.72)]
def neck3():   # Hanging by a Thread: a tungsten spider that lets itself down
    o=cord(2,.85,low=0)+clasp(2)+[C((0,0,.4),(0,-7,.4),.36,.36,m('thread'))];c=V(0,-9.4,.6)
    for k in(-1,1):
        for (a,b),(d,e) in(((3.6,3.4),(5.0,.2)),((4.8,1.6),(6.6,-2.0)),((4.6,-1.4),(6.0,-5.2)),((3.0,-3.2),(3.4,-7.0))):o+=tube([c+V(k*.9,.5,0),c+V(k*a,b,.8),c+V(k*d,e,.2)],[.52,.5,.24],'tung',8)
    return o+[E(c+V(0,-1.6,0),(2.9,3.5,2.6),m('tung')),E(c+V(0,2.0,.3),(1.9,1.8,1.7),m('tung')),plate(c+V(0,-1.8,2.35),I3,[(0,2.0),(1.3,0),(0,-2.0),(-1.3,0)],.4,'g_blue')]+[E(c+V(k*.75,2.5,1.8),.42,m('g_blue')) for k in(-1,1)]
def neck4():   # Collarbone: two bones that meet in a violet stone
    o=cord(3,.95,low=-1.0)+clasp(3)
    for k in(-1,1):
        o+=tube([(k*1.6,-3.2,1.2),(k*4.6,-2.2,1.5),(k*7.6,.8,1.3),(k*9.0,4.2,1.0)],[1.15,.9,.9,1.05],'bone',9)+[E((k*9.0,5.0,1.0),(1.25,1.1,1.1),m('bone')),E((k*10.0,4.2,1.0),(1.1,1.1,1.1),m('bone'))]
        o+=[K((k*4.0,-2.6,1.5),(k*5.4,-1.6,1.5),1.35,1.35,m('vsteel'))]
    return o+[plate((0,-5.8,1.4),I3,[(0,5.4),(3.6,1.4),(2.6,-3.0),(0,-7.0),(-2.6,-3.0),(-3.6,1.4)],1.0,'vsteel'),plate((0,-5.8,2.5),I3,[(0,3.4),(2.1,.9),(1.5,-1.8),(0,-4.4),(-1.5,-1.8),(-2.1,.9)],.6,'vglow')]
def neck5():   # Hot Under the Collar: a flame held in aetherium
    o=cord(4,1.1,low=-1.4)+clasp(4);c=V(0,-7.0,.6);o+=[torus((0,-1.9,.6),1.2,.45,'aeth',Z),torus(c,5.4,1.0,'aeth',Z)]
    for i in range(8):a=np.radians(22.5+45*i);d=V(np.cos(a),np.sin(a),0);o+=[C(c+d*6.0,c+d*8.0,.85,.12,m('sun'))]
    drop=lambda s:[(0,5.6*s),(1.5*s,2.6*s),(3.2*s,.2*s),(3.0*s,-2.4*s),(1.4*s,-4.0*s),(-1.4*s,-4.0*s),(-3.0*s,-2.4*s),(-2.8*s,.4*s),(-1.4*s,1.6*s)]
    return o+[plate(c+V(0,-.2,0),I3,[(x*1.3,y*1.0) for x,y in[(4.2*np.cos(a),4.2*np.sin(a)) for a in np.linspace(0,2*np.pi,20)[:-1]]],.4,'emclothD'),plate(c+V(0,.1,1.2),I3,drop(1.0),.7,'pouch'),plate(c+V(.1,-1.2,2.1),I3,drop(.62),.5,'ember')]
def neck6():   # Lucky Star: one big star with a piece of the night sky in the middle
    o=cord(5,1.05,low=-1.6)+clasp(5);q=bez([V(*p) for p in loop(low=-1.6)],64)
    for i in(10,20,44,54):o+=[plate(q[i]+V(0,0,1.0),I3,star_poly(5,2.3,1.0),.5,'starg')]
    c=V(0,-7.6,.6);sk=spots('nebula','g_white',18,4,.3,5)
    return o+[torus((0,-1.9,.6),1.0,.42,'starm',Z),plate(c,I3,star_poly(5,7.6,3.5),1.0,'starm'),plate(c+V(0,0,1.0),I3,star_poly(5,5.6,2.6),.5,'starg'),E(c+V(0,0,1.7),(2.3,2.3,1.1),lambda q:WH(q[...,1]+q[...,0]*.4>.3,m('ssilk'),m('nebula'))),plate(c+V(.5,.6,3.0),I3,star_poly(4,1.0,.32),.3,'g_white')]
NECKS=[neck1,neck2,neck3,neck4,neck5,neck6]
def one(n):
    k,t=n.split('-');f=(RINGS if k=='ring' else NECKS)[int(t)-1]();yaw,tl=(-14,6) if k=='ring' else (0,0)
    (im,),_=shoot(flat_(f),yaw=yaw,W=170,H=170,scale=2.0,tilt=tl);return im.crop(im.getbbox())
if __name__=='__main__':
    N=[a for a in ARGS if not a.endswith('.png')] or [f'{k}-{t}' for k in('ring','neck') for t in range(1,7)];look=[a for a in ARGS if a.endswith('.png')]
    with Pool(4) as p:I=p.map(one,N,chunksize=1)
    F=[]
    for n,im in zip(N,I):f=f'{ART}ui/icons/{n}.png';im.save(f);F.append(f)
    for f,im in zip(F,smooth.go(F)):g=f.replace('/ui/','/ui4/');im.save(g);[open(x+'.import','w').write('[remap]\n\nimporter="keep"\n') for x in(f,g)]
    if look:
        S=Image.new('RGB',(6*250,((len(N)+5)//6)*300),(58,42,38))
        for i,f in enumerate(F):
            a=Image.open(f.replace('/ui/','/ui4/'));x,y=i%6*250,i//6*300;b=a.copy();b.thumbnail((210,220));S.paste(b,(x+105-b.width//2,y+115-b.height//2),b);c=a.copy();c.thumbnail((36,36));S.paste(c,(x+200,y+250),c);d=a.copy();d.thumbnail((72,72));S.paste(d,(x+110,y+228),d)
        S.save(look[0])
    print([(n,im.size) for n,im in zip(N,I)])
