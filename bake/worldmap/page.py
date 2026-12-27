import sys,json
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
AREA=[('Levels 1–10','The Briarwood','#b9c7a4','#6f8a57'),('Levels 11–20','Greyfog Ridge','#c3ccd3','#7d8c99'),('Levels 21–30','The Loomdeep','#aebfcd','#5f7a90'),('Levels 31–40','The Ghostwood','#c6bbd6','#80709c'),('Levels 41–49','The Sunhold','#bcd6df','#7fa3b0'),('Level 50','The Starfall','#a3a9d6','#5b5fa6')]
N=[('Pine','Copper','A thorny rose vine climbs the trunk','Orange nuggets in a mossy boulder, green where they tarnish'),('Mahogany','Damascus','Wind-bent, rust red, with grey moss hanging down','Sheets of wavy folded steel standing in split slate'),('Ebony','Tungsten','Black wood wrapped in glowing thread, with silk cocoons','Heavy metal cubes tied up in glowing thread'),('Ghostwood','Voidsteel','A white willow with a worried face','A split rock with sharp pieces floating over purple light'),('Glowbark','Aetherium','Light runs up the bark into golden leaves','Sky-blue crystals in white marble with gold seams'),('Starbark','Starmetal','A nebula for a crown, with little stars hanging from it','Silver metal with glowing gold seams, set in black glass')]
hexc=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5));mix=lambda a,b,t:tuple(int(x*(1-t)+y*t) for x,y in zip(a,b));INK=(30,24,40)
big=lambda p,z:(lambda i:i.resize((i.width*z,i.height*z),0))(Image.open(p).convert('RGBA'))
IC='/mnt/project-files/design/class-ui/icons/'
CW,CH,G=1500,900,24;S=Image.new('RGB',(2*CW+3*G,3*CH+4*G+110),(244,241,234));d=ImageDraw.Draw(S);d.text((G+4,28),'Trees and rocks to gather, one of each per area',font=F(52),fill=INK)
for i in range(6):
    lv,ar,bg,ac=AREA[i];bg,ac=hexc(bg),hexc(ac);tn,rn,td,rd=N[i];x,y=G+(i%2)*(CW+G),110+G+(i//2)*(CH+G);d.rounded_rectangle((x,y,x+CW,y+CH),18,fill=bg)
    d.text((x+28,y+20),ar,font=F(40),fill=INK);d.text((x+CW-28,y+30),lv,font=F(25),fill=INK,anchor='ra')
    def put(p,z,cx,yb,sw=.8):
        im=big(p,z);w=int(im.width*sw/2);nm=p[4:-4];ft=json.load(open(f'out/foot-{i+1}.json'))[nm][0]*z if nm[0]=='t' else im.width//2;sx=cx-im.width//2+ft;d.ellipse((sx-w,yb-w//5-6,sx+w,yb+w//6-6),fill=mix(bg,ac,.5));S.paste(im,(cx-im.width//2,yb-im.height),im);return im
    put(f'out/tree-{i+1}@2.72.png',2,x+330,y+CH-104,.5);d.text((x+330,y+CH-64),f'{tn} tree',font=F(27),fill=INK,anchor='mm');d.text((x+330,y+CH-30),td,font=F(19,False),fill=mix(INK,bg,.1),anchor='mm')
    put(f'out/rock-{i+1}@2.72.png',3,x+890,y+440,.9);d.text((x+890,y+476),f'{rn} rock',font=F(27),fill=INK,anchor='mm');d.text((x+890,y+510),rd,font=F(19,False),fill=mix(INK,bg,.1),anchor='mm')
    im=big(IC+f'mat-0-{i+1}.png',4);S.paste(im,(x+1330-im.width//2,y+330-im.height//2),im);d.text((x+1330,y+476),rn,font=F(23),fill=INK,anchor='mm')
    put(f'out/stump-{i+1}@2.72.png',2,x+735,y+CH-104,.8);d.text((x+735,y+CH-64),'Chopped',font=F(23),fill=INK,anchor='mm')
    put(f'out/empty-{i+1}@2.72.png',2,x+1025,y+CH-104,.9);d.text((x+1025,y+CH-64),'Mined',font=F(23),fill=INK,anchor='mm')
    im=big(IC+f'mat-3-{i+1}.png',3);S.paste(im,(x+1330-im.width//2,y+CH-168-im.height//2),im);d.text((x+1330,y+CH-64),f'{tn} logs',font=F(23),fill=INK,anchor='mm')
S.save(sys.argv[1]);print(S.size)
