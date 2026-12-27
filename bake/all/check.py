import glob,sys,os
import numpy as np
from PIL import Image
def comps(M,diag):
    H,W=M.shape;L=np.zeros((H,W),int);n=0;out=[]
    for y,x in zip(*np.where(M)):
        if L[y,x]:continue
        n+=1;st=[(y,x)];L[y,x]=n;px=[]
        while st:
            a,b=st.pop();px.append((a,b))
            for dy,dx in((0,1),(1,0),(0,-1),(-1,0))+(((1,1),(1,-1),(-1,1),(-1,-1)) if diag else ()):
                c,d=a+dy,b+dx
                if 0<=c<H and 0<=d<W and M[c,d] and not L[c,d]:L[c,d]=n;st.append((c,d))
        out.append((len(px),tuple(np.mean(px,0).astype(int)[::-1])))
    return sorted(out,reverse=True)
if __name__=='__main__':
  for f in sorted(glob.glob(sys.argv[1]+'/*.png')):
      n=os.path.basename(f)[:-4]
      if n.startswith('_') or n.endswith('-fx'):continue
      a=np.array(Image.open(f).convert('RGBA'))[...,3]>0;c=comps(a,True);h=[x for x in comps(~a,False) if x[0]<6];semi=np.unique(np.array(Image.open(f).convert('RGBA'))[...,3])
      print(f'{n:18}',Image.open(f).size,'parts',len(c),[x for x in c[1:]],'| pinholes',h,'| alpha',semi.tolist())
