# the music of the game, composed and played by this program. music.py [names]
import numpy as np,sys,subprocess,wave,os
SR=32000;OUT='/home/user/game/art/music/'
MODE={'major':[0,2,4,5,7,9,11],'dorian':[0,2,3,5,7,9,10],'minor':[0,2,3,5,7,8,10],'mixo':[0,2,4,5,7,9,10],'lydian':[0,2,4,6,7,9,11],'phryg':[0,1,3,5,7,8,10],'harm':[0,2,3,5,7,8,11]}
hz=lambda m:440*2**((m-69)/12)
C={}
def note(ins,m,d):
    k=(ins,m,round(d,3))
    if k in C:return C[k]
    f=hz(m);rel={'harp':.9,'lute':.5,'flute':.12,'pad':.7,'bass':.2,'bell':1.6,'oboe':.12,'choir':.8,'horn':.25,'celesta':1.2,'strings':.3}[ins];n=int(SR*(d+rel));t=np.arange(n)/SR;x=np.zeros(n);H=int(min(16,SR*.45/f))
    if ins in('harp','lute'):
        b=1. if ins=='harp' else 1.7
        for h in range(1,min(H,12)+1):x+=np.sin(2*np.pi*f*h*np.sqrt(1+.0003*h*h)*t+h)*(1/h**(1.5 if ins=='harp' else 1.05))*np.exp(-t*(1.6+.9*h)*b)
        x*=np.minimum(1,t/.003)
    elif ins in('bell','celesta'):
        for r,v,q in((1,1,1.6),(2.0 if ins=='celesta' else 2.76,.4,2.8),(4. if ins=='celesta' else 5.4,.18,5)):x+=v*np.sin(2*np.pi*f*r*t)*np.exp(-t*q)
        x*=np.minimum(1,t/.002)
    elif ins in('flute','oboe','horn'):
        vib=.0045*np.sin(2*np.pi*5.1*t)*np.clip((t-.18)/.25,0,1);p=2*np.pi*np.cumsum(f*(1+vib))/SR;W={'flute':(1,.28,.08,.03),'oboe':(.6,1,.75,.5,.32,.2,.1),'horn':(1,.6,.36,.2,.1,.05)}[ins]
        for h,v in enumerate(W,1):
            if f*h<SR*.45:x+=v*np.sin(p*h)
        a={'flute':.05,'oboe':.04,'horn':.08}[ins];x*=np.minimum(1,t/a)*np.clip((d+rel-t)/rel,0,1)*(.85+.15*np.exp(-t*3))
        if ins=='flute':x+=.02*np.random.RandomState(m).randn(n)*np.exp(-t*14)
        x*={'flute':.8,'oboe':.42,'horn':.6}[ins]
    elif ins in('pad','strings','choir'):
        for dt in(-.0035,0,.0035):
            p=2*np.pi*f*(1+dt)*t
            for h in range(1,min(H,9)+1):
                v=1/h**1.6
                if ins=='choir':v*=np.exp(-((f*h-620)/420)**2)+.25
                x+=v*np.sin(p*h+dt*900*h)
        a={'pad':.5,'strings':.07,'choir':.6}[ins];x*=np.minimum(1,t/a)*np.clip((d+rel-t)/rel,0,1)*.3
    elif ins=='bass':
        for h,v in enumerate((1,.45,.2,.08),1):x+=v*np.sin(2*np.pi*f*h*t)
        x*=np.minimum(1,t/.012)*np.exp(-t*1.1)*np.clip((d+rel-t)/rel,0,1)
    C[k]=x;return x
def drum(k,r):
    if k=='low':t=np.arange(int(SR*.5))/SR;return np.sin(2*np.pi*(52*t+34*(1-np.exp(-t*26))/26*3))*np.exp(-t*8)
    if k=='tap':t=np.arange(int(SR*.12))/SR;return (np.sin(2*np.pi*210*t)+.6*r.randn(len(t)))*np.exp(-t*42)
    if k=='shake':t=np.arange(int(SR*.1))/SR;x=r.randn(len(t));return np.diff(x,prepend=0)*np.exp(-t*50)*np.minimum(1,t/.01)
    if k=='snare':t=np.arange(int(SR*.2))/SR;x=r.randn(len(t));return (.7*np.sin(2*np.pi*185*t)+x)*np.exp(-t*22)
RH=[[(0,1),(1,1),(2,2)],[(0,1.5),(1.5,.5),(2,1),(3,1)],[(0,2),(2,1),(3,1)],[(0,1),(1,.5),(1.5,.5),(2,2)],[(0,.5),(.5,.5),(1,1),(2,1),(3,1)],[(0,3),(3,1)]]
RB=[[(0,.5),(.5,.5),(1,.5),(1.5,1),(2.5,.5),(3,1)],[(0,1),(1,.5),(1.5,.5),(2,.5),(2.5,.5),(3,1)],[(0,.75),(.75,.75),(1.5,.5),(2,1),(3,.5),(3.5,.5)]]
def song(name,key,mode,bpm,A,B,lead,lead2,arp,seed,drums='',pad='pad',bright=1.,bars=4,density=1.,octv=0,fast=False,swing=0.,form='AABA'):
    r=np.random.RandomState(seed);S=MODE[mode];deg=lambda d,o=0:key+S[d%7]+12*(d//7)+12*o;b=60/bpm;L=[]   # L: time, dur, ins, midi, vol, pan
    def melody(ch,seedm):
        q=np.random.RandomState(seedm);RR=RB if fast else RH;m1=RR[q.randint(len(RR))];m2=RR[q.randint(len(RR))];cur=4;out=[]
        steps=q.choice([-2,-1,1,2,1,-1],16)
        for i,c in enumerate(ch):
            rh=(m1,m2,m1,RR[2] if not fast else RR[1])[i%4]
            for k,(t,d) in enumerate(rh):
                if density<1 and q.rand()>density and k>0:continue
                T=[c,c+2,c+4,c+7,c-3,c+9]
                if t%2==0:cur=min(T,key=lambda z:abs(z-(cur+(steps[(i%2)*4+k]))) + (0 if 1<z<11 else 3))
                else:cur=int(np.clip(cur+steps[(i%2)*4+k],0,11))
                out.append((i*4+t,d,cur))
        out[-1]=(out[-1][0],out[-1][1],ch[-1] if ch[-1]>1 else ch[-1]+7);return out
    MA=melody(A,seed*7+1);MB=melody(B,seed*7+2);pos=0
    for part,(sec) in enumerate(form):
        ch,ml=(A,MA) if sec=='A' else (B,MB);n=len(ch);inst=lead if part%2==0 else (lead2 or lead)
        for i,c in enumerate(ch):
            t0=(pos+i*4)*b;tri=[c,c+2,c+4]
            for z in tri:L.append((t0,4*b*.98,pad,deg(z,0) if deg(z,0)<key+14 else deg(z,-1),.16,.0))
            L.append((t0,2*b*.95,'bass',deg(c,-2)+(12 if deg(c,-2)<33 else 0),.5,0));L.append((t0+2*b,1.9*b,'bass',deg(c+(4 if i%2 else 0),-2)+(12 if deg(c+(4 if i%2 else 0),-2)<33 else 0),.38,0))
            pat=[0,2,4,7,4,2] if arp[1]==6 else [0,4,7,9,7,4,2,4] if arp[1]==8 else [0,2,4,2]
            for k in range(arp[1]):L.append((t0+k*4/arp[1]*b,4/arp[1]*b,arp[0],deg(c+pat[k%len(pat)],0),.20*(1.15 if k%4==0 else .9)*r.uniform(.9,1.05),-.35))
            if drums:
                for k,at,v in{'soft':[('low',0,.35),('tap',2,.08),('shake',1,.05),('shake',3,.05)],'walk':[('low',0,.45),('tap',1,.10),('low',2,.3),('tap',3,.10),('shake',.5,.05),('shake',1.5,.05),('shake',2.5,.05),('shake',3.5,.05)],'war':[('low',0,.75),('low',.75,.45),('snare',1,.2),('low',1.5,.5),('low',2,.7),('snare',3,.22),('snare',3.5,.13),('low',2.75,.4)]+[('shake',z/2,.07) for z in range(8)],'heart':[('low',0,.5),('low',.4,.3)]}[drums]:L.append((t0+at*b,0,'#'+k,0,v,.1))
        if not(form[part]=='A' and part==0 and len(form)>3 and name.startswith('wild')) or True:
            for(t,d,z)in ml:L.append(((pos+t)*b,d*b*.93,inst,deg(z,1+octv),.42,.18))
            if part>=2:
                for(t,d,z)in ml:
                    if t%2==0:L.append(((pos+t)*b,d*b*.9,'harp' if arp[0]!='harp' else 'celesta',deg(z-2,1+octv),.12,-.2))
        pos+=n*4
    tot=int(pos*b*SR);y=np.zeros((2,tot+SR*4))
    for(t,d,i,m,v,p)in L:
        x=drum(i[1:],r) if i[0]=='#' else note(i,m,d);k=int(t*SR);e=min(len(x),y.shape[1]-k);y[0,k:k+e]+=x[:e]*v*(1-max(0,p));y[1,k:k+e]+=x[:e]*v*(1+min(0,p))
    n=int(SR*1.9);t=np.arange(n)/SR;w=.13 if name not in('cave','wild3','inside') else .22
    for c in(0,1):
        ir=np.random.RandomState(c).randn(n)*np.exp(-t*3.2);ir=np.convolve(ir,np.ones(6)/6,'same');ir/=np.sqrt((ir**2).sum());N=y.shape[1]+n;F=np.fft.irfft(np.fft.rfft(y[c],N)*np.fft.rfft(ir,N),N)[:y.shape[1]];y[c]+=F*w*1.7
    y[:,:SR*4]+=y[:,tot:tot+SR*4];y=y[:,:tot]   # the end runs into the start
    y=np.tanh(y/np.abs(y).max()*1.25)*.8;f=OUT+name+'.wav';w=wave.open(f,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y.T*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-c:a','libvorbis','-q:a','3',OUT+name+'.ogg'],check=True);os.remove(f);print(name,round(tot/SR,1),'s')
A1=[0,3,4,0,5,3,1,4];B1=[3,4,0,5,3,1,4,4];Am=[0,5,2,6,0,3,4,0];Bm=[5,6,0,0,3,0,4,4];Ad=[0,3,0,6,0,3,4,0];Bd=[2,6,3,0,2,6,4,4]
J=dict(
title=lambda:song('title',62,'major',76,[0,4,5,3,0,4,3,3],[5,3,0,4,5,3,1,4],'flute','oboe',('harp',8),11,'soft'),
town1=lambda:song('town1',65,'major',92,A1,B1,'flute','oboe',('lute',8),21),
wild1=lambda:song('wild1',65,'mixo',84,[0,6,3,0,0,6,3,4],[3,0,6,0,3,0,4,4],'oboe','flute',('harp',8),22,'soft'),
town2=lambda:song('town2',62,'dorian',80,Ad,Bd,'horn','oboe',('harp',6),31),
wild2=lambda:song('wild2',62,'dorian',74,Ad,Bd,'oboe','horn',('harp',8),32,'heart',density=.8),
town3=lambda:song('town3',64,'lydian',84,[0,1,0,4,0,1,5,4],[5,1,0,4,5,1,4,4],'celesta','flute',('lute',8),41),
wild3=lambda:song('wild3',60,'minor',70,Am,Bm,'celesta','flute',('harp',6),42,density=.7),
town4=lambda:song('town4',57,'minor',72,Am,Bm,'oboe','flute',('celesta',4),51),
wild4=lambda:song('wild4',57,'harm',68,[0,3,0,4,0,5,4,0],[5,3,0,4,5,3,4,4],'choir','oboe',('harp',6),52,'heart',density=.7),
town5=lambda:song('town5',67,'major',96,[0,5,3,4,0,5,1,4],[3,4,2,5,3,4,0,4],'horn','flute',('harp',8),61,'soft'),
wild5=lambda:song('wild5',67,'mixo',90,[0,6,3,0,5,6,0,4],[3,6,0,0,3,6,4,4],'horn','oboe',('harp',8),62,'walk'),
town6=lambda:song('town6',61,'minor',70,Am,Bm,'flute','celesta',('harp',8),71),
wild6=lambda:song('wild6',61,'lydian',64,[0,1,5,1,0,1,4,4],[5,1,0,1,5,4,1,4],'choir','celesta',('celesta',8),72,density=.7),
inside=lambda:song('inside',65,'major',72,[0,3,0,4,5,3,4,0],[3,0,1,4,3,0,4,4],'harp','flute',('lute',4),81,density=.8),
cave=lambda:song('cave',57,'phryg',66,[0,1,0,6,0,1,3,0],[5,1,0,0,5,3,1,1],'choir','oboe',('harp',4),82,'heart',density=.6),
boss=lambda:song('boss',57,'harm',148,[0,0,5,4,0,0,3,4],[5,6,0,0,5,3,4,4],'strings','horn',('strings',8),91,'war',fast=True,form='AABABB'),
feast=lambda:song('feast',67,'major',126,[0,3,4,0,0,3,4,0],[3,0,3,4,3,0,4,0],'flute','oboe',('lute',8),101,'walk',fast=True),
last=lambda:song('last',62,'minor',138,[0,5,6,0,0,5,3,4],[5,6,2,0,5,6,4,4],'horn','strings',('strings',8),111,'war',fast=True,form='AABABB'),
quiet=lambda:song('quiet',60,'major',60,[0,4,5,2,3,0,1,4],[5,2,3,0,5,2,3,4],'celesta','flute',('harp',6),121,density=.7))
for n in(sys.argv[1:] or J):J[n]()
