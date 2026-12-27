# bars.py: the health bars, one idea for each class and an ornament for each tier (art/ui/bars and four times as large in art/ui4/bars)
# melee: a blade fresh from the fire, that cools to grey steel. ranged: a quiver with ten arrows. magic: a flask of living light.
import resvg_py,io,json,math,sys
from PIL import Image
U='/home/user/game/art/ui/bars/';V='/home/user/game/art/ui4/bars/';W,H=264,54;K='#1a1018'
# metal light, metal, metal dark, second color, second dark, gem
T={1:('#ffd9a0','#d8893e','#8a4a1e','#5c9a48','#2f5a2c','#ff7a9a'),2:('#f2f6fa','#a4b2c2','#5a6678','#d8c8a8','#8a7a5c','#8fe4ff'),3:('#ffe29a','#c8983c','#74501c','#4e4a5a','#2a2632','#7fd8ff'),
   4:('#e2d4ff','#9c86d8','#4c3a84','#3a2e58','#1e1636','#c890ff'),5:('#fffbe6','#ffce52','#b8761c','#f6f2ea','#b4a890','#7ff0e0'),6:('#fff6cc','#f2c860','#a8782c','#4a62c0','#242e70','#ffffff')}
def P(d,f,s=K,w=1.2,x=''):return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
def C(x,y,r,f,s=K,w=1.2,e=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}" {e}/>'
def R(x,y,w,h,r,f,s=K,sw=1.2,e=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" {e}/>'
def star(x,y,r,n=5,k=.45,a0=-90):return 'M'+' L'.join('%.2f %.2f'%(x+math.cos(math.radians(a0+i*180/n))*(r if i%2==0 else r*k),y+math.sin(math.radians(a0+i*180/n))*(r if i%2==0 else r*k)) for i in range(2*n))+'Z'
def defs(t):
    a,b,c,d,e,g=T[t]
    def G(n,*s,v=1):return f'<linearGradient id="{n}" x1="0" y1="0" x2="{0 if v else 1}" y2="{1 if v else 0}">'+''.join(f'<stop offset="{o}" stop-color="{q}"/>' for o,q in s)+'</linearGradient>'
    return '<defs>'+G('m',(0,a),(.45,b),(1,c))+G('d',(0,d),(1,e))+G('hot',(0,'#ff8a5a'),(.3,'#f0403c'),(.62,'#d02038'),(1,'#8e1030'))+G('lag',(0,'#e8a860'),(1,'#a86428'))+G('cold',(0,'#5c6272'),(.5,'#3a3e4c'),(1,'#262834'))+G('steel',(0,'#f4f8fc'),(.5,'#b4bfcc'),(1,'#6c7686'))+G('lea',(0,'#a0683c'),(.5,'#7a4826'),(1,'#4a2a16'))+G('leaf',(0,'#7ab85c'),(1,'#2f6a34'))+G('glass',(0,'#ffffff'),(.18,'#ffffff'),(.4,'#ffffff'),(1,'#ffffff'))+f'<radialGradient id="g" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="{g}"/><stop offset="1" stop-color="{e}"/></radialGradient></defs>'
def orn(t,x,y,r):   # the sign of the tier
    a,b,c,d,e,g=T[t]
    if t==1:   # a wild rose with two leaves
        s=P(f'M{x-r*.4} {y-r*.7}q{-r*.5} {-r*.9} {r*.4} {-r*1.1}q{r*.7} {r*.5} {r*.2} {r*1.1}Z','url(#leaf)')+P(f'M{x-r*.4} {y+r*.7}q{-r*.5} {r*.9} {r*.4} {r*1.1}q{r*.7} {-r*.5} {r*.2} {-r*1.1}Z','url(#leaf)')
        for i in range(5):n=math.radians(i*72-90);s+=C('%.2f'%(x+math.cos(n)*r*.55),'%.2f'%(y+math.sin(n)*r*.55),'%.2f'%(r*.48),'#e8587c',w=1)
        return s+C(x,y,r*.36,'#ffd870',w=.9)
    if t==2:   # ram horns around ice
        return ''.join(P(f'M{x} {y+k*r*.35}c{r*1.1} {k*r*.1} {r*1.1} {k*r*1.35} {-r*.1} {k*r*1.25}c{-r*.75} {-k*r*.05} {-r*.6} {-k*r*.8} 0 {-k*r*.55}','none',K,r*.62)+P(f'M{x} {y+k*r*.35}c{r*1.1} {k*r*.1} {r*1.1} {k*r*1.35} {-r*.1} {k*r*1.25}c{-r*.75} {-k*r*.05} {-r*.6} {-k*r*.8} 0 {-k*r*.55}','none','#e4d6b8',r*.38) for k in(-1,1))+P(star(x,y,r*.75,4,.6),'url(#g)')
    if t==3:   # a cog of brass
        return ''.join(R(x-r*.17,y-r*1.05,r*.34,r*2.1,1,'url(#m)',e=f'transform="rotate({k*45} {x} {y})"') for k in range(4))+C(x,y,r*.78,'url(#m)')+C(x,y,r*.4,'url(#g)')
    if t==4:   # a moon that holds a light
        return P(f'M{x+r*.55} {y-r}A{r*1.05} {r*1.05} 0 1 0 {x+r*.55} {y+r}A{r*.8} {r*.95} 0 1 1 {x+r*.55} {y-r}Z','url(#m)')+C(x+r*.2,y,r*.42,'url(#g)')
    if t==5:return P(star(x,y,r*1.2,12,.68),'url(#m)')+C(x,y,r*.55,'url(#g)')
    return P(star(x,y,r*1.2),'url(#m)')+P(star(x,y,r*.6),'#fffdf0','none',0)
def melee(t,lay):
    a,b,c,d,e,g=T[t];cy=27;h=[0,10,10.5,11,10,10.5,10.5][t]
    # blade outlines
    tip={1:f'L222 {cy-h}Q246 {cy-h+1} 258 {cy}Q246 {cy+h-1} 222 {cy+h}',2:f'L226 {cy-h}L258 {cy}L226 {cy+h}',3:f'L240 {cy-h}L254 {cy-3}V{cy+3}L240 {cy+h}',
         4:f'Q80 {cy-h-3} 100 {cy-h}T140 {cy-h}T180 {cy-h}T220 {cy-h}Q244 {cy-h} 258 {cy}Q244 {cy+h} 220 {cy+h}Q200 {cy+h+3} 180 {cy+h}T140 {cy+h}T100 {cy+h}T60 {cy+h}',5:f'Q140 {cy-h-3} 214 {cy-h}Q242 {cy-h+1} 260 {cy}Q242 {cy+h-1} 214 {cy+h}Q140 {cy+h+3} 60 {cy+h}',6:f'L212 {cy-h}L224 {cy-h-4}L232 {cy-h+2}L260 {cy}L232 {cy+h-2}L224 {cy+h+4}L212 {cy+h}'}[t]
    D=f'M50 {cy-h}{tip}L50 {cy+h}Z';I=f'transform="translate(48 {cy}) scale(.972 .74) translate(-48 {-cy})"'
    s=''
    if lay=='empty':
        s+=P(D,'url(#steel)',w=1.6)+P(D,'url(#cold)','#14121a',1,I)
        s+=P(f'M60 {cy}H214','none','#6a7084',1.2)+P(f'M58 {cy-1.2}H214','none','#1c1c26',1)
        for x in(88,131,166,205):s+=P(f'M{x} {cy-7}l3 4 -3 3 4 4 -2 3','none','#17161e',.9)
    else:
        f='url(#hot)' if lay=='full' else 'url(#lag)'
        s+=P(D,f,'#ffb060' if lay=='full' else '#ffe8b0',1.4,I)
        if lay=='full':s+=P(f'M56 {cy-5.4}H222','none','#ffd0a0',1.5,'opacity=".75"')+P(f'M60 {cy+4.6}H216','none','#6c0c28',1.4,'opacity=".5"')
    if lay=='empty' or 1:   # the hilt lies over the start of the blade
        s+=R(10,cy-4.5,30,9,3,'url(#lea)')+''.join(P(f'M{x} {cy-4}l4 8','none',c if t!=6 else b,1.3) for x in range(14,36,6))+C(8,cy,6.2,'url(#m)')+C(6.8,cy-1.4,1.7,a,'none',0)
        gd={1:f'M40 {cy-19}Q50 {cy-15} 47 {cy-8}V{cy+8}Q50 {cy+15} 40 {cy+19}Q36 {cy} 40 {cy-19}Z',3:f'M37 {cy-22}H49V{cy+22}H37Z',4:f'M52 {cy-25}Q40 {cy-14} 48 {cy}Q40 {cy+14} 52 {cy+25}Q34 {cy+16} 38 {cy}Q34 {cy-16} 52 {cy-25}Z',5:f'M38 {cy-20}L46 {cy-24} 48 {cy-12} 50 {cy} 48 {cy+12} 46 {cy+24} 38 {cy+20} 42 {cy}Z'}.get(t,f'M38 {cy-17}Q50 {cy-14} 48 {cy}Q50 {cy+14} 38 {cy+17}Q40 {cy} 38 {cy-17}Z')
        s+=P(gd,'url(#m)',w=1.4)+orn(t,44,cy,8)
    return s
def arrow(x,t,lay):   # one arrow in the quiver: its feathers and the end of its shaft stand over the edge
    a,b,c,d,e,g=T[t];top=5;f={1:('#f04848','#fff0e0'),2:('#e84450','#c8d4e0'),3:('#e84050','#4aa0a8'),4:('#e03a58','#8a70d0'),5:('#f04440','#ffd45a'),6:('#ee4260','#7a92f0')}[t]
    if lay=='empty':   # a missing arrow leaves the faint outline of the whole arrow, feathers and all
        w='none';o=''
        for d in[f'M{x+k*1.4} {top+3.2}Q{x+k*7.2} {top+.4} {x+k*6.9} {top+7}V{top+15}Q{x+k*6.3} {top+19.6} {x+k*1.4} {top+21.4}Z' for k in(-1,1)]+[f'M{x-1.4} {top+21.4}V33M{x+1.4} {top+21.4}V33',f'M{x-1.9} {top-1.4}H{x+1.9}V{top+2}H{x-1.9}Z']:o+=P(d,'#f4e6cc' if d[-1]=='Z' else w,'#1a1018',1.7,'fill-opacity=".12" stroke-opacity=".30"')+P(d,w,'#fff0d8',.9,'stroke-opacity=".75"')
        o+=P(''.join(f'M{x+k*2.2} {y+2.8}L{x+k*5.4} {y+.6}' for k in(-1,1) for y in(top+7,top+12)),w,'#fff0d8',.9,'stroke-opacity=".35"')
        return R(x-3.6,33,7.2,3.6,1.6,'#120a10',K,.8)+o
    if lay=='lag':q='#d89850';f=(q,q)
    s=P(f'M{x} {top+1}V36','none',K,4)+P(f'M{x} {top+1}V36','none','#dcb27a' if lay=='full' else f[0],2)
    for k in(-1,1):
        s+=P(f'M{x+k*1.2} {top+3}Q{x+k*7.6} {top} {x+k*7.2} {top+7}V{top+15}Q{x+k*6.6} {top+20} {x+k*1.2} {top+22}Z',f[0],w=1.1)
        s+=''.join(P(f'M{x+k*1.8} {y+3}L{x+k*6.2} {y}','none',f[1],1.5) for y in((top+7,top+12) if lay=='full' else ()))
    return s+R(x-2,top-1.6,4,4,1.2,a if lay=='full' else f[0],sw=.9)
def ranged(t,lay):
    a,b,c,d,e,g=T[t];s='';x0,x1=36,228;n=(x1-x0)/10
    for i in range(10):s+=arrow(x0+n*(i+.5),t,lay)
    # the body of the quiver, with the bar let into the leather
    if lay=='empty':
        s+=P('M26 32H238Q244 32 243 37L240 49Q239 52 234 52H30Q25 52 24 49L21 37Q20 32 26 32Z','url(#lea)',w=1.6)+P('M27 34H237','none','#c89060',1.1,'opacity=".8"')+P('M28 50.2H236','none','#e8c090',.9,'stroke-dasharray="3 2.4" opacity=".7"')
        s+=R(x0-3,35.6,x1-x0+6,12.8,4,'#1c0f16','#120a10',1.2)
    else:s+=R(x0-2,36.6,x1-x0+4,10.8,3.4,'url(#hot)' if lay=='full' else 'url(#lag)','none',0)+(P(f'M{x0} 39H{x1}','none','#ffc09a',1.4,'opacity=".7"') if lay=='full' else '')
    for x in(24,240):s+=R(x-6,29.5,12,22.8,3,'url(#m)',sw=1.4)
    s+=orn(t,18 if t!=4 else 16,39,7.8)+f'<g transform="translate(264 0) scale(-1 1)">{orn(t,18 if t!=4 else 16,39,7.8)}</g>'
    return s
def magic(t,lay):
    a,b,c,d,e,g=T[t];cy=28;s=''
    D=f'M42 {cy-10}H226V{cy+10}H42A19 19 0 1 1 42 {cy-10}Z';I=f'M39.5 {cy-7}H223V{cy+7}H39.5A15.4 15.4 0 1 1 39.5 {cy-7}Z'
    if lay=='empty':
        s+=P(D,'#cfe6f4',w=1.6,x='fill-opacity=".55"')+P(I,'#1c1426','#0e0a14',.8,'fill-opacity=".9"')
        s+=''.join(P(f'M{x} {cy+7}v{-4 if k%2 else -6}','none','#8894a8',1) for k,x in enumerate(range(62,216,14)))
    else:
        s+=P(I,'url(#hot)' if lay=='full' else 'url(#lag)','none',0)
        if lay=='full':
            s+=P(f'M15 {cy+6}Q26 {cy+18} 40 {cy+6}H220V{cy+7}H39.5A15.4 15.4 0 0 1 12 {cy+5}Z','#6c0c3a','none',0,'opacity=".55"')
            for x,y,r in((22,cy+3,3),(31,cy-5,2),(34,cy+6,1.6),(20,cy-6,1.5)):s+=C(x,y,r,'#ffb0a0','none',0,'opacity=".6"')
    # shine of the glass
    s+=P(f'M46 {cy-7.4}H212','none','#fff',2.2,'opacity=".62"')+P(f'M14 {cy-6}Q19 {cy-13} 28 {cy-13.5}','none','#fff',2.8,'opacity=".8"')+P(f'M60 {cy+8}H140','none','#fff',1,'opacity=".3"')
    # the metal: a collar at the bulb, two rings, the cap with the sign of the tier
    s+=R(43,cy-12.5,7,25,2,'url(#m)',sw=1.3)
    for x in(219,):s+=R(x,cy-12.5,9,25,2.4,'url(#m)',sw=1.4)
    s+=R(227,cy-7.5,7,15,1.6,'url(#lea)',sw=1.2)+orn(t,244,cy,11 if t!=2 else 9.5)
    # a claw that holds the bulb
    s+=P(f'M9 {cy+15}Q14 {cy+23} 28 {cy+23.4}Q42 {cy+23} 46 {cy+12}','none',K,5)+P(f'M9 {cy+15}Q14 {cy+23} 28 {cy+23.4}Q42 {cy+23} 46 {cy+12}','none',b,2.8)+C(9,cy+14.5,2.6,a)
    return s
F={}
for n,fn,f in(('melee',melee,(52,250)),('ranged',ranged,(36,228)),('magic',magic,(10,219))):
    for t in range(1,7):
        F[f'bar-{n}-{t}']=f
        for lay in('empty','lag','full'):
            svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{defs(t)}{fn(t,lay)}</svg>'
            im=Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg,width=W*4,height=H*4)))).convert('RGBA')
            p=f'bar-{n}-{t}-{lay}.png';im.save(V+p);im.convert('RGBa').resize((W,H),Image.BOX).convert('RGBA').save(U+p)
json.dump(F,open(U+'fill-start-end.json','w'))
S=Image.new('RGB',(1640,700),(70,110,80))
for i,n in enumerate(('melee','ranged','magic')):
    for t in range(1,7):
        z=F[f'bar-{n}-{t}'];q=[1,.72,.5,.85,.3,.6][t-1];e=Image.open(V+f'bar-{n}-{t}-empty.png');f=Image.open(V+f'bar-{n}-{t}-full.png');x=int((z[0]+(z[1]-z[0])*q)*4);f=f.crop((0,0,x,H*4)) if q<1 else f
        e.alpha_composite(f);e=e.resize((W*2,H*2),Image.LANCZOS);S.paste(e,(8+i*544,(t-1)*116+4),e)
S.save('/tmp/c.png')
