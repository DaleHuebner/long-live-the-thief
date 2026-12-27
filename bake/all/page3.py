# the page that shows the star weapons next to the ones in the game now
import sys;sys.path.insert(0,'..')
from smooth import go
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
K=('scythe','crossbow','staff');C=('melee','ranged','magic');N=go([f'out/w3-{k}.png' for k in K]);O=go([f'out/now-{k}.png' for k in K]);H=go([f'out/held3-{c}-6.png' for c in C])
FD='/home/user/game/art/font/';import glob;ff=sorted(glob.glob('/home/user/game/**/*.ttf',recursive=True));b=[f for f in ff if 'Bold' in f and 'Ital' not in f] or ff;F=lambda s:ImageFont.truetype(b[0],s)
W,Ht=2400,1800;y=np.linspace(0,1,Ht)[:,None,None];bg=np.array([[[74,78,116]]])*(1-y)+np.array([[[138,132,160]]])*y;S=Image.fromarray(np.broadcast_to(bg,(Ht,W,3)).astype(np.uint8)).convert('RGBA');d=ImageDraw.Draw(S)
T=[('Good Night','A crescent moon with a star map on the blade'),('Long Shot','Wings like comet tails, the bolt is a falling star'),('Last Word','A star in a moon, with three small worlds around it')]
def put(im,cx,cy,z,glow=None):
    im=im.resize((int(im.width*z),int(im.height*z)),Image.LANCZOS);x,y=int(cx-im.width/2),int(cy-im.height/2)
    if glow:
        a=im.getchannel('A');p=60;g=Image.new('L',(im.width+2*p,im.height+2*p));g.paste(a,(p,p));g=g.resize((g.width//4,g.height//4)).filter(ImageFilter.GaussianBlur(6)).resize(g.size).point(lambda v:int(v*.55));S.paste(Image.new('RGBA',g.size,glow),(x-p,y-p),g)
    S.alpha_composite(im,(x,y))
for i in range(3):
    cx=W*(i+.5)/3;d.rounded_rectangle((cx-380,24,cx+380,Ht-24),26,fill=(40,42,74,255));d=ImageDraw.Draw(S)
    d.text((cx,74),T[i][0],font=F(62),fill=(255,236,170),anchor='mm');d.text((cx,134),T[i][1],font=F(29),fill=(214,220,244),anchor='mm')
    put(N[i],cx,590,.98,(150,180,255,255))
    d.text((cx-210,1060),'In the game now',font=F(28),fill=(190,196,226),anchor='mm');d.text((cx+150,1060),'In your hands',font=F(28),fill=(190,196,226),anchor='mm')
    put(O[i],cx-235,1380,.50);put(H[i],cx+130,1410,.98*min(1,430/(H[i].width*.9)))
S.convert('RGB').save('/tmp/w3page.png');print(b[:1],[h.size for h in H])
