# the pictures of the six cloths: a neat stack, folded three times, with a woven stripe and one loose corner
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,sys
U='/home/user/game/art/ui/icons/';V='/home/user/game/art/ui4/icons/'
C={1:('e9dcc0','2f7a42','linen'),2:('8c9aae','c98a24','wool'),3:('e8eef6','7a5aa8','silk'),4:('5a2f9a','a87cf0','veil'),5:('d8582a','ffc23c','ember'),6:('3f3f9c','e070c0','night')}
hx=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)],float)
def mix(a,b,t):return tuple(int(v) for v in np.clip(a+(b-a)*t,0,255))
W,H,S=232,176,4
def draw(i):
    a,b,k=C[i];a=hx(a);b=hx(b);ink=np.array([24,16,30.]);wh=np.array([255,252,244.]);im=Image.new('RGBA',(W*S,H*S));d=ImageDraw.Draw(im);P=lambda *q:[(x*S,y*S) for x,y in q]
    lo=a*.45+np.array([20,8,40])*.25
    x0,x1,sk,top,dep=18,190,30,34,40   # front left, front right, how far the top leans, y of the back edge, depth of the top
    def band(y,h,x0,x1,seed):   # one folded layer seen from the front: round, light on top, dark in the crease
        n=int(h*S)
        d.rounded_rectangle([(x0-3)*S,(y-3)*S,(x1+3)*S,(y+h+3)*S],radius=int((h/2+3)*S),fill=(*ink.astype(int),255))
        m=Image.new('L',im.size);ImageDraw.Draw(m).rounded_rectangle([x0*S,y*S,x1*S,(y+h)*S],radius=int(h/2*S),fill=255);g=np.zeros((H*S,W*S,4),np.uint8);yy=(np.arange(H*S)/S-y)/h
        t=np.clip(1-np.abs(yy-.32)*1.7,0,1)[:,None];xx=np.arange(W*S)[None,:]/S;wv=.5+.5*np.sin(xx*.21+seed)*np.sin(xx*.083+seed*2)
        col=lo+(a-lo)*np.clip(t+.10*wv-.05,0,1)[...,None];st=((xx>x1-46)&(xx<x1-34)|(xx>x1-30)&(xx<x1-26));cs=b*.55+(b-b*.55)*np.clip(t,0,1)[...,None];col=np.where(st[...,None],cs,col);hi=np.clip(1-np.abs(yy-.24)*9,0,1)[:,None,None]*.45;col=col+(wh-col)*hi
        g[...,:3]=np.clip(col,0,255);g[...,3]=255;im.paste(Image.fromarray(g),(0,0),m)
        # the round end of the fold, on the left: rings
        cx,cy=(x0+h*.5)*S,(y+h*.5)*S
        for r,c in((h*.36,mix(a,ink,.35)),(h*.24,mix(a,wh,.15)),(h*.12,mix(a,ink,.45))):d.ellipse([cx-r*S,cy-r*S,cx+r*S,cy+r*S],fill=(*c,255))
    q=P((x0+sk+6,top),(x1+sk,top+1),(x1+2,top+dep+8),(x0+4,top+dep+8))
    band(120,32,x0+2,x1+2,1.);band(92,32,x0-2,x1-3,2.6)
    d.line(q+[q[0]],fill=(*ink.astype(int),255),width=7*S,joint='curve');d.polygon(q,fill=(*mix(a,wh,.22),255))
    # right side of the stack, in the shade, between the top and the lower layers
    for y,h,xx in((120,32,x1+2),(92,32,x1-3),(64,32,x1)):
        s=P((xx-8,y+h*.5),(xx,y+3),(xx+sk*.92,y-dep+10),(xx+sk*.98,y-dep+h-6),(xx,y+h-2));d.line(s+[s[0]],fill=(*ink.astype(int),255),width=5*S,joint='curve');d.polygon(s,fill=(*mix(lo,a,.30),255))
    band(120,32,x0+2,x1+2,1.);band(92,32,x0-2,x1-3,2.6);d.polygon(q,fill=(*mix(a,wh,.22),255));band(64,32,x0,x1,4.)
    d.polygon(P((x0+sk+8,top+2),(x1+sk-3,top+3),(x1-2,top+dep-6),(x0+8,top+dep-6)),fill=(*mix(a,wh,.20),255))
    for u0,u1 in((x1-46,x1-34),(x1-30,x1-26)):d.polygon(P((u0+sk-2,top+2),(u1+sk-2,top+2),(u1,top+dep-3),(u0,top+dep-3)),fill=(*mix(b,wh,.12),255))
    d.line(P((x0+16,top+dep-3),(x1-52,top+dep-3)),fill=(*mix(a,wh,.75),255),width=2*S)
    if k in('night','silk','ember'):
        g=np.random.RandomState(i)
        for _ in range(11):x,y=g.uniform(x0+34,x1-56),g.uniform(top+7,top+dep-9);r=g.uniform(1.4,2.8);d.polygon(P((x,y-r*1.5),(x+r*.5,y),(x,y+r*1.5),(x-r*.5,y)),fill=(255,250,225,255));d.polygon(P((x-r*1.5,y),(x,y-r*.5),(x+r*1.5,y),(x,y+r*.5)),fill=(255,250,225,255))
    return im.convert('RGBa').resize((W,H),Image.LANCZOS).convert('RGBA')
for i in C:
    b=draw(i);b.save(V+f'mat-2-{i}.png');b.convert('RGBa').resize((W//4,H//4),Image.BOX).convert('RGBA').save(U+f'mat-2-{i}.png')
if len(sys.argv)>1:
    s=Image.new('RGB',(1440,260),(60,50,50))
    for i in C:a=Image.open(V+f'mat-2-{i}.png');s.paste(a,((i-1)*240,10),a);t=a.resize((40,30),Image.LANCZOS);s.paste(t,((i-1)*240+90,210),t)
    s.save(sys.argv[1])
