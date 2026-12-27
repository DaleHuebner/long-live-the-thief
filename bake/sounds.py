# all sounds of the game, made from scratch
import numpy as np,wave,sys
SR=32000;R=np.random.RandomState(5)
def T(d):return np.arange(int(SR*d))/SR
def noise(d):return R.rand(int(SR*d))*2-1
def lp(x,f):
    f=np.broadcast_to(np.asarray(f,float),x.shape);a=1-np.exp(-2*np.pi*f/SR);y=np.zeros_like(x);s=0.
    for i in range(len(x)):s+=a[i]*(x[i]-s);y[i]=s
    return y
def hp(x,f):return x-lp(x,f)
def bp(x,lo,hi):return hp(lp(lp(x,hi),hi),lo)
def env(d,a=.005,k=6.):t=T(d);return np.minimum(1,t/a)*np.exp(-t*k/d*1.)
def sweep(d,f0,f1,p=1.):t=T(d)/d;f=f0*(f1/f0)**(t**p);return np.cumsum(f)/SR*2*np.pi
def tone(d,f,h=(1,),k=5.,a=.004,vib=0):
    t=T(d);p=2*np.pi*f*t+(vib*np.sin(2*np.pi*5.2*t) if vib else 0);return sum(v*np.sin(p*(i+1)) for i,v in enumerate(h))*env(d,a,k)
def bell(d,f,k=5.):return sum(v*tone(d,f*r,(1,),k*q) for r,v,q in((1,1,1),(2.01,.5,1.4),(3.02,.28,2.),(4.1,.16,2.7),(5.43,.1,3.4)))
def put(L,d):
    o=np.zeros(int(SR*d))
    for at,x in L:i=int(at*SR);n=min(len(x),len(o)-i);o[i:i+n]+=x[:n]
    return o
S={}
def add(n,x,g=.8):
    x=x-x.mean();m=np.abs(x).max()+1e-9;x=np.tanh(x/m*1.15)*g;f=int(SR*.012);x[-f:]*=np.linspace(1,0,f);S[n]=x
def whoosh(d,lo,hi,c=.45,w=.22):t=T(d)/d;e=np.exp(-((t-c)/w)**2);return bp(noise(d),lo,lo+(hi-lo)*e)*e
add('whoosh',whoosh(.26,300,2600),.5);add('swing',whoosh(.2,500,4200,.4,.18)+.25*whoosh(.2,1500,6000,.42,.1),.6);add('draw',bp(noise(.22),700,1800)*env(.22,.05,3)*(.5+.5*np.sign(np.sin(2*np.pi*70*T(.22)))),.3)
add('shot',np.sin(sweep(.18,900,180))*env(.18,.001,9)+.6*whoosh(.18,900,4500,.2,.15),.6);add('cast',sum(np.sin(sweep(.34,f,f*1.7))*env(.34,.02,5)*v for f,v in((420,1),(632,.6),(845,.4)))+.2*hp(noise(.34),4000)*env(.34,.02,7),.5)
add('special',put([(0,whoosh(.4,300,3000)),(.05,.8*bell(.5,523,6)),(.12,.7*bell(.5,784,6)),(.19,.6*bell(.5,1046,6))],.75),.7)
add('hit',np.sin(sweep(.16,260,70))*env(.16,.001,7)+.7*bp(noise(.16),500,3500)*env(.16,.001,14),.8);add('hurt',np.sin(sweep(.22,200,60))*env(.22,.001,6)+.5*bp(noise(.22),200,1500)*env(.22,.001,11),.8);add('hurtbig',np.sin(sweep(.5,170,34))*env(.5,.001,5)+.7*bp(noise(.5),100,1400)*env(.5,.001,8),.95)
add('block',.7*bell(.4,1480,9)+.5*bell(.4,2210,10)+np.sin(sweep(.4,240,90))*env(.4,.001,14)+.5*hp(noise(.4),3000)*env(.4,.001,24),.8);add('clang',bell(.6,980,7)+.7*bell(.6,1477,8)+.4*hp(noise(.6),3500)*env(.6,.001,24),.8)
add('dodge',whoosh(.24,900,5200,.35,.18)+.3*np.sin(sweep(.24,700,1500))*env(.24,.03,6),.5);add('roll',bp(noise(.34),120,900)*(np.exp(-((T(.34)-.08)/.05)**2)+.8*np.exp(-((T(.34)-.22)/.05)**2)),.6);add('puff',bp(noise(.4),300,2400)*env(.4,.02,6),.55)
add('blink',np.sin(sweep(.26,500,2400))*env(.26,.01,6)+.5*np.sin(sweep(.26,750,3300))*env(.26,.01,7),.4);add('drink',put([(i*.13,np.sin(sweep(.1,300+60*i,520+80*i))*env(.1,.01,4)) for i in range(4)],.6),.6)
add('heal',put([(i*.07,.7*bell(.7,f,5)) for i,f in enumerate((523,659,784,1046))],1.),.55);add('down',put([(0,np.sin(sweep(.35,420,110))*env(.35,.004,5)),(.05,.5*bp(noise(.5),1500,5000)*env(.5,.05,5)),(.18,.3*bell(.5,1318,5)),(.26,.25*bell(.5,1760,5))],.8),.6)
add('ko',put([(0,np.sin(sweep(.9,300,50))*env(.9,.005,3)),(0,.5*tone(1.2,110,(1,.5,.3),3)),(.25,.4*tone(1.,104,(1,.5,.3),3))],1.4),.8)
add('level',put([(i*.09,bell(1.,f,4)) for i,f in enumerate((392,523,659,784,1046))],1.6),.7);add('quest',put([(i*.13,bell(1.2,f,4)+.4*tone(1.2,f/2,(1,.4,.2),4)) for i,f in enumerate((392,494,587,784,988))]+[(.8,.8*bell(1.4,784,4)),(.8,.6*bell(1.4,1175,4))],2.3),.75)
add('find',put([(0,bell(.5,880,6)),(.08,bell(.6,1318,6))],.7),.5);add('key',put([(0,bell(.9,330,4)),(.16,bell(.9,494,4)),(.34,bell(1.2,740,4)),(.34,.6*bell(1.2,370,4))],1.6),.75)
add('boom',np.sin(sweep(.7,130,28))*env(.7,.002,5)+.9*lp(noise(.7),700)*env(.7,.001,8),.95);add('beam',(np.sign(np.sin(sweep(.4,900,240)))*.3+np.sin(sweep(.4,1400,200))+.5*hp(noise(.4),2500))*env(.4,.002,6),.6);add('thud',np.sin(sweep(.3,150,40))*env(.3,.001,7)+.6*lp(noise(.3),900)*env(.3,.001,14),.9)
add('break',put([(i*.035,bp(noise(.2),400+300*R.rand(),2500+3000*R.rand())*env(.2,.001,9)*R.uniform(.5,1)) for i in range(8)]+[(0,np.sin(sweep(.5,190,45))*env(.5,.001,6))],.7),.9);add('element',put([(0,np.sin(sweep(.4,300,1400))*env(.4,.02,5)),(.05,.6*bell(.6,1046,6)),(.05,.5*hp(noise(.5),3000)*env(.5,.02,7))],.7),.6)
add('web',bp(noise(.3),900,3500)*env(.3,.03,6)+.4*np.sin(sweep(.3,1200,500))*env(.3,.01,6),.5);add('cut',put([(0,hp(noise(.08),3000)*env(.08,.001,6)),(.05,whoosh(.18,1200,5000))],.26),.6);add('pull',np.sin(sweep(.8,60,140))*env(.8,.2,2)+.4*lp(noise(.8),400)*env(.8,.2,2),.7);add('shield',put([(0,bell(.7,660,5)),(.06,bell(.7,990,5)),(0,.4*np.sin(sweep(.6,200,600))*env(.6,.05,4))],.9),.6)
def growl(d,f0,f1):t=T(d);p=sweep(d,f0,f1);r=.55+.45*np.sin(2*np.pi*27*t+2*np.sin(2*np.pi*3*t));x=sum(np.sin(p*k+k)/k**.7 for k in range(1,14))*r+.8*bp(noise(d),200,1600);return lp(x,1500)*np.minimum(1,t/.08)*np.minimum(1,(d-t)/.3)
add('roar',growl(1.1,96,62),.9);add('tick',tone(.05,1500,(1,.3),5),.35);add('no',put([(0,tone(.12,220,(1,.6,.4),3)),(.1,tone(.16,175,(1,.6,.4),3))],.3),.5);add('open',put([(0,bp(noise(.16),600,2600)*env(.16,.02,5)),(.06,.4*tone(.14,520,(1,.3),4))],.24),.4);add('shut',put([(0,bp(noise(.13),400,1700)*env(.13,.01,6)),(.03,.4*tone(.12,390,(1,.3),5))],.2),.4)
add('equip',put([(0,bp(noise(.1),500,2500)*env(.1,.004,6)),(.07,.5*bell(.3,1175,8)),(.07,np.sin(sweep(.14,240,120))*env(.14,.002,6))],.42),.55);add('craft',put([(i*.24,.8*bell(.4,1240+40*i,9)+hp(noise(.4),2500)*env(.4,.001,26)*.6+np.sin(sweep(.4,220,80))*env(.4,.001,12)) for i in range(3)]+[(.8,.7*bell(.9,784,5)),(.88,.7*bell(.9,1046,5))],1.7),.7)
add('temper',put([(0,hp(noise(.7),2200)*env(.7,.05,5)*.8),(.1,bell(.5,1318,7)),(.35,bell(.9,988,5)),(.43,bell(.9,1318,5))],1.2),.65);add('enchant',put([(i*.06,.6*bell(.8,f,5)) for i,f in enumerate((659,784,988,1175,1318,1568))],1.2),.5)
add('chop',np.sin(sweep(.16,330,110))*env(.16,.001,8)+.8*bp(noise(.16),600,3000)*env(.16,.001,13),.75);add('chip',bell(.22,1760,12)*.6+.8*bp(noise(.22),1500,6500)*env(.22,.001,16)+np.sin(sweep(.22,280,120))*env(.22,.001,16),.65)
def vo(d,f):t=T(d);x=np.sign(np.sin(2*np.pi*f*t+.3*np.sin(2*np.pi*22*t)))*.5+np.sin(2*np.pi*f*t);return bp(x,350,1700)*np.sin(np.pi*t/d)**.7
add('voice',vo(.055,300),.4);add('notice',put([(0,tone(.12,740,(1,.4),3)),(.09,tone(.2,1108,(1,.4),4))],.32),.5)
# the warnings: a small one, and a deep clear one for big moves
add('windup',np.sin(sweep(.2,340,620))*env(.2,.03,3)*.7+.2*bp(noise(.2),500,1600)*env(.2,.05,3),.35);add('bigwarn',put([(0,tone(.55,146.8,(1,.8,.6,.45,.3,.2),2.2,.02)),(0,tone(.55,220,(1,.7,.5,.3),2.2,.02)),(.14,.8*tone(.5,293.7,(1,.7,.4),3,.01)),(0,.4*lp(noise(.5),500)*env(.5,.02,4))],.75),.85)
add('gong',put([(0,bell(3.,98,2.)+.5*bell(3.,147,2.2))],3.),.8);add('starfall',np.sin(sweep(1.6,2400,180))*env(1.6,.3,2.5)*.6+.3*bp(noise(1.6),1500,5000)*env(1.6,.4,3),.5);add('step',bp(noise(.07),200,1400)*env(.07,.004,6),.2);add('snore',growl(.8,70,95)*.5,.35);add('train',lp(noise(.3),300)*env(.3,.02,5),.4)
# ---- 2.2: the falling bomb of the dev weapon, its shots, and weapons on shields (made after all others, so that those stay the same)
def siren(d=6.4):   # an air raid siren: a motor winds two rows of ports up to a sour minor third, holds it, and dies away after the blast at 3 seconds
    N=np.random.RandomState(9);t=T(d);up=1-np.exp(-t/.72);dn=np.exp(-np.maximum(0,t-3.05)/1.5);v=np.maximum(.09,up*dn)   # v: how fast the motor turns
    def horn(f,wob,m):   # chopped air: nearly a saw, duller when it turns slowly
        g=f*v*(1+.006*np.sin(2*np.pi*wob*t));p=np.cumsum(g)/SR*2*np.pi;x=np.zeros(len(t))
        for k in range(1,m):x+=np.sin(p*k+.4*k*k)/k**.95*np.clip((3600*(.25+.75*v)-g*k)/900,0,1)
        return x
    x=horn(466,3.1,15)+.92*horn(388,3.1,17);x+=.5*horn(466*.947,2.3,13)+.45*horn(388*.947,2.3,13)   # and a second one across town, a little flat: the two rub against each other
    x=np.tanh(x*.55)*(.16+.84*v**1.3);x+=.12*v*bp(N.rand(len(t))*2-1,300,1800)
    n=int(SR*2.2);ir=(N.rand(n)*2-1)*np.exp(-np.arange(n)/SR*2.6);ir=lp(ir,1500);ir[:int(SR*.02)]=0;L=1<<int(np.ceil(np.log2(len(t)+n)))   # it comes back from every wall
    wet=np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(ir,L),L)[:len(t)];x=x/np.abs(x).max()+.75*wet/np.abs(wet).max()
    low=np.tanh(1.6*(np.sin(2*np.pi*43.7*t)+np.sin(2*np.pi*46.2*t)+.5*np.sin(2*np.pi*87.4*t)))*np.minimum(1,t/1.2)*dn
    hit=put([(i,np.sin(sweep(.95,96,34,.5))*env(.95,.004,5)+.35*lp(N.rand(int(SR*.95))*2-1,260)*env(.95,.003,9)) for i in(0,1,2)],d)   # one heavy beat for each number
    return (x*.8+.2*low+.6*hit)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/1.2)
def whistle(d=1.05):
    t=T(d);f=1500*(520/1500)**((t/d)**1.25);p=np.cumsum(f)/SR*2*np.pi+.5*np.sin(2*np.pi*11*t);return (np.sin(p)+.22*np.sin(2*p)+.35*bp(noise(d),500,1500)*(.4+t/d))*(.25+.75*(t/d)**1.4)*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.05)
def nuke(d=4.2):
    t=T(d);sub=np.sin(sweep(d,82,25,.6))*np.exp(-t*.75);grit=np.tanh(3*np.sin(sweep(d,120,34,.5)))*np.exp(-t*.95)*.42
    roll=lp(lp(noise(d),160+520*np.exp(-t*1.6)),900)*2.6*(np.exp(-t*.62)*(1-.35*np.exp(-((t-.3)/.14)**2))+.55*np.exp(-((t-.75)/.38)**2));return (.8*sub+1.35*grit+1.5*roll+1.8*bp(noise(d),250,1500)*np.exp(-t*1.2)+1.6*lp(noise(d),2600)*np.exp(-t*20))*np.minimum(1,t/.003)*np.minimum(1,(d-t)/.8)
def gun(d=.17):return 1.*np.sin(sweep(d,250,72,.6))*env(d,.0015,5.5)+1.7*bp(noise(d),500,2600)*env(d,.001,13)+.25*np.sin(sweep(d,620,210))*env(d,.001,12)
def clash(d,f,sh,wood,pit):   # blade on a round shield: a dull knock, a short warm ring, a little scrape
    ring=sum(v*tone(d,f*r,(1,),k) for r,v,k in((1,1,7),(1.48,.62,9),(2.27,.42,12),(3.11,.2,16),(.5,.45,7)))
    return ring*sh+wood*(np.sin(sweep(d,pit,pit*.38))*env(d,.0015,13)+.9*bp(noise(d),250,1500)*env(d,.001,20))+.5*bp(noise(d),1100,3600)*env(d,.002,13)+.3*sh*(tone(d,f*4.23,(1,),19)+.7*tone(d,f*5.6,(1,),26))
add('siren',siren(),.82);add('whistle',whistle(),.5);add('nuke',nuke(),1.);add('gun',gun(),.6)
add('clash1',clash(.5,610,.75,1.,230),.72);add('clash2',clash(.55,498,.8,.9,190),.72);add('clash3',clash(.42,742,.6,1.15,260),.7);add('clash4',clash(.6,556,.9,.8,170)+put([(.09,.4*clash(.45,690,.7,.5,220))],.6),.72)
add('thud2',put([(0,np.sin(sweep(.42,128,42))*env(.42,.004,6)+.8*lp(lp(noise(.42),420),700)*env(.42,.003,10)+.5*np.tanh(2*np.sin(sweep(.42,260,95)))*env(.42,.002,12)+.5*bp(noise(.42),300,1200)*env(.42,.002,18)),(.07,.35*lp(noise(.25),600)*env(.25,.01,7))],.45),.9)
if len(sys.argv)>1:S={k:v for k,v in S.items() if k in sys.argv[1:]}   # sounds.py NAME... writes only these
for n,x in S.items():
    w=wave.open('/home/user/game/art/snd/%s.wav'%n,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
print(len(S),'sounds',round(sum(len(x) for x in S.values())/SR,1),'s')
