"""The music since 2.5: every piece runs at least six minutes before it comes around again.   music5.py outdir [names]
Each piece begins as it did in 2.3 (music4.py). After that come more acts. Every act brings five tunes of its own, written from new motifs over
new turns of the same land's chords, another plucked figure underneath, and other hands for the melody. One old tune comes back in each act, so it stays the same place."""
import sys;sys.path.insert(0,'/home/user/bake')
import numpy as np,os,shutil
import music2 as Q,music4 as M
from music4 import S,F_,L3,s_,v1,V1,V2,PL,LEAD,AREA,PROG
from music2 import tune
from multiprocessing import Pool
AIM=368.
KIND=lambda n:'boss' if n[:4]=='boss' or n=='last' else 'deep' if n[:4]=='deep' or n=='quiet' else 'town' if n[:4] in('town','feas','insi') else 'wild'
LAND=lambda n:6 if n=='last' else 4 if n=='quiet' else int(n.strip('b')[-1]) if n.strip('b')[-1].isdigit() else 1
def num(n):return int(''.join(c for c in n if c.isdigit()) or LAND(n))
SEED={n:200+17*i for i,n in enumerate(M.J)}
PLUCK={1:('lute','harp','guitar','dulcimer'),2:('guitar','harp','strings','lute'),3:('marimba','kalimba','harp','dulcimer'),4:('harp','guitar','musicbox','lute'),5:('harp','lute','guitar','dulcimer'),6:('kalimba','harp','dulcimer','guitar')}
FIG={6:([0,2,3,4,3,2],[0,3,2,4,2,3],[0,2,4,5,4,2],[0,None,3,2,4,3]),4:([0,2,3,4,5,4,3,2],[0,3,2,4,3,5,4,2],[0,None,3,2,4,None,3,2],[0,2,4,3,5,3,4,2]),7:([0,3,2,4,0,3,2],[0,2,3,0,4,3,2],[0,None,3,4,2,3,2],[0,4,3,2,5,3,2]),3:([0,2,3,4,3,2],[0,3,4,2,3,4],[0,None,2,4,3,2],[0,4,2,3,5,3])}
def turns(n,g):   # new chord rows: the first half of one and the second half of another, so that every row still leads home
    P={k:s.split() for k,s in PROG[n].items()};o={}
    for k in'DEFHM':
        c=[x for x in P if len(P[x])==len(P[k])];a,b=g.choice(len(c),2,replace=len(c)<2);h=len(P[k])//2;o[k]=' '.join(P[c[a]][:h]+P[c[b]][h:])
    return o
def act(n,o,k):
    """five new tunes for act k, and how they follow each other"""
    a=LAND(n);b=o['bar'];seed=SEED[n]+k;g=np.random.RandomState(seed);kd=KIND(n);pr=turns(a,g);pcs={(q)%12 for q in M.scale(a)}
    if kd=='boss':pcs=None
    lo={'D':56,'E':55,'F':50,'H':55,'M':54};st={'D':'walk','E':'dance','F':'dark','H':'air','M':'walk'}
    if kd=='deep':lo={q:max(48,v-5) for q,v in lo.items()};st['E']='walk'
    base=M.parts(a,seed,kd=='boss')   # takes care of the key of the land
    k0=min(0,M.TOP-max(m for p in((AREA[a]['X'] if kd=='boss' else AREA[a]).get(q) for q in'ABC') if isinstance(p,dict) for v in('a','b') if v in p for _,_,m in tune(p[v])[0]))
    pcs={(q+k0)%12 for q in M.scale(a)};row={q:' '.join(M.Z.ch(s.split(),k0)) for q,s in pr.items()}
    for q in'DEFHM':o['parts'][q+str(k)]=M.make(row[q],st[q],b,pcs,seed*7+ord(q),lo[q])
    o['parts']['T'+str(k)]=M.turned(o['parts']['E'+str(k)],b)
    J=o['parts'].get('J') or dict(ch=o['parts']['A']['ch'][:4]);o['parts'].setdefault('J',J)
    I=list(LEAD[a]);g.shuffle(I);x,y,z,l,w,u=I;x=x if x not in PL else y if y not in PL else z;lead=[i for i in I if i not in PL] or ['cello'];pl=[i for i in I if i in PL] or ['guitar'];A,B=lead[k%len(lead)],lead[(k+1)%len(lead)];C=pl[k%len(pl)]
    if A==B:B='horn' if A!='horn' else 'cello'
    d=AREA[a].get('drive','beat');W=('war','beat',s_);N=lambda q:q+str(k)
    old=('A','B','V')[(k-1)%3];old=old if old in o['parts'] else 'A'
    if kd=='wild':f=[S('J',('pad','arp')),S(N('H'),('arp','pad'),(),v1(C)),S(N('M'),L3,('light',s_),v1(A),V2('cello',.2),fill=1),S(N('E'),F_,('light',d,s_,'clap'),v1(B),V2('horn'),crash=1),S(N('D'),F_,(d,s_),v1(A),V2('cello'),fill=1),
        S(N('F'),('pad','bass'),('half',),v1('cello' if A!='cello' else 'horn'),V2('low choir')),S(old,L3,('light',s_),v1(B),V2('cello'),swell=1),S(N('T'),F_,(d,'toms',s_),v1(A),V2('horn'),crash=1,fill=1),S(N('H'),('arp','pad'),(),v1(B),V2('cello',.18))]
    elif kd=='town':
        dr=('light',s_)+(('march',) if AREA[a].get('town') else ());soft=n=='inside'
        if soft:f=[S(N('H'),('arp',),(),v1(C)),S(N('M'),('arp','pad'),(),v1('cello')),S(N('D'),('arp','bass'),('light',),v1('guitar'),V2('cello',.16)),S('J',('arp','pad')),S(N('E'),('arp','bass','pad'),('light',),v1('reed')),S(N('F'),('pad','arp'),(),v1('harp'),V2('cello',.16))]
        else:f=[S(N('H'),('arp','bass'),('light',),v1(C)),S(N('E'),L3,('light','clap'),v1(A),V2('cello',.18)),S(N('M'),F_,dr,v1(B),V2('cello',.18)),S('J',('arp','pad')),S(N('D'),L3,('light',s_),v1(A),V2('horn' if A!='horn' else 'cello',.18)),S(old,F_,dr,v1(C),V2('cello',.18)),S(N('F'),('arp','pad'),(),v1('cello')),S(N('T'),F_,dr+('clap',),v1(B),V2('cello',.18))]
    elif kd=='deep':
        if n=='quiet':f=[S(N('H'),('arp','pad'),(),v1('guitar')),S('J',('pad',)),S(N('F'),('pad','arp'),(),v1('cello')),S(N('M'),('arp','pad'),(),v1('harp'),V2('cello',.16)),S('J',('pad','arp'))]
        else:f=[S(N('F'),('bass','pad'),('half',),v1('cello')),S(N('M'),L3,('half',s_),v1('horn'),V2('cello'),fill=1),S('J',('pad','arp')),S(N('H'),('arp','pad'),(),v1(C)),S(N('D'),L3,('toms',s_),v1('reed'),V2('cello'),crash=1),S(N('E'),L3,('toms',s_,'clap'),v1('horn'),V2('cello'),fill=1),S(N('H'),('pad','bass'),('half',),v1('cello'),V2('low choir'))]
    else:f=[S(N('D'),F_,W,v1(A),V2('cello' if A!='cello' else 'horn'),crash=1,fill=1),S(N('E'),F_,W+('clap',),v1(B),V2('horn' if B!='horn' else 'cello'),crash=1,fill=1),S(N('F'),('bass','pad'),('toms',),v1('horn'),V2('cello')),S(N('H'),L3,('toms',s_),v1('cello'),V2('horn'),swell=1,fill=1),S(N('M'),F_,('war',s_,'clap'),v1('brass'),V2('horn'),crash=1,fill=1),S(old,F_,W,v1(A),V2('cello' if A!='cello' else 'horn'),fill=1),S(N('T'),F_,W+('clap',),v1(B),V2('horn' if B!='horn' else 'cello'),crash=1,fill=1)]
    ar=dict(o['arp'])
    if kd!='boss' and k%2 or kd=='boss' and k==2:ar.update(ins=PLUCK[a][(k+1)%4],pat=FIG[b][k%4],acc=(0,) if b==3 else (0,3) if b==6 else (0,4) if b==4 else (0,3))
    return [dict(s,arp=ar) for s in f]
def full(n):
    o=M.full(n);o=dict(o,parts=dict(o['parts']),form=[dict(s) for s in o['form']]);b=o['bar'];T=lambda F:sum(len(o['parts'][s['p']]['ch']) for s in F)*b*60/o['bpm'];end=o['form'][-1];body=o['form'][:-1] if not end.get('sing') else o['form'];tail=[end] if not end.get('sing') else [];k=1
    while T(body+tail)<AIM:
        for s in act(n,o,k):
            body.append(s)
            if T(body+tail)>=AIM+8 and s.get('sing') and s['p'][0] in'HTFM':break
        k+=1
    o['form']=body+tail
    for s in o['form']:s['sing']=[x for x in s.get('sing',[]) if x[0] in o['parts'][s['p']]]
    return o
def check():
    for n in M.J:
        o=full(n);b=o['bar'];bars=sum(len(o['parts'][s['p']]['ch']) for s in o['form'])
        for k,p in o['parts'].items():
            for v in('a','b'):
                if v not in p:continue
                assert len(p[v].split('|'))==len(p['ch']),(n,k,v)
                for i,w in enumerate(p[v].split('|')):assert abs(tune(w)[1]-b)<1e-6,(n,k,v,i+1,w)
                for t,d,m in tune(p[v])[0]:assert 36<=m<=M.TOP,(n,k,v,m)
        print(n,'%d s, %d tunes'%(bars*b*60/o['bpm'],len({s['p'] for s in o['form'] if s.get('sing')})),end='; ')
    print()
def go(a):
    n,out=a;d=out+'/w_'+n;os.makedirs(d,exist_ok=True);Q.song(n,full(n),d);shutil.move(d+'/'+n+'.ogg',out+'/'+n+'.ogg');os.rmdir(d);sys.stdout.flush()
if __name__=='__main__':
    if len(sys.argv)==1:check()
    else:
        with Pool(int(os.environ.get('J','3'))) as p:p.map(go,[(n,sys.argv[1]) for n in(sys.argv[2:] or M.J)],chunksize=1)
