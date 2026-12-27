"""The hair styles of the player and the townspeople: all/styles.py, baked one by one"""
from custom import *
import custom as cu
from styles import *
import kit
import styles
STYLE=dict(messy=messy,short=short,swept=swept,buzz=lambda f,mt:crop(f,1.04,rh*.16,ry*.46,'buzzm'),mohawk=mohawk,afro=afro,viking=viking,tail=tail,bob=bob,long=long_,braids=braids,dreads=dreads,bun=bun,bald=cu.bald)
def under(f,mt,full):   # what is seen of the hair under a hat: close to the head, from the forehead over the temples to the neck
    from styles import lock,cap,at,out,wrap,side,V,np
    if full:cap(f,mt,1.07,.20,.36,low=-.72,tone=-.9)
    else:styles.crop(f,1.045,rh*.10,ry*.40,mt,-.50)
    g=np.random.RandomState(3)
    for th,y in((-57,-.02),(-47,.20),(-37,.10),(-27,.30),(-17,.18),(-7,.34),(3,.20),(13,.33),(23,.17),(33,.28),(43,.08),(53,.16),(61,-.06)):   # over the forehead
        a=th+5;s=np.sqrt(max(.05,1-y*y*.8));lock(f,mt,[at(th*.96,66,1.05),at(th,48,1.13),at(th+2,34,1.13),out(a)*1.085*s+V(0,y,0)],.128,.85,wob=.03,tone=g.uniform(-.15,.12))
    n=17 if full else 15
    for lay in((0,1) if full else (0,)):
        for i in range(n):   # around the sides and the back
            th=66+(i+.5*lay)*(228/(n-1))+g.uniform(-3,3)
            if th>296:continue
            b=np.clip((wrap(th)-75)/60,0,1);e=(-.30-.42*b if full else -.02-.36*b)+.10*g.rand()+.10*lay;d=5*side(th);k=1.13+.05*lay
            lock(f,mt,[at(th,60,1.05),at(th,42,k),at(th+d*.3,18,k+.03),at(th+d,e*30,k+.02),out(th+d*1.4)*(1.10+.03*lay)*np.sqrt(max(.3,1-e*e*.8))+V(0,e,0)],.150 if full else .125,.85,wob=.03,tone=-.25+.2*lay+g.uniform(-.1,.1))
UNDER=dict(underfull=lambda f,mt:under(f,mt,True),undershort=lambda f,mt:under(f,mt,False))
def one_style(n):   # one style on its own, for the pool
    from bake_player import Model,NM,G,bone,kit,C as _c;import base
    M=Model({**NM,**{i:k for k,i in kit.ID.items() if i not in NM}})
    for k in('brow','xhair','iris','fade','buzzm'):M.names[kit.ID[k]]=k
    f=G(0,crouch=.15,lean=0,step=1.0,stance=3.7);f.P=[];f.cur='face';cu.F0['face'](f,'iris','brow',.86);face=list(f.P);f.P=[];f.cur='hair_'+n;{**STYLE,**UNDER}[n](f,'xhair');g=f.P
    for p in g:p.part='hair_'+n
    if g:M.add('hair_'+n,g,bone,occl=g+face)
    return n,M.parts.get('hair_'+n,[]),M.names
