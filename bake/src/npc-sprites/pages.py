# Character pages: python3 pages.py <sprite folder> <out folder>
import sys
from sheets import *
from enemies import ground
D='/mnt/project-files/design/'
MAIN=[('remy','Remy Dee','Healer and your oldest friend','You meet her in Starbrook'),('corvin','Corvin Vale','A Collector with very good manners','You meet him in the Loomdeep'),('wren',"Wren Vale","Corvin's sister, locked in a tower",'You meet her in the Sunhold'),('maren','Queen Maren','Rules the Sunhold','You meet her in the Sunhold'),
('nodd','Nodd',"A young Voidguard who can't stay awake",'You meet him on Greyfog Ridge'),('button','Button','The golem you fix for the weavers','You meet it in the Loomdeep'),('young','Young Alden','The ghost of who the Regent used to be','You follow him in the Ghostwood'),('collector','A Collector',"One of the Crown's people",'They hunt you from the Briarwood on')]
TOWN=[('singer','The Singer','Starbrook','The village sings when its lamps come back'),('miner','The Bell Miner','Bellridge','Rings the real bell in the fog'),('weaver','The Weaver','Threadwell',"Knits Button's scarf"),('chandler','The Candle Maker','Dimwick','Keeps a light on against the dark'),('glassmaker','The Lamp Maker','Afterglow','Makes the lamps the Crown keeps draining'),('lookout','The Lookout','Longshot','Watches the pit from its edge')]
def page(src,title,sub,rows,out,bg=(134,138,150),z=4):
    pad=60;R=[]
    for r in rows:
        A=[Image.open(f'{src}/{k[0]}.png') for k in r];R.append((r,[a.resize((a.width*z,a.height*z),0) for a in A]))
    cell=max(max(a.width for _,A in R for a in A)+50,600);W=cell*max(len(r) for r,_ in R)+pad*2;hs=[max(a.height for a in A)+190 for _,A in R];S=Image.new('RGBA',(W,150+sum(hs)+20),bg+(255,));d=ImageDraw.Draw(S)
    d.text((pad,48),title,font=fb(54),fill=INK);d.text((pad+d.textlength(title,font=fb(54))+24,70),sub,font=fr(30),fill=INK);y=150
    for (r,A),h in zip(R,hs):
        for i,(k,a) in enumerate(zip(r,A)):
            cx=int(pad+cell*(i+.5+(max(len(q) for q,_ in R)-len(r))/2));by=y+h-190;ground(S,a,cx,by,12);S.alpha_composite(a,(cx-a.width//2,by-a.height));d=ImageDraw.Draw(S)
            d.text((cx,by+44),k[1],font=fb(38),fill=INK,anchor='mm')
            for j,t in enumerate(k[2:]):d.text((cx,by+88+j*36),t,font=fit(d,t,cell-24,fr,26),fill=INK,anchor='mm')
        y+=h
    S.convert('RGB').save(out);return S.size
def lineup(src,out,z=3,bg=(132,134,142)):
    C=D+'class-sprites/3-halfway-detailed-v9/game-size/';op=lambda p:(lambda i:i.crop(i.getbbox()))(Image.open(p))
    rows=[[(C+'melee.png','Melee (yours)'),(C+'ranged.png','Ranged (yours)'),(C+'magic.png','Magic (yours)')]+[(f'{src}/{k[0]}.png',k[1]) for k in MAIN[:4]],
          [(f'{src}/{k[0]}.png',k[1]) for k in MAIN[4:]]+[(D+'enemy-sprites/game-size/voidsteel-knight.png','Voidguard (drawn earlier)'),(D+'boss-sprites/game-size/void-regent.png','Alden, the Void Regent (drawn earlier)')],
          [(f'{src}/{k[0]}.png',k[2]) for k in TOWN]]
    rows=[[(op(p),t) for p,t in r] for r in rows];mw=lambda i:max(i.width*z,300);W=max(sum(mw(i)+34 for i,_ in r) for r in rows)+60;hs=[max(i.height for i,_ in r)*z+120 for r in rows];S=Image.new('RGBA',(W,sum(hs)+40),bg+(255,));y=30
    for r,h in zip(rows,hs):
        g=(W-sum(mw(i) for i,_ in r))/(len(r)+1);x=g
        for i,t in r:
            w=mw(i);b=i.resize((i.width*z,i.height*z),0);cx=int(x+w/2);by=y+h-90;ground(S,b,cx,by,10);S.alpha_composite(b,(cx-b.width//2,by-b.height));d=ImageDraw.Draw(S);d.text((cx,by+36),t,font=fit(d,t,w+min(g,60)*.8,fb,28),fill=INK,anchor='mm');x+=w+g
        y+=h
    S.convert('RGB').save(out);return S.size
if __name__=='__main__':
    s,o=sys.argv[1:3]
    print(page(s,'The main characters','People you meet in the story',[MAIN[:4],MAIN[4:]],o+'/1-main-characters.png'));print(page(s,'The six ally towns','One person from each town you save',[TOWN[:3],TOWN[3:]],o+'/2-townspeople.png',(140,146,140)));print(lineup(s,o+'/all-14-with-your-classes.png'))
