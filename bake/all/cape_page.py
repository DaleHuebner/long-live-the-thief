# one page with the six capes: the cape alone, then worn by each class from behind and from the front
import sys
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'/mnt/project-files/design/armor-sets/source')
F=lambda s,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
AREA=[('Levels 1–10','#b9c7a4','#6f8a57'),('Levels 11–20','#c3ccd3','#7d8c99'),('Levels 21–30','#aebfcd','#5f7a90'),('Levels 31–40','#c6bbd6','#80709c'),('Levels 41–49','#a9cbdc','#c08a2c'),('Level 50','#a3a9d6','#5b5fa6')]
N=[('Leaf of Absence','Briarwood','Overlapping forest leaves with a leafy collar'),('Mist Opportunity','Greyfog Ridge','Grey wool, a fur collar, and snowy peaks sinking into fog'),('Thread Lightly','Loomdeep','A silver spider web with drops of dew along the hem'),('Null and Void','Ghostwood','A black hole in purple void, with a torn hem breaking apart'),('Hot Pursuit','Sunhold','Flames from deep red to white hot, with a burning hem'),('Milky Wear','Starfall','A spiral galaxy, a gold edge, and stars falling off the hem')]
W1={'melee':'sword','ranged':'slingshot','magic':'wand'}
hexc=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5));mix=lambda a,b,t:tuple(int(x*(1-t)+y*t) for x,y in zip(a,b));INK=(30,24,40)
big=lambda p,z:(lambda i:i.resize((i.width*z,i.height*z),0))(Image.open(p))
CW,CH,G=1740,1090,24;S=Image.new('RGB',(2*CW+3*G,3*CH+4*G+110),(244,241,234));d=ImageDraw.Draw(S);d.text((G+4,28),'Capes, one design per tier',font=F(52),fill=INK)
for i in range(6):
    lv,bg,ac=AREA[i];bg,ac=hexc(bg),hexc(ac);nm,ar,ds=N[i];x,y=G+(i%2)*(CW+G),110+G+(i//2)*(CH+G);d.rounded_rectangle((x,y,x+CW,y+CH),18,fill=bg)
    d.text((x+28,y+20),nm,font=F(40),fill=INK);d.text((x+CW-28,y+30),f'{ar}  ·  {lv}',font=F(25),fill=INK,anchor='ra');d.text((x+28,y+72),ds,font=F(22,False),fill=mix(INK,bg,.12))
    c=big(f'out/cape-alone-{i+1}.png',4);S.paste(c,(x+232-c.width//2,y+150+(CH-190-c.height)//2),c)
    for r,(cl,k) in enumerate(W1.items()):
        cx=x+680+r*420
        for suf,z,yb in(('-back',3,y+690),('',2,y+CH-26)):
            f=big(f'out/cape-{cl}-{i+1}-{k}{suf}.png',z);w=40*z;d.ellipse((cx-w,yb-w//5,cx+w,yb+w//9),fill=mix(bg,ac,.45));S.paste(f,(cx-f.width//2,yb-f.height),f)
S.save(sys.argv[1]);print(S.size)
