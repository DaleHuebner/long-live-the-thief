# the achievement sound: soft, short, nothing like the quest jingle. Writes samples for Dale
import numpy as np,wave,sys
src=open('/home/user/bake/sounds.py').read().split("add('whoosh'")[0];exec(src)
def soft(d,f,k=5.):return tone(d,f,(1,.18,.05),k,.012)   # round and woody, no metal ring
def sparkle():return put([(0,.8*soft(1.1,784,5)),(.10,.9*soft(1.2,1175,5)),(.10,.12*bell(1.2,2350,6)),(.17,.08*bell(1.,3136,7)),(.24,.06*bell(.9,3520,7))],1.5)
def harp():return put([(i*.055,(.55+.09*i)*(tone(1.1,f,(1,.45,.2,.08),6,.003))) for i,f in enumerate((587,740,880,1109,1175))],1.5)
def norm(x,g):x=x-x.mean();return x/np.abs(x).max()*g
def write(p,x):
    w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
if __name__=='__main__':
    w=wave.open('/home/user/game/art/snd/quest.wav');q=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32767.;assert w.getframerate()==SR
    for n,x in(('1-soft-sparkle',norm(sparkle(),.34)),('2-little-harp',norm(harp(),.34))):
        write('/tmp/%s.wav'%n,put([(.2,q),(3.1,x),(5.6,x)],7.4));r=lambda v:20*np.log10(np.sqrt((v[:int(SR*.6)]**2).mean()));print(n,'quest %.1f dB, achievement %.1f dB'%(r(q),r(x)))
