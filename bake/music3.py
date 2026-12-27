"""Sample for the update after 2.2.2: the first area's music, lower and with far more in it.   python3 music3.py outdir   (needs bake/ on the path)
Old: 114 s, one tune in 5 of 9 sections, melody up to G5. New: about 3.5 minutes, seven themes, melody never above TOP."""
import sys;sys.path.insert(0,'/home/user/bake')
import music2 as Q
from music2 import P,AREA,K,F_
TOP=72   # C5
NM=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def shift(s,k):return ' '.join(w if w[0] in'|-' else NM[(Q.midi(w.split(':')[0])+k)%12]+str((Q.midi(w.split(':')[0])+k)//12-1)+':'+w.split(':')[1] for w in s.split())
def ch(s,k):
    def one(c):n=2 if len(c)>1 and c[1] in'#b' else 1;return NM[(Q.midi(c[:n]+'3')+k)%12]+c[n:]
    return [ '/'.join(one(c) for c in x.split('/')) for x in s]
def part(p,k):return dict(ch=ch(p['ch'],k),**{v:shift(p[v],k) for v in('a','b') if v in p})
def wild1():
    a,o=Q.base(1);T=-7   # the old tune in G instead of D: seven half steps lower
    X={n:part(AREA[1][n],T) for n in'ABC'}
    # the old tune, told differently: other rhythm, more air
    X['V']=P('G F C G G F C/D G','B3:3 D4:3 | C4:4 A3:2 | E4:2 D4:1 C4:3 | B3:5 A3:1 | G3:1 B3:1 D4:1 G4:3 | F4:3 E4:1 D4:2 | E4:3 F#4:3 | G4:6','G3:6 | F3:6 | G3:6 | G3:6 | B3:6 | A3:6 | G3:3 A3:3 | B3:6')
    # a walking song, 16 bars, new
    X['D']=P('Em C G D Em C D D Em C G D Am C D G','E4:2 G4:1 B4:3 | G4:2 E4:1 C4:3 | D4:2 G4:1 B4:2 A4:1 | A4:5 G4:1 | G4:2 F#4:1 E4:3 | E4:1 G4:1 C5:1 B4:2 G4:1 | A4:3 F#4:3 | D4:6 | E4:2 G4:1 B4:3 | C5:2 B4:1 G4:3 | B4:2 A4:1 G4:2 D4:1 | F#4:3 A4:3 | A4:2 G4:1 E4:3 | G4:2 E4:1 C4:2 E4:1 | D4:3 F#4:2 A4:1 | G4:6',
      'B3:6 | C4:6 | B3:6 | F#3:6 | B3:6 | G3:6 | F#3:6 | A3:6 | G3:6 | E4:6 | D4:6 | D4:6 | C4:6 | C4:6 | A3:6 | B3:6')
    # a dance, short notes, 8 bars, new
    X['E']=P('G C G D G C D G','G3:1 B3:1 D4:1 G4:2 D4:1 | E4:1 D4:1 C4:1 E4:2 G4:1 | D4:1 B3:1 G3:1 B3:1 C4:1 D4:1 | A3:3 -:3 | G3:1 B3:1 D4:1 G4:2 A4:1 | G4:1 E4:1 C4:1 E4:2 C4:1 | D4:1 E4:1 F#4:1 A4:2 F#4:1 | G4:3 -:3','B3:6 | G3:6 | G3:6 | F#3:3 -:3 | B3:6 | C4:6 | A3:6 | B3:3 -:3')
    # the woods get dark: low, long notes, 16 bars, new
    X['F']=P('Am Am Em Em F F G G Am Am Dm Dm Em Em Am Am','A3:6 | C4:4 B3:2 | B3:6 | -:3 G3:3 | A3:4 C4:2 | F4:6 | D4:6 | B3:4 -:2 | C4:6 | E4:4 C4:2 | D4:6 | F4:3 D4:3 | E4:6 | B3:4 D4:2 | C4:6 | A3:4 -:2',
      'E3:6 | E3:6 | G3:6 | E3:6 | F3:6 | A3:6 | G3:6 | G3:6 | A3:6 | A3:6 | F3:6 | A3:6 | G3:6 | G3:6 | E3:6 | E3:4 -:2')
    # a question on the lute, 8 bars, new
    X['H']=P('C G Am Em C G D D','E4:3 G4:3 | D4:4 B3:2 | C4:3 E4:3 | B3:5 -:1 | C4:1 D4:1 E4:1 G4:3 | B3:1 C4:1 D4:1 G4:3 | F#4:2 E4:1 D4:3 | A3:4 -:2','G3:6 | G3:6 | A3:6 | G3:5 -:1 | G3:6 | D4:6 | A3:6 | F#3:4 -:2')
    X['I']=dict(ch=['G','F','C','G']);X['J']=dict(ch=['Am','Am','Em','Em']);X['L']=dict(ch=['C','G','D','G'])
    o.update(parts=X,bpm=342);o['arp']=dict(o['arp'],lo=43,ins='guitar')
    S=lambda p,on,dr,*sing,**k:dict(p=p,on=on,dr=dr,sing=list(sing),**k);L=('arp','bass','pad');b='beat';s='shake'
    o['form']=[S('I',('arp','bass'),('light',)),
     S('A',L,('light',s),('a','reed',.38,.1,0),fill=1),S('V',F_,('light',b,s),('a','fiddle',.36,.05,0),('b','cello',.22,-.3,0),crash=1),
     S('B',F_,(b,'toms',s),('a','horn',.40,.05,0),('b','cello',.24,-.25,0),fill=1),S('L',L,('light',)),
     S('D',F_,('light',s),('a','lute',.46,.1,0),('b','cello',.20,-.3,0)),S('D',F_,('light',b,s,'clap'),('a','reed',.36,.1,0),('b','horn',.24,-.25,0),fill=1),
     S('E',('bass','chop'),('light','clap'),('a','dulcimer',.44,.05,0)),S('E',F_,(b,s,'clap'),('a','fiddle',.36,.05,0),('b','horn',.22,-.25,0),fill=1),
     S('J',('pad',),()),S('F',('pad','bass'),('half',),('a','cello',.42,0,0),('b','low choir',.22,-.3,0)),S('F',('pad','bass','arp'),('half',s),('a','horn',.40,.05,0),('b','cello',.24,-.2,0),swell=1),
     S('H',('arp','pad'),(),('a','guitar',.48,0,0)),S('H',L,('light',),('a','reed',.36,.1,0),('b','cello',.22,-.3,0),fill=1),
     S('C',('bass',),('toms',),('a','cello',.42,0,0)),S('A',F_,('light',b,s),('a','horn',.40,.05,0),('b','reed',.18,-.3,0),crash=1,fill=1),
     S('B',F_,(b,'toms',s,'clap'),('a','brass',.36,.05,0),('b','horn',.24,-.25,0),crash=1,fill=1),S('V',L,('light',s),('a','lute',.46,.1,0),('b','cello',.22,-.3,0)),S('L',('arp','pad'),())]
    return o
if __name__=='__main__':
    o=wild1();b=o['bar']
    for k,p in o['parts'].items():
        for v in('a','b'):
            if v not in p:continue
            assert len(p[v].split('|'))==len(p['ch']),(k,v)
            for i,w in enumerate(p[v].split('|')):
                assert abs(Q.tune(w)[1]-b)<1e-6,(k,v,i+1,w)
            for t,d,m in Q.tune(p[v])[0]:
                assert m<=TOP,(k,v,m);r,iv=Q.chord(p['ch'][int(t//b)].split('/')[0])
                if t%b==0 and (m-r)%12 not in iv:print('not in the chord',k,v,int(t//b)+1,m)
    Q.song('wild1',o,sys.argv[1])
