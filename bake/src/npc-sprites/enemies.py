# Enemy pages: python3 enemies.py <src folder> <out folder> <area digits, or all>
import sys
from sheets import *
N=lambda c:'Normal, '+c
U=lambda c:'Unique, '+c
EN=[[('briar-boar','Briar Boar',N('Melee'),'Tusk: one slow swing.'),
 ('thorn-slinger','Thorn Slinger',N('Ranged'),'Toss: one slow thorn at a time.'),
 ('candle-wisp','Candle Wisp',N('Magic'),'Flicker: a small bolt after a long glow.'),
 ('goldhorn-ram','Goldhorn Ram',U('Melee'),'Headbutt: a slow run in a straight line.','Charge: its first attack does 50% more damage.'),
 ('mossback-toad','Mossback Toad',U('Magic'),'Bubble: a slow bubble you can step away from.','Regrow: heals 3% after each attack.')],
[('ridge-bear','Ridge Bear',N('Melee'),'Two Paws: two quick swipes at half damage.'),
 ('crag-spitter','Crag Spitter',N('Ranged'),'Rockfall: three small rocks.'),
 ('fog-caller','Fog Caller',N('Magic'),'Haze: your next attack does 25% less.'),
 ('bloodmane-wolf','Bloodmane Wolf',U('Melee'),'Pounce: jumps the gap, then bites.','Blood Rush: 30% more damage below half health.'),
 ('quillback','Quillback',U('Ranged'),'Quill Fan: a wide spread of quills.','Barbed Hide: sends back 15% of damage.')],
[('tungsten-golem','Tungsten Golem',N('Melee'),'Slam: every third attack is slow but does double.'),
 ('cave-wyvern','Cave Wyvern',N('Ranged'),'Swoop: two shots, then a dive for double.'),
 ('silkweaver','Silkweaver',N('Magic'),'Web: holds you in place for its next attack.'),
 ('boulderback','Boulderback',U('Melee'),'Roll: rolls through you, then comes back.','Stone Skin: 25% more defense.'),
 ('twinfang-serpent','Twinfang Serpent',U('Ranged'),'Spit and Strike: switches between near and far.','Double Strike: every third attack hits twice.')],
[('voidsteel-knight','Voidsteel Knight',N('Melee'),'Guard: hit it while it blocks and it hits back double.'),
 ('shadow-stalker','Shadow Stalker',N('Ranged'),'Vanish: hides, then hits from behind for triple.'),
 ('ghostwood-witch','Ghostwood Witch',N('Magic'),'Curse: you do 30% less until you land three hits.'),
 ('blinkshade','Blinkshade',U('Ranged'),'Mark: marks you, and its next hit does double.','Phase: every fourth hit on it misses.'),
 ('soul-leech','Soul Leech',U('Magic'),'Siphon: a beam that hurts until you break away.','Drain: heals half the damage it deals.')],
[('aether-sentinel','Aether Sentinel',N('Melee'),'Judgment: a long wind-up, then takes 25% health.'),
 ('sunscale-drake','Sunscale Drake',N('Ranged'),'Sunbeam: sweeps the area for 20% health.'),
 ('ember-oracle','Ember Oracle',N('Magic'),'Ember Rings: three rings, 10% health each.'),
 ('glowbark-titan','Glowbark Titan',U('Melee'),'Root Crush: pins you, then takes 30% health.','Barrier: a 25% shield that returns at half health.'),
 ('dawn-phoenix','Dawn Phoenix',U('Magic'),'Dive: marks the ground, then takes 30% health.','Rebirth: comes back once with 30% health.')],
[('starmetal-colossus','Starmetal Colossus',N('Melee'),'Gravity Slam: pulls you in, then takes 40% health.'),
 ('comet-archer','Comet Archer',N('Ranged'),'Comet Rain: five shots, 10% health each.'),
 ('nebula-seer','Nebula Seer',N('Magic'),'Collapse: land three hits in time or lose 50% health.'),
 ('supernova-hawk','Supernova Hawk',U('Ranged'),'Burning Sky: one safe spot, or lose 50% health.','Last Light: blows up as it falls for 40% health.'),
 ('starscale-wyrm','Starscale Wyrm',U('Magic'),'Starfall: stars track you, 20% health each.','Rising Star: each attack does 10% more damage.')]]
def ground(S,b,cx,by,dy):   # soft shadow under the parts that are near the ground
    a=b.getchannel('A');h=b.height;x0,_,x1,_=a.crop((0,int(h*(.70 if b.width>b.height*1.1 and b.width<b.height*1.3 else .87)),b.width,h)).getbbox();x0,x1=(x0,x1) if x1-x0>b.width*.35 else ((x0+x1)//2-int(b.width*.18),(x0+x1)//2+int(b.width*.18));shadow(S,cx-b.width//2+(x0+x1)//2,by-dy,int((x1-x0)*1.08))
def page(src,i,out):
    nm,lv,bg=AREAS[i][:3];nm=nm.split('  ')[1];z=3;z2=2;pad=56;B=[]
    for L in(EN[i][:3],EN[i][3:]):
        A=[Image.open(f'{src}/{k[0]}.png') for k in L];X=[Image.open(f'{src}/{k[0]}-fx.png') for k in L]
        B.append((L,A,X,[max(a.width*z,x.width*z2,620)+pad for a,x in zip(A,X)],max(a.height for a in A)*z,max(x.height for x in X)*z2))
    W=max(sum(b[3]) for b in B)+pad;hs=[b[4]+130+40+b[5]+(80 if len(b[0])==3 else 124)+44 for b in B];H=106+sum(hs);S=Image.new('RGBA',(W,H),bg+(255,));d=ImageDraw.Draw(S)
    d.text((pad,44),nm,font=fb(54),fill=INK);d.text((pad+d.textlength(nm,font=fb(54))+24,66),lv+': enemies',font=fr(30),fill=INK);y=130
    for (L,A,X,cw,h1,h2),h in zip(B,hs):
        dk=tuple(int(c*.90) for c in bg)+(255,);ImageDraw.Draw(S).rectangle((0,y+h1+122,W,y+h-24),fill=dk);g=(W-sum(cw)+pad)/(len(L)+1) if len(L)==2 else pad;x=g
        for k,a,f,w in zip(L,A,X,cw):
            cx=int(x+(w-pad)/2);b=a.resize((a.width*z,a.height*z),0);by=y+h1;ground(S,b,cx,by,14);S.alpha_composite(b,(cx-b.width//2,by-b.height));d=ImageDraw.Draw(S)
            d.text((cx,by+44),k[1],font=fit(d,k[1],w-20,fb,38),fill=INK,anchor='mm');d.text((cx,by+86),k[2],font=fr(26),fill=INK,anchor='mm')
            q=f.resize((f.width*z2,f.height*z2),0);fy=by+130+40+h2;S.alpha_composite(q,(cx-q.width//2,fy-q.height));d=ImageDraw.Draw(S)
            for j,t in enumerate(k[3:]):d.text((cx,fy+42+j*42),t,font=fit(d,t,w-16,fr,26),fill=INK,anchor='mm')
            x+=w-pad+g if len(L)==2 else w
        y+=h
    S.convert('RGB').save(out);return S.size
def lineup(src,heroes,out):
    z=2;bg=(132,134,142);rows=[]
    op=lambda p:(lambda i:i.crop(i.getbbox()))(Image.open(p))
    rows.append([(op(p),t) for p,t in heroes])
    for a in EN:rows.append([(op(f'{src}/{k[0]}.png'),k[1]) for k in a])
    rows=[rows[0]+rows[1]]+rows[2:];mw=lambda i:max(i.width*z,240)
    W=max(sum(mw(i)+40 for i,_ in r) for r in rows)+40;hs=[max(i.height for i,_ in r)*z+104 for r in rows];S=Image.new('RGBA',(W,sum(hs)+30),bg+(255,));y=20
    for r,h in zip(rows,hs):
        g=(W-sum(mw(i) for i,_ in r))/(len(r)+1);x=g
        for i,t in r:
            w=mw(i);b=i.resize((i.width*z,i.height*z),0);cx=int(x+w/2);by=y+h-84;ground(S,b,cx,by,10);S.alpha_composite(b,(cx-b.width//2,by-b.height));d=ImageDraw.Draw(S)
            d.text((cx,by+34),t,font=fit(d,t,w+min(g,60)*.8,fb,28),fill=INK,anchor='mm');x+=w+g
        y+=h
    S.convert('RGB').save(out);return S.size
if __name__=='__main__':
    src,out,w=sys.argv[1:4]
    for i,n in enumerate(('briarwood','greyfog-ridge','loomdeep','ghostwood','sunhold','starfall')):
        if w=='all' or str(i+1) in w:print(n,page(src,i,f'{out}/{i+1}-{n}.png'))
    if w=='all' or '0' in w:
        C='/mnt/project-files/design/class-sprites/3-halfway-detailed-v9/game-size/'
        print('line-up',lineup(src,[(C+'melee.png','Melee (yours)'),(C+'ranged.png','Ranged (yours)'),(C+'magic.png','Magic (yours)')],f'{out}/all-30-with-your-classes.png'))
