# glvicon.py: the bag pictures of the six magic gloves, the weapon (art/ui/icons/gloves-1..6.png and their sharp copies)
import sys;sys.path.insert(0,'/home/user/bake/all');sys.path.insert(0,'/home/user/bake');sys.argv=['x']
from bake_player import *
from icons import *
from smooth import go
U='/home/user/game/art/';F=[]
for t in range(6):   # one open hand, held up, its palm full of light
    base,tr_,gl,n,q_=GLV[t];mt=m(base);I3=np.eye(3);o=[B((0,0,0),(2.05,2.0,.95),.9,mt),E((0,-1.9,0),(1.75,1.2,1.0),mt)]
    for x,y,an,l,w in((-1.55,1.5,17,2.7,.62),(-.55,1.95,6,3.2,.66),(.52,1.9,-6,3.0,.65),(1.52,1.4,-18,2.3,.58)):
        a=V(x,y,0);d=V(-np.sin(np.radians(an)),np.cos(np.radians(an)),.10);e=a+d*l;o+=[C(a,e,w*1.06,w*.94,mt),E(e+d*.15,(w*1.02,w*1.25,w*1.02),m(gl),rot(0,0,an))]
    o+=[C((1.6,-1.1,.3),(3.0,.1,.5),.86,.72,mt),C((3.0,.1,.5),(3.7,1.6,.5),.72,.62,mt),E((3.75,1.75,.5),(.72,.86,.72),m(gl),rot(0,0,-22))]
    o+=[E((0,.0,.75),(1.75,1.75,.40),m(tr_)),E((0,.0,.95),(1.42,1.42,.36),mt),plate((0,.0,1.45),I3,star_poly(n,1.32,1.32*q_),.16,gl)]
    o+=[K((0,-2.2,0),(0,-5.2,0),1.55,2.55,lambda q:WH(q[...,1]<-.75,m(tr_),mt)),K((0,-2.5,0),(0,-3.0,0),1.75,1.85,m(gl)),E((0,-5.2,0),(2.3,.2,2.3),m('inside'))]
    st=[plate((x,y,2),I3,star_poly(4,r,.30*r),.2,'g_white' if i%2 else gl) for i,(x,y,r) in enumerate(((-4.2,3.6,1.15),(4.3,4.9,.95),(-3.9,-1.2,.75)))]
    (im,),_=shoot(flat_(xf(flat_(o),(0,0,0),rot(0,0,-8))+st),yaw=0,W=150,H=150,scale=3.7,tilt=4,hp=None);im=im.crop(im.getbbox());p=U+f'ui/icons/gloves-{t+1}.png';im.save(p);F.append(p);print(t+1,im.size)
for p,im in zip(F,go(F)):im.save(p.replace('/ui/','/ui4/'))
for p in F:
    for q in(p,p.replace('/ui/','/ui4/')):open(q+'.import','w').write('[remap]\n\nimporter="keep"\n')
if __name__=='__main__':
    S=Image.new('RGB',(6*300,560),(46,38,62))
    for i,p in enumerate(F):
        a=Image.open(p.replace('/ui/','/ui4/'));S.paste(a,(i*300+20,10),a);b=Image.open(U+f'ui4/icons/magic-{i+1}-gloves.png');S.paste(b,(i*300+20,300),b)
    S.save('/tmp/glv.png')
