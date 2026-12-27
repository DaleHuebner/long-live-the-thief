# smooth.py: sharper copies of the interface pictures for the smooth look (art/ui/x.png -> art/ui4/x.png, four times as large)
import numpy as np,struct,subprocess,os,sys,glob
from PIL import Image
U='/home/user/game/art/ui/';V='/home/user/game/art/ui4/'
def big(L):   # rounds the edges twice as finely as needed, then shrinks a little for soft edges
    d=struct.pack('<i',len(L))
    for a in L:d+=struct.pack('<ii',a.shape[1],a.shape[0])+a.tobytes()
    f='/tmp/w/xbr%d.raw'%os.getpid();open(f,'wb').write(d);subprocess.run(['node',os.path.dirname(os.path.abspath(__file__))+'/xbr/run.js',f],check=True);b=np.fromfile(f+'.out',np.uint8);os.remove(f);os.remove(f+'.out');o=[];p=0
    for a in L:h,w=a.shape[0]*4,a.shape[1]*4;o.append(b[p:p+h*w*4].reshape(h,w,4));p+=h*w*4
    return o
def pad(a,k=2):   # clear points keep the color of their neighbors, so that no dark seams appear
    q=np.pad(a,((k,k),(k,k),(0,0)));return q
def go(F):
    A=[pad(np.array(Image.open(f).convert('RGBA'))) for f in F];B=big(A);R=[]
    for b in B:
        im=Image.fromarray(b[8:-8,8:-8].copy())
        R.append(im)
    return R
if __name__=='__main__':
    F=sorted(glob.glob(U+'*/*.png'));F=[f for f in F if '/bg/' not in f];N=[int(a) for a in sys.argv[1:] if a.isdigit()]+[0,1];k,n=N[:2] if len(N)>2 else(0,1)
    if 'maps' in sys.argv:F=sorted(glob.glob('/home/user/game/data/maps/*_mini.png'));U='/home/user/game/data/';k=0;n=1
    if 'rocks' in sys.argv:   # stones and stumps in place, only their edges
        F=[f for f in sorted(glob.glob('/home/user/game/art/flora/*.png')) if os.path.basename(f)[:4] in('rock','stum','empt')]
        for f,im in zip(F,go(F)):im.convert('RGBa').resize((im.width//4,im.height//4),Image.BOX).convert('RGBA').save(f)
        print(len(F));sys.exit()
    for f,im in zip(F[k::n],go(F[k::n])):
        o=V+f[len(U):];os.makedirs(os.path.dirname(o),exist_ok=True);im.save(o);open(o+'.import','w').write('[remap]\n\nimporter="keep"\n')
    print(len(F[k::n]))
