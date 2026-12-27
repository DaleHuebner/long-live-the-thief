"""The music of the game since 2.0: written tunes, fast, with real drums.   music2.py outdir [names]
Every area has a tune of its own for its wild places and town, a short motif for its dungeon, and another tune for its bosses.
A tune is written as 'note:length' in beats. Sections say who plays, so a song grows, falls back and comes home."""
import numpy as np,sys,subprocess,wave,os
import music as M
from music import note,soft,SR
from multiprocessing import Pool
PC={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def midi(s):return 12*(int(s[-1])+1)+PC[s[0]]+s.count('#')-s[1:].count('b')
def tune(s):
    o=[];t=0.
    for w in s.replace('|',' ').split():
        a,d=w.split(':');d=float(d)
        if a!='-':o.append((t,d,midi(a)))
        t+=d
    return o,t
def drum(k,r):
    T=lambda s:np.arange(int(SR*s))/SR;N=lambda t,w:soft(r.randn(len(t)),w)
    if k=='kick':t=T(.42);return (np.sin(2*np.pi*(50*t+3.2*(1-np.exp(-t*32))))*np.exp(-t*8)+.25*N(t,8)*np.exp(-t*110))*1.25
    if k=='taiko':t=T(1.1);return np.sin(2*np.pi*(62*t+2.4*(1-np.exp(-t*20))))*np.exp(-t*4.6)*1.2+.5*np.sin(2*np.pi*97*t)*np.exp(-t*9)+.35*N(t,12)*np.exp(-t*45)
    if k in('tom1','tom2','tom3'):f={'tom1':92,'tom2':118,'tom3':148}[k];t=T(.6);return np.sin(2*np.pi*(f*t+1.4*(1-np.exp(-t*26))))*np.exp(-t*7.5)+.22*N(t,9)*np.exp(-t*55)
    if k=='snare':t=T(.26);return .7*np.sin(2*np.pi*(188*t+.4*(1-np.exp(-t*50))))*np.exp(-t*24)+1.9*N(t,4)*np.exp(-t*19)
    if k=='clap':t=T(.24);return sum(N(t,5)*np.exp(-np.maximum(0,t-d)*34)*(t>=d) for d in(0,.011,.023))*1.0
    if k=='shake':t=T(.09);return N(t,2)*np.minimum(1,t/.018)*np.exp(-t*42)*1.5
    if k=='bodhran':t=T(.3);return np.sin(2*np.pi*(98*t+.9*(1-np.exp(-t*40))))*np.exp(-t*14)+.45*N(t,8)*np.exp(-t*60)
    if k=='tip':t=T(.12);return (.8*np.sin(2*np.pi*230*t)+.8*N(t,6))*np.exp(-t*48)
    if k=='swell':t=T(1.4);return N(t,3)*(t/1.4)**3*np.clip((1.4-t)/.03,0,1)*1.1
    if k=='crash':t=T(1.9);return N(t,2)*np.exp(-t*2.6)*np.minimum(1,t/.004)*1.0
CH={'':(0,4,7),'m':(0,3,7),'5':(0,7,12)}
def chord(c):
    k=2 if len(c)>1 and c[1] in'#b' else 1;return midi(c[:k]+'3')%12,CH[c[k:]]
def fit(m,lo,hi):
    while m<lo:m+=12
    while m>hi:m-=12
    return m
def song(name,o,out):
    r=np.random.RandomState(5);b=60/o['bpm'];bar=o['bar'];L=[];pos=0
    def add(t,d,i,m,v,p=0.):L.append((t*b+r.uniform(-.006,.006),d*b,i,m,v*r.uniform(.94,1.05),p))
    for si,s in enumerate(o['form']):
        A=o['parts'][s['p']];cs=A['ch'];n=len(cs);lev=s.get('lev',1.);on=s['on']
        for i,c in enumerate(cs):   # each bar may hold two chords
            two=c.split('/')
            for j,cc in enumerate(two):
                root,iv=chord(cc);t0=pos+(i+j/len(two))*bar;ln=bar/len(two);tri=[root+q for q in iv]
                if 'pad' in on:
                    for z in tri:add(t0,ln*.98,o['pad'],fit(z,50,66),.15*lev,r.uniform(-.4,.4))
                if 'bass' in on:
                    for t,d,v,k in o['bass']:
                        if t<ln:add(t0+t,min(d,ln-t),'bass',fit(root+7*k,33,46),v*lev)
                if 'arp' in on:
                    P=s.get('arp',o['arp']);st=bar/len(P['pat'])
                    for k in range(int(round(ln/st))):
                        z=P['pat'][k]
                        if z is None:continue
                        up=tri+[tri[0]+12,tri[1]+12,tri[2]+12];q=up[z]-tri[0]+fit(tri[0],P['lo'],P['lo']+11);add(t0+k*st,st*1.5,P['ins'],q,P['v']*lev*(1.3 if k in P['acc'] else .8),-.35)
                if 'chop' in on:
                    for t in o['chop']:
                        if t<ln:
                            for g,z in enumerate(tri):add(t0+t+g*.012/b,.5,'guitar',fit(z,52,66),.16*lev,.38)
            for g in s.get('dr',()):
                for t,k,v in o['drums'][g]:
                    if k:add(pos+i*bar+t,0,'#'+k,0,v,{'shake':.4,'tip':-.3,'tom2':-.25,'tom3':.3,'clap':.1}.get(k,0))
            if s.get('fill') and i==n-1:
                for t,k,v in o['fill']:add(pos+i*bar+t,0,'#'+k,0,v,{'tom3':-.4,'tom2':0,'tom1':.4}.get(k,0))
        if s.get('crash') and not o.get('soft'):add(pos,0,'#crash',0,.20,.2);add(pos,0,'#taiko',0,.5)
        if s.get('swell'):add(pos+n*bar-1.4/b,0,'#swell',0,.30,-.2)
        for role,ins,v,pan,sh in s.get('sing',()):
            for t,d,m in tune(A[role])[0]:add(pos+t,d*.95,ins,m+sh,v,pan)
        pos+=n*bar
    tot=int(pos*b*SR);N=tot+SR*5;G={}
    for t,d,i,m,v,p in L:
        t=max(0,t);x=drum(i[1:],r) if i[0]=='#' else note(i,m,d);k=int(t*SR);q=min(len(x),N-k);g='drums' if i[0]=='#' else 'bass' if i=='bass' else 'lead' if v>=.26 else 'rest'
        y=G.setdefault(g,np.zeros((2,N)));y[0,k:k+q]+=x[:q]*v*(1-max(0,p));y[1,k:k+q]+=x[:q]*v*(1+min(0,p))
    mix=dict(drums=o.get('md',1.),bass=.75,lead=1.12,rest=.72);print(name,round(tot/SR),'s',{g:round(20*np.log10(np.sqrt((y**2).mean())*mix[g]),1) for g,y in G.items()})
    y=sum(G[g]*mix[g] for g in G);n=int(SR*2.);t=np.arange(n)/SR;wet=sum(G[g]*mix[g]*(.5 if g=='drums' else .15 if g=='bass' else 1) for g in G)
    for c in(0,1):
        ir=soft(np.random.RandomState(c).randn(n)*np.exp(-t*3.6),9);ir/=np.sqrt((ir**2).sum());K=N+n;y[c]+=np.fft.irfft(np.fft.rfft(wet[c],K)*np.fft.rfft(ir,K),K)[:N]*o.get('room',.2)
    y[:,:SR*5]+=y[:,tot:tot+SR*5];y=y[:,:tot];f=np.fft.rfftfreq(tot,1/SR);cut=1/np.sqrt(1+(f/6500)**4)*(1+.7*np.exp(-((f-2600)/1000)**2))*(f/(f+28));y=np.fft.irfft(np.fft.rfft(y,axis=1)*cut,tot,axis=1)
    y*=.17/np.sqrt((y**2).mean());y=np.tanh(y*1.1)*.92;w=out+'/'+name+'.wav';h=wave.open(w,'wb');h.setnchannels(2);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(y,-1,1).T*32767).astype('<i2').tobytes());h.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-c:a','libvorbis','-q:a','2',out+'/'+name+'.ogg'],check=True);os.remove(w)

# ---------------------------------------------------------------- drums and basses for each kind of bar (its length: 6, 4, 7 or 3)
K={6:dict(light=[(0,'bodhran',.42),(2,'tip',.16),(3,'bodhran',.30),(4,'tip',.12),(5,'bodhran',.20)],beat=[(0,'kick',.50),(3,'snare',.24),(5,'kick',.26)],shake=[(i,'shake',.15 if i%3 else .24) for i in range(6)],toms=[(0,'taiko',.42),(2,'tom2',.26),(3,'tom1',.34),(5,'tom3',.24)],
  clap=[(3,'clap',.18)],half=[(0,'taiko',.50),(3,'tom1',.24),(5,'tom1',.16)],war=[(0,'taiko',.55),(0,'kick',.4),(2,'tom2',.28),(3,'snare',.34),(4,'tom1',.26),(5,'kick',.36)],fill=[(0,'tom3',.34),(1,'tom3',.30),(2,'tom2',.36),(3,'tom2',.34),(4,'tom1',.40),(5,'snare',.34)]),
 4:dict(light=[(0,'bodhran',.44),(1,'tip',.16),(1.5,'bodhran',.24),(2,'bodhran',.32),(3,'tip',.18),(3.5,'bodhran',.24)],beat=[(0,'kick',.50),(1,'snare',.30),(1.5,'kick',.32),(2.5,'kick',.38),(3,'snare',.32),(3.75,'snare',.10)],shake=[(i*.5,'shake',.22 if i%2 else .13) for i in range(8)],
  toms=[(0,'taiko',.52),(.75,'tom1',.22),(1.5,'tom1',.30),(2,'taiko',.40),(2.75,'tom2',.22),(3,'tom3',.28),(3.5,'tom2',.26)],clap=[(1,'clap',.20),(3,'clap',.22)],half=[(0,'taiko',.55),(2.5,'taiko',.34),(3,'tom1',.30)],
  march=[(0,'kick',.42),(0,'snare',.14),(.5,'snare',.10),(1,'snare',.26),(1.5,'snare',.10),(1.75,'snare',.10),(2,'kick',.36),(2.5,'snare',.12),(3,'snare',.28),(3.5,'snare',.12),(3.75,'snare',.14)],
  war=[(0,'taiko',.55),(0,'kick',.45),(.5,'tom1',.22),(1,'snare',.36),(1.5,'kick',.40),(2,'taiko',.40),(2.5,'kick',.40),(3,'snare',.38),(3.5,'tom2',.28),(3.75,'tom3',.22)],
  fill=[(0,'tom3',.36),(.5,'tom3',.32),(1,'tom2',.38),(1.5,'tom2',.34),(2,'tom1',.42),(2.5,'tom1',.38),(3,'snare',.34),(3.25,'snare',.30),(3.5,'snare',.38),(3.75,'snare',.42)]),
 7:dict(light=[(0,'bodhran',.42),(1,'tip',.12),(2,'bodhran',.28),(3,'tip',.12),(4,'bodhran',.36),(5,'tip',.12),(6,'tip',.18)],beat=[(0,'kick',.50),(2,'snare',.28),(4,'kick',.42),(5,'kick',.22),(6,'snare',.26)],shake=[(i,'shake',.22 if i in(0,2,4) else .13) for i in range(7)],
  toms=[(0,'taiko',.46),(2,'tom2',.28),(4,'tom1',.38),(5,'tom3',.22),(6,'tom3',.26)],clap=[(2,'clap',.16),(6,'clap',.16)],half=[(0,'taiko',.50),(4,'tom1',.32),(6,'tip',.16)],war=[(0,'taiko',.52),(0,'kick',.42),(2,'snare',.34),(3,'kick',.26),(4,'taiko',.40),(4,'kick',.36),(5,'tom2',.24),(6,'snare',.32)],
  fill=[(0,'tom3',.36),(1,'tom3',.30),(2,'tom2',.38),(3,'tom2',.32),(4,'tom1',.42),(5,'snare',.34),(6,'snare',.40)]),
 3:dict(light=[(0,'bodhran',.42),(1,'tip',.16),(1.5,'tip',.10),(2,'bodhran',.24)],beat=[(0,'kick',.48),(1,'snare',.20),(2,'snare',.24),(2.5,'kick',.24)],shake=[(i*.5,'shake',.20 if i%2==0 else .12) for i in range(6)],toms=[(0,'taiko',.46),(1,'tom2',.26),(1.5,'tom2',.18),(2,'tom1',.30)],clap=[(1,'clap',.13),(2,'clap',.15)],
  half=[(0,'taiko',.46),(2,'tom1',.22)],war=[(0,'taiko',.52),(0,'kick',.42),(.5,'tom1',.20),(1,'snare',.30),(1.5,'kick',.30),(2,'snare',.32),(2.5,'tom2',.26)],fill=[(0,'tom3',.36),(.5,'tom3',.32),(1,'tom2',.38),(1.5,'tom1',.38),(2,'snare',.36),(2.5,'snare',.40)])}
BASS={6:[(0,2.6,.42,0),(3,1.6,.34,1),(5,.9,.28,0)],4:[(0,1.4,.42,0),(1.5,.45,.34,0),(2,.9,.36,0),(3,.45,.30,1),(3.5,.45,.30,0)],7:[(0,1.8,.42,0),(2,1.8,.32,1),(4,1.8,.38,0),(6,.9,.28,1)],3:[(0,1.6,.42,0),(2,.9,.30,1)]}
CHOP={6:(1.,2.,4.,5.),4:(.5,1.5,2.5,3.5),7:(1.,3.,5.,6.),3:(1.,2.)}
# ---------------------------------------------------------------- the tunes: chords, melody a, second voice b
P=lambda ch,a,b=None:dict(ch=ch.split(),a=a,**({'b':b} if b else {}))
AREA={
1:dict(bar=6,bpm=366,pad='strings',ins='lute',pat=[0,2,3,4,3,2],acc=(0,3),lo=50,lead=('whistle','fiddle','brass'),second=('reed','horn'),low='cello',
 A=P('D C G D D C G/A D','D4:1 F#4:1 A4:1 D5:3 | C5:2 B4:1 G4:3 | B4:1 C5:1 D5:1 B4:2 G4:1 | A4:3 F#4:1 G4:1 A4:1 | D4:1 F#4:1 A4:1 D5:2 E5:1 | E5:2 D5:1 C5:2 G4:1 | B4:2 D5:1 C#5:2 E5:1 | D5:6','F#4:3 F#4:3 | E4:3 E4:3 | D4:3 G4:3 | F#4:6 | F#4:3 F#4:3 | G4:3 E4:3 | G4:3 A4:3 | F#4:6'),
 B=P('Bm G D A G D A A','F#5:4 E5:2 | D5:3 B4:3 | A4:2 D5:1 F#5:3 | E5:5 D5:1 | D5:3 G5:3 | F#5:2 E5:1 D5:3 | E5:2 F#5:1 E5:2 C#5:1 | A4:3 A4:1 B4:1 C#5:1','D4:6 | G4:6 | F#4:6 | C#5:6 | B4:6 | A4:6 | A4:3 C#5:3 | E4:6'),
 C=P('D C D A','D4:3 A3:3 | C4:3 G3:3 | D4:2 E4:1 F#4:3 | E4:3 C#4:3'),
 X=dict(bpm=420,A=P('Dm C Dm Bb Dm C A Dm','D5:1 D5:1 E5:1 F5:2 D5:1 | C5:1 C5:1 D5:1 E5:2 C5:1 | D5:1 A4:1 F4:1 D4:2 F4:1 | Bb4:2 A4:1 Bb4:2 D5:1 | D5:1 D5:1 E5:1 F5:2 A4:1 | G4:1 C5:1 E5:1 G5:2 E5:1 | E5:1 C#5:1 A4:1 C#5:2 E5:1 | D5:6'),
  B=P('F C Gm Dm Bb Gm A A','F5:3 C5:3 | E5:3 G4:3 | D5:2 Bb4:1 G4:3 | A4:6 | D5:3 F5:3 | G5:2 F5:1 D5:3 | E5:3 C#5:3 | A4:6','A4:6 | G4:6 | Bb4:6 | F4:6 | F4:6 | Bb4:6 | A4:6 | E4:6'))),
2:dict(bar=4,bpm=128,pad='low choir',ins='strings',pat=[0,0,2,0,3,0,2,0],acc=(0,3,6),lo=45,lead=('horn','brass','fiddle'),second=('cello','horn'),low='cello',
 A=P('Dm Bb F C Dm Bb Gm A','D4:1.5 F4:.5 A4:2 | Bb4:1.5 A4:.5 F4:2 | A4:1 C5:1 A4:.5 G4:.5 F4:1 | G4:3 E4:1 | D4:1.5 F4:.5 A4:1 D5:1 | D5:1.5 C5:.5 Bb4:1 A4:1 | Bb4:1 A4:1 G4:1 F4:1 | E4:1.5 F4:.5 E4:2','A3:2 F4:2 | D4:2 D4:2 | F4:2 C4:2 | E4:4 | A3:2 F4:2 | F4:2 G4:1 F4:1 | G4:2 D4:2 | C#4:4'),
 B=P('Bb C Dm F Gm Dm Bb A','D5:2 F5:2 | E5:3 C5:1 | D5:1.5 C5:.5 A4:2 | A4:1 C5:1 F5:2 | D5:2 Bb4:1 D5:1 | A4:3 F4:1 | Bb4:1 C5:1 D5:1 F5:1 | E5:4','F4:4 | G4:4 | F4:4 | C5:4 | G4:4 | D4:4 | F4:4 | C#5:4'),
 C=P('Dm Bb Gm A','D4:.5 D4:.5 -:1 F4:.5 E4:.5 D4:1 | Bb3:.5 Bb3:.5 -:1 D4:.5 C4:.5 Bb3:1 | G3:.5 G3:.5 -:1 Bb3:.5 A3:.5 G3:1 | A3:1 C#4:1 E4:2'),
 X=dict(bpm=148,A=P('Gm Gm Eb D Gm F Eb D','G4:.5 G4:.5 Bb4:1 G4:.5 D5:1.5 | D5:.5 C5:.5 Bb4:1 G4:2 | G4:.5 G4:.5 Bb4:1 Eb5:2 | D5:1 C5:1 A4:1 F#4:1 | G4:.5 G4:.5 Bb4:1 G4:.5 D5:1.5 | F5:1 C5:1 A4:2 | G5:1 Eb5:1 Bb4:1 G4:1 | A4:1.5 Bb4:.5 A4:2'),
  B=P('Eb F Gm Bb Eb Cm D D','Eb5:3 D5:1 | C5:2 F5:2 | D5:4 | F5:2 D5:2 | G5:3 F5:1 | Eb5:2 C5:2 | D5:1 C5:1 A4:2 | F#4:2 A4:2','G4:4 | A4:4 | Bb4:4 | D5:4 | Bb4:4 | G4:4 | F#4:4 | D4:4'))),
3:dict(bar=7,bpm=312,pad='pad',ins='marimba',pat=[0,3,2,4,0,3,2],acc=(0,2,4),lo=52,lead=('dulcimer','reed','fiddle'),second=('kalimba','cello'),low='cello',
 A=P('Em F Em Dm Am F G Em','E4:2 G4:2 B4:3 | A4:2 F4:2 C5:3 | B4:2 G4:2 E4:3 | F4:2 A4:2 D4:3 | E4:2 A4:2 C5:3 | C5:2 A4:2 F4:3 | G4:2 B4:2 D5:3 | E5:2 B4:2 E4:3','B3:4 E4:3 | C4:4 F4:3 | E4:4 B3:3 | D4:4 A3:3 | C4:4 E4:3 | F4:4 C4:3 | D4:4 G4:3 | G4:4 B3:3'),
 B=P('Am G F Em Am Dm G Em','E5:4 C5:3 | D5:4 B4:3 | C5:2 A4:2 C5:3 | B4:7 | C5:2 E5:2 A4:3 | D5:2 F5:2 A4:3 | B4:2 D5:2 G5:3 | E5:4 B4:3','C5:7 | B4:7 | A4:7 | G4:7 | E4:7 | F4:7 | G4:7 | G4:7'),
 C=P('Em F Em Dm','E4:2 E4:2 G4:3 | F4:2 F4:2 A4:3 | E4:2 G4:2 B4:3 | A4:2 F4:2 D4:3'),
 X=dict(bpm=378,A=P('Em F Em Dm Am F G Em','E5:1 E5:1 D5:1 E5:1 B4:3 | C5:1 C5:1 B4:1 C5:1 A4:3 | G4:1 B4:1 G4:1 E4:1 B4:3 | A4:1 F4:1 A4:1 D5:1 F5:3 | E5:1 C5:1 A4:1 C5:1 E5:3 | F5:1 E5:1 C5:1 A4:1 C5:3 | D5:1 B4:1 G4:1 B4:1 D5:3 | E5:4 B4:3'),
  B=P('Am F C G Dm Am F B','A4:2 C5:2 E5:3 | F5:2 C5:2 A4:3 | G4:2 C5:2 E5:3 | D5:4 B4:3 | D5:2 F5:2 A4:3 | E5:2 C5:2 A4:3 | C5:2 A4:2 F4:3 | B4:4 F#4:3','E4:7 | A4:7 | E4:7 | G4:7 | F4:7 | E4:7 | A4:7 | D#4:7'))),
4:dict(bar=3,bpm=172,pad='choir',ins='harp',pat=[0,2,3,4,3,2],acc=(0,),lo=48,lead=('musicbox','fiddle','cello'),second=('reed','cello'),low='cello',
 A=P('Am Am Dm Dm E E Am Am F F Dm Dm E E Am Am','A4:1.5 B4:.5 C5:1 | E5:2 C5:1 | D5:1.5 C5:.5 D5:1 | F5:2 D5:1 | E5:1.5 D5:.5 B4:1 | G#4:2 B4:1 | C5:1.5 B4:.5 A4:1 | E4:3 | F4:1 A4:1 C5:1 | F5:2 C5:1 | D5:1 C5:1 A4:1 | F4:2 A4:1 | B4:1 C5:1 D5:1 | E5:2 G#4:1 | A4:3 | A4:3',
  'E4:3 | A4:3 | F4:3 | A4:3 | G#4:3 | E4:3 | E4:3 | C4:3 | C4:3 | A4:3 | F4:3 | D4:3 | G#4:3 | B4:3 | E4:3 | C4:3'),
 B=P('C G Am Em F Dm E E','E5:3 | D5:2 B4:1 | C5:2 A4:1 | B4:3 | A4:1 C5:1 F5:1 | D5:2 F5:1 | E5:2 D5:1 | B4:3','G4:3 | G4:3 | E4:3 | G4:3 | F4:3 | A4:3 | G#4:3 | G#4:3'),
 C=P('Am Dm E Am Am Dm E Am','A3:1 C4:1 E4:1 | F4:2 D4:1 | E4:1 G#4:1 B4:1 | A4:3 | A3:1 C4:1 E4:1 | F4:2 A4:1 | G#4:1 E4:1 B3:1 | A3:3'),
 X=dict(bpm=214,A=P('Am Am G G F F E E Am Am Dm Dm E E Am Am','A4:.5 B4:.5 C5:1 A4:1 | E5:2 C5:1 | B4:.5 C5:.5 D5:1 B4:1 | G4:2 D5:1 | A4:.5 C5:.5 F5:1 C5:1 | A4:2 F4:1 | G#4:.5 A4:.5 B4:1 E5:1 | D5:1 B4:1 G#4:1 | A4:.5 B4:.5 C5:1 E5:1 | E5:1 D5:1 C5:1 | D5:.5 E5:.5 F5:1 D5:1 | A4:3 | B4:1 D5:1 E5:1 | E5:1 D5:1 B4:1 | C5:1 B4:1 A4:1 | A4:3'),
  B=P('Dm Dm Am Am F C E E','F5:2 D5:1 | A4:3 | E5:2 C5:1 | A4:3 | C5:2 F5:1 | E5:3 | D5:1 B4:1 G#4:1 | E5:3','A4:3 | F4:3 | C5:3 | E4:3 | A4:3 | G4:3 | G#4:3 | B4:3'))),
5:dict(bar=4,bpm=126,pad='strings',ins='harp',pat=[0,2,3,4,5,4,3,2],acc=(0,4),lo=50,lead=('horn','brass','fiddle'),second=('horn','cello'),low='horn',town='march',drive='march',
 A=P('D A Bm G D G A D','D4:1 F#4:.5 G4:.5 A4:2 | E5:1 C#5:1 A4:2 | D5:1.5 C#5:.5 B4:1 F#4:1 | G4:3 A4:1 | F#4:1 A4:.5 B4:.5 D5:2 | B4:1 D5:1 G5:1 D5:1 | E5:1.5 D5:.5 C#5:1 E5:1 | D5:4','A3:2 F#4:2 | C#4:2 E4:2 | F#4:2 D4:2 | B3:2 D4:2 | D4:2 F#4:2 | G4:2 B4:2 | A4:2 A4:2 | F#4:4'),
 B=P('Bm F#m G D Em Bm G A','F#5:2 D5:1 B4:1 | C#5:2 A4:2 | B4:1 D5:1 G5:2 | F#5:3 D5:1 | E5:1.5 F#5:.5 G5:1 E5:1 | D5:2 B4:2 | B4:1 C#5:1 D5:2 | C#5:2 E5:2','D4:4 | F#4:4 | G4:4 | A4:4 | G4:4 | F#4:4 | G4:4 | A4:4'),
 C=P('Bm G Em F#','B3:1 D4:1 F#4:2 | G4:1 D4:1 B3:2 | E4:1 G4:1 B4:2 | A#4:2 F#4:2'),
 X=dict(bpm=146,A=P('Bm G Em F# Bm A G F#','B4:1 F#4:.5 F#4:.5 D5:1 B4:1 | G4:.5 A4:.5 B4:1 D5:2 | E5:1 B4:.5 B4:.5 G5:1 E5:1 | C#5:2 A#4:2 | D5:1 B4:.5 C#5:.5 D5:1 F#5:1 | E5:1.5 D5:.5 C#5:2 | D5:1 B4:1 G4:1 B4:1 | A#4:1 C#5:1 F#5:2'),
  B=P('G A Bm Bm Em Bm F# F#','G5:2 D5:2 | E5:2 C#5:2 | D5:1 F#5:1 B4:2 | F#4:4 | G4:1 B4:1 E5:2 | D5:2 F#5:2 | F#5:1 C#5:1 A#4:2 | C#5:4','B4:4 | A4:4 | F#4:4 | D4:4 | E4:4 | B4:4 | A#4:4 | F#4:4'))),
6:dict(bar=4,bpm=138,pad='choir',ins='kalimba',pat=[0,2,4,2,5,2,4,2],acc=(0,3,6),lo=49,lead=('cello','horn','fiddle'),second=('glass','cello'),low='cello',
 A=P('Cm Ab Eb Bb Cm Ab Fm G','C4:1 G4:3 | C5:1.5 Bb4:.5 Ab4:2 | G4:1 Bb4:1 Eb5:2 | D5:3 Bb4:1 | C5:1 Eb5:1 G5:2 | Eb5:1.5 D5:.5 C5:2 | Ab4:1 C5:1 F5:2 | D5:4','G3:4 | Eb4:4 | Eb4:4 | F4:4 | G4:4 | Ab4:4 | F4:4 | B4:4'),
 B=P('Ab Bb Cm Cm Fm Eb Ab G','Eb5:2 C5:2 | D5:2 F5:2 | Eb5:1.5 D5:.5 C5:2 | G4:4 | Ab4:1 C5:1 F5:2 | G5:2 Eb5:2 | C5:1 Eb5:1 C5:1 Ab4:1 | B4:4','Ab4:4 | Bb4:4 | G4:4 | Eb4:4 | F4:4 | Bb4:4 | Ab4:4 | D4:4'),
 C=P('Cm Ab Fm G','C4:.5 C4:.5 -:1 G4:2 | Ab4:2 Eb4:2 | F4:.5 F4:.5 -:1 C5:2 | B4:2 G4:2'),
 X=dict(bpm=152,A=P('Cm Cm Ab G Cm Bb Ab G','C5:.5 C5:.5 G4:1 Eb5:1.5 D5:.5 | C5:1 G4:1 Eb4:2 | Ab4:.5 Ab4:.5 C5:1 Eb5:2 | D5:1 B4:1 G4:2 | C5:.5 C5:.5 G4:1 G5:1.5 F5:.5 | F5:1 D5:1 Bb4:2 | Eb5:1 C5:1 Ab4:1 C5:1 | B4:2 D5:2'),
  B=P('Fm Cm Ab Eb Fm Cm Ab G','F5:3 Eb5:1 | C5:2 G4:2 | C5:2 Eb5:2 | G5:4 | F5:2 Ab4:2 | G4:1 C5:1 Eb5:2 | C5:1 Bb4:1 Ab4:2 | G4:2 B4:2','Ab4:4 | Eb4:4 | Ab4:4 | Bb4:4 | C5:4 | G4:4 | Eb4:4 | D4:4')))}
def base(n,**k):
    a=AREA[n];b=a['bar'];o=dict(bpm=a['bpm'],bar=b,pad=a['pad'],room=.2,md=.95,arp=dict(ins=a['ins'],pat=a['pat'],lo=a['lo'],v=.17,acc=a['acc']),chop=CHOP[b],bass=BASS[b],drums={q:v for q,v in K[b].items() if q!='fill'},fill=K[b]['fill'],
     parts=dict(A=a['A'],B=a['B'],C=a['C'],I=dict(ch=a['A']['ch'][:8 if b==3 else 4])));o.update(k);return a,o
F_=('arp','bass','pad','chop')
def wild(n):
    a,o=base(n);x,y,z=a['lead'];s,t=a['second'];l=a['low'];d=a.get('drive','beat')
    o['form']=[dict(p='I',on=('arp','bass'),dr=('light',),swell=1),dict(p='A',on=('arp','bass','pad'),dr=('light','shake'),sing=[('a',x,.38,.1,0)],fill=1),dict(p='A',on=F_,dr=('light',d,'shake'),sing=[('a',y,.40,.05,0),('b',s,.18,-.3,0)],crash=1,fill=1),
     dict(p='B',on=F_,dr=(d,'toms','shake'),sing=[('a',z,.38,.1,0),('b',t,.24,-.25,0)],crash=1,fill=1),dict(p='A',on=F_,dr=('light',d,'shake','clap'),sing=[('a',y,.36,.05,0),('a',z,.27,.2,0),('b',s,.18,-.3,0)],crash=1),
     dict(p='C',on=('bass',),dr=('toms',),sing=[('a',l,.40,0,0)]),dict(p='C',on=('bass','arp'),dr=('toms','shake'),sing=[('a',l,.38,0,0),('a',x,.26,.2,12)],swell=1,fill=1),
     dict(p='B',on=F_,dr=(d,'toms','shake','clap'),sing=[('a',y,.36,.05,0),('a',z,.27,.2,0),('b',t,.24,-.25,0)],crash=1,fill=1),dict(p='A',on=F_,dr=('light',d,'shake','clap'),sing=[('a',y,.37,.05,0),('a',x,.27,-.2,0),('b',s,.18,-.3,0)],crash=1,fill=1)];return o
def town(n):   # the same tune at home: slower, plucked, a hand drum and claps, no war drums
    a,o=base(n);o.update(bpm=a['bpm']*.86,md=.72,soft=1,pad='pad',arp=dict(o['arp'],ins={1:'guitar',2:'guitar',3:'marimba',4:'harp',5:'lute',6:'guitar'}[n]));x,y,z={1:('fiddle','whistle','reed'),2:('reed','horn','fiddle'),3:('kalimba','dulcimer','whistle'),4:('reed','musicbox','fiddle'),5:('fiddle','horn','whistle'),6:('reed','fiddle','horn')}[n]
    d=('light','shake')+(('march',) if a.get('town') else ());o['form']=[dict(p='B',on=('arp','bass','pad'),dr=('light',),sing=[('a',x,.36,.1,0)]),dict(p='A',on=F_,dr=d,sing=[('a',x,.38,.05,0),('b',z,.17,-.3,0)]),dict(p='A',on=F_,dr=d+('clap',),sing=[('a',y,.38,.05,0),('b',z,.17,-.3,0)],fill=0),dict(p='C',on=('arp','bass'),dr=('light',),sing=[('a','guitar',.44,0,0)]),
     dict(p='B',on=F_,dr=d+('clap',),sing=[('a',y,.38,.05,0),('b',x,.20,-.3,0)]),dict(p='A',on=F_,dr=d+('clap',),sing=[('a',x,.36,.05,0),('a',y,.24,.2,0),('b',z,.18,-.3,0)])];return o
def deep(n):   # the dungeon: low, slower, big drums far down, the motif goes round and round
    a,o=base(n);l=a['low'];x=a['lead'][0];s=a['second'][0];o.update(bpm=a['bpm']*.76,room=.34,pad='low choir',md=.95)
    o['form']=[dict(p='C',on=('bass','pad'),dr=('half',),sing=[('a',l,.40,0,0)]),dict(p='C',on=('bass','pad','arp'),dr=('half','shake'),sing=[('a',l,.38,0,0)],fill=1),dict(p='A',on=('arp','bass','pad'),dr=('half','shake'),sing=[('a',l,.40,.05,-12 if l=='cello' else 0),('b',s,.18,-.3,0)]),
     dict(p='B',on=('arp','bass','pad'),dr=('toms','shake'),sing=[('a','reed',.34,.1,0),('b',l,.24,-.2,0)],crash=1,fill=1),dict(p='C',on=('bass','pad'),dr=('toms',),sing=[('a',l,.40,0,0),('a',x,.22,.25,12)]),dict(p='A',on=('arp','bass','pad'),dr=('toms','shake','clap'),sing=[('a','horn',.36,.05,0),('b',l,.22,-.3,0)],crash=1,fill=1)];return o
def boss(n,bpm=None):   # a fight: another tune, everything at once from the first bar on
    a,o=base(n);X=a['X'];b=a['bar'];o.update(bpm=bpm or X['bpm'],pad='strings' if n in(1,3) else 'choir',md=.84,room=.18);o['parts']=dict(A=X['A'],B=X['B'],C=dict(X['A'],ch=X['A']['ch'][:len(X['A']['ch'])//2],a='|'.join(X['A']['a'].split('|')[:len(X['A']['ch'])//2])),I=dict(ch=X['A']['ch'][:4]))
    o['arp']=dict(o['arp'],ins='strings' if n not in(1,3) else a['ins'],v=.18);y,z={1:('fiddle','brass'),2:('brass','horn'),3:('dulcimer','fiddle'),4:('fiddle','cello'),5:('brass','fiddle'),6:('brass','fiddle')}[n];t=a['second'][1]
    o['form']=[dict(p='I',on=('arp','bass'),dr=('toms',),swell=0,fill=1),dict(p='A',on=F_,dr=('war','shake'),sing=[('a',y,.40,.05,0)],crash=1,fill=1),dict(p='A',on=F_,dr=('war','shake','clap'),sing=[('a',y,.36,.05,0),('a',z,.27,-.2,0)],crash=1,fill=1),dict(p='B',on=F_,dr=('war','beat','shake'),sing=[('a',z,.38,.1,0),('b',t,.25,-.25,0)],crash=1,fill=1),
     dict(p='C',on=('bass',),dr=('toms','clap'),sing=[('a','cello',.40,0,-12)],swell=1,fill=1),dict(p='B',on=F_,dr=('war','beat','shake','clap'),sing=[('a',y,.36,.05,0),('a',z,.27,.2,0),('b',t,.25,-.25,0)],crash=1,fill=1),dict(p='A',on=F_,dr=('war','beat','shake','clap'),sing=[('a',y,.36,.05,0),('a',z,.29,-.2,0)],crash=1,fill=1)];return o
def title():   # the first tune of the game, broad: horns first, then everybody
    a,o=base(1);o.update(bpm=300,room=.28,pad='strings');o['form']=[dict(p='I',on=('arp','pad'),swell=0),dict(p='A',on=('arp','pad','bass'),sing=[('a','horn',.40,0,0)],dr=('half',),swell=1),dict(p='A',on=('arp','pad','bass','chop'),dr=('toms','shake'),sing=[('a','fiddle',.38,.05,0),('b','horn',.24,-.25,0)],crash=1,fill=1),
     dict(p='B',on=F_,dr=('toms','beat','shake'),sing=[('a','brass',.36,.05,0),('b','cello',.24,-.25,0)],crash=1,fill=1),dict(p='A',on=F_,dr=('toms','beat','shake'),sing=[('a','brass',.34,.05,0),('a','fiddle',.28,.2,0),('b','horn',.22,-.25,0)],crash=1),dict(p='C',on=('arp','pad'),dr=('half',),sing=[('a','cello',.40,0,0)],swell=0)];return o
def feast():
    o=town(1);o.update(bpm=408,md=.95);return o
def last():   # the last fight: the tune of the pit, faster, and the tune of home on top in the middle
    o=boss(6,158);o['parts']['T']=P('Cm Bb Ab G Fm Cm Ab G','C5:1 Eb5:1 G5:2 | F5:1.5 Eb5:.5 D5:2 | Eb5:1 C5:1 Ab4:2 | D5:3 B4:1 | F5:2 Ab4:1 C5:1 | Eb5:2 G5:2 | C5:1 Eb5:1 C5:2 | B4:4','G4:4 | F4:4 | Eb4:4 | G4:4 | Ab4:4 | G4:4 | Ab4:4 | D4:4');f=o['form'];f.insert(4,dict(p='T',on=F_,dr=('war','beat','shake','clap'),sing=[('a','brass',.36,.05,0),('a','fiddle',.27,.2,0),('b','horn',.24,-.2,0)],crash=1,fill=1));return o
J={'title':title,'feast':feast,'last':last}
for n_ in AREA:J.update({f'wild{n_}':lambda n=n_:wild(n),f'town{n_}':lambda n=n_:town(n),f'deep{n_}':lambda n=n_:deep(n),f'boss{n_}':lambda n=n_:boss(n)})
def longer(o):   # a short round goes twice, the second time other hands carry the tune
    n=sum(len(o['parts'][s['p']]['ch']) for s in o['form'])*o['bar']*60/o['bpm']
    if n<76:
        I=[s['sing'][0][1] for s in o['form'] if s.get('sing')];I=list(dict.fromkeys(I));nx={a:I[(k+1)%len(I)] for k,a in enumerate(I)}
        o['form']=o['form']+[dict(s,sing=[(r,nx.get(i,i) if j==0 else i,v,p,sh) for j,(r,i,v,p,sh) in enumerate(s['sing'])]) for s in o['form'] if s.get('sing')]
    return o
def go(a):song(a[0],longer(J[a[0]]()),a[1])
def check():
    for n,f in J.items():
        o=f()
        for k,p in o['parts'].items():
            for v in('a','b'):
                if v not in p:continue
                N_=tune(p[v]);assert abs(N_[1]-len(p['ch'])*o['bar'])<1e-6,(n,k,v,N_[1],len(p['ch'])*o['bar'])
                for i,b_ in enumerate(p[v].split('|')):assert abs(tune(b_)[1]-o['bar'])<1e-6,(n,k,v,i+1,b_)
                for t,d,m_ in N_[0]:
                    assert m_<=79,(n,k,v,m_);i=int(t//o['bar']);two=p['ch'][i].split('/');c=two[min(len(two)-1,int((t%o['bar'])/(o['bar']/len(two))))];r,iv=chord(c)
                    if (m_-r)%12 not in[x%12 for x in iv] and t%o['bar']==0:print('not in the chord:',n,k,v,'bar',i+1,c,m_)
if __name__=='__main__':
    check()
    with Pool(4) as p:p.map(go,[(n,sys.argv[1]) for n in(sys.argv[2:] or J)],chunksize=1)
