"""gunsound.py OUT: a rifle shot built the way a real one is heard: crack, muzzle blast, chest thump, the bolt, then the echo of the woods. Four takes, so that a burst never repeats the same shot."""
import sys,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000
def T(d):return np.arange(int(SR*d))/SR
def f_(x,lo=None,hi=None,o=2):
    if lo and hi:s=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo:s=butter(o,lo,'high',fs=SR,output='sos')
    else:s=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x)
def put(o,x,at,v=1.):i=int(at*SR);n=min(len(x),len(o)-i);o[i:i+n]+=x[:n]*v
def room(R,d,size):   # echo: a few hard returns from trunks and walls, then a dark wash that loses its highs as it goes
    n=int(SR*d);t=np.arange(n)/SR;h=np.zeros(n)
    for _ in range(26):
        at=R.uniform(.012,.30)*size**.5;k=int(at*SR)
        if k<n-400:h[k:k+200]+=f_(R.randn(200),300,3800)*R.uniform(.3,1.)*np.exp(-at*7)
    w=np.zeros(n)
    for lo,hi,dec in((90,350,3.6),(350,1200,5.),(1200,3500,8.5),(3500,8000,15.)):w+=f_(R.randn(n),lo,hi)*np.exp(-t*dec/size)
    w*=np.minimum(1,t/.02);return h*.9+w*.10
def shot(seed,echo=.35,size=1.,d=1.3):
    R=np.random.RandomState(seed);o=np.zeros(int(SR*d));j=lambda a:R.uniform(1-a,1+a)
    # the crack: a very short, very bright edge
    t=T(.012);put(o,f_(R.randn(len(t)),2200,None)*np.exp(-t*650),0,1.5*j(.1));o[0:14]+=np.linspace(1.8,-1.4,14)
    # the blast: wide noise through a hard clip, with the hollow bark of the barrel
    t=T(.22);b=R.randn(len(t));b=f_(b,180,5200)*np.exp(-t*34)+.55*f_(b,420*j(.06),1100*j(.06))*np.exp(-t*24)*1.6
    b=np.tanh(b*3.4);b*=np.exp(-t*20);put(o,b,.0006,1.05)
    # the thump
    t=T(.20);f=48+118*np.exp(-t*34);put(o,np.tanh(2.*np.sin(2*np.pi*np.cumsum(f*j(.04))/SR))*np.exp(-t*21),.001,.95)
    dry=o.copy()
    # the bolt: back, then forward; steel, not a bell
    for at,v,fs in((.034,.17,(1850,3120,4700)),(.072,.22,(1420,2660,3980,5900))):
        t=T(.05);c=f_(R.randn(len(t)),1500,7500)*np.exp(-t*170)
        for q in fs:c+=.35*np.sin(2*np.pi*q*j(.03)*t+R.uniform(0,6))*np.exp(-t*R.uniform(90,150))
        put(o,c,at*j(.05),v)
    e=fftconvolve(dry,room(R,d,size))[:len(o)];e/=np.abs(e).max()+1e-9
    o=o/np.abs(o).max()+echo*e;o=f_(o,38,None);o=np.tanh(o*1.9)/np.tanh(1.9)
    k=int(SR*.15);o[-k:]*=np.linspace(1,0,k)**2;return o/np.abs(o).max()*.92
def save(p,x):
    w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
def demo(echo,size):
    S=[shot(11+i,echo,size) for i in range(4)];o=np.zeros(int(SR*8.6));R=np.random.RandomState(2);last=-1;t=.25
    for n,gap,rest in((1,0,1.5),(1,0,1.5),(4,.1,1.6),(14,.1,0)):
        for i in range(n):
            k=R.choice([q for q in range(4) if q!=last]);last=k;put(o,S[k],t+R.uniform(-.003,.003),.62*R.uniform(.93,1.));t+=gap
        t+=rest
    o=np.tanh(o*1.25)/np.tanh(1.25);return o/np.abs(o).max()*.92
if __name__=='__main__':
    out=sys.argv[1]
    for n,e,s in(('1-close-and-punchy',.14,.6),('2-echo-in-the-woods',.42,1.5)):save(f'{out}/{n}.wav',demo(e,s))
