"""The music of the game, composed and played by this program.   music.py [names]
Every area has one tune of its own. Its town, its wild places, its dungeon and its bosses are that same tune,
played by other hands: the area's own instruments, meter, drums and air (wind, drips, crickets, a low hum).
No melody goes above G5 (784 Hz), and every sound is dull at the top, so nothing is shrill."""
import numpy as np,sys,subprocess,wave,os
SR=32000;OUT='/home/user/game/art/music/'
MODE={'major':[0,2,4,5,7,9,11],'dorian':[0,2,3,5,7,9,10],'minor':[0,2,3,5,7,8,10],'mixo':[0,2,4,5,7,9,10],'lydian':[0,2,4,6,7,9,11],'phryg':[0,1,3,5,7,8,10],'harm':[0,2,3,5,7,8,11]}
TOP=79
hz=lambda m:440*2**((m-69)/12)
CACHE={}
# instrument: loudness of its overtones, how fast they fade, attack, release, share of vibrato, where it gets dull
PLUCK={'lute':(1.25,2.2,1.1,2600),'harp':(1.7,1.3,.7,2200),'guitar':(1.5,1.6,.9,1900),'dulcimer':(1.2,1.5,1.3,2400),'pizz':(1.5,5.5,2.,1700)}
BOW={'whistle':((1,.22,.05),.05,.12,1.,2600),'reed':((.8,.75,.5,.28,.16,.08),.05,.12,1.,1700),'horn':((1,.62,.36,.18,.08),.09,.28,.4,1300),
 'cello':((1,.7,.48,.34,.22,.15,.1),.09,.22,1.,1300),'fiddle':((1,.55,.42,.25,.16,.1),.06,.14,1.,1900),'brass':((1,.8,.62,.42,.26,.15,.08),.05,.2,.3,1700)}
WIDE={'pad':(1.7,.6,.9,1100),'strings':(1.25,.10,.35,1700),'choir':(1.2,.45,.9,1400),'low choir':(1.1,.5,1.,900),'glass':(3.,.8,1.4,1500)}
def note(ins,m,d):
    k=(ins,m,round(d,3))
    if k in CACHE:return CACHE[k]
    f=hz(m);r=np.random.RandomState(m*7+len(ins));dull=lambda h,c:1/(1+(f*h/(2.2*c))**2)**.75
    if ins in PLUCK:
        p,fade,hf,cut=PLUCK[ins];n=int(SR*min(d+1.2,3.4));t=np.arange(n)/SR;x=np.zeros(n)
        for h in range(1,13):
            if f*h<6500:x+=np.sin(2*np.pi*f*h*np.sqrt(1+.00025*h*h)*t+h)*dull(h,cut)/h**p*np.exp(-t*(fade+hf*h))
        x*=np.minimum(1,t/.004)*np.clip((n/SR-t)/.3,0,1)
    elif ins in('marimba','kalimba','musicbox','bell','gong'):   # struck wood and metal
        L={'marimba':((1,1.,5.),(3.9,.16,14.)),'kalimba':((1,1.,3.2),(2.0,.10,6.),(5.4,.05,16.)),'musicbox':((1,1.,2.6),(2.,.22,3.6),(3.01,.07,6.)),'bell':((.5,.5,.9),(1,1.,1.3),(1.19,.4,1.6),(2.0,.2,2.6)),'gong':((1,1.,.7),(1.47,.6,.9),(2.09,.4,1.2),(2.56,.25,1.8))}[ins]
        n=int(SR*{'marimba':1.1,'kalimba':1.8,'musicbox':2.2,'bell':4.,'gong':5.}[ins]);t=np.arange(n)/SR;x=np.zeros(n)
        for q,v,e in L:x+=v*np.sin(2*np.pi*f*q*t)*np.exp(-t*e)/(1+(f*q/2000)**2)
        x*=np.minimum(1,t/.004)*np.clip((n/SR-t)/.3,0,1)
    elif ins in BOW:
        W,at,rel,vib,cut=BOW[ins];n=int(SR*(d+rel));t=np.arange(n)/SR;v=.0042*vib*np.sin(2*np.pi*(4.9+r.rand()*.4)*t)*np.clip((t-.22)/.35,0,1);p=2*np.pi*np.cumsum(f*(1+v))/SR;x=np.zeros(n)
        for h,a in enumerate(W,1):x+=a*dull(h,cut)*np.sin(p*h+h*h)
        e=np.minimum(1,t/at)*np.clip((d+rel-t)/rel,0,1);x*=e*e*(3-2*e)*(.82+.18*np.exp(-t*2.5))
        if ins=='whistle':b=np.convolve(r.randn(n),np.ones(9)/9,'same');x+=.05*b*np.exp(-t*7)
        x*={'whistle':.8,'reed':.55,'horn':.7,'cello':.62,'fiddle':.55,'brass':.55}[ins]
    elif ins in WIDE:
        p,at,rel,cut=WIDE[ins];n=int(SR*(d+rel));t=np.arange(n)/SR;x=np.zeros(n)
        for dt in(-.0032,.0004,.0036):
            for h in range(1,9):
                a=dull(h,cut)/h**p
                if 'choir' in ins:a*=np.exp(-((f*h-(560 if ins=='choir' else 420))/330)**2)+.22
                if f*h<5000:x+=a*np.sin(2*np.pi*f*h*(1+dt)*t+dt*2000*h)
        e=np.minimum(1,t/at)*np.clip((d+rel-t)/rel,0,1);x*=e*e*(3-2*e)*.33
        if ins=='glass':x*=1+.25*np.sin(2*np.pi*3.1*t+m)
    elif ins=='bass':
        n=int(SR*(d+.25));t=np.arange(n)/SR;x=sum(v*np.sin(2*np.pi*f*h*t) for h,v in enumerate((1,.42,.16,.06),1))*np.minimum(1,t/.014)*np.exp(-t*1.)*np.clip((d+.25-t)/.25,0,1)
    elif ins=='drone':
        n=int(SR*(d+.8));t=np.arange(n)/SR;x=sum(v*np.sin(2*np.pi*f*h*(1+.0007*h)*t) for h,v in enumerate((1,.5,.3,.12),1))*np.minimum(1,t/.7)*np.clip((d+.8-t)/.8,0,1)*(1+.12*np.sin(2*np.pi*.9*t))*.6
    CACHE[k]=x;return x
def soft(x,k):return np.convolve(x,np.hanning(k+2)[1:-1]/np.hanning(k+2).sum(),'same')
def drum(k,r):
    T=lambda s:np.arange(int(SR*s))/SR
    if k=='big':t=T(.9);return np.sin(2*np.pi*(46*t+1.7*(1-np.exp(-t*22))))*np.exp(-t*5.5)+.10*soft(r.randn(len(t)),24)*np.exp(-t*30)
    if k=='low':t=T(.5);return np.sin(2*np.pi*(54*t+1.5*(1-np.exp(-t*26))))*np.exp(-t*8.5)
    if k=='tap':t=T(.16);return (np.sin(2*np.pi*(180*t+.5*(1-np.exp(-t*60))))+.5*soft(r.randn(len(t)),10))*np.exp(-t*34)     # the skin of a small drum
    if k=='brush':t=T(.18);x=soft(r.randn(len(t)),7);return x*np.exp(-t*26)*np.minimum(1,t/.02)*1.6
    if k=='wood':t=T(.12);return (np.sin(2*np.pi*430*t)+.4*np.sin(2*np.pi*710*t))*np.exp(-t*55)                               # the clack of a loom
    if k=='wood2':t=T(.12);return (np.sin(2*np.pi*330*t)+.4*np.sin(2*np.pi*545*t))*np.exp(-t*50)
    if k=='pick':t=T(.35);return (np.sin(2*np.pi*620*t)+.5*np.sin(2*np.pi*935*t)+.3*np.sin(2*np.pi*1370*t))*np.exp(-t*19)*np.minimum(1,t/.002)*.7   # a pick on stone, far off
    if k=='snare':t=T(.2);return (.8*np.sin(2*np.pi*175*t)+soft(r.randn(len(t)),6)*1.6)*np.exp(-t*22)
DRUMS={   # beat in the bar, what, how loud
 '':[],'folk':[('low',0,.34),('tap',1,.10),('tap',1.5,.06),('low',2,.22),('tap',3,.12),('brush',.5,.05),('brush',2.5,.05)],
 'walk':[('low',0,.26),('brush',1,.06),('low',2.5,.14),('brush',3,.06)],
 'mine':[('big',0,.42),('pick',1,.10),('low',2,.24),('pick',3,.07)],
 'far':[('big',0,.34),('low',2.5,.14)],
 'loom':[('wood',0,.12),('wood2',.5,.07),('wood',1,.09),('wood2',1.5,.07),('low',0,.22),('wood',2,.12),('wood2',2.5,.07),('wood',3,.09),('wood2',3.5,.09)],
 'drip':[('wood2',.75,.05),('low',0,.2),('wood',2.75,.04)],
 'waltz':[('low',0,.26),('brush',1,.05),('brush',2,.05)],
 'heart':[('low',0,.34),('low',.35,.20)],
 'march':[('big',0,.34),('snare',1,.07),('low',2,.24),('snare',3,.07),('snare',3.5,.045)],
 'pulse':[('low',0,.22),('low',1.5,.10),('low',3,.12)],
 'war':[('big',0,.62),('low',.75,.34),('snare',1,.17),('low',1.5,.36),('big',2,.5),('snare',3,.18),('low',3.5,.28)],
 'war3':[('big',0,.62),('low',.5,.3),('snare',1,.16),('low',1.5,.3),('snare',2,.17),('low',2.5,.3)]}
# the rhythm of a tune: start, length
R4={'calm':[[(0,2),(2,2)],[(0,1.5),(1.5,.5),(2,2)],[(0,3),(3,1)],[(0,2),(2,1),(3,1)]],'free':[[(0,1),(1,1),(2,2)],[(0,1.5),(1.5,.5),(2,1),(3,1)],[(0,1),(1,.5),(1.5,.5),(2,2)],[(0,2),(2,1),(3,1)]],
 'quick':[[(0,.5),(.5,.5),(1,1),(2,.5),(2.5,.5),(3,1)],[(0,1),(1,.5),(1.5,.5),(2,1),(3,1)],[(0,.75),(.75,.75),(1.5,.5),(2,1),(3,1)],[(0,1.5),(1.5,.5),(2,.5),(2.5,.5),(3,1)]]}
R3={'calm':[[(0,3)],[(0,2),(2,1)],[(0,2),(2,1)],[(0,1),(1,2)]],'free':[[(0,2),(2,1)],[(0,1.5),(1.5,.5),(2,1)],[(0,1),(1,1),(2,1)],[(0,2),(2,1)]],'quick':[[(0,1),(1,.5),(1.5,.5),(2,1)],[(0,.5),(.5,.5),(1,1),(2,1)],[(0,1),(1,1),(2,1)],[(0,1.5),(1.5,.5),(2,1)]]}
# how a tune rises and falls over its eight bars, one way for each area
ARCH=[[2.,4.5,6.,4.,5.,7.5,5.,2.],[4,5.5,4,2,4,6,7,4],[0,4,7,4,2,7,4,0],[2,6,3,6,4,8,5,2],[7,6,5,4,7,5,3,2],[0,2,4,7,4,6,8,7],[4,8,6,4,8,9,5,4]]
def tune(chords,seed,beats,feel,low,arch):
    """a melody for eight bars: a thought, the same thought on other chords, the thought turned around, and a rest.
    On strong beats it stands on the chord, in between it walks step by step."""
    r=np.random.RandomState(seed);R=(R4 if beats==4 else R3)[feel];a,b,c=r.permutation(len(R))[:3];plan=[a,b,a,-1,a,b,c,-1];arch=ARCH[arch];o=[];prev=None;wob=r.uniform(-1.1,1.1,8);wob[4:6]=wob[0:2]
    strong=[]
    for i,ch in enumerate(chords):
        rh=R[plan[i]] if plan[i]>=0 else [(0,beats-1)]
        for t,d in rh:
            if t%(2 if beats==4 else 3)==0 or d>=2:strong.append((i,t,d,True))
            else:strong.append((i,t,d,False))
    for i,t,d,s in strong:
        ch=chords[i];goal=arch[i]+wob[i]+1.2*np.sin(t*1.7+i)
        if s:
            T=[ch+7*k+q for k in(-1,0,1) for q in(0,2,4)];z=min(T,key=lambda q:abs(q-goal)+(.45*abs(q-prev) if prev is not None else 0)+(0 if low<=q<=low+10 else 9))
        else:z=prev+(1 if goal>prev else -1) if prev is not None else ch
        if i==7:z=min([ch,ch+7,ch-7],key=lambda q:abs(q-prev))
        z=int(np.clip(z,low,low+10));o.append((i*beats+t,d,z));prev=z
    return o
def song(name,key,mode,bpm,A,B,seed,lead,lead2,arp,bed,drums,beats=4,feel='free',air='',arps=None,bass='bass',form='AABA',room=.16,echo=.0,sway=0.,gap=0,strum=False,arch=0):
    """key: the note the tune comes home to, near middle C. arp: instrument, notes in a bar. bed: what holds the chords"""
    r=np.random.RandomState(seed+900);S=MODE[mode];b=60/bpm;L=[]
    def deg(d,lo,hi):   # a step of the scale, moved by octaves until it lies between two notes
        m=key+S[d%7]+12*(d//7)
        while m>hi:m-=12
        while m<lo:m+=12
        return m
    def sing(d):   # the tune keeps its shape: the whole of it moves, not single notes
        return key+S[d%7]+12*(d//7)
    MA,MB=tune(A,seed*7+1,beats,feel,0,arch),tune(B,seed*7+2,beats,feel,1,(arch+2)%7);hi=max(sing(z) for _,_,z in MA+MB);down=12*max(0,int(np.ceil((hi-TOP)/12)));pos=0
    for part,sec in enumerate(form):
        ch,ml=(A,MA) if sec=='A' else (B,MB);n=len(ch);full=part>=2 or len(form)>4
        for i,c in enumerate(ch):
            t0=(pos+i*beats)*b;bar=beats*b
            for z in(c,c+2,c+4):L.append((t0,bar*.97,bed,deg(z,48,64),.15 if full else .11,r.uniform(-.3,.3)))
            lo=deg(c,36,47);L.append((t0,bar*(.5 if beats==4 else .66)*.95,bass,lo,.44,0))
            if beats==4 and bass=='bass':L.append((t0+2*b,1.9*b,bass,deg(c+4,36,47) if i%2 else lo,.30,0))
            pat=arps or ([0,4,7,9,7,4,2,4] if arp[1]>=8 else [0,2,4,7,4,2] if arp[1]==6 else [0,4,2,4])
            for k in range(arp[1]):
                if gap and (k*5+i)%gap==0:continue
                at=t0+k*beats/arp[1]*b+(sway*b if k%2 else 0)
                if strum and k%4==0:
                    for j,z in enumerate((c,c+2,c+4)):L.append((at+j*.018,beats/arp[1]*b*2,arp[0],deg(z,53,66),.10,-.3))
                else:L.append((at,beats/arp[1]*b*1.6,arp[0],deg(c+pat[k%len(pat)],50,69),.17*(1.2 if k%4==0 else .85)*r.uniform(.88,1.06),-.32))
            for k,at,v in DRUMS[drums]:
                if at<beats:L.append((t0+at*b,0,'#'+k,0,v*(1 if part or n<8 else .6),.12 if at%1 else -.05))
        ins=lead if part%2==0 or not lead2 else lead2
        for t,d,z in ml:
            L.append(((pos+t)*b,d*b*.95,ins,sing(z)-down,.38,.14))
            if part==len(form)-1 or sec=='B':   # a second voice, a third below on the long notes
                if d>=1.5:m=sing(z-2)-down;L.append(((pos+t)*b,d*b*.92,lead2 or lead,m if m>=50 else m+12,.15,-.22))
        pos+=n*beats
    tot=int(pos*b*SR);N=tot+SR*6;y=np.zeros((2,N));e=np.zeros(N)
    for t,d,i,m,v,p in L:
        x=drum(i[1:],r) if i[0]=='#' else note(i,m,d);k=int(t*SR);q=min(len(x),N-k);y[0,k:k+q]+=x[:q]*v*(1-max(0,p));y[1,k:k+q]+=x[:q]*v*(1+min(0,p))
        if echo and i in(lead,lead2,arp[0]):e[k:k+q]+=x[:q]*v
    if os.environ.get('ROLES'):
        Q={}
        for t,d,i,m,v,p in L:
            x=drum(i[1:],r) if i[0]=='#' else note(i,m,d);g='drums' if i[0]=='#' else 'tune' if i in(lead,lead2) and v==.38 else 'second' if v==.15 and i in(lead,lead2) else 'chords' if i==bed else 'bass' if i==bass else 'arp';Q[g]=Q.get(g,0)+(x**2).sum()*v*v
        print(name,{k_:round(10*np.log10(q_/tot),1) for k_,q_ in Q.items()},'leaps',max(abs(a_[2]-b_[2]) for a_,b_ in zip(MA,MA[1:])),[z_[2] for z_ in MA])
    if echo:   # the tune comes back from far away, now on one side, now on the other
        D=int(b*1.5*SR)
        for j in(1,2,3):s=np.roll(e,D*j);s[:D*j]=0;s=soft(s,14+8*j);y[j%2]+=s*echo*.62**j;y[1-j%2]+=s*echo*.25*.62**j
    y+=air_(air,N,r)
    n=int(SR*2.6);t=np.arange(n)/SR
    for c in(0,1):   # the room
        ir=np.random.RandomState(c).randn(n)*np.exp(-t*(4.6 if room<.2 else 2.3));ir=soft(ir,16);ir/=np.sqrt((ir**2).sum());M=N+n;y[c]+=np.fft.irfft(np.fft.rfft(y[c],M)*np.fft.rfft(ir,M),M)[:N]*room*1.7
    y[:,:SR*6]+=y[:,tot:tot+SR*6];y=y[:,:tot]   # the end runs into the start
    f=np.fft.rfftfreq(tot,1/SR);cut=1/np.sqrt(1+(f/4300)**4)*(1+.9*np.exp(-((f-2600)/900)**2))*(f/(f+22))   # nothing sharp at the top, no rumble at the bottom
    y=np.fft.irfft(np.fft.rfft(y,axis=1)*cut,tot,axis=1)
    y*=.15/np.sqrt((y**2).mean());y=np.tanh(y*1.05)*.93
    f=OUT+name+'.wav';w=wave.open(f,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1).T*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-c:a','libvorbis','-q:a','3',OUT+name+'.ogg'],check=True);os.remove(f)
    F=np.abs(np.fft.rfft(y.mean(0)))**2;q=np.fft.rfftfreq(tot,1/SR);print('%-8s %4d s   highest note %d   above 2 kHz %.2f%%   above 4 kHz %.3f%%'%(name,tot/SR,hi-down,100*F[q>2000].sum()/F.sum(),100*F[q>4000].sum()/F.sum()),flush=True)
def air_(k,N,r):
    """what the place itself sounds like, very quiet"""
    o=np.zeros((2,N));t=np.arange(N)/SR
    if k in('wind','cold'):
        for c in(0,1):
            x=np.fft.rfft(r.randn(N));f=np.fft.rfftfreq(N,1/SR);x=np.fft.irfft(x*np.exp(-((f-(330 if k=='wind' else 480))/170)**2),N);x/=x.std();o[c]=x*.020*(1+.8*np.sin(2*np.pi*t/9.7+c)+.5*np.sin(2*np.pi*t/4.1))
    if k=='drips':
        for _ in range(int(N/SR/2.6)):
            at=r.randint(N-SR);n=int(SR*.12);q=np.arange(n)/SR;x=np.sin(2*np.pi*(r.uniform(500,760)*q+34*q*q*r.uniform(4,9)))*np.exp(-q*40)*.05
            for j in range(4):
                a=at+int(j*.21*SR)
                if a+n<N:o[(j+at)%2,a:a+n]+=x*.55**j
    if k in('hum','deep'):o+=(.035*np.sin(2*np.pi*(55 if k=='hum' else 41)*t)*(1+.5*np.sin(2*np.pi*t/7.3)))[None]
    if k=='leaves':
        for c in(0,1):x=soft(r.randn(N),9);o[c]=x/x.std()*.007*np.clip(np.sin(2*np.pi*t/11.+c*.7)+.2,0,1.2)
    return o
# ---------------------------------------------------------------- the two quiet tunes. All the others are in music2.py
J=dict(
inside=lambda:song('inside',60,'major',76,[0,3,0,4,5,3,4,0],[3,0,1,4,3,0,4,4],81,lead='guitar',lead2='whistle',arp=('harp',4),bed='pad',drums='',feel='calm',room=.14),
quiet=lambda:song('quiet',60,'major',60,[0,4,5,2,3,0,4,0],[5,2,3,0,5,2,4,4],121,lead='guitar',lead2='cello',arp=('harp',4),bed='pad',drums='',feel='calm',room=.24))
if __name__=='__main__':
    for n in(sys.argv[1:] or J):J[n]()
