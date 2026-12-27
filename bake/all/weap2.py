# the darker crossbow and staff, then the page that compares both scythes
import wp2
from wp import *
from multiprocessing import Pool
from PIL import ImageDraw,ImageFont
wp2.recolor()
def job(n):
    ps=crossbow() if n=='crossbow' else staff();yaw=-16 if n=='crossbow' else 0
    if n=='crossbow':ps=xf(ps,(0,0,0),rot(0,-24,-34))
    im=paint(ps,yaw=yaw,W=280,H=280,ss=3,ox=0,oy=112,H0=(0,40,0));im.crop(im.getbbox()).save(f'out/w-{n}2.png')
with Pool(2) as p:p.map(job,['crossbow','staff'])
F=lambda s,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s);INK=(30,24,40)
big=lambda p,z:(lambda i:i.resize((i.width*z,i.height*z),0))(Image.open(p));G='/mnt/project-files/design/armor-sets/game-size/'
W=2008;S=Image.new('RGB',(W,2050),(244,241,234));d=ImageDraw.Draw(S);d.text((28,26),'Red Harvest, two versions',font=F(50),fill=INK)
for k,(p,t,c) in enumerate(((G+'scythe.png','First version','Straight handle, bright red, purple-black bone'),('out/w-scythe2.png','Second version','Twisted dead wood, blood crystals, deeper red and charcoal'))):
    x=24+k*992;d.rounded_rectangle((x,110,x+968,1190),18,fill=(150,152,166));d.text((x+28,130),t,font=F(38),fill=INK);d.text((x+28,182),c,font=F(24,False),fill=INK);i=big(p,5);S.paste(i,(x+484-i.width//2,225+(945-i.height)//2),i)
d.rounded_rectangle((24,1214,W-24,2026),18,fill=(163,169,214));d.text((52,1234),'All three in the second version\'s colors',font=F(38),fill=INK)
for k,c in enumerate(('melee','ranged','magic')):
    i=big(f'out/held-v2-{c}-6.png',4);x=24+int(1960*(k+.5)/3);d.ellipse((x-190,1960,x+190,2010),fill=(126,130,186));S.paste(i,(x-i.width//2,1994-i.height),i)
S.save('out/scythe-page.png')
