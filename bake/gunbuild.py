import sys;sys.path.insert(0,'/home/user/bake')
import numpy as np
from scipy.signal import fftconvolve
import gunsound as g, featsound as f
for i in range(4):g.save('/home/user/game/art/snd/gun_%d.wav'%i,g.shot(11+i,.26,1.,.85)*.95)
R=np.random.RandomState(11);d=2.9;o=np.zeros(int(g.SR*d));s=g.shot(11,.0,1.,.4);g.put(o,s,0)
e=fftconvolve(o,g.room(R,d,2.1))[:len(o)];e/=np.abs(e).max();e=e[int(g.SR*.15):];n=len(e);e/=np.abs(e[:3000]).max();e*=np.minimum(1,np.arange(n)/(g.SR*.03));e[-9000:]*=np.linspace(1,0,9000)**2
g.save('/home/user/game/art/snd/gun_tail.wav',e*.40)
f.write('/home/user/game/art/snd/feat.wav',f.norm(f.sparkle(),.34))
