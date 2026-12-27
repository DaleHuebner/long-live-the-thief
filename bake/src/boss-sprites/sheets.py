import glob,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
I='/usr/share/fonts/opentype/inter/';fb=lambda s:ImageFont.truetype(I+'Inter-Bold.otf',s);fr=lambda s:ImageFont.truetype(I+'Inter-Medium.otf',s)
AREAS=[('1  The Briarwood','Levels 1 to 10',(141,152,116),[
 ('old-briarback','Old Briarback','Miniboss, Melee','Root Ring: roots close in around you. Step out in time.'),
 ('thistle-queen','Thistle Queen','Miniboss, Ranged','Thorn Line: thorns shoot out in a straight row. Step aside.'),
 ('hollow-stag','The Hollow Stag','Boss, Magic','Root Ring and Thorn Line together')]),
('2  Greyfog Ridge','Levels 11 to 20',(146,158,168),[
 ('cragjaw','Cragjaw','Miniboss, Ranged','Falling Rocks: rings on the ground show where they land.'),
 ('mist-widow','The Mist Widow','Miniboss, Magic','Thick Fog: it hides her. Lanterns push it back.'),
 ('gravelmane','Gravelmane, the Ridge King','Boss, Melee','Falling Rocks inside the Thick Fog')]),
('3  The Loomdeep','Levels 21 to 30',(118,138,160),[
 ('loom-mother','The Loom Mother','Miniboss, Magic','Silk Tether: the thread holds you. Cut it.'),
 ('tungsten-warden','Tungsten Warden','Miniboss, Melee','Shockwave: a ring of stone rolls out from the hammer.'),
 ('skyrend','Skyrend, the Great Wyvern','Boss, Ranged','Silk Tether and Shockwave together')]),
('4  The Ghostwood','Levels 31 to 40',(160,155,178),[
 ('captain-nullblade','Captain Nullblade','Miniboss, Melee','Riposte: hit the glowing blade and it hits you back.'),
 ('pale-hunter','The Pale Hunter','Miniboss, Ranged','Shadow Copies: only the real one leaves footprints.'),
 ('void-regent','The Void Regent','Boss, Magic','Shadow Copies and Riposte together')]),
('5  The Sunhold','Levels 41 to 49',(136,132,152),[
 ('sunspear','Sunspear','Miniboss, Ranged','Light Beam: it sweeps the room. Hide behind a pillar.'),
 ('emberweaver','The Emberweaver','Miniboss, Magic','Closing Circle: the fire shrinks. Stay inside.'),
 ('solmarch','Solmarch, the Aether Giant','Boss, Melee','Light Beam and Closing Circle together')]),
('6  The Starfall','Level 50',(130,126,158),[
 ('star-eater','The Star Eater','Miniboss, Magic','Black Star: it pulls you in, then bursts.'),
 ('fallen-titan','Fallen Titan','Miniboss, Melee','Star Shield: break it before time runs out.'),
 ('himothy','Himothy, the Last Star','Boss, Ranged','Black Star and Star Shield together')])]
INK=(24,18,34)
def fit(d,t,w,mk,s):
    while d.textlength(t,font=mk(s))>w:s-=1
    return mk(s)
def shadow(S,cx,y,w):
    L=Image.new('L',S.size,0);ImageDraw.Draw(L).ellipse((cx-w//2,y-w//16-6,cx+w//2,y+w//16+6),fill=90);L=L.filter(ImageFilter.GaussianBlur(7));S.paste(Image.new('RGBA',S.size,(20,14,32,255)),(0,0),L)
def sheet(src,i,out):
    nm,lv,bg,L=AREAS[i];z=3;z2=2;pad=50
    A=[Image.open(f'{src}/{k[0]}.png') for k in L];X=[Image.open(f'{src}/{k[0]}-fx.png') for k in L]
    cw=[max(a.width*z,x.width*z2,560)+pad for a,x in zip(A,X)];W=sum(cw)+pad;h1=max(a.height for a in A)*z;h2=max(x.height for x in X)*z2;H=150+h1+150+h2+120
    S=Image.new('RGBA',(W,H),bg+(255,));d=ImageDraw.Draw(S);d.rectangle((0,150+h1+130,W,H),fill=tuple(int(c*.90) for c in bg)+(255,))
    d.text((pad,44),nm.split('  ')[1],font=fb(54),fill=INK);d.text((pad+d.textlength(nm.split('  ')[1],font=fb(54))+24,66),lv,font=fr(30),fill=INK)
    x=pad
    for k,a,f,w in zip(L,A,X,cw):
        cx=x+(w-pad)//2;b=a.resize((a.width*z,a.height*z),0);shadow(S,cx,135+h1-14,int(b.width*.8));S.alpha_composite(b,(cx-b.width//2,135+h1-b.height));d=ImageDraw.Draw(S)
        d.text((cx,135+h1+38),k[1],font=fit(d,k[1],w-20,fb,38),fill=INK,anchor='mm');d.text((cx,135+h1+80),k[2],font=fr(26),fill=INK,anchor='mm')
        g=f.resize((f.width*z2,f.height*z2),0);S.alpha_composite(g,(cx-g.width//2,150+h1+150+h2-g.height));d=ImageDraw.Draw(S);d.text((cx,H-56),k[3],font=fit(d,k[3],w-20,fr,25),fill=INK,anchor='mm');x+=w
    S.convert('RGB').save(out);return S.size
def overview(src,heroes,out):
    z=2;rows=[];bg=(132,134,142)
    for r in range(3):
        its=[(Image.open(heroes[r][0]),heroes[r][1])]
        its[0]=(its[0][0].crop(its[0][0].getbbox()),its[0][1])
        for a in AREAS[r*2:r*2+2]:its+=[(Image.open(f'{src}/{k[0]}.png'),k[1].split(',')[0]) for k in a[3]]
        rows.append(its)
    gap=34;W=max(sum(max(i.width*z,230)+gap for i,_ in r) for r in rows)+gap;hs=[max(i.height for i,_ in r)*z+96 for r in rows];S=Image.new('RGBA',(W,sum(hs)+30),bg+(255,));y=20
    for r,h in zip(rows,hs):
        tot=sum(max(i.width*z,230) for i,_ in r);g=(W-tot)/(len(r)+1);x=g
        for i,t in r:
            w=max(i.width*z,230);b=i.resize((i.width*z,i.height*z),0);cx=int(x+w/2);by=y+h-80;shadow(S,cx,by-10,int(b.width*.8));S.alpha_composite(b,(cx-b.width//2,by-b.height));d=ImageDraw.Draw(S);d.text((cx,by+32),t,font=fit(d,t,w+g*.8,fb,28),fill=INK,anchor='mm');x+=w+g
        y+=h
    S.convert('RGB').save(out);return S.size
