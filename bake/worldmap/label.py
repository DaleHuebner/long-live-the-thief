import sys,os,json
from PIL import Image,ImageDraw,ImageFont
OUT='/mnt/project-files/design/world-map/' if '--save' in sys.argv else '/tmp/wm/'
os.makedirs(OUT+'dungeons/without-labels',exist_ok=True)
FONT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'jersey15.ttf');_f={}
def font(k):return _f.setdefault(k,ImageFont.truetype(FONT,15*k))
INK=(24,18,34,255);CREAM=(255,244,214,255);GOLD=(255,206,84,255)
AREA={1:('Briarwood','Levels 1 to 10',(96,176,72,255)),2:('Greyfog Ridge','Levels 11 to 20',(150,186,204,255)),3:('The Loomdeep','Levels 21 to 30',(70,190,222,255)),4:('The Ghostwood','Levels 31 to 40',(170,112,240,255)),5:('The Sunhold','Levels 41 to 49',(255,190,60,255)),6:('The Starfall','Level 50',(236,104,206,255))}
# area, number, kind, tip of the pin (map px), name, where and what
Q=[(1,1,'t',292,1106,'Until Morning','Starbrook. Guard the healing house until sunrise.'),
(1,2,'q',650,1276,'Three Small Lights','South woods. Catch three dying Candle Wisps.'),
(1,3,'q',428,1194,'Wanted','Starbrook. Take your poster down without being seen.'),
(1,4,'q',480,1120,'Something in the Well','The village well. Get the Mossback Toad out.'),
(1,5,'m',216,966,'What Briarback Ate','Broken trees in the west. Old Briarback, left key half.'),
(1,6,'m',706,1068,'The Thorn Garden','The hedge maze. Thistle Queen, right key half.'),
(1,7,'b',498,790,'The Hollow Stag',"The Stag's Hollow, off the north road. Break the first seal."),
(2,1,'t',318,536,'Follow the Bell','Bellridge. Bring the miners home through the fog.'),
(2,2,'q',686,536,'Let Them Fight','Between the two camps. Set the Collectors on the Voidguard.'),
(2,3,'q',212,414,'The Old Wolf','The cave in the west. Help or finish the Bloodmane Wolf.'),
(2,4,'m',368,306,'Under Cragjaw','The cliff nest. Cragjaw, left key half.'),
(2,5,'q',440,306,'Hold It Together','The snow above the cliff. Mend three broken shrines.'),
(2,6,'m',548,416,'Three Lanterns','Three lanterns in the fog. Mist Widow, right key half.'),
(2,7,'b',650,256,'The Ridge King',"The King's Den, under the high peaks. Beat Gravelmane."),
(3,1,'t',1192,1012,'Cut Them Loose','Threadwell. Free the weavers from the webs.'),
(3,2,'q',1262,1126,'Down the Thread','The deep shaft. Climb down while the ropes are cut.'),
(3,3,'q',1032,1052,'Good as New','The rockfall. Start the broken Tungsten Golem again.'),
(3,4,'q',940,1194,'A Polite Offer','The Crown cell. Break out and find your gear.'),
(3,5,'m',1126,1262,"The Loom Mother's Picture",'The great loom. Loom Mother, left key half.'),
(3,6,'m',1300,1184,"The Warden's Doors",'Three locked doors. Tungsten Warden, right key half.'),
(3,7,'b',1402,962,"Skyrend's Chain","Skyrend's Roost, below the way up. Break the third seal."),
(4,1,'t',1318,606,'Marked in Dimwick','Dimwick. Drive the Blinkshades out of town.'),
(4,2,'q',1052,558,'The Trees Remember','The west path. Follow the laughing ghost.'),
(4,3,'q',1058,356,'Three Curses',"The witch's circle. Carry three curses to her."),
(4,4,'q',1146,344,'Open Cells','The cells under the keep. Free the prisoners.'),
(4,5,'m',1236,384,"The Captain's Oath","The keep's courtyard. Captain Nullblade, left key half."),
(4,6,'m',1522,480,'Hunt the Hunter','Your trap in the east. Pale Hunter, right key half.'),
(4,7,'q',1386,340,"The Regent's Journal",'The black pond. Take the pages back from the Soul Leeches.'),
(4,8,'b',1475,102,'The Void Regent',"The Regent's Throne, past the black pond. Beat Alden."),
(5,1,'t',1672,628,'The Day the Lamps Went Out','Afterglow, outside the gate. Save the last lamps.'),
(5,2,'q',1784,360,'The Last Page',"The Queen's library. Steal the page she hid."),
(5,3,'q',1886,504,'First Vault: The Drake Yard','The open yard. Carry a heavy jar past the drakes.'),
(5,4,'q',2168,418,'Second Vault: The Sleeping Garden','The garden. Rob the roots of the Glowbark Titan.'),
(5,5,'q',2236,190,'Out on Bright Wings',"The healers' tower. Fly Remy out on a Dawn Phoenix."),
(5,6,'m',1846,160,"Sunspear's Mirrors",'The mirror tower. Sunspear, left key half.'),
(5,7,'m',2234,362,"The Emberweaver's Wall",'The wall of light. Emberweaver, right key half.'),
(5,8,'b',2240,606,"The Queen's Giant",'The Last Vault, outside the city walls. Beat Solmarch.'),
(6,1,'t',1944,716,'Hold On, Longshot','Longshot, on the edge. Beat the Starmetal Colossus.'),
(6,2,'q',1722,984,'The Long Way Down','The broken pit. Let each Colossus pull you across.'),
(6,3,'q',1920,866,'Names on the Wall','The pit wall. Find the names of five thieves.'),
(6,4,'m',1800,1106,'The Hunger','The dark island. Star Eater, left key half.'),
(6,5,'m',2072,1090,'The One Who Went Alone','The arena island. Fallen Titan, right key half.'),
(6,6,'q',2236,940,'Keep It or Give It Back','The signal fire or the Starscale Wyrm. You choose.'),
(6,7,'b',1945,1192,'Himothy, the Last Star',"The Star's Cage, the heart of the pit. The last fight.")]
# names under the towns, minibosses and bosses: area, kind, centre x, top y, words
N=[(1,'t',186,1204,'Starbrook'),(1,'m',222,1036,'Old Briarback'),(1,'m',730,1194,'Thistle Queen'),(1,'b',498,924,'The Hollow Stag'),
(2,'t',186,640,'Bellridge'),(2,'m',362,380,'Cragjaw'),(2,'m',546,498,'Mist Widow'),(2,'b',648,382,'Gravelmane'),
(3,'t',1190,1144,'Threadwell'),(3,'m',1172,1384,'Loom Mother'),(3,'m',1300,1276,'Tungsten Warden'),(3,'b',1400,1100,'Skyrend'),
(4,'t',1290,752,'Dimwick'),(4,'m',1236,466,'Captain Nullblade'),(4,'m',1548,560,'Pale Hunter'),(4,'b',1475,256,'The Void Regent'),
(5,'t',1668,762,'Afterglow'),(5,'m',1862,264,'Sunspear'),(5,'m',2246,466,'Emberweaver'),(5,'b',2240,752,'Solmarch'),
(6,'t',2006,836,'Longshot'),(6,'m',1802,1208,'Star Eater'),(6,'m',2092,1208,'Fallen Titan'),(6,'b',1945,1350,'Himothy')]
# the way to the next area: from area, x, y, words
G=[(1,742,800,'To Greyfog Ridge'),(2,1004,768,'Down to the Loomdeep'),(3,1420,826,'Up to the Ghostwood'),(4,1512,640,'To the Sunhold'),(5,2290,786,'Down to the Starfall')]
# other places, on the close-ups only
L=[(1,292,1166,'Healing house'),(1,702,1196,''),(2,196,460,'Wolf cave'),(2,674,598,'Collectors'),(2,752,494,'Voidguard'),(3,934,1250,'Crown cell'),(3,1420,1320,'Rows of beds'),(3,1028,1118,'Broken golem'),(4,1030,414,"Witch's circle"),(4,1452,372,'Black pond'),
(5,1782,430,"Queen's library"),(5,1886,570,'Drake yard'),(5,2168,530,'Sleeping garden'),(5,2236,300,"Healers' tower"),(5,2240,770,'The Last Vault'),(1,498,942,"The Stag's Hollow"),(2,648,400,"The King's Den"),(3,1400,1118,"Skyrend's Roost"),(4,1475,274,"The Regent's Throne"),(6,1945,1368,"The Star's Cage"),(6,2234,1030,'Signal fire'),(6,2226,1112,'Starscale Wyrm')]
def text(im,xy,s,k,fill=CREAM,out=INK,anchor='mt',w=None):
    d=ImageDraw.Draw(im);d.fontmode='1';f=font(k);w=k if w is None else w;x,y=xy;b=f.getbbox(s,anchor='lt')
    if anchor[0]=='m':x=x-(b[2]-b[0])//2
    if anchor[1]=='m':y=y-(b[3]-b[1])//2
    for dx in(-w,0,w):
        for dy in(-w,0,w,w*2 if w else 0):
            if dx or dy:d.text((x+dx,y+dy),s,font=f,fill=out,anchor='lt')
    d.text((x,y),s,font=f,fill=fill,anchor='lt');return x,y,x+b[2]-b[0],y+b[3]-b[1]
def width(s,k):b=font(k).getbbox(s,anchor='lt');return b[2]-b[0]
def dark(c,f):return tuple(int(v*f) for v in c[:3])+(255,)
DIG={1:'..##.. .###.. ####.. ..##.. ..##.. ..##.. ..##.. ..##.. ######',2:'.####. ###### ##..## ....## ...##. ..##.. .##... ###### ######',3:'.####. ##..## ....## ....## ..###. ....## ....## ##..## .####.',4:'...##. ..###. .####. ##.##. ##.##. ###### ###### ...##. ...##.',5:'###### ###### ##.... #####. ....## ....## ....## ##..## .####.',6:'..###. .##... ##.... #####. ##..## ##..## ##..## ##..## .####.',7:'###### ###### ....## ....## ...##. ...##. ..##.. ..##.. ..##..',8:'.####. ##..## ##..## ##..## .####. ##..## ##..## ##..## .####.'}
DIG.update(A='..##.. .####. ##..## ##..## ###### ###### ##..## ##..## ##..##',B='#####. ##..## ##..## #####. #####. ##..## ##..## ##..## #####.',C='.####. ##..## ##.... ##.... ##.... ##.... ##.... ##..## .####.',D='####.. ##.##. ##..## ##..## ##..## ##..## ##..## ##.##. ####..',E='###### ###### ##.... #####. #####. ##.... ##.... ###### ######',F='###### ###### ##.... #####. #####. ##.... ##.... ##.... ##....',G='.####. ##..## ##.... ##.... ##.### ##..## ##..## ##..## .####.')
def pin(kind,n,a,key=None):   # drawn on a small grid, scaled up later
    im=Image.new('RGBA',(40,42),(0,0,0,0));d=ImageDraw.Draw(im);d.fontmode='1';c=AREA[a][2];cx=20;bot=40
    r={'q':10,'t':11,'m':11,'b':13}[kind];cy=bot-6-r
    face={'q':(255,246,222,255),'t':(70,150,74,255),'m':(196,52,58,255),'b':(255,204,72,255)}[kind];num={'q':INK,'t':CREAM,'m':CREAM,'b':INK}[kind]
    if kind=='t':   # a little house
        body=[(cx-10,cy+9),(cx-10,cy-3),(cx-13,cy-3),(cx,cy-14),(cx+13,cy-3),(cx+10,cy-3),(cx+10,cy+9),(cx+4,cy+9),(cx,bot),(cx-4,cy+9)]
        for dx,dy in((-1,0),(1,0),(0,-1),(0,1)):d.polygon([(x+dx,y+dy) for x,y in body],fill=INK)
        d.polygon(body,fill=CREAM);d.rectangle((cx-8,cy-3,cx+8,cy+7),fill=face);d.polygon([(cx-10,cy-4),(cx,cy-12),(cx+10,cy-4)],fill=(214,92,62,255));ty=cy+2
    else:
        d.polygon([(cx-6,cy+r-3),(cx+6,cy+r-3),(cx,bot+1)],fill=INK);d.ellipse((cx-r-1,cy-r-1,cx+r+1,cy+r+1),fill=INK)
        ring=c if kind=='q' else CREAM if kind=='m' else (196,120,30,255)
        d.polygon([(cx-4,cy+r-3),(cx+4,cy+r-3),(cx,bot-1)],fill=ring);d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=ring);d.ellipse((cx-r+2,cy-r+2,cx+r-2,cy+r-2),fill=face);ty=cy
    if kind=='b':
        t=cy-r-1;d.polygon([(cx-9,t+4),(cx-10,t-6),(cx-5,t-1),(cx,t-8),(cx+5,t-1),(cx+10,t-6),(cx+9,t+4)],fill=INK);d.polygon([(cx-7,t+2),(cx-8,t-3),(cx-4,t+1),(cx,t-5),(cx+4,t+1),(cx+8,t-3),(cx+7,t+2)],fill=(255,232,130,255));d.point((cx,t),fill=(220,60,90,255))
    for j_,r_ in enumerate(DIG[n].split()):
        for i_,c_ in enumerate(r_):
            if c_=='#':d.point((cx-3+i_+(0 if kind=='t' else 0),ty-4+j_),fill=num)
    if key:   # half a boss key: ring half or teeth half
        kx,ky=cx+r-2,cy+r-7
        for p,col in((1,INK),(0,GOLD)):
            if key=='L':d.ellipse((kx-p,ky-p,kx+7+p,ky+7+p),fill=col);d.rectangle((kx+7-p,ky+3-p,kx+9+p,ky+4+p),fill=col)
            else:d.rectangle((kx-p,ky+3-p,kx+9+p,ky+4+p),fill=col);d.rectangle((kx+5-p,ky+4-p,kx+5+p,ky+7+p),fill=col);d.rectangle((kx+8-p,ky+4-p,kx+8+p,ky+6+p),fill=col)
        if key=='L':d.rectangle((kx+2,ky+2,kx+5,ky+5),fill=INK)
    return im
KEY={(1,5):'L',(1,6):'R',(2,4):'L',(2,6):'R',(3,5):'L',(3,6):'R',(4,5):'L',(4,6):'R',(5,6):'L',(5,7):'R',(6,4):'L',(6,5):'R'}
def put_pin(im,x,y,u,q):p=pin(q[2],q[1],q[0],KEY.get(q[:2]));p=p.resize((p.width*u,p.height*u),0);im.alpha_composite(p,(int(x-20*u),int(y-41*u)))
def arrow(im,x,y,u):   # small gold sign in front of the words
    g=['..#.....','..##....','######..','#######.','######..','..##....','..#.....'];d=ImageDraw.Draw(im)
    for p,col in((1,INK),(0,GOLD)):
        for j,r in enumerate(g):
            for i,c in enumerate(r):
                if c=='#':d.rectangle((x+(i-p)*u,y+(j-p)*u,x+(i+1+p)*u-1,y+(j+1+p)*u-1),fill=col)
def banner(im,cx,cy,a,k):
    nm,lv,c=AREA[a];w=max(width(nm,k),width(lv,k-2))+k*14;h=k*21;d=ImageDraw.Draw(im);x0,y0=cx-w//2,cy-h//2;e=k*6
    for s in(-1,1):   # folded ribbon ends
        x=x0 if s<0 else x0+w;q=[(x+s*-e,y0+k*3),(x+s*e*1.4,y0+k*3),(x+s*e*.7,y0+k*3+h//2),(x+s*e*1.4,y0+k*3+h),(x+s*-e,y0+k*3+h)]
        d.polygon([(px+s*k,py+(k if py>cy else -k)) for px,py in q],fill=INK);d.polygon(q,fill=dark(c,.5))
    d.rectangle((x0-k,y0-k,x0+w+k-1,y0+h+k-1),fill=INK);d.rectangle((x0,y0,x0+w-1,y0+h-1),fill=dark(c,.72));d.rectangle((x0+k,y0+k,x0+w-k-1,y0+h-k-1),outline=c,width=max(2,k//2))
    text(im,(cx,y0+int(k*2.6)),nm,k);text(im,(cx,y0+int(k*13.2)),lv,k-2,fill=GOLD,w=max(2,k//2-1))
def marks(im,Z,u,ox,oy,only=None,places=False):
    P=lambda x,y:(int((x-ox)*Z),int((y-oy)*Z));ok=lambda a:only is None or a==only
    if places:
        for a,x,y,s in L:
            if ok(a) and s:text(im,P(x,y),s,u-1,fill=(222,226,240,255))
    for a,x,y,s in G:
        if ok(a) or (only and a+1==only):
            X_,Y_=P(x,y);w=width(s,u);
            if X_-w//2<8 or X_+w//2>im.width-8 or not 8<Y_<im.height-60:continue
            t=text(im,(X_,Y_),s,u,fill=GOLD);arrow(im,t[0]-11*u,t[1]+u*2,u)
    for a,k,x,y,s in N:
        if ok(a):text(im,P(x,y),s,u+1 if k=='t' else u,fill={'t':(190,246,160,255),'m':(255,190,180,255),'b':GOLD}[k])
    for q in sorted(Q,key=lambda q:q[4]):
        if ok(q[0]):put_pin(im,*P(q[3],q[4]),u,q)
def frame(W,H,m):   # dark wood frame with a gold line
    im=Image.new('RGBA',(W,H),(38,28,44,255));d=ImageDraw.Draw(im);d.rectangle((0,0,W-1,H-1),outline=INK,width=8);d.rectangle((m//3,m//3,W-1-m//3,H-1-m//3),outline=(150,110,52,255),width=4);return im
def save(im,n):
    im=im.convert('RGB').quantize(256,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE) if 0 else im.convert('RGB');im.save(OUT+n,compress_level=6);print(n,im.size,round(os.path.getsize(OUT+n)/1e6,1),'MB')
def world(base):
    Z=2;m=48;top=190;bot=250;B=base.resize((base.width*Z,base.height*Z),0);marks(B,Z,3,0,0)
    for a,x,y in((1,420,1478),(2,420,48),(3,1196,1490),(4,1230,48),(5,1990,48),(6,1960,1500)):banner(B,x*Z,y*Z,a,6)
    W,H=B.width+2*m,B.height+top+bot;im=frame(W,H,m);im.paste(B,(m,top));d=ImageDraw.Draw(im);d.rectangle((m-4,top-4,m+B.width+3,top+B.height+3),outline=(150,110,52,255),width=4)
    text(im,(W//2,48),'The Thief and the Last Star',8,fill=GOLD) if 0 else text(im,(W//2,46),'World Map',9,fill=GOLD)
    y=top+B.height;cy=y+bot//2-6;x=m+60
    for kd,nn,a,ky,s1,s2 in(('t',1,1,None,'Town','First quest of every area'),('q',2,1,None,'Quest','Play them in order'),('m',5,1,'L','Miniboss','Drops half a boss key'),('b',7,1,None,'Boss','In a lair locked by both key halves')):
        p=pin(kd,nn,a,ky);p=p.resize((p.width*4,p.height*4),0);im.alpha_composite(p,(x,cy-96));text(im,(x+180,cy-44),s1,5,anchor='lt');text(im,(x+180,cy+24),s2,3,fill=(214,206,226,255),anchor='lt');x+=230+max(width(s1,5),width(s2,3))+70
    arrow(im,x+20,cy-34,6);text(im,(x+100,cy-44),'Next area',5,anchor='lt');text(im,(x+100,cy+24),'Opens when the boss is beaten',3,fill=(214,206,226,255),anchor='lt');x+=100+width('Opens when the boss is beaten',3)+110
    d.rectangle((x-50,cy-60,x-47,cy+64),fill=(150,110,52,255));text(im,(x,cy-44),'Caves drawn cut open',5,anchor='lt');text(im,(x,cy+18),'The Loomdeep lies under Greyfog Ridge,',3,fill=(214,206,226,255),anchor='lt');text(im,(x,cy+58),'and the Starfall under the Sunhold.',3,fill=(214,206,226,255),anchor='lt')
    print('key ends at',x+width('The Loomdeep lies under Greyfog Ridge,',3),'of',W-m);save(im,'1-world-map.png')
WIN={1:(0,716),2:(30,0),3:(740,740),4:(860,0),5:(1500,0),6:(1500,655)};GA={1:('Pine','Copper'),2:('Mahogany','Damascus'),3:('Ebony','Tungsten'),4:('Ghostwood','Voidsteel'),5:('Glowbark','Aetherium'),6:('Starbark','Starmetal')}
def wrap(s,k,w):
    o=[''];
    for t in s.split():
        if width((o[-1]+' '+t).strip(),k)>w:o.append(t)
        else:o[-1]=(o[-1]+' '+t).strip()
    return o
def close(base,a):
    Z=3;u=4;x,y=WIN[a];C_=base.crop((x,y,x+900,y+820)).resize((2700,2460),0);marks(C_,Z,u,x,y,a,True);m=48;pw=1240
    W,H=2700+pw+m*2,2460+m*2;im=frame(W,H,m);im.paste(C_,(m,m));d=ImageDraw.Draw(im);d.rectangle((m-4,m-4,m+2703,m+2463),outline=(150,110,52,255),width=4)
    px=m+2700+70;banner(im,px+(pw-110)//2,190,a,9);rows=[q for q in Q if q[0]==a];y0=360;y1=H-430;st=min(260,(y1-y0)//len(rows))
    for i,q in enumerate(rows):
        yy=y0+i*st;p=pin(q[2],q[1],a,KEY.get(q[:2]));p=p.resize((p.width*4,p.height*4),0);im.alpha_composite(p,(px-24,yy-14));k=5 if width(q[5],5)<pw-250 else 4
        text(im,(px+150,yy+6),q[5],k,fill={'t':(190,246,160,255),'m':(255,190,180,255),'b':GOLD}.get(q[2],CREAM),anchor='lt')
        for j,t in enumerate(wrap(q[6],3,pw-250)):text(im,(px+150,yy+82+j*46),t,3,fill=(214,206,226,255),anchor='lt',w=2)
    gy=H-m-330;d.rectangle((px,gy,px+pw-120,gy+3),fill=(150,110,52,255));text(im,(px,gy+34),'Gather here',5,anchor='lt')
    for i,(f,s) in enumerate(((f'tree{a}_1',GA[a][0]),(f'rock{a}_1',GA[a][1]))):
        s_=Image.open(f'out/{f}.png').convert('RGBA');z=3 if i==0 else 4;s_=s_.resize((s_.width*z,s_.height*z),0);bx=px+20+i*560;im.alpha_composite(s_,(bx,gy+300-s_.height));text(im,(bx+s_.width+24,gy+200),s,5,anchor='lt')
    save(im,f'{a+1}-{AREA[a][0].lower().replace("the ","").replace(" ","-")}.png')
# ---- the six dungeons: name, boss line, attacks, rooms (letter, pin tip on the 900x820 map, name, line)
DUN={1:("The Stag's Hollow",'Leads to the Hollow Stag',('Root Ring','Thorn Line'),[('A',450,664,'The Root Door','Briar Boars guard the way in.'),('B',172,572,'The Ring Room','Root Rings close around you. Step out in time.'),('C',190,386,'The Thorn Walk','Thorn Slingers fire lines down the hall. Step aside.'),('D',700,574,'The Sleeping Den','Side room. Animals rest by the last magic. Chest.'),('E',500,398,'Ring, Then Line',"Step out of a ring, then dodge the line that follows."),('F',764,392,'Quiet Roots','A safe fire to heal at before the boss.'),('Z',500,106,'The First Seal','The Hollow Stag uses both attacks.')]),
2:("The King's Den",'Leads to Gravelmane, the Ridge King',('Falling Rocks','Thick Fog'),[('A',752,650,'The Cave Mouth','Bloodmane Wolves guard the way in.'),('B',470,596,'The Dropping Hall','Shadows show where the rocks land. Keep moving.'),('D',160,646,'The Shrine Shelf','Side room. Every stone here says HOLD. Chest.'),('C',246,372,'The White Room','Fog Callers hide the path. Walk lantern to lantern.'),('E',540,376,'The Blind Fall','Rocks drop inside the fog, and a Ridge Bear hunts you.'),('F',806,396,'The Warm Ledge','A safe fire to heal at before the boss.'),('Z',450,106,'The Second Seal','Gravelmane drops rocks inside the fog.')]),
3:("Skyrend's Roost",'Leads to Skyrend, the Great Wyvern',('Silk Tether','Shockwave'),[('A',150,152,'The Long Ledge','Cave Wyverns guard the way in.'),('B',470,122,'The Thread Hall','Silkweavers tie you to one spot. Cut the thread.'),('C',742,248,'The Shaking Floor','Shockwaves roll across the room. Dodge or block.'),('D',806,86,'The Chain Room',"Side room. The great winch on Skyrend's chain. Chest."),('E',470,344,'The Tied Bridge','Cut yourself loose before the wave reaches you.'),('F',116,402,'The Last Camp','A safe fire to heal at before the boss.'),('Z',440,556,'The Third Seal','Skyrend ties you down, then sends the wave.')]),
4:("The Regent's Throne",'Leads to Alden, the Void Regent',('Shadow Copies','Riposte'),[('A',450,648,'The Open Hall',"Voidsteel Knights guard the way in."),('B',158,662,'The Mirror Room','Three attack you. Only the real one leaves footprints.'),('C',742,660,'The Glowing Guard','Never hit a knight while it glows.'),('D',186,428,"Alden's Study",'Side room. His desk and lost journal pages. Chest.'),('E',450,454,'The Hall of Faces','Find the real one. The glowing copies hit back.'),('F',754,412,'The Empty Guest Room','A safe fire to heal at before the boss.'),('Z',450,118,'The Throne','Alden splits into glowing copies of himself.')]),
5:('The Last Vault','Leads to Solmarch, the Aether Giant',('Light Beam','Closing Circle'),[('A',152,676,'The Gold Door','Aether Sentinels guard the way in.'),('B',134,458,'The Beam Hall','A beam sweeps the room. Hide behind a pillar.'),('C',196,184,'The Shrinking Floor','The safe ground shrinks. Stay inside the circle.'),('D',464,112,'The Jar Room','Side room. Stolen magic from every village. Chest.'),('E',742,146,'The Narrow Light','Dodge the beam while the ground shrinks.'),('F',790,392,"The Guards' Rest",'A safe fire to heal at before the boss.'),('Z',478,344,"The Crown's Magic",'Solmarch sweeps the beam as the circle closes.'),('G',478,644,'The Way Down','Corvin opens this door after the fight. To the Starfall.')]),
6:("The Star's Cage",'Leads to Himothy, the Last Star',('Black Star','Star Shield'),[('A',450,664,'The First Step','Supernova Hawks guard the way in.'),('B',150,600,'The Pull','A Black Star drags you in. Hold on to the posts.'),('C',150,356,'The Shield Room','Break the Star Shield before it bursts.'),('D',446,498,'The Five Seats','Side room. One for each thief who held the star. Chest.'),('E',236,136,'The Long Pull','Break the shield while the Black Star drags you.'),('F',520,122,'The Last Fire','A safe fire to heal at before the boss.'),('Z',612,262,"The Star's Cage",'Himothy pulls you in behind his Star Shield.')])}
def dungeon(a):
    nm,sub,at,rows=DUN[a];Z=3;u=4;m=48;pw=1240;B=Image.open(f'out/dungeon{a}.png').convert('RGBA').resize((2700,2460),0);n7=[q[1] for q in Q if q[0]==a and q[2]=='b'][0]
    pn=lambda r:pin('b',n7,a) if r[0]=='Z' else pin('q',r[0],a)
    for r in sorted(rows,key=lambda r:r[2]):p=pn(r);p=p.resize((p.width*u,p.height*u),0);B.alpha_composite(p,(int(r[1]*Z-20*u),max(0,int(r[2]*Z-41*u))))
    W,H=2700+pw+m*2,2460+m*2;im=frame(W,H,m);im.paste(B,(m,m));d=ImageDraw.Draw(im);d.rectangle((m-4,m-4,m+2703,m+2463),outline=(150,110,52,255),width=4);px=m+2770;cx=px+(pw-110)//2
    k=8;w=max(width(nm,k),760)+110;x0=cx-w//2;c=AREA[a][2];d.rectangle((x0-8,82,x0+w+7,298),fill=INK);d.rectangle((x0,90,x0+w-1,290),fill=dark(c,.72));d.rectangle((x0+8,98,x0+w-9,282),outline=c,width=4);text(im,(cx,122),nm,k);text(im,(cx,222),sub,3,fill=GOLD)
    y0=356;y1=H-440;st=min(252,(y1-y0)//len(rows))
    for i,r in enumerate(rows):
        yy=y0+i*st;p=pn(r);p=p.resize((p.width*4,p.height*4),0);im.alpha_composite(p,(px-24,yy-14));text(im,(px+150,yy+6),r[3],5,fill=GOLD if r[0]=='Z' else CREAM,anchor='lt')
        for j,t in enumerate(wrap(r[4],3,pw-250)):text(im,(px+150,yy+82+j*46),t,3,fill=(214,206,226,255),anchor='lt',w=2)
    gy=H-m-346;d.rectangle((px,gy,px+pw-120,gy+3),fill=(150,110,52,255));text(im,(px,gy+34),'Two attacks to learn',5,anchor='lt');text(im,(px,gy+112),f'{at[0]} and {at[1]}',4,fill=(255,190,180,255),anchor='lt')
    for i in range(0,80,8):d.line((px+i,gy+250,px+i+34,gy+206),fill=(255,96,80,255),width=8)
    d.rectangle((px-6,gy+198,px+124,gy+258),outline=(255,128,104,255),width=5);text(im,(px+150,gy+208),'Red marks show where an attack lands.',3,fill=(214,206,226,255),anchor='lt',w=2)
    save(im,f"dungeons/{a}-{nm.lower().replace(chr(39),'').replace(' ','-')}.png")
if __name__=='__main__':
    from multiprocessing import Pool
    base=Image.open('out/map.png').convert('RGBA');w=[int(v) for v in sys.argv[1:] if v.isdigit()] or list(range(7))+list(range(11,17))
    with Pool(4) as p:
        R=[p.apply_async(world,(base,)) if i==0 else p.apply_async(close,(base,i)) if i<7 else p.apply_async(dungeon,(i-10,)) for i in w];[r.get() for r in R]
    if '--save' in sys.argv:
        for a in DUN:save(Image.open(f'out/dungeon{a}.png').resize((2700,2460),0),f"dungeons/without-labels/{a}-{DUN[a][0].lower().replace(chr(39),'').replace(' ','-')}.png")
        save(base.resize((4800,3120),0),'8-map-without-labels.png')
