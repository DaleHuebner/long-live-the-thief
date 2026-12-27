# capetex.py: the capes from Dale's board picture (/mnt/project-files/design/capes/2-capes-new-from-board.webp) as cloth for the game:
# art/cape/cape-N.png (four times as fine, clear around the edge), art/ui/cape/cape-N-small.png and its sharp copy, and data/capes.json with the size of one point
import sys,json,os;sys.path.insert(0,'/home/user/bake');from PIL import Image;import numpy as np
from scipy import ndimage as nd
import smooth
G='/home/user/game/';im=Image.open('/mnt/project-files/design/capes/2-capes-new-from-board.webp').convert('RGB');A=np.asarray(im)
def grid(lo,n):   # where the points of the picture begin: the picture is three times as large as it was drawn
    return lo+1
BOX=dict(c1=(36,350),c2=(1310,350),c3=(36,1135),c4=(1310,1105),c5=(27,1920),c6=(1310,1915));SZ=dict(c1=(100,125),c2=(100,125),c3=(102,133),c4=(98,158),c5=(108,152),c6=(98,157))
def best(x,y,w,h):   # the phase of the drawn points: neighbors inside a point are the same
    r=[]
    for dx in range(3):
        for dy in range(3):q=A[y+dy:y+dy+h*3,x+dx:x+dx+w*3].astype(int).reshape(h,3,w,3,3);r.append((np.abs(q-q.mean((1,3),keepdims=True)).sum(),dx,dy))
    return min(r)[1:]
os.makedirs(G+'art/cape',exist_ok=True);meta={};F=[]
for i,(n,(x,y)) in enumerate(BOX.items()):
    w,h=SZ[n];dx,dy=best(x,y,w,h);q=np.median(A[y+dy:y+dy+h*3,x+dx:x+dx+w*3].reshape(h,3,w,3,3),(1,3));bg=np.median(q[:4].reshape(-1,3),0);d=np.abs(q-bg).max(-1);near=d<13
    lab,k=nd.label(near);e=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0};clear=np.isin(lab,list(e))
    if n!='c2':
        sz=nd.sum(near,lab,range(1,k+1))
        for j in range(k):
            if sz[j]>3:clear|=lab==j+1
    c=np.dstack([q,np.where(clear,0,255)]).astype(np.uint8)
    if n in('c5','c6','c4'):   # what falls off the hem is drawn by the game itself, moving
        L,k=nd.label(~clear,np.ones((3,3)));s=nd.sum(~clear,L,range(1,k+1));c[(L!=1+int(np.argmax(s)))]=0
    ys,xs=np.where(c[...,3]>0);c=c[ys.min():ys.max()+1,xs.min():xs.max()+1];p=f'/tmp/w/cape{i+1}.png';Image.fromarray(c).save(p);F.append(p);print(n,(dx,dy),c.shape,bg)
for i,(p,b) in enumerate(zip(F,smooth.go(F))):
    b.save(f'/tmp/w/cape{i+1}-4.png')
S=Image.new('RGB',(6*430,640),(140,150,160))
for i in range(6):b=Image.open(f'/tmp/w/cape{i+1}-4.png');S.paste(b,(i*430,0),b)
S.save('/tmp/w/capes4.png')
# the cloth for the game
Y0=[5,7,3,9,9,4]   # the row of the neck
for i in range(6):
    b=np.array(Image.open(f'/tmp/w/cape{i+1}-4.png'));h,w=b.shape[:2]
    a=b[80:240,:,3]>128;xs=[np.where(r)[0] for r in a];cx=float(np.mean([(r[0]+r[-1])/2 for r in xs]))
    if i==5:   # below the golden zigzag the game draws falling stars and light itself
        gold=(b[...,0]>200)&(b[...,1]>150)&(b[...,2]<200)&(b[...,3]>128)
        for x in range(w):
            r=np.where(gold[415:470,x])[0]
            if len(r):
                e=415+r[0]
                while e<h and gold[e,x]:e+=1
                b[e+4:,x,3]=0
            else:b[440:,x,3]=0
    if i==3:b[492:,:,3]=0
    b[b[...,3]<8]=0
    # clear points take the color of their neighbors, so that no gray line shows at the edge
    k=b[...,3]>200;idx=nd.distance_transform_edt(~k,return_distances=False,return_indices=True);b[...,:3]=b[idx[0],idx[1],:3]
    Image.fromarray(b).save(G+f'art/cape/cape-{i+1}.png');meta[i+1]=[round(cx,1),Y0[i]*4,w,h]
    # pictures for the bag
    p=Image.open(f'/tmp/w/cape{i+1}.png');z=66/p.height;q=Image.open(f'/tmp/w/cape{i+1}-4.png');s=(round(p.width*z),66);q.resize((s[0]*4,s[1]*4),1).save(G+f'art/ui4/cape/cape-{i+1}-small.png');q.resize(s,1).save(G+f'art/ui/cape/cape-{i+1}-small.png')
json.dump(meta,open(G+'data/capes.json','w'));print(meta)
