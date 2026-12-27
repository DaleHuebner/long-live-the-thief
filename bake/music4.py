"""The music since 2.3: lower, about three times as long, and seven or eight tunes in every song.   music4.py outdir [names]
The old tunes of each area stay, moved down; the new ones are made here from a short motif that goes through a phrase the way a song does:
said, answered, turned, and brought home. No melody goes above C5."""
import sys;sys.path.insert(0,'/home/user/bake')
import numpy as np,subprocess,os,shutil
import music2 as Q,music3 as Z
from music2 import AREA,F_,midi,tune,chord
from multiprocessing import Pool
TOP=72;LOW=47;NM=Z.NM
R_={6:dict(walk=[[2,1,3],[2,1,2,1],[1,1,1,3],[3,2,1]],dance=[[1,1,1,2,1],[2,1,1,1,1],[1,1,1,1,1,1]],dark=[[6],[4,2],[3,3]],air=[[3,3],[4,2],[2,1,3]]),
 4:dict(walk=[[1.5,.5,2],[1,1,2],[1,.5,.5,2],[2,1,1]],dance=[[.5,.5,1,.5,.5,1],[1,.5,.5,1,1],[.5,.5,.5,.5,1,1]],dark=[[4],[3,1],[2,2]],air=[[2,2],[3,1],[1,1,2]]),
 7:dict(walk=[[2,2,3],[4,3],[2,1,1,3],[3,1,3]],dance=[[1,1,1,1,3],[1,1,2,3],[2,1,1,1,2]],dark=[[7],[4,3]],air=[[4,3],[2,2,3],[7]]),
 3:dict(walk=[[1.5,.5,1],[2,1],[1,1,1]],dance=[[.5,.5,1,1],[1,.5,.5,1],[.5,.5,.5,.5,1]],dark=[[3],[2,1]],air=[[2,1],[3],[1,1,1]])}
CO={'walk':[[0,1,2,1],[0,-1,1,0],[0,2,1,0],[2,1,0,1]],'dance':[[0,1,2,3,2,1],[0,2,1,2,0,1],[2,1,0,1,2,0]],'dark':[[0,-1],[0,1]],'air':[[0,2],[0,-1,-2],[0,1,-1]]}
ARCH=[0,.35,.7,.45,.6,1.,.7,0]
PROG={1:dict(D='Bm G D A Bm G A A Bm G D A Em G A D',E='D G D A D G A D',F='Em Em Bm Bm C C D D Em Em Bm Bm G G A A',H='G D Em Bm G D A A',M='D A Bm G D A G A'),
2:dict(D='F C Dm Bb F C Gm A F C Dm Bb Gm Bb C Dm',E='Dm C Dm C F C A Dm',F='Gm Gm Dm Dm Bb Bb A A',H='Bb F Gm Dm Bb F C A',M='Dm F C Gm Dm F Bb A'),
3:dict(D='Am G Am Em F G Am Em',E='Em Em F Em Em Dm F Em',F='Dm Dm Am Am F F Em Em',H='C G Am Em F C Dm Em',M='Am C G Em Am F Dm Em'),
4:dict(D='Am Am F F C C G G Am Am F F Dm Dm E E',E='Am Am Dm Dm Am Am E E Am Am Dm Dm E E Am Am',F='Dm Dm Am Am E E Am Am F F Dm Dm E E Am Am',H='C C G G Am Am Em Em F F C C Dm Dm E E',M='F F C C Dm Dm Am Am F F C C E E Am Am'),
5:dict(D='G D A Bm G D A A G D A Bm Em G A D',E='D G A D D G A D',F='Bm Bm Em Em G G A A',H='D Bm G A D Bm Em A',M='G A Bm D G A D D'),
6:dict(D='Eb Bb Cm Ab Eb Bb Fm G Eb Bb Cm Ab Fm Ab G Cm',E='Cm Bb Cm Bb Ab Bb G Cm',F='Fm Fm Cm Cm Ab Ab G G',H='Ab Eb Bb Cm Ab Eb Fm G',M='Cm Eb Bb Fm Cm Eb Ab G')}
name=lambda m:NM[m%12]+str(m//12-1)
def scale(n):   # the seven notes the area's tunes really use
    w=[0.]*12
    for p in(AREA[n]['A'],AREA[n]['B'],AREA[n]['C']):
        for v in('a','b'):
            for t,d,m in tune(p.get(v,''))[0]:w[m%12]+=d
        for c in p['ch']:
            r,iv=chord(c.split('/')[0])
            for q in iv:w[(r+q)%12]+=.7
    return set(sorted(range(12),key=lambda i:-w[i])[:7])
def make(prog,style,bar,pcs,seed,lo=55,hi=TOP):
    """a tune over these chords: one motif, said, answered, turned and brought home"""
    g=np.random.RandomState(seed);cs=prog.split();n=len(cs);rs=R_[bar][style]
    m1=rs[g.randint(len(rs))];m2=rs[g.randint(len(rs))];c1=CO[style][g.randint(len(CO[style]))];c2=CO[style][g.randint(len(CO[style]))];o=[];b=[]
    for i,c in enumerate(cs):
        r,iv=chord(c);ton={(r+q)%12 for q in iv};pb=set(pcs)
        for x in ton-pcs:pb-={y for y in((x-1)%12,(x+1)%12) if y not in ton};pb.add(x)   # a sharp in the chord takes the place of its neighbor
        steps=[m for m in range(40,TOP+1) if m%12 in pb];k=i%8;a=ARCH[k] if n>=8 else ARCH[2*(k%4)];goal=lo+3+(hi-lo-6)*a+g.uniform(-1.5,1.5)
        near=lambda x,l=lo:min((m for m in range(l,hi+1) if m%12 in ton),key=lambda m:abs(m-x))
        last=i==n-1;half=i%4==3
        rh=[bar] if last else m1 if i%4 in(0,1) else m2 if i%4==2 else (max(rs,key=lambda q:max(q)) if not half else ([bar-1,1] if bar!=3 and g.rand()<.5 else [bar]))
        if last:x0=min((m for m in range(lo,hi-3) if m%12==r%12),key=lambda m:abs(m-(o[-1][1] if o else goal)))
        else:x0=near(.55*goal+.45*(o[-1][1] if o else goal))
        co=c1 if i%4<2 else c2;s0=min(range(len(steps)),key=lambda j:abs(steps[j]-x0));t=0.;w=[]
        for j,d in enumerate(rh):
            j2=max(0,min(len(steps)-1,s0+co[j%len(co)]));m=steps[j2] if j else x0
            if m<lo:m=near(lo+2)
            strong=d>=2 or t in(0,bar/2)
            if strong and m%12 not in ton:m=near(m)
            w.append((d,m));o.append((d,m));t+=d
        b.append((bar,w))
    A=' | '.join(' '.join(f'{name(m)}:{d:g}' for d,m in w) for _,w in b);S=[];prev=None
    for (_,w),c in zip(b,cs):   # the second voice: long chord notes a sixth or so below, moving as little as it can
        r,iv=chord(c);ton={(r+q)%12 for q in iv};top=min(m for _,m in w);goal=top-6 if prev is None else .6*prev+.4*(top-6);m=min((x for x in range(43,max(top-2,50)) if x%12 in ton),key=lambda x:abs(x-goal));prev=m;S.append(f'{name(m)}:{bar:g}')
    return dict(ch=cs,a=A,b=' | '.join(S))
def turned(p,bar):   # the same notes in another rhythm: long ones come early, short ones late, and now and then a breath
    o=[]
    for i,w in enumerate(p['a'].split('|')):
        L=[x.split(':') for x in w.split()];d=[x[1] for x in L][::-1]
        o.append(' '.join(f'{x[0]}:{e}' for x,e in zip(L,d)))
    return dict(p,a=' | '.join(o))
def parts(n,seed,X=False):
    a=AREA[n];b=a['bar'];src={k:a[k] for k in'ABC'}
    if X:src=dict(A=a['X']['A'],B=a['X']['B'])
    hi=max(m for p in src.values() for v in('a','b') if v in p for _,_,m in tune(p[v])[0]);k=min(0,TOP-hi);o={q:Z.part(p,k) for q,p in src.items()};pcs={(q+k)%12 for q in scale(n)};pr={q:' '.join(Z.ch(s.split(),k)) for q,s in PROG[n].items()}
    o['V']=turned(o['A'],b);g=seed*100+n*7
    for q,st,lo in(('D','walk',56),('E','dance',55),('F','dark',50),('H','air',55),('M','walk',54)):o[q]=make(pr[q],st,b,pcs,g+ord(q),lo)
    if n==1 and not X and seed==1:
        w=Z.wild1()['parts'];o.update({q:w[q] for q in'VDEFH'})
    half=8 if b==3 else 4;o['I']=dict(ch=o['A']['ch'][:half]);o['J']=dict(ch=o['F']['ch'][:half]);o['L']=dict(ch=o['H']['ch'][-half:]);return o
S=lambda p,on,dr=(),*sing,**k:dict(p=p,on=on,dr=dr,sing=list(sing),**k)
L3=('arp','bass','pad');s_='shake'
V1=lambda i,v=.38,p=.08:('a',i,v,p,0)
V2=lambda i,v=.22,p=-.28:('b',i,v,p,0)
LEAD={1:('reed','fiddle','horn','lute','cello','dulcimer'),2:('horn','cello','fiddle','guitar','brass','reed'),3:('kalimba','reed','dulcimer','cello','marimba','fiddle'),4:('reed','cello','fiddle','harp','musicbox','horn'),5:('horn','fiddle','brass','lute','reed','cello'),6:('cello','horn','fiddle','guitar','reed','kalimba')}
PL={'lute','guitar','harp','dulcimer','kalimba','marimba','musicbox'}
def v1(i,p=.08):return V1(i,.45 if i in PL else .37,p)
def wild(n,second=False):
    a,o=Q.base(n);o['parts']=parts(n,2 if second else 1);o['arp']=dict(o['arp'],lo=max(41,a['lo']-6));o['bpm']=a['bpm']*(.86 if second else .95);x,y,z,l,w,u=LEAD[n];d=a.get('drive','beat')
    if not second:
        o['form']=[S('I',('arp','bass'),('light',)),S('A',L3,('light',s_),v1(x),fill=1),S('V',F_,('light',d,s_),v1(y),V2(w),crash=1),S('B',F_,(d,'toms',s_),v1(z),V2('cello'),fill=1),S('L',L3,('light',)),
         S('D',L3,('light',s_),v1(l),V2('cello',.2)),S('D' if len(o['parts']['D']['ch'])<12 else 'M',F_,('light',d,s_,'clap'),v1(x),V2('horn'),fill=1),S('E',('bass','chop'),('light','clap'),v1(u)),S('E',F_,(d,s_,'clap'),v1(y),V2('horn'),fill=1),
         S('J',('pad',)),S('F',('pad','bass'),('half',),v1('cello'),V2('low choir')),S('F',L3,('half',s_),v1('horn'),V2('cello'),swell=1),S('H',('arp','pad'),(),v1(l)),S('H',L3,('light',),v1(x),V2('cello'),fill=1),
         S('C',('bass',),('toms',),v1('cello')),S('A',F_,('light',d,s_),v1(z),V2(x,.18),crash=1,fill=1),S('B',F_,(d,'toms',s_,'clap'),v1(y),V2('horn'),crash=1,fill=1),S('V',L3,('light',s_),v1(l),V2('cello')),S('L',('arp','pad'))]
    else:   # the other song of the land: slower to start, its tunes in another order, the old one only near the end
        o['arp']=dict(o['arp'],ins={1:'harp',2:'guitar',3:'kalimba',4:'guitar',5:'lute',6:'harp'}[n],pat=o['arp']['pat'][::-1])
        o['form']=[S('J',('pad','arp')),S('H',('arp','pad'),(),v1(l)),S('H',L3,('light',),v1('cello'),V2(x,.2)),S('M',L3,('light',s_),v1(x),V2('cello'),fill=1),S('M',F_,('light',d,s_),v1(z),V2('cello'),crash=1),S('L',('arp','bass'),('light',)),
         S('E',L3,('light','clap'),v1(u)),S('F',('pad','bass'),('half',),v1('horn'),V2('low choir')),S('D',L3,('light',s_),v1(y),V2('cello'),fill=1),S('E',F_,(d,s_,'clap'),v1(x),V2('horn'),crash=1,fill=1),S('J',('pad',)),
         S('C',('bass','pad'),('half',),v1('cello')),S('B',L3,('light',s_),v1(l),V2('cello')),S('D' if len(o['parts']['D']['ch'])<12 else 'M',F_,('light',d,s_),v1(z),V2('horn'),crash=1,fill=1),S('A',F_,(d,s_,'clap'),v1(y),V2('cello'),fill=1),S('H',('arp','pad'),(),v1('guitar')),S('L',('pad','arp'))]
    return o
def town(n):
    o=Q.town(n);a=AREA[n];o['parts']=parts(n,3);o['bpm']=a['bpm']*.80;o['arp']=dict(o['arp'],lo=max(41,a['lo']-6));x,y,z={1:('fiddle','guitar','reed'),2:('reed','horn','guitar'),3:('kalimba','dulcimer','reed'),4:('reed','harp','cello'),5:('fiddle','horn','lute'),6:('reed','guitar','horn')}[n]
    d=('light',s_)+(('march',) if a.get('town') else ());o['form']=[S('I',('arp','pad'),('light',)),S('B',L3,('light',),v1(x)),S('A',F_,d,v1(z),V2('cello',.18)),S('M',L3,('light',),v1(y),V2('cello',.18)),S('E',F_,d+('clap',),v1(x),V2('horn',.18)),S('L',('arp','pad')),S('H',('arp','bass'),('light',),v1('guitar')),
     S('H',L3,('light',s_),v1(z),V2('cello',.18)),S('V',F_,d,v1(y),V2('cello',.18)),S('D',L3,('light',s_),v1(x),V2('cello',.18)),S('C',('arp','bass'),('light',),v1('guitar')),S('E',F_,d+('clap',),v1(y),V2('horn',.18)),S('B',F_,d,v1(z),V2('cello',.2)),S('L',('arp','pad'))];return o
def deep(n):
    o=Q.deep(n);a=AREA[n];o['parts']=parts(n,4);o['bpm']=a['bpm']*.70;o['arp']=dict(o['arp'],lo=max(40,a['lo']-9));l='cello';x,y,z,p,w,u=LEAD[n]
    o['form']=[S('J',('pad',)),S('F',('bass','pad'),('half',),v1(l)),S('C',('bass','pad','arp'),('half',s_),v1('horn'),fill=1),S('F',L3,('half',s_),v1('reed'),V2(l)),S('J',('pad','arp')),S('H',('arp','pad'),(),v1(p)),S('A',L3,('half',s_),v1(l),fill=1),S('B',L3,('toms',s_),v1('reed'),V2(l),crash=1),
     S('J',('pad','bass'),('half',)),S('M',L3,('half',),v1('horn'),V2('low choir')),S('C',('bass','pad'),('toms',),v1(l)),S('V',L3,('toms',s_,'clap'),v1('horn'),V2(l),crash=1,fill=1),S('F',('pad','arp'),(),v1(p),V2('low choir'))];return o
def boss(n,bpm=None):
    o=Q.boss(n,bpm);X=parts(n,5,True);half=len(X['A']['ch'])//2;y,z={1:('fiddle','brass'),2:('brass','horn'),3:('dulcimer','fiddle'),4:('fiddle','cello'),5:('brass','fiddle'),6:('brass','fiddle')}[n];t='horn';W=('war','beat',s_)
    X['C']=dict(X['A'],ch=X['A']['ch'][:half],a='|'.join(X['A']['a'].split('|')[:half]));X['C'].pop('b',None);o['parts']=X;o['bpm']*=.97;o['arp']=dict(o['arp'],lo=max(41,AREA[n]['lo']-6))
    o['form']=[S('I',('arp','bass'),('toms',),fill=1),S('A',F_,('war',s_),v1(y),crash=1,fill=1),S('V',F_,('war',s_,'clap'),v1(z),V2('cello'),crash=1,fill=1),S('B',F_,W,v1(z),V2(t),crash=1,fill=1),S('E',F_,W,v1(y),V2('cello'),fill=1),S('C',('bass',),('toms','clap'),v1('cello'),swell=1,fill=1),
     S('M',F_,W,v1('brass'),V2('horn'),crash=1,fill=1),S('F',('bass','pad'),('toms',),v1('horn'),V2('cello')),S('H',L3,('toms',s_),v1('cello'),V2('horn'),swell=1,fill=1),S('B',F_,W+('clap',),v1(y),V2('cello'),crash=1,fill=1),S('A',F_,W+('clap',),v1(z),('a','cello',.24,-.2,0),crash=1,fill=1),S('E',F_,W,v1('fiddle'),V2(t),fill=1)];return o
def title():
    o=Q.title();o['parts']=parts(1,1);o['arp']=dict(o['arp'],lo=43);o['form']=[S('I',('arp','pad')),S('A',L3,('half',),v1('horn'),swell=1),S('V',('arp','pad','bass','chop'),('toms',s_),v1('fiddle'),V2('horn'),crash=1,fill=1),S('B',F_,('toms','beat',s_),v1('brass'),V2('cello'),crash=1,fill=1),S('H',('arp','pad'),(),v1('guitar')),S('F',('pad','bass'),('half',),v1('cello'),V2('low choir')),
     S('D',L3,('half',s_),v1('reed'),V2('cello'),swell=1),S('A',F_,('toms','beat',s_),v1('brass'),V2('horn'),crash=1),S('C',('arp','pad'),('half',),v1('cello')),S('L',('arp','pad'))];return o
def feast():o=town(1);o['parts']=parts(1,6);o.update(bpm=380,md=.95);return o
def last():
    o=boss(6,154);h=Z.part(Q.last()['parts']['T'],-7);o['parts']['T']=h;f=o['form'];f.insert(5,S('T',F_,('war','beat',s_,'clap'),v1('brass'),V2('horn'),crash=1,fill=1));f.append(S('T',F_,('war','beat',s_,'clap'),v1('fiddle'),V2('horn'),crash=1,fill=1));return o
def inside():o=town(1);o['parts']=parts(1,8);o.update(bpm=292,md=.5,room=.16);o['form']=[S('I',('arp',)),S('H',('arp',),(),v1('guitar')),S('M',('arp','pad'),(),v1('cello')),S('D',('arp','bass'),('light',),v1('guitar'),V2('cello',.16)),S('L',('arp','pad')),S('H',('arp','bass','pad'),('light',),v1('reed')),S('F',('pad','arp'),(),v1('harp'),V2('cello',.16)),S('L',('arp',))];return o
def quiet():o=deep(4);o['parts']=parts(4,9);o.update(bpm=92,md=.4,room=.28,pad='pad');o['form']=[S('J',('pad',)),S('H',('arp','pad'),(),v1('guitar')),S('F',('pad','arp'),(),v1('cello')),S('M',('arp','pad'),(),v1('harp'),V2('cello',.16)),S('J',('pad','arp'))];return o
J={'title':title,'feast':feast,'last':last,'inside':inside,'quiet':quiet}
for n_ in AREA:J.update({f'wild{n_}':lambda n=n_:wild(n),f'wild{n_}b':lambda n=n_:wild(n,True),f'town{n_}':lambda n=n_:town(n),f'deep{n_}':lambda n=n_:deep(n),f'boss{n_}':lambda n=n_:boss(n)})
def full(n):
    if n=='wild1':return Z.wild1()   # the sample, as it was
    o=J[n]();b=o['bar']
    for s in o['form']:s['sing']=[x for x in s.get('sing',[]) if x[0] in o['parts'][s['p']]]
    if n not in('title','feast') and sum(len(o['parts'][s['p']]['ch']) for s in o['form'])*b*60/o['bpm']<125:   # short bars: a second round, in other hands
        I=list(dict.fromkeys(s['sing'][0][1] for s in o['form'] if s['sing']));nx={a:I[(k+1)%len(I)] for k,a in enumerate(I)}
        o['form']=o['form']+[dict(s,sing=[(r,nx.get(i,i) if j==0 else i,v,q,sh) for j,(r,i,v,q,sh) in enumerate(s['sing'])]) for s in o['form'][3:]+o['form'][1:3]]
    return o
def check():
    for n,f in J.items():
        o=full(n);b=o['bar'];bars=sum(len(o['parts'][s['p']]['ch']) for s in o['form'])
        for k,p in o['parts'].items():
            for v in('a','b'):
                if v not in p:continue
                assert len(p[v].split('|'))==len(p['ch']),(n,k,v)
                for i,w in enumerate(p[v].split('|')):assert abs(tune(w)[1]-b)<1e-6,(n,k,v,i+1,w)
                for t,d,m in tune(p[v])[0]:assert 36<=m<=TOP,(n,k,v,m)
        print(n,'%d s, %d tunes'%(bars*b*60/o['bpm'],len({s['p'] for s in o['form'] if s.get('sing')})),end='; ')
    print()
def go(a):
    n,out=a;d=out+'/w_'+n;os.makedirs(d,exist_ok=True);Q.song(n,full(n),d);shutil.move(d+'/'+n+'.ogg',out+'/'+n+'.ogg');os.rmdir(d);sys.stdout.flush()
if __name__=='__main__':
    check()
    if len(sys.argv)>1:
        s=open('/home/user/bake/music2.py').read()
        with Pool(4) as p:p.map(go,[(n,sys.argv[1]) for n in(sys.argv[2:] or J)],chunksize=1)
