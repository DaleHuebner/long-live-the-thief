# picture pages: one per class, plus the big weapons
import sys,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
F=lambda s,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
AREA=[('Levels 1–10','The Briarwood','#b9c7a4','#6f8a57'),('Levels 11–20','Greyfog Ridge','#c3ccd3','#7d8c99'),('Levels 21–30','The Loomdeep','#aebfcd','#5f7a90'),('Levels 31–40','The Ghostwood','#c6bbd6','#80709c'),('Levels 41–49','The Sunhold','#a9cbdc','#c08a2c'),('Level 50','The Starfall','#a3a9d6','#5b5fa6')]
SET={'melee':[('Copper','Oh Deer','Copper with real antlers, oak leaves and a thorn-rimmed shield'),('Damascus','Ramshackle','Wavy steel, ram horns and thick fur for the foggy peaks'),('Tungsten','Deadbolt','Heavy bolted plates with glowing keyholes, like a vault door'),('Voidsteel','Void Warranty','Purple-edged spikes and a shield that watches back'),('Aetherium','High Noon','White and gold, winged helmet, sun halo and a sun shield'),('Starmetal','Starstruck','A comet for a crest and a five-pointed star for a shield')],
'ranged':[('Rawhide','Leaf Me Alone','Stitched hide, a collar of leaves and a boar-faced buckler'),('Bearpelt','Bear With Me','A bear hood, claw gloves and a paw print buckler'),('Wyvernhide','Winging It','Teal scales, long horns, little wings and a crystal buckler'),('Shadowhide','Night Owl','An owl hood with glowing eyes, feathers and a moon buckler'),('Sunscale','Sunburn','Golden scales, a frill of sun rays and a sunflower buckler'),('Starscale','Shooting Star','A hood that trails off like a comet, with a star on the end')],
'magic':[('Linen','Late Bloomer','A flower hat, a leafy hem and a pressed-flower ward'),('Wool','Wool I Never','A bobble hat, a cozy poncho, mittens and a fog ward'),('Silk','Web Designer','Webs on every hem and a spider that hangs from the hat'),('Voidsilk','Ghost of a Chance','A hat with its own face and a friendly ghost in the ward'),('Emberweave','Hot Couture','A crown of flames and a robe that burns at the hem'),('Starsilk','Space Case','Planets circle the hat, and the ward is a tiny sky')]}
LAB={'melee':('Helmet','Chestplate','Gloves','Boots','Shield'),'ranged':('Hood','Chestpiece','Gloves','Boots','Buckler'),'magic':('Hat','Robe top','Gloves','Boots','Ward')}
hexc=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5));mix=lambda a,b,t:tuple(int(x*(1-t)+y*t) for x,y in zip(a,b));INK=(30,24,40)
def big(p,z):i=Image.open(p) if isinstance(p,str) else p;return i.resize((i.width*z,i.height*z),0)
def shadow(S,cx,y,w,col):
    d=ImageDraw.Draw(S);d.ellipse((cx-w//2,y-w//11,cx+w//2,y+w//11),fill=col)
def page(cls,out):
    CW,CH,G=1240,900 if cls=='magic' else 800,24;S=Image.new('RGB',(2*CW+3*G,3*CH+4*G+110),(244,241,234));d=ImageDraw.Draw(S);d.text((G+4,28),{'melee':'Melee','ranged':'Ranged','magic':'Magic'}[cls]+' armor, one set per tier',font=F(52),fill=INK)
    for i in range(6):
        lv,ar_,bg,ac=AREA[i];bg,ac=hexc(bg),hexc(ac);mt,nm,ds=SET[cls][i];x,y=G+(i%2)*(CW+G),110+G+(i//2)*(CH+G);d.rounded_rectangle((x,y,x+CW,y+CH),18,fill=bg)
        d.text((x+28,y+20),nm,font=F(40),fill=INK);d.text((x+CW-28,y+30),f'{mt}  ·  {lv}',font=F(25),fill=INK,anchor='ra');d.text((x+28,y+72),ds,font=F(22,False),fill=mix(INK,bg,.12))
        w=Image.open(f'out/{cls}-{i+1}-worn.png');z=4;fig=big(w,z);fx=x+268;shadow(S,fx-20*z//3,y+CH-34,95*z,mix(bg,ac,.45));S.paste(fig,(fx-fig.width//2,y+CH-26-fig.height),fig)
        its=[Image.open(f'out/{cls}-{i+1}-{p}.png') for p in('helm','chest','gloves','boots','shield')];x0,x1=x+530,x+CW-16;row=[(0,1),(2,3,4)];yb=[y+CH-370,y+CH-62]
        for r,ids in enumerate(row):
            wd=(x1-x0)/len(ids)
            for j,n in enumerate(ids):
                cx=int(x0+wd*(j+.5));it=big(its[n],4 if its[n].width*4<wd-4 and its[n].height*4<(CH-490 if r==0 else 236) else 3)
                S.paste(it,(cx-it.width//2,yb[r]-it.height),it);d.text((cx,yb[r]+22),LAB[cls][n],font=F(23),fill=INK,anchor='mm')
    S.save(out);print(out,S.size)
def weapons(out):
    W=2408;S=Image.new('RGB',(W,2110),(244,241,234));d=ImageDraw.Draw(S);d.text((28,28),'Scythe, crossbow and staff, one matching set',font=F(52),fill=INK)
    N=[('scythe','Red Harvest','Scythe','Melee'),('crossbow','Bad Blood','Crossbow','Ranged'),('staff','Bloodshot','Staff','Magic')];cw=(W-4*24)//3;bg=(58,48,66);y0=128
    for i,(k,nm,ty,cl) in enumerate(N):
        x=24+i*(cw+24);d.rounded_rectangle((x,y0,x+cw,y0+1090),18,fill=bg);it=big(f'out/w-{k}.png',5 if k!='scythe' else 5)
        gl=Image.new('RGBA',S.size,(0,0,0,0));im=Image.new('L',(cw,1090),0);ImageDraw.Draw(im).ellipse((cw//2-250,220,cw//2+250,720),fill=120);im=im.resize((cw//8,1090//8)).filter(ImageFilter.GaussianBlur(14)).resize((cw,1090));S.paste(Image.new('RGB',(cw,1090),(150,28,48)),(x,y0),im)
        d=ImageDraw.Draw(S);d.text((x+30,y0+22),nm,font=F(42),fill=(255,236,228));d.text((x+cw-30,y0+34),ty,font=F(27),fill=(255,190,180),anchor='ra');S.paste(it,(x+cw//2-it.width//2,y0+82+(1000-it.height)//2),it)
        y1=y0+1114;d.rounded_rectangle((x,y1,x+cw,y1+840),18,fill=hexc('#a3a9d6'));h=big(f'out/held-{ {"Melee":"melee","Ranged":"ranged","Magic":"magic"}[cl]}.png',4);shadow(S,x+cw//2+{'Melee':10,'Ranged':0,'Magic':50}[cl],y1+792,400,(126,130,186));S.paste(h,(x+cw//2-h.width//2,y1+800-h.height),h)
        d=ImageDraw.Draw(S);d.text((x+30,y1+20),f'{cl}, level 50 set',font=F(27),fill=INK)
    S.save(out);print(out,S.size)
if __name__=='__main__':
    O=sys.argv[1]
    for c in sys.argv[2].split(','):weapons(f'{O}/4-scythe-crossbow-staff.png') if c=='weapons' else page(c,f"{O}/{dict(melee='1-melee',ranged='2-ranged',magic='3-magic')[c]}-armor.png")
