import sys,glob,os
import numpy as np
from PIL import Image
from check import comps
src,dst=sys.argv[1:3];os.makedirs(dst,exist_ok=True)
for f in sorted(glob.glob(src+'/*.png')):
    n=os.path.basename(f)
    if n.startswith('_'):continue
    a=np.array(Image.open(f).convert('RGBA'));M=a[...,3]==0;H,W=M.shape;k=0;L=np.zeros((H,W),bool)
    for y,x in zip(*np.where(M)):
        if L[y,x]:continue
        st=[(y,x)];L[y,x]=True;px=[]
        while st:
            p,q=st.pop();px.append((p,q))
            for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
                c,d=p+dy,q+dx
                if 0<=c<H and 0<=d<W and M[c,d] and not L[c,d]:L[c,d]=True;st.append((c,d))
        if len(px)<7 and all(a[min(max(c+dy,0),H-1),min(max(d+dx,0),W-1),3] in(0,255) for c,d in px for dy,dx in((0,1),(1,0),(0,-1),(-1,0))):
            nb=[a[c+dy,d+dx,:3] for c,d in px for dy,dx in((0,1),(1,0),(0,-1),(-1,0)) if 0<=c+dy<H and 0<=d+dx<W and a[c+dy,d+dx,3]==255 and not M[c+dy,d+dx]]
            col=min(nb,key=lambda v:int(v.sum()))
            for c,d in px:a[c,d]=(*col,255);k+=1
    Image.fromarray(a).save(f'{dst}/{n}')
    if k:print(n,'filled',k,end='; ')
