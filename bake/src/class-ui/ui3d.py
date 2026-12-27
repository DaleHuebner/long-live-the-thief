# UI art: class health bars, bags, and item icons, drawn like the character sprites
import sys,os
from wp import *
from am import wing,sunface,keyhole
from ag import planet,flower
from multiprocessing import Pool
reg({'hp':['#5a0a1e','#a3142e','#e0304a','#ff6a72','#ffc0b4'],'mahog':['#2a0f12','#561f1e','#8a3a2c','#b9664a','#e4a884'],'ebony':['#0d0a10','#1f181e','#3a2d33','#5e4c50','#94807c'],'ghostw':['#3a3d52','#666b84','#9aa0b4','#cdd2dc','#f4f6fa'],'glowb':['#4a2a10','#8a5a1c','#ca963a','#f4d070','#fff6c4'],'starb':['#11143a','#262c66','#454d98','#7681c8','#bcc8f2'],'inkb':['#0b0a14','#141320','#1f1d30','#2c2a42','#3c3a56']})
HPS={'full':MATS['hp'],'lag':['#8a6a4a','#c8a878','#f4e2b8','#fff6dc','#ffffff'],'empty':['#0e0b16','#16121f','#1f1a2b','#292337','#342d44']}
METALS=['copper',waves('dam','damD') if 0 else 'dam','tung','vsteel','aeth','starm'];TRIM=['gold','steel','brass','vtrim','sun','starg'];WOOD=['wood','mahog','ebony','ghostw','glowb','starb'];GEM=['g_leaf','g_fog','g_blue','g_vio','g_aeth','g_white'];GEMM=['leaf','fog','thread','vglow','aether','starg'];CLOTHC=['leafD','navy','stars','vcape','red','ssilk']
HIDE=['hide','furD','scale','shade','sscale','stars'];HIDET=['straw','fur','scaleB','paleD','sun','starg'];CLO=['linen','woolD','silk','vsilk','emcloth','ssilk'];CLOT=['leaf','must','membrane','vtrim','sun','nebula']
def bar_mat(metal,hx0,hx1,rim=1.15):
    def g(q,d):
        x=q[...,0];return WH((d<-rim)&(x>hx0)&(x<hx1),m('hp'),mx(metal,q))
    return g
def sword(t):
    M=[ 'copper',lambda q:WH(np.sin(q[...,0]*1.5+1.4*np.sin(q[...,1]*1.6))>.3,m('damD'),m('dam')),'tung','vsteel','aeth','starm'][t];T_=TRIM[t]
    top=[[(-24,3.7),(20,4.2),(31,3.6),(39.5,0)],[(-24,3.8),(27,3.8),(39.5,0)],[(-24,4.5),(33,4.5),(37.5,1.6)],[(-24,3.6),(-14,3.4),(-11,5.6),(-7,3.6),(3,3.6),(6,5.6),(10,3.6),(20,3.6),(23,5.4),(27,3.4),(40,0)],[(-24,3.2),(-10,4.1),(4,3.4),(18,4.3),(30,3.2),(40,0)],[(-24,3.6),(26,3.6),(29,5.6),(40,0)]][t]
    poly=top+[(x,-y) for x,y in top[::-1] if y>0];o=[plate((0,0,0),I3,poly,.95,bar_mat(M,-22.6,38.5),lambda x,y:-.012*y*y)]
    o+=[C((-36,0,0),(-26,0,0),1.35,1.35,lambda q:WH(np.sin(q[...,0]*3.2+q[...,1])>0,m('strap'),m(['hide','slateD','dark','night','red','ssilk'][t])))]
    if t==0:o+=[C((-24.6,-7,0),(-24.6,7,0),1.0,1.0,m('gold'))]+[leaf((-24.4,k*2.0,1.2),V(.25,k,0),Z,7.0,2.0,'leaf','moss',0) for k in(-1,1)]+[E((-24.6,0,1.2),1.6,m('rose')),E((-37.4,0,0),(1.7,1.9,1.7),m('gold'))]
    if t==1:
        for k in(-1,1):
            a=np.radians(np.linspace(0,330,18));q=[V(-24.6-(2.9-1.8*i/17)*np.sin(a[i])*1.0,k*(4.6+(2.9-1.8*i/17)*(1-np.cos(a[i]))-0),1.0) for i in range(18)];o+=[C(q[i],q[i+1],1.25-.05*i,1.2-.05*i,m('bone')) for i in range(17)]
        o+=[C((-24.6,-5,0),(-24.6,5,0),1.25,1.25,m('steel')),E((-24.6,0,1.2),1.5,m('crystal')),E((-37.4,0,0),(1.7,2.0,1.7),m('steel'))]
    if t==2:o+=[B((-24.8,0,0),(1.7,7.4,1.5),.5,m('tungD'))]+[E((-24.8,k*5.6,1.5),.9,m('brass')) for k in(-1,1)]+[E((-24.8,0,1.0),(2.7,2.7,1.1),m('brass'))]+[E((-24.8,.5,2.0),(1.0,.95,.4),m('g_blue')),B((-24.8,-.9,2.0),(.42,1.0,.35),.1,m('g_blue')),B((-37.2,0,0),(1.5,2.0,1.6),.5,m('brass'))]
    if t==3:o+=[spike((-24.6,k*1.5,0),V(.18,k,0),7.2,1.4,'vsteel',(1.6,0,0)) for k in(-1,1)]+[spike((-25.6,k*1.5,0),V(-.5,k,0),4.4,1.0,'vsteel') for k in(-1,1)]+[E((-24.8,0,1.0),(2.3,2.7,1.0),m('vtrim')),E((-24.8,0,1.6),(1.4,1.8,.8),m('g_vio')),E((-24.8,0,2.2),(.32,1.4,.4),m('night')),spike((-36.6,0,0),(-1,0,0),3.4,1.5,'vsteel')]
    if t==4:o+=sum([wing(V(-24.4,k*1.6,.4),frame(V(0,1,0),Z) if k>0 else rot(0,0,0)@np.diag([1,-1,-1.]),-1,.72,('aeth',),3) for k in(-1,1)],[]);fk=type('f',(),{'a':lambda s,*p:o.extend(flat_(p))})();sunface(fk,V(-24.4,0,1.4),I3,3.4,10);o+=[E((-37.4,0,0),(1.8,1.9,1.8),m('sun'))]
    if t==5:o+=[plate((-25,0,.8),rot(0,0,18),star_poly(5,6.4,2.8),.8,'starg'),E((-25,0,1.9),(1.5,1.5,.7),m('g_white')),plate((-37.8,0,.2),I3,star_poly(5,2.9,1.3),.8,'starg')]
    return o
def arrow(t):
    Wd,T_=WOOD[t],TRIM[t];M=['copper','dam','tung','vsteel','aeth','starm'][t];o=[]
    o.append(plate((0,0,0),I3,[(-25,4.0),(25.5,4.0),(25.5,-4.0),(-25,-4.0)],1.6,bar_mat(Wd,-23.6,24.4,1.0),lambda x,y:-.07*y*y))
    o+=[C((-40,0,0),(-24,0,0),1.35,1.35,m(Wd)),B((-40.4,0,0),(.9,1.9,1.2),.3,m(T_))]
    c1,c2=[('red','page'),('woolD','slate'),('scale','membrane'),('shade','paleD'),('sun','red'),('stars','nebula')][t]
    for k in(-1,1):   # feathers with cut barbs
        o.append(plate((0,0,.2),I3,[(-38.6,k*1.0),(-40.0,k*4.4),(-38.6,k*6.4),(-35.6,k*6.9),(-34.9,k*5.6),(-33.6,k*6.7),(-30.4,k*6.2),(-29.7,k*5.0),(-28.6,k*5.7),(-25.6,k*3.4),(-23.6,k*1.0)][::k],.45,lambda q,d,k=k:WH(np.abs(q[...,0]*.5+q[...,1]*k*.6+17.2-np.round((q[...,0]*.5+q[...,1]*k*.6+17.2)/2.4)*2.4)<.35,m(c2),m(c1))))
    o.append(plate((0,0,1.6),frame((0,1,0),(0,.0,1)),[(-38,-.9),(-37,1.2),(-26,.9),(-24.6,-.9)],.4,c2))
    o+=[K((23.4+i*1.5,0,0),(24.4+i*1.5,0,0),4.3,4.3,m('strap' if i%2 else T_)) for i in range(3)]
    hd_=[[(27,3.0),(26,6.6),(34,4.4),(42,0)],[(27,3.0),(25.6,7.4),(42.5,0)],[(27,3.0),(27,6.4),(36,6.4),(42,0)],[(27,3.0),(23.4,8.0),(29.6,5.6),(30.2,7.6),(35.4,3.6),(44,0)],[(27,3.0),(27.6,6.0),(33,6.6),(38,3.2),(44,0)],[(27,3.0),(24.6,7.2),(33.6,3.6),(44.5,0)]][t]
    o.append(plate((0,0,.2),I3,hd_+[(x,-y) for x,y in hd_[::-1] if y>0],.95,lambda q,d:WH(np.abs(q[...,1])<.5,m(T_),mx(M,q)),lambda x,y:-.03*y*y))
    if t==5:o+=[plate((31.5,0,1.5),I3,star_poly(5,2.8,1.2),.4,'starg')]
    elif t==3:o+=[E((30.5,0,1.2),(1.9,1.3,.6),m('g_vio'))]
    elif t==4:o+=[E((31.5,0,1.2),(1.6,1.6,.7),m('g_aeth'))]
    return o
def wand(t):
    Wd,T_,Gm=WOOD[t],TRIM[t],GEMM[t];o=[plate((0,0,0),I3,[(-19,3.9),(24,3.6),(24,-3.6),(-19,-3.9)],2.0,bar_mat(Wd,-17.4,22.8,.95),lambda x,y:-.08*y*y)]
    q=[V(x,.45*np.sin(x*.55),0) for x in np.linspace(-39,-19,15)];o+=[C(q[i],q[i+1],1.9-.02*i,1.9,m(Wd)) for i in range(14)];o+=[K((-20.6,0,0),(-18.6,0,0),4.7,4.7,m(T_)),K((22.8,0,0),(25.2,0,0),4.1,4.5,m(T_)),E((-39.6,0,0),(2.2,2.3,2.2),m(T_))]
    o+=[C((-36+i*2.6,-1.9,1.0),(-34.6+i*2.6,1.9,1.0),.55,.55,m(CLOTHC[t])) for i in range(5)]
    e=V(33,0,.4)
    if t==0:
        for k in(-1,1):o+=[leaf((25,k*1.2,0),V(1,k*.75,0),Z,7.5,2.1,'leaf','moss',0)]
        fk=type('f',(),{'a':lambda s,*p:o.extend(flat_(p))})();flower(fk,e+V(-.6,0,.8),Z,5.2,'rose','sun',5,.0)
    if t==1:
        a=np.linspace(.4,9.0,34);p=[e+V(np.cos(x)*.72*x*.86,np.sin(x)*.72*x*.86,0) for x in a[::-1]];o+=[C(p[i],p[i+1],1.15-.012*i,1.15-.012*i,m(Wd)) for i in range(33)];o+=[E(e,(2.2,2.2,1.7),m('g_fog'))]
    if t==2:
        o+=[torus(e,5.6,.75,'chitin',Z)]+[C(e,e+V(np.cos(x)*5.6,np.sin(x)*5.6,0),.24,.24,m('silk')) for x in np.linspace(0,2*np.pi,9)[:-1]]+[torus(e,3.4,.24,'silk',Z),E(e+V(0,0,.6),(2.0,2.0,1.4),m('thread'))]+[E(e+V(-.5,.6,1.9),.5,m('g_white'))]
    if t==3:
        a=np.radians(np.linspace(40,320,20));o+=[C(e+V(np.cos(a[i])*5.4,np.sin(a[i])*5.4,0),e+V(np.cos(a[i+1])*5.4,np.sin(a[i+1])*5.4,0),.3+1.4*np.sin(np.pi*i/19),.3+1.4*np.sin(np.pi*(i+1)/19),m('pale')) for i in range(19)]+[E(e+V(1.3,0,.4),(2.7,2.7,2.0),m('vglow')),E(e+V(.7,.9,2.0),.6,m('g_white'))]
    if t==4:
        o+=[C(e,e+V(np.cos(x)*l,np.sin(x)*l,0),1.1,.1,m('sun')) for x,l in((2*np.pi*i/12,8.4 if i%2==0 else 6.6) for i in range(12))]+[E(e,(4.0,4.0,2.0),m('sun')),E(e+V(0,0,1.4),(2.6,2.6,1.2),m('aether')),E(e+V(-.7,.8,2.5),.6,m('g_white'))]
    if t==5:
        o+=[plate(e,I3,star_poly(5,7.2,3.1),1.0,'starg'),E(e+V(0,0,1.2),(1.9,1.9,.8),m('g_white')),torus(e,9.0,.32,'nebula',(.25,1,.55),.6),E(e+V(8.0,-3.0,3.2),1.4,m('stars')),E(e+V(-7.0,2.4,1.6),1.1,m('ember'))]
    return o
def shoot(ps,yaw=0,W=300,H=80,ss=3,scale=2.72,hp=None,oy=None,ox=0,tilt=10):
    r=render2(ps,yaw=yaw,W=W,H=H,oy=0 if oy is None else oy,ox=ox,scale=scale,metal=METAL,ss=ss,tilt=tilt);k=m('hp');out=[]
    for st in (hp or [None]):
        if st:RAMP[k]=HPS[st]
        out.append(paint2(*r,RAMP,FLAT,CL,NOL,soft=()))
    return out,r[0]
LQ={'full':('#ff9c98','#ee4058','#c8243f','#8c1430'),'lag':('#fffbe8','#fbeec4','#efd594','#c9a464'),'empty':('#0c0a14','#17131f','#1d1828','#2a2338')}
def liquid(im,om,st):   # shade the health inside the bar: light on top, dark below
    a=np.array(im);k=om==m('hp')
    for x in np.where(k.any(0))[0]:
        ys=np.where(k[:,x])[0];y0,n=ys[0],max(len(ys),1)
        for y in ys:
            v=(y-y0+.5)/n;i=0 if v<.17 else 1 if v<.55 else 2 if v<.85 else 3;a[y,x,:3]=hx(LQ[st][i])
    return Image.fromarray(a)
def jbar(a):
    c,t=a;ps=flat_({'melee':sword,'ranged':arrow,'magic':wand}[c](t));ims,om=shoot(ps,hp=['full','lag','empty'],tilt=0);bx=ims[0].getbbox();xs=np.where((om==m('hp')).any(0))[0]
    for n,i in zip(('full','lag','empty'),ims):liquid(i,om,n).crop(bx).save(f'out/bar-{c}-{t+1}-{n}.png')
    return f'bar-{c}-{t+1}',[int(xs[0]-bx[0]),int(xs[-1]+1-bx[0])]
if __name__=='__main__':
    import json
    with Pool(4) as p:r=dict(p.map(jbar,[(c,t) for c in('melee','ranged','magic') for t in range(6)]))
    json.dump(r,open('out/bars.json','w'))
    S=Image.new('RGB',(3*620,6*110),(132,134,142))
    for j,c in enumerate(('melee','ranged','magic')):
        for t in range(6):
            f,l,e=[Image.open(f'out/bar-{c}-{t+1}-{n}.png') for n in('full','lag','empty')];x0,x1=r[f'bar-{c}-{t+1}'];im=e.copy();a=int(x0+(x1-x0)*.62);b=int(x0+(x1-x0)*.75);im.paste(l.crop((0,0,b,l.height)),(0,0));im.paste(f.crop((0,0,a,f.height)),(0,0));im=im.resize((im.width*2,im.height*2),0) if im.width*2<610 else im.resize((im.width*2,im.height*2),0);S.paste(im,(j*620+8,t*110+55-im.height//2),im)
    S.save('out/bars.png')
