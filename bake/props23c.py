"""the third part of 2.3: Afterglow as a desert town, small things that make each town its own, the wild castle over the Black Pond"""
from props23b import *
from props23b import J3
import gates as GT
# ---- Afterglow: clay houses with flat roofs, beams, awnings and outside stairs. Same width, doors and windows as the old ones
def clay(x,y,z,w,h,d,mat='clayW',r=7.):return b(x,y,z,w,h,d,mat,r)
def wind5(x,y,z,s=1.,lit=True,sh=None):
    P_=[slab((x,y,z),[(-7*s,-9*s),(7*s,-9*s),(7*s,4*s)]+[(np.cos(a)*7*s,4*s+np.sin(a)*7*s) for a in np.linspace(0,np.pi,9)[1:-1]]+[(-7*s,4*s)],2.6,'clayD',None,.6,False),slab((x,y,z+1.2),[(-5*s,-7*s),(5*s,-7*s),(5*s,3.6*s)]+[(np.cos(a)*5*s,3.6*s+np.sin(a)*5*s) for a in np.linspace(0,np.pi,7)[1:-1]]+[(-5*s,3.6*s)],1.4,'glassY' if lit else 'soot',None,.2,False)]
    P_+=[c((x+q*s,y-7*s,z+2.3),(x+q*s,y+7.4*s,z+2.3),.5,'plankD') for q in(-2.4,0,2.4)]+[c((x-5*s,y+q*s,z+2.3),(x+5*s,y+q*s,z+2.3),.5,'plankD') for q in(-3,2)]
    if sh:
        for q in(-1,1):P_+=[b(x+q*11*s,y-1,z+1.4,6.4*s,18*s,1.6,sh,.4),b(x+q*11*s,y+3,z+2.4,4.8*s,1.2,.6,'plankD',.1),b(x+q*11*s,y-5,z+2.4,4.8*s,1.2,.6,'plankD',.1)]
    return P_
def door5(x,z,mt='teal',h=42,w=24):
    o=lambda r,hh:[(-r,0),(r,0),(r,hh)]+[(np.cos(a)*r,hh+np.sin(a)*r) for a in np.linspace(0,np.pi,11)[1:-1]]+[(-r,hh)]
    return [slab((x,0,z),o(w/2+4,h-w/2),4,'clayD',None,1.,False),slab((x,0,z+2),o(w/2,h-w/2-1),2.6,mt,None,.4,False)]+[c((x+q,2,z+3.6),(x+q,h-w/2+np.sqrt(max(0,(w/2)**2-q*q))-3,z+3.6),.4,'plankD') for q in(-6,0,6)]+[torus(V(x+w*.3,h*.42,z+4),2.2,.6,'brass',(0,0,1)),b(x,1,z+8,w+12,2.4,12,'stoneW',.8)]+[e(x+q,h*.62,z+3.6,1.,'brass') for q in(-9,-3,3,9)]
def awn(x,y,z,w,d,c1,c2='linen',n=6):   # striped cloth on two poles
    P_=[]
    for j in range(n):
        x0=x-w/2+j*w/n;P_+=surf(lambda u,v,x0=x0:(x0+u*w/n,y-9*v+2.6*np.sin(v*3.14)*-1,z+v*d),3,6,c1 if j%2 else c2,lambda u,v:1.-.1*np.sin(v*3.14))
        P_+=surf(lambda u,v,x0=x0:(x0+u*w/n,y-9-v*(3+1.6*np.sin(u*3.14)),z+d+.2),5,2,c1 if j%2 else c2,lambda u,v:.94)
    return P_+[c((x+s*(w/2-1),0,z+d-1),(x+s*(w/2-1),y-9,z+d-1),1.1,'plankD') for s in(-1,1)]
def hut(w,d,h,seed,door_x,wins,extra='',shut='teal'):
    g=G(seed);P_=[clay(0,h/2-3,0,w,h+6,d),b(0,3,0,w+5,8,d+5,'clayD',3.)]
    for s,q,l in((1,0,w),(-1,0,w)):P_.append(clay(0,h+4,s*(d/2-3),w+1.6,9,6.4,'clayW',3.))   # a low wall around the roof
    P_+=[clay(s*(w/2-3),h+4,0,6.4,9,d-4,'clayW',3.) for s in(-1,1)]+[b(0,h+.4,0,w-8,2,d-8,'clayW',.4)]
    n=int(w/13)
    P_+=[C(V(-w/2+8+j*(w-16)/(n-1),h-7,d/2-2),V(-w/2+8+j*(w-16)/(n-1),h-7+g.uniform(-.4,.4),d/2+5+g.uniform(-1,1.6)),1.7,1.6,m('plankD')) for j in range(n)]
    P_+=door5(door_x,d/2+.4,shut)
    for x,y in wins:P_+=wind5(x,y,d/2+.6,1.05,True,shut)
    for s in(-1,1):P_+=[b(s*(w/2+.6),30,2,2.4,16,12,'clayD',1.),b(s*(w/2+1.4),30,2,1.8,12,8.4,'glassY',.4)]+[C(V(s*(w/2-2),h-7,z),V(s*(w/2+4),h-7,z),1.6,1.6,m('plankD')) for z in np.linspace(-d/2+10,d/2-10,5)]
    for j in range(5):x=g.uniform(-w/2+8,w/2-8);y=g.uniform(8,h-14);P_+=[b(x,y,d/2+.2,g.uniform(5,8),2.4,1.,'clayD',.4),b(x+3,y+2.6,d/2+.2,g.uniform(4,7),2.2,1.,'clayD',.4)] if all(abs(x-q[0])>17 for q in wins) and abs(x-door_x)>20 else []   # where the plaster came off
    if 'dome' in extra:P_+=dome(-w*.2,h+4,-d*.12,22,20,'roofS' if 'g' in extra else 'clayW',36,8,10)+[c((-w*.2,h+22,-d*.12),(-w*.2,h+34,-d*.12),1.1,'gold'),e(-w*.2,h+35,-d*.12,2.4,'gold')]
    if 'up' in extra:   # a room on the roof
        P_+=[clay(w*.2,h+17,-d*.14,w*.44,30,d*.52,'clayW',5.),clay(w*.2,h+33,-d*.14,w*.44+3,6,d*.52+3,'clayW',2.4)]+wind5(w*.2,h+18,-d*.14+d*.26+.4,.9,True,shut)+[C(V(w*.2+q,h+27,-d*.14+d*.24),V(w*.2+q,h+27,-d*.14+d*.26+5),1.4,1.4,m('plankD')) for q in(-15,-5,5,15)]
    if 'line' in extra:P_+=[c((x,h+6,d*.1),(x,h+28,d*.1),1.1,'plankD') for x in(-w*.4,w*.02)]+[c((-w*.4,h+27,d*.1),(w*.02,h+27,d*.1),.4,'ropeC')]+sum([surf(lambda u,v,x=x,l=l:(x+u*11,h+27-v*l+.6*np.sin(u*3.14),d*.1+.8*np.sin(u*5+v*2)),5,4,q,lambda u,v:.95+.1*np.sin(u*6)) for x,l,q in((-w*.36,15,'rugT'),(-w*.36+14,12,'red'),(-w*.36+27,16,'must'))],[])
    if 'jars' in extra:P_+=sum([jug(-w*.36+j*9,h+1,-d*.1+(j%2)*7,.8,q) for j,q in enumerate(('clay','clayD','teal'))],[])
    return P_
def lathe(x,y,z,prof,mat,n=22,sh=None):   # a pot: prof is a list of (radius, height)
    pr=np.array(prof,float);t=np.linspace(0,1,len(pr));return surf(lambda u,v:(x+np.cos(u*6.2832)*np.interp(v,t,pr[:,0]),y+np.interp(v,t,pr[:,1]),z+np.sin(u*6.2832)*np.interp(v,t,pr[:,0])),n+1,len(pr),mat,sh or (lambda u,v:.92+.1*v),wrap=True,inner=mat)[:1]
def jug(x,y,z,s=1.,mt='clay'):
    P_=lathe(x,y,z,[(3.4*s,0),(5*s,3*s),(6.3*s,7*s),(6.4*s,9.4*s),(5.4*s,12*s),(3.2*s,14*s),(2.4*s,15.4*s),(2.7*s,16.6*s),(3.5*s,17.2*s),(3.5*s,17.8*s),(2.5*s,17.8*s),(2.1*s,16*s)],mt);L=[V(x+3*s,y+15*s,z),V(x+7*s,y+15*s,z),V(x+7.6*s,y+11.6*s,z),V(x+5.4*s,y+9.6*s,z)]
    return P_+[C(p,q,.7*s,.7*s,m(mt)) for p,q in zip(L,L[1:])]+lathe(x,y,z,[(6.5*s,8.*s),(6.75*s,8.6*s),(6.55*s,9.4*s)],'must')
def house5():return hut(112,84,54,1,-112*.22,[(24,31)],'dome jars','teal')+awn(24,48,43,40,16,'must','linen',4)
def houseb5():return hut(150,88,58,3,-33,[(-62,32),(4,32),(50,32)],'up line','rugT')+[clay(44,56+4,-14,.1,.1,.1)][:0]+awn(50,50,45,44,18,'red','linen',5)
def shop5():return hut(96,80,54,2,96*.22,[(-22,31)],'gdome','red')+awn(-20,49,41,52,24,'teal','linen',6)+[b(-22,12,50,40,3,14,'plank',.8)]+[b(-22+q,6,50,3,12,12,'plankD',.6) for q in(-17,17)]+[k((-36+j*9.4,18,50),(-36+j*9.4,13.4,50),4.2,3.6,'clayD') for j in range(4)]+[E(V(-36+j*9.4,18,50),(3.9,2.6,3.9),m(q)) for j,q in enumerate(('must','red','carrot','rugT'))]
def housec5():
    P_=hut(92,78,54,5,-20,[(22,31)],'','must')[:];h=54;P_+=[clay(0,h+20,-6,82,40,62,'clayW',6.),clay(0,h+42,-6,86,8,66,'clayW',3.),b(0,h+45.6,-6,72,2,52,'clayW',.4)]+wind5(-18,h+19,25.6,1.,True,'must')+wind5(18,h+19,25.6,1.,True,'must')+[C(V(x,h+34,22),V(x,h+34,31),1.5,1.5,m('plankD')) for x in(-30,-18,-6,6,18,30)]
    for j in range(8):P_.append(b(49,3.4+j*6.8,30-j*8.2,14,6.8+(0 if j else 1),9.4,'clayW',1.));P_.append(b(49,(3.4+j*6.8)/2,30-j*8.2,13,3.4+j*6.8,9.,'clayD',.6))   # the outside stairs
    return P_+sum([jug(x,h+46,z,.7,q) for x,z,q in((-26,-18,'clay'),(-17,-22,'teal'))],[])
def lamp5():   # a leaning pole of twisted wood with a big lamp of colored glass
    P_=bark([(0,-1,0),(-1.6,16,0),(1,34,0),(3,46,0),(9,51,0),(14,48,0)],[2.8,2.2,1.9,1.7,1.4,1.],'plankD',3,14,ridge=.12,ends=(None,None))+pebbles(3,3,5,'clayD',5)+[c((14,48,0),(14,43,0),.4,'brass')]
    P_+=[k((14,44,0),(14,40.6,0),.8,4.2,'brass'),E(V(14,34.6,0),(5.6,6.4,5.6),m('g_sun'))]+[C(V(14+np.cos(a)*np.sin(t)*5.9,34.6+np.cos(t)*6.7,np.sin(a)*np.sin(t)*5.9),V(14+np.cos(a)*np.sin(t+.4)*5.9,34.6+np.cos(t+.4)*6.7,np.sin(a)*np.sin(t+.4)*5.9),.4,.4,m('brass')) for a in np.arange(6)*1.047 for t in np.arange(.4,2.7,.4)]
    return P_+[torus(V(14,34.6,0),5.8,.6,'brass'),k((14,28.6,0),(14,25.6,0),2.8,.4,'brass')]+[E(V(14+np.cos(a)*5.7,36+np.sin(a*2)*2,np.sin(a)*5.7),(1.3,1.7,1.3),m(['ember','teal','rose'][int(a)%3])) for a in np.arange(6)*1.047+.5]
def palm(i=0):
    g=G(i+2);l=[18,-14,8][i];H=[88,74,98][i];pts=[(0,-1,0),(l*.25,H*.3,0),(l*.62,H*.66,1),(l,H,2)];P_=bark(pts,[6.2,4.4,3.8,3.4],'plankD',i,18,ridge=.05,ends=(None,None),step=4)
    P_+=[torus(V(np.interp(q,[0,.3,.66,1],[p[0] for p in pts]),q*H,q*2),np.interp(q,[0,.3,1],[6.2,4.7,3.8]),.8,'plank') for q in np.arange(.04,.98,.085)]
    top=V(l,H,2)
    for j in range(12):
        a=j/12*6.283+g.uniform(-.15,.15);L=g.uniform(34,44);up=.55 if j%2 else .95;o=V(np.cos(a),0,np.sin(a));sd=V(-o[2],0,o[0]);q=lambda u:top+o*L*u+V(0,L*(up*u-1.15*u*u),0)
        P_+=surf(lambda u,v:q(v)+sd*(u-.5)*2*(8.4*np.sin(np.pi*min(.06+v*.98,1))**.7)*(.75+.25*np.cos(v*60))+V(0,-abs(u-.5)*2*4.4*np.sin(np.pi*v),0),5,17,'palmG',lambda u,v:.86+.2*(1-abs(u-.5)*2)-.1*v+.07*np.cos(v*60))
    return P_+[E(top+V(np.cos(a)*3.4,-3,np.sin(a)*3.4),(2.4,2.7,2.4),m('clayD')) for a in(.4,2.2,4.1,5.4)]
def cactus(i=0):
    P_=[];rib=lambda a,b_,r:[surf(lambda u,v:tuple(V(*a)+(V(*b_)-V(*a))*min(max(v*1.2-.1,0),1)+np.array(fr(a,b_,u))*r*(1+.1*np.cos(u*9*6.283))*(np.sqrt(max(0,1-((v-.83)/.17)**2)) if v>.83 else 1.)+(V(*b_)-V(*a))/max(np.linalg.norm(V(*b_)-V(*a)),1)*r*.9*max(0,(v-.83)/.17)),37,10,'palmG',lambda u,v:.86+.22*np.cos(u*9*6.283),wrap=True,inner='palmG')[0]]
    def fr(a,b_,u):
        d=nrm(V(*b_)-V(*a));x=nrm(np.cross(d,V(.1,.2,.97)));z=np.cross(d,x);return x*np.cos(u*6.2832)+z*np.sin(u*6.2832)
    if i==0:P_=rib((0,-1,0),(0,40,0),6.4)+rib((5,18,0),(13,20,0),3.6)+rib((13,18,0),(13.6,33,0),3.7)+rib((-5,24,1),(-12,25,1),3.4)+rib((-12,23,1),(-12.4,36,1),3.4)+bloom(0,47,0,1.6,'rose')
    else:
        for x,z,r,h in((0,0,8,9),(11,4,5.6,6),(-9,6,5,5)):P_+=rib((x,-1,z),(x,h,z),r)+bloom(x,h+r*.8,z,1.1,'ember')
    return P_+pebbles(i,9,14,'clayD',6)
def shrubd(i=0):   # a dry shrub
    g=G(i+4);P_=[]
    for j in range(16):a=g.uniform(0,6.28);l=g.uniform(8,15);p=V(np.cos(a)*l*.7,l*.8,np.sin(a)*l*.6);P_+=[c((0,0,0),p*.6,.7,'plankD',.4),c(p*.6,p,.4,'plank',.2)]+[prick(p*.7+g.uniform(-2,2,3),nrm(g.uniform(-1,1,3)+V(0,.6,0)),3.,.8,'sandD' if j%2 else 'palmG') for _ in range(2)]
    return P_
def jars5(i=0):return sum([jug(x,0,z,s,q) for x,z,s,q in [((0,0,1.5,'clay'),(13,4,1.1,'clayD'),(-11,6,1.,'teal')),((0,0,1.2,'must'),(-10,3,1.4,'clay'),(10,7,.8,'rugT'),(2,11,.7,'clay'))][i]],[])
def rugroll():   # rugs, one hanging and some rolled
    P_=[c((x,0,0),(x,44,0),1.4,'plankD') for x in(-26,26)]+[c((-28,43,0),(28,43,0),1.2,'plankD')]
    for x,q,t in((-13,'red','must'),(12,'rugT','linen')):
        P_+=surf(lambda u,v,x=x:(x+(u-.5)*22,43.6-v*37,1.6+.7*np.sin(u*6)*v),7,6,q,lambda u,v:.95+.08*np.sin(u*6))
        P_+=[b(x,43.6-y,2.9,19,1.6,.5,t,.1) for y in(4,33)]+[slab((x,43.6-19,3.1),star_poly(4,s,s*.6),.5,w,None,.1,False) for s,w in((9,t),(5.6,q),(2.6,t))]
    return P_+[C(V(-20,4,13),V(16,4,12),3.8,3.8,m('must')),C(V(-18,3.6,20),V(18,3.6,21),3.5,3.5,m('red')),C(V(-15,10,17),V(17,10,16),3.4,3.4,m('teal'))]
def poolrim():   # stones around the water
    g=G(8);P_=[]
    for j in range(30):a=j/30*6.283;r=1+g.uniform(-.02,.02);P_.append(rock(V(np.cos(a)*118*r,1,np.sin(a)*76*r),g.uniform(6,9.4),'clayW' if j%3 else 'clayD',j,(1.2,.55,1)))
    for a in(.3,.9,2.4,2.9,3.9,5.2):x,z=np.cos(a)*106,np.sin(a)*66;P_+=[prick(V(x+g.uniform(-4,4),0,z+g.uniform(-3,3)),nrm(V(g.uniform(-.2,.2),1,g.uniform(-.1,.2))),g.uniform(12,24),1.,'palmG' if q%3 else 'leaf') for q in range(12)]
    return P_
def dune(i=0):   # a drift of sand at the edge of town
    ph=i*2.1;return surf(lambda u,v:((u-.5)*260,22*np.sin(np.pi*u)**1.4*(np.sin(np.pi*min(v*1.35,1))**1.5 if v<.74 else 0)*(1+.25*np.sin(u*7+ph))-.6,(v-.5)*120+12*np.sin(u*5+ph)),29,15,'clayW',lambda u,v:1.03+.08*np.sin(v*52+3*np.sin(u*9))-.12*(v<.3),c0=(0,0,0),inner='clayW')[:1]
def camel():return []
J3.update(house5=(house5,(),(58,44)),houseb5=(houseb5,(),(78,46)),shop5=(shop5,(),(50,42)),housec5=(housec5,(),(50,42)),lamp5=(lamp5,(),5),cactus0=(cactus,(0,),9),cactus1=(cactus,(1,),12),jars50=(jars5,(0,),14),jars51=(jars5,(1,),13),rugroll=(rugroll,(),(28,12)),poolrim=(poolrim,(),0),shrubd0=(shrubd,(0,),6),shrubd1=(shrubd,(1,),6),dune0=(dune,(0,),0),dune1=(dune,(1,),0))
for i in range(3):J3[f'palm{i}']=(palm,(i,),7)
# ---- lamps for squares and gardens (low), and a small lantern by the door
def lamplow(i):
    gl=ST[i][6]
    if i==1:return bark([(0,-1,0),(.6,10,0),(-.4,20,0)],[4.2,3.4,3.6],'bark',4,16,ends=(None,'cutw'))+[k((0,25,0),(0,20,0),3.6,4.,'plankD'),E(V(0,28.4,0),(4.6,5.2,4.6),m(gl)),k((0,38,0),(0,32.6,0),.5,6.2,'thatch')]+tuft(-5,3,.7,1)+tuft(4,3,.6,3)
    if i==2:return [b(0,8,0,11,16,11,'stoneA',1.6),b(0,17.4,0,13,3,13,'stoneB',1),*[c((x,18,z),(x,30,z),.8,'copper') for x in(-4,4) for z in(-4,4)],b(0,24,0,6.4,9.6,6.4,gl,1),k((0,37,0),(0,30,0),1,8,'copper',curve=.7)]
    if i==3:return [b(0,2,0,12,4,12,'stoneK',1.4),k((0,20,0),(0,3,0),2.4,4.4,'tung')]+[E(V(0,25,0),(6,6.6,6),m(gl))]+[torus(V(0,25+q,0),5.9*np.sqrt(max(.1,1-(q/6.8)**2)),.5,'thread') for q in(-4,-1.4,1.4,4)]
    if i==4:return [b(0,3,0,14,6,14,'stoneK',1.4),b(0,13,0,9,16,9,'stoneK',1)]+[b(0,22,0,13,3,13,'vsteelD',.8)]+[c((x,23,z),(x,23+h,z),1.5,'page') for x,z,h in((-3,1,8),(2.6,2.4,5.6),(1,-3,10))]+sum([flame(x,23+h,z,.7,'g_vio','g_vio2') for x,z,h in((-3,1,8),(2.6,2.4,5.6),(1,-3,10))],[])
    if i==5:return lathe(0,0,0,[(6,0),(4.6,3),(4,8),(6,14),(8.8,20),(8.2,20.4),(5,17)],'clay')+[torus(V(0,20,0),8.6,1.,'brass'),E(V(0,22,0),(7.2,5.6,7.2),m('g_sun'))]+[C(V(np.cos(a)*7.4,21,np.sin(a)*7.4),V(np.cos(a)*1.6,29,np.sin(a)*1.6),.5,.5,m('brass')) for a in np.arange(6)*1.047]+[e(0,29.6,0,1.7,'brass')]
    return [b(0,2,0,14,4,14,'stoneK',1.2),b(0,10,0,7,14,7,'starmD',1.),b(0,17.6,0,11,2.4,11,'gold',.8)]+star3((0,26,0),7.4,'g_star')
def lampwall(i):   # by a door. Origin on the wall, at the height of the lamp
    gl=ST[i][6];mt={1:'plankD',2:'copper',3:'tung',4:'ironK',5:'brass',6:'gold'}[i];return [b(0,1,.6,3.4,7,1.4,mt,.5),c((0,3,1),(0,4,6),.7,mt),c((0,4,6),(0,2,6),.4,mt),k((0,2.4,6),(0,.4,6),.5,3.,mt),E(V(0,-2.4,6),(2.3,2.9,2.3),m(gl)),k((0,-4.8,6),(0,-6,6),1.7,.5,mt)]
for i in range(1,7):J3[f'lamplow{i}']=(lamplow,(i,),6);J3[f'lampwall{i}']=(lampwall,(i,),0)
# ---- each town's own things
def beehives():
    P_=[b(0,9,0,64,3,16,'plank',.8)]+[b(x,4,z,3,9,3,'plankD',.5) for x in(-28,28) for z in(-5,5)]
    for x in(-20,0,20):P_+=[torus(V(x,12+j*2.6,0),7.4*np.sqrt(max(.08,1-(j/6.4)**2)),1.9,'straw') for j in range(6)]+[E(V(x,17,0),(6.6,9,6.6),m('thatch')),E(V(x,13.4,8.2),(2,1.4,.8),m('soot'))]
    return P_+flowers(-34,8,.8,3)+flowers(33,6,.8,5,'rose')
def rowboat():
    f=lambda s:lambda u,v:((u-.5)*62,4+9*(1-v)+3.4*(abs(u-.5)*2)**3,s*(12*np.sqrt(max(0,1-(abs(u-.5)*2)**2.6)))*(1-.55*v**2))
    P_=surf(f(1),17,5,'plank',lambda u,v:.95-.14*(int(v*4)%2),'plankD')+surf(f(-1),17,5,'plank',lambda u,v:.95-.14*(int(v*4)%2),'plankD')+[b(0,4,0,46,1.6,9,'plankD',.6)]+[b(x,9.6,0,5,1.6,21-abs(x)*.3,'plank',.4) for x in(-13,8)]
    return P_+[c((-22,13,4),(24,14,-7),.8,'plank'),b(26,14.2,-7.5,10,1,3.6,'plank',.3),c((-26,2,18),(-22,46,15),.6,'plankD',.3),c((-22,46,15),(-14,20,22),.15,'white')]
def orecart():
    P_=[b(0,14,0,40,16,24,'plank',1.2)]+[b(x,14,0,2.6,17,25,'ironK',.5) for x in(-18,0,18)]+[torus(V(x,6,z),5,1.4,'ironK',(0,0,1)) for x in(-12,12) for z in(-13,13)]+[c((x,6,-13),(x,6,13),1,'ironK') for x in(-12,12)]+[b(0,1,z,70,2,3,'ironK',.4) for z in(-13,13)]+[b(-28+j*11,.2,0,4,1.6,36,'plankD',.4) for j in range(6)]
    g=G(3);return P_+[rock(V(g.uniform(-14,14),22+g.uniform(0,3),g.uniform(-7,7)),g.uniform(4,6.4),['stoneA','copper','stoneB','copore'][j%4],j) for j in range(11)]
def bells3():return [c((x,0,0),(x,40,0),2,'plankD') for x in(-24,24)]+[b(0,41,0,58,4,5,'plank',.8)]+sum([[c((x,39,0),(x,34,0),.5,'ropeC'),k((x,34,0),(x,34-h,0),h*.22,h*.55,'brass',curve=1.8),torus(V(x,34-h,0),h*.55,1,'brass'),e(x,33-h,0,1.7,'ironK')] for x,h in((-14,13),(0,17),(14,10))],[])
def yarnrack():
    P_=[c((x,0,0),(x,46,0),1.5,'tung') for x in(-30,30)]+[c((-31,y,0),(31,y,0),1.,'tung') for y in(45,26)];q=['red','teal','must','sky','rose','purple','g_blue2','moss'];g=G(1)
    for r_,y in enumerate((45,26)):
        for j in range(6):x=-24+j*9.6;P_+=[torus(V(x,y-7,0),5.2,2.1,q[(j+r_*3)%8],(.3*g.uniform(-1,1),0,1))]
    return P_
def dyepots():return sum([[k((x,13,z),(x,0,z),r,r*.86,'stoneK'),torus(V(x,13,z),r,1.2,'tung'),disc_(13.4,r*.9,q,12,20,x,z)] for x,z,r,q in((-17,0,11,'teal'),(8,-5,12,'purple'),(20,12,9,'must'),(-2,14,8,'red'))],[])+[c((8,12,-5),(16,34,-9),.9,'plank'),c((-17,12,0),(-24,33,-2),.9,'plank')]
def candleshelf():
    P_=[b(0,y,0,52,2,11,'plankD',.5) for y in(10,25)]+[b(x,18,0,3,38,11,'plankD',.6) for x in(-25,25)]+[b(0,38,0,56,3,14,'roofV',.8)];g=G(6)
    for y in(11,26):
        for j in range(9):h=g.uniform(4,9);x=-20+j*5+g.uniform(-1,1);P_+=[c((x,y,0),(x,y+h,0),g.uniform(1,1.7),['page','purple','white'][j%3])]+(flame(x,y+h,0,.5,'g_vio','g_vio2') if j%2 else [])
    return P_
def lampstring(i=4):
    gl=ST[i][6];P_=[c((x,0,0),(x,60,0),1.6,'plankD') for x in(-70,70)];f=lambda x:46+12*(x/70)**2
    P_+=[c((x,f(x),0),(x+10,f(x+10),0),.4,'ropeC') for x in range(-70,70,10)]+sum([[c((x,f(x),0),(x,f(x)-4,0),.3,'ropeC'),E(V(x,f(x)-8,0),(3.2,4,3.2),m(gl if j%2 else ('g_vio2' if i==4 else 'ember'))),k((x,f(x)-3.4,0),(x,f(x)-4.8,0),.6,2,'ironK')] for j,x in enumerate(range(-55,60,22))],[])
    return P_
def scope():return [C(V(0,26,0),V(np.cos(a)*13,0,np.sin(a)*13),1.2,1.4,m('plankD')) for a in(.5,2.6,4.7)]+[C(V(-13,20,3),V(0,31,0),2.6,3.4,m('brass')),C(V(0,31,0),V(20,48,-5),4.,5.,m('navy')),torus(V(20,48,-5),5.2,1.1,'gold',tuple(nrm(V(20,17,-5)))),torus(V(0,31,0),4.6,1,'gold',tuple(nrm(V(20,17,-5)))),e(0,27,0,3,'brass')]
def charts():return tablet()+[b(0,19.8,0,30,.6,19,'page',.2,RY(4)),b(-9,20.4,3,16,.5,12,'sky',.2,RY(-12)),C(V(-16,21,-8),V(14,21,-9),1.6,1.6,m('page')),torus(V(9,20.6,2),4,.4,'gold')]+[e(x,20.6,z,.6,'gold') for x,z in((-13,2),(-8,5),(-5,1),(4,-3),(11,-4))]+[k((16,24,6),(16,19.6,6),1.6,2,'navy')]+star3((-2,23,-2),2.6,'g_star')
def ropesl():return [torus(V(0,3+j*3.4,0),9-(j%2),2.1,'ropeC') for j in range(4)]+[torus(V(19,3+j*3.,4),6.4,1.8,'ropeC') for j in range(2)]+[c((-14,0,-6),(-14,34,-6),1.6,'plankD'),torus(V(-14,30,-4),5,1.4,'ironK',(0,0,1)),c((-14,25,-3),(-8,2,8),1.2,'ropeC')]
def doorbits(i):   # a small thing for beside a door
    if i==0:return [c((0,0,0),(5,38,-6),1.,'plank'),k((-.4,7,.6),(-1.4,-.4,1.2),2.,5.,'straw')]+[k((14,9,2),(14,0,2),5.6,4.4,'plankD'),torus(V(14,7,2),5.4,.6,'ironK')]   # broom and bucket
    if i==1:return [b(0,10,0,17,2.4,16,'plank',.7),b(0,22,-7,17,20,2.4,'plank',.7,RX(-7))]+[c((x,0,z),(x,10,z),1.1,'plankD') for x in(-7,7) for z in(-6,6)]+[b(0,12.4,0,14,2.6,13,'red',1.3)]   # a chair
    if i==2:   # a sleeping cat
        return [E(V(0,4,0),(9,5,6),m('furD')),e(8,5.4,3,3.6,'furD'),prick(V(6.6,7.6,3),V(-.1,1,0),3.4,1.4,'furD',.8),prick(V(9.8,7.6,3),V(.2,1,0),3.4,1.4,'furD',.8),tube([V(-8,3,0),V(-7,2,6),V(1,2,8),V(5,2,7)],[1.8,1.6,1.4,1.],'furD',7),b(0,.4,1,26,1,18,'must',.3)]
    if i==3:return [b(0,3,0,22,6,12,'plankD',.7)]+sum([[k((x,14,0),(x,6,0),3.6,2.8,'clay')]+[prick(V(x,13,0),nrm(V(np.cos(a)*.6,1,np.sin(a)*.6)),8,1.4,'leaf') for a in np.arange(5)*1.257] for x in(-6.6,1,8)],[])   # herbs in pots
    if i==4:return [k((0,16,0),(0,0,0),8.4,6.6,'straw'),torus(V(0,16,0),8.2,1.,'ropeC')]+[E(V(x,17+y,z),(4,2.4,4),m(q)) for x,y,z,q in((-3,0,1,'linen'),(3,1,-1,'sky'),(0,2.4,2,'red'))]   # a washing basket
    return [c((x,3.4+y,-8),(x,3.4+y,8),3.2,'bark') for x,y in((-7,0),(0,0),(7,0),(-3.5,6),(3.5,6),(0,12))]+[k((x,3.4+y,8.4),(x,3.4+y,7),2.7,2.7,'cutw') for x,y in((-7,0),(0,0),(7,0),(-3.5,6),(3.5,6),(0,12))]
def planterb(i,v):   # other flower boxes: a half barrel, a stone trough, pots in a row
    g=G(i*5+v);fl={1:('rose','white','must'),2:('white','sky','rose'),3:('crystal','g_blue2','teal'),4:('purple','g_vio2','white'),5:('ember','rose','white'),6:('g_star','purple','white')}[i];lf='leaf' if i in(1,2) else 'palmG' if i==5 else 'greenD';w_={1:'plank',2:'stoneB',3:'tung',4:'stoneK',5:'clay',6:'stoneK'}[i];P_=[]
    if v==0:X=[(-14,0),(0,2),(14,0)];P_+=[p for x,z in X for p in(k((x,11,z),(x,0,z),7,5,w_ if i!=1 else 'clay'),torus(V(x,11,z),7,1.,w_ if i!=1 else 'clay'))];Y=11
    if v==1:X=[(-9,0),(0,1),(9,0)];P_+=[k((0,11,0),(0,0,0),19,16,'plankD' if i in(1,2) else w_,sq=.55),torus(V(0,.1,0),.1,.1,'ironK')];Y=11
    if v==2:X=[(-13,0),(-4,1),(5,0),(14,1)];P_+=[b(0,5,0,42,10,13,'stoneA' if i<3 else w_,2.6)];Y=10
    for j,(x,z) in enumerate(X):
        P_+=[prick(V(x+g.uniform(-3,3),Y,z+g.uniform(-2,2)),nrm(V(g.uniform(-.6,.6),1,g.uniform(-.4,.6))),g.uniform(7,13),1.7,lf,.7) for _ in range(9)]
        for q in range(4):a,b2=x+g.uniform(-4,4),z+g.uniform(-2,4);h=g.uniform(6,11);P_+=[c((a,Y,b2),(a,Y+h,b2),.35,lf)]+bloom(a,Y+h,b2,1.15,fl[(j+q)%3])
    return P_
for i in range(1,7):
    for v in range(3):J3[f'planter{i}{"bcd"[v]}']=(planterb,(i,v),(22,8))
def stallb(i):   # a second stall with other goods and other colors
    c1,c2=[('must','green'),('sky','linen'),('purple','linen'),('teal','linen'),('rugT','must'),('purple','must')][i-1];P_=[c((x,0,z),(x,44 if z>0 else 50,z),1.7,'plankD') for x in(-28,28) for z in(-12,14)]
    from canopy import canopy
    P_+=[c((s*28,40,1),(s*28,58,1),1.5,'plankD') for s in(1,-1)]+canopy(surf,c,e,c1,c2,'ridge',seed=i)
    P_+=[b(0,15,8,58,2.6,17,'plank',.7),b(0,7.4,8,54,13,14,'plankD',.8)];g=G(i*3)
    if i in(1,2,5):P_+=sum([[k((-21+j*10.6,20.6,9),(-21+j*10.6,16.6,9),4.8,3.8,'straw')]+[e(-21+j*10.6+g.uniform(-2.6,2.6),20.8+g.uniform(0,1.6),9+g.uniform(-2.6,2.6),1.9,q) for _ in range(6)] for j,q in enumerate((('must','rose','leaf','apple','carrot'),('stoneB','copper','silv','coal' if 'coal' in ID else 'soot','brass'),('must','ember','red','palmG','rugT'))[{1:0,2:1,5:2}[i]])],[])
    elif i==3:P_+=[C(V(-22+j*9,18.6,2),V(-22+j*9,18.6,14),2.8,2.8,m(q)) for j,q in enumerate(('teal','red','must','sky','purple','rose'))]+[C(V(-17+j*9,23.6,2),V(-17+j*9,23.6,14),2.8,2.8,m(q)) for j,q in enumerate(('linen','sky','teal','must','red'))]
    elif i==4:P_+=sum([[c((-22+j*8.6,16,8+(j%2)*4),(-22+j*8.6,16+h,8+(j%2)*4),1.9,q)]+flame(-22+j*8.6,16+h,8+(j%2)*4,.6,'g_vio','g_vio2') for j,(h,q) in enumerate(((9,'page'),(6,'purple'),(11,'white'),(7,'page'),(10,'purple'),(5,'white')))],[])
    else:P_+=sum([star3((-20+j*10,20.4,8),3.6,q) for j,q in enumerate(('g_star','gold','silv','g_star','purple'))],[])+[C(V(-20,17.6,14),V(8,17.6,14),1.3,1.3,m('page'))]
    return P_
for i in range(1,7):J3[f'stallb{i}']=(stallb,(i,),(31,17))
J3.update(beehives=(beehives,(),(33,10)),rowboat=(rowboat,(),(32,14)),orecart=(orecart,(),(34,17)),bells3=(bells3,(),(28,5)),yarnrack=(yarnrack,(),(32,6)),dyepots=(dyepots,(),(29,20)),candleshelf=(candleshelf,(),(28,8)),lampstring4=(lampstring,(4,),0),lampstring5=(lampstring,(5,),0),scope=(scope,(),14),charts=(charts,(),(21,13)),ropesl=(ropesl,(),(24,12)))
for i in range(6):J3[f'doorbit{i}']=(doorbits,(i,),[8,9,0,(12,7),9,(11,9)][i])
# ---- the wild castle of the Regent over the Black Pond. The gate itself stays the one you know, the castle grows out of it
def castle():
    P_=GT.gate4();g=G(9)
    def tw(x,z,h,r,lean,tip,ww=2,roof='roofV'):   # a crooked tower that gets thinner and leans
        f=lambda y:x+lean*(y/h)**1.7+3*np.sin(y*.03+x)
        o=surf(lambda u,v:(f(v*h)+np.sin(u*6.2832)*r*(1-.16*v)*(1+.035*np.sin(u*25+int(v*h/12)*2.)),v*h,z+np.cos(u*6.2832)*r*(1-.16*v)),25,int(h/12)*2+1,'stoneK',lambda u,v:(.66 if int(v*h/6)%2==0 and False else .92+.1*np.sin(u*25+int(v*h/12)*2.4))-.16*((v*h/12)%1<.12),wrap=True,inner='stoneK')[:1]
        o+=surf(lambda u,v:(f(h)+np.sin(u*6.2832)*(r*.86+7*np.sin(v*1.57)),h-6+v*12,z+np.cos(u*6.2832)*(r*.86+7*np.sin(v*1.57))),25,4,'vsteelD',lambda u,v:.95,wrap=True,inner='vsteelD')[:1]
        o+=surf(lambda u,v:(f(h)+lean*.25*(1-v)**2+np.sin(u*6.2832)*(r+9)*v**1.25*(1+.03*np.cos(u*50)),h+6+tip*(1-v),z+np.cos(u*6.2832)*(r+9)*v**1.25*(1+.03*np.cos(u*50))),25,13,roof,lambda u,v:(.84 if int(v*12)%2 else 1.03)+.06*np.cos(u*50),wrap=True,inner=roof)[:1]
        T=V(f(h)+lean*.25,h+6+tip,z);o+=[c(T-V(0,4,0),T+V(0,16,0),1.2,'ironK')]+surf(lambda u,v:(T[0]+u*18,T[1]+15-v*9*(1-u*.4)+1.3*np.sin(u*8),T[2]+1.5*np.sin(u*7+x)),8,3,'purple')
        for j in range(ww):
            y=h*(.30+.30*j)+6;q=f(y);o+=[slab((q,y,z+r*(1-.16*y/h)+.8),[(-5,-9),(5,-9),(5,5),(0,13),(-5,5)],2.4,'vsteelD',None,.6,False),slab((q,y,z+r*(1-.16*y/h)+2.2),[(-3.2,-7),(3.2,-7),(3.2,4),(0,10),(-3.2,4)],1.6,'g_vio',None,.2,False),c((q,y-7,z+r*(1-.16*y/h)+3.4),(q,y+9,z+r*(1-.16*y/h)+3.4),.5,'ironK')]
        return o
    for x,z,h,r,ln,tip,ww,rf in((-196,-40,236,30,-26,96,3,'roofV'),(-262,-26,150,26,-16,74,2,'roofB'),(-118,-62,300,34,14,118,3,'roofV'),(-330,-34,196,28,10,88,2,'roofV'),(0,-112,352,40,-12,140,2,'roofV'),(122,-60,268,32,-18,104,3,'roofB'),(204,-40,330,31,30,120,3,'roofV'),(270,-28,170,27,20,80,2,'roofV'),(336,-34,232,29,-14,92,2,'roofB')):P_+=tw(x,z,h,r,ln,tip,ww,rf)
    for x0,x1,h,z in((-316,-206,112,-30),(-190,-128,150,-44),(128,196,142,-44),(214,322,120,-30)):   # walls between them
        n=int((x1-x0)/17)
        for j in range(n):
            for y in range(int(h/13)):P_.append(b(x0+(j+.5+(y%2-.5)*.4)*(x1-x0)/n,6.5+y*13,z+g.uniform(-1,1),(x1-x0)/n-1,12,22,'stoneK' if g.rand()<.8 else 'vsteelD',1.))
            if j%2==0:P_.append(b(x0+(j+.5)*(x1-x0)/n,h+8,z+4,12,17,14,'stoneK',1.))
        for x in np.linspace(x0+24,x1-24,2):P_+=winb(x,h*.55,z+12,12,24)
    P_+=[C(V(-116,236,-50),V(0,262,-98),9,9,m('stoneK')),C(V(0,268,-98),V(118,232,-50),9,9,m('stoneK'))]+[C(V(x,h_,-56),V(x*.98,h_+20,-56),2.4,2.4,m('vsteelD')) for x,h_ in((-90,246),(-60,252),(-30,258),(30,258),(60,250),(90,244))]
    for s,x in((-1,-232),(1,238),(-1,-150),(1,164)):   # dead willows grow through the stones
        base=V(x,0,-4);tp=[base,base+V(s*8,40,4),base+V(s*2,86,0),base+V(s*22,128,6)];P_+=bark([tuple(q) for q in tp],[13,10,8,4.6],'ebark',int(abs(x)),20,ridge=.13,ends=(None,None),step=5)
        for j in range(7):
            q=tp[2]+(tp[3]-tp[2])*g.uniform(-.2,1.);d=nrm(V(g.uniform(-1,1),g.uniform(.3,.9),g.uniform(-.2,.8)));l=g.uniform(26,44);e_=q+d*l;P_+=bark([tuple(q),tuple(q+d*l*.6),tuple(e_)],[3.4,2.3,1.2],'ebarkD',j,8,ends=(None,None),step=6)
            for w in range(4):p=q+d*l*g.uniform(.5,1.);L=g.uniform(24,52);P_.append(tube([p,p+V(s*2,-L*.5,3),p+V(s*3,-L,2)],[.8,.7,.3],m('purpleD' if w%2 else 'greenD'),5))
        for j in range(6):a=j*1.05;P_+=bark([tuple(base+V(np.cos(a)*7,9,abs(np.sin(a))*7)),tuple(base+V(np.cos(a)*24,6+j%3*3,12+np.sin(a)*8)),tuple(base+V(np.cos(a)*44,-2,16+np.sin(a)*18))],[4.6,3.2,1.2],'ebark',j,9,ends=(None,None),step=5)
    # a bridge of black stone to the door, chains, bowls of violet fire
    P_+=[b(0,.6,48,108,3,92,'stoneK',1)]+[b(x+(r_%2)*6-3,2.4,8+r_*13,16,1.8,12,'stoneB' if (r_*3+j)%4==0 else 'vsteelD',.7) for r_ in range(7) for j,x in enumerate(range(-42,50,17))]
    for s in(-1,1):
        for z in(14,48,84):P_+=[b(s*58,13,z,11,28,11,'stoneK',1.2),k((s*58,34,z),(s*58,27,z),8,4,'ironK')]+flame(s*58,33,z,1.5,'g_vio','g_vio2')
        P_+=chain([(s*58,24,16),(s*58,15,31),(s*58,24,46)],'ironK',4.4,1.3)+chain([(s*58,24,50),(s*58,15,66),(s*58,24,82)],'ironK',4.4,1.3)
    for x,y,z in((-90,330,-20),(40,410,-40),(170,372,-20),(-230,290,0),(250,300,0)):   # bats
        for s in(-1,1):P_+=surf(lambda u,v:(x+s*(1+u*13),y+5*np.sin(u*2.6)-v*(5-3.6*abs(np.sin(u*6.4))),z),9,3,'black')
        P_+=[E(V(x,y-1,z),(1.7,2.6,1.7),m('black'))]
    return P_
J3['gate4']=(castle,(),(345,20))
