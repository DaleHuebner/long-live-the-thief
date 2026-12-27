# the sky on the two last capes: a whole spiral as large as the cloth, which the shader turns, and a mask that says where the cloth shows it
import numpy as np
from PIL import Image
from scipy import ndimage as ND
import json
O='/home/user/game/art/cape/';R=19.;S=16;N=int(R*2*S)
org=json.load(open('/home/user/game/data/capes.json'));hexc=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)],float)
def noise(g,n,sg):
    a=ND.gaussian_filter(g.rand(n,n),sg,mode='wrap');return (a-a.mean())/a.std()
def spiral(k):
    g=np.random.RandomState(40+k);q=(np.arange(N*2)+.5)/(S*2)-R;x,y=np.meshgrid(q,q);r=np.hypot(x,y)+1e-6;a=np.arctan2(y,x);n1=noise(g,N*2,22);n2=noise(g,N*2,9)
    C=np.zeros((N*2,N*2,3))
    if k==4:
        # two arms wind out of the ring; each has a light side and a dark side
        ph=(a-1.55*np.log(r/3.6)*1.25)/np.pi+.05*n1*np.clip((r-4)/6,0,1);u=ph-np.floor(ph)   # 0..1 across one arm and the gap after it
        C[:]=hexc('120c1e');w=.56
        for lo,hi,c in((0,w,'37196c'),(.05,w-.05,'4b2494'),(.10,w-.17,'5f2fae'),(.13,w-.33,'7a44cc')):C[(u>lo+.006*n2)&(u<hi+.006*n2)]=hexc(c)
        C[(u>.80+.015*n2)&(u<.88+.015*n2)&(r>7)]=hexc('201338')
        glow=5.0+.55*np.sin(a*2+.6)+.12*n2;C[r<glow]=hexc('8f52ea');C[r<glow-.5]=hexc('b88aff');C[r<3.95]=hexc('ffffff');C[r<3.3]=hexc('0c0716')
        st=[('b88aff',.20,64),('e6d4ff',.15,40)];r0=5.8
    else:
        ph=(a-1.9*np.log(r/2.)*1.08)/np.pi+.045*n1*np.clip((r-2)/6,0,1);u=np.abs(ph-np.floor(ph)-.5)*2   # 1 in the middle of an arm
        C[:]=hexc('1c2260');C[(n1>.9)&(r>6)]=hexc('252a78');v=u+.03*n2-.012*np.clip(r-6,0,20)
        for lo,c in((.36,'4a3a9c'),(.50,'7a52bd'),(.66,'d873b4'),(.80,'f7d2bd')):C[v>lo+(.0 if c!='f7d2bd' else np.clip((r-8)*.035,0,.4))]=hexc(c)
        C[r<3.3+.4*np.sin(a*2)+.15*n2]=hexc('f7d2bd');C[np.hypot(x,y*1.25)<1.55]=hexc('ffffff');st=[('ffffff',.17,110),('ffe9a0',.22,34),('ff9fd0',.2,26)];r0=3.8
    for c,sz,m in st:
        for i in range(m):
            rr=r0+(R-1-r0)*g.rand()**.62;aa=g.rand()*6.283;X,Y=rr*np.cos(aa),rr*np.sin(aa);C[np.hypot(x-X,y-Y)<sz*(.7+.7*g.rand())]=hexc(c)
    if k==6:   # stars with four points
        for i in range(17):
            rr=5+(R-6.5)*((i+.5)/17)**.7;aa=i*2.4+.4;X,Y=rr*np.cos(aa),rr*np.sin(aa);z=.95+.35*(i%3);C[np.sqrt(abs(x-X))+np.sqrt(abs(y-Y))<z**.5]=hexc('ffe9a0');C[np.hypot(x-X,y-Y)<.2*z]=hexc('ffffff')
    im=Image.fromarray(C.clip(0,255).astype(np.uint8)).resize((N,N),Image.LANCZOS);im.save(O+f'spin-{k}.png');return im
def mask(k):
    a=np.array(Image.open(O+f'cape-{k}.png').convert('RGBA')).astype(float);al=a[...,3]>128;h,w=al.shape;yy=np.arange(h)[:,None]*np.ones((1,w));ox,oy,_,_=org[str(k)];py=(yy-oy)/S
    al=ND.binary_closing(np.pad(al,12),iterations=5)[12:-12,12:-12];d=ND.distance_transform_edt(np.pad(al,1))[1:-1,1:-1]
    if k==6:
        gold=(a[...,0]>215)&(a[...,1]>170)&(a[...,2]<190);trim=ND.binary_dilation(ND.binary_opening(gold&((d<24)|(py<3.4)),iterations=2),iterations=5);m=(d>9)&~trim&(py>2.2)&(py<26.)
    else:m=(d>6)&(py>1.4)
    lab,n=ND.label(m);c=np.bincount(lab.ravel());c[0]=0;m=ND.binary_fill_holes(lab==c.argmax());m=ND.gaussian_filter(m.astype(float),1.2)
    Image.fromarray((m*255).astype(np.uint8)).save(O+f'mask-{k}.png');return m
if __name__=='__main__':
    Sh=Image.new('RGB',(2100,620),(120,120,120))
    for i,k in enumerate((4,6)):
        im=spiral(k);m=mask(k);cp=Image.open(O+f'cape-{k}.png').convert('RGBA');Sh.paste(im,(i*1050,0));Sh.paste(cp,(i*1050+640,0),cp)
        ov=np.array(cp).astype(float);ov[...,:3]=ov[...,:3]*(1-m[...,None])+np.array([0,255,0])*m[...,None];ov=Image.fromarray(ov.astype(np.uint8)).resize((186,284));Sh.paste(ov,(i*1050+830,330),ov)
    Sh.save('/tmp/w/s.png')
