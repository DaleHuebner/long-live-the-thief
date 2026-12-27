import sys,importlib
from PIL import Image
# view.py e1 [z] [names]: sprites large on top, attack scenes below
mo=sys.argv[1];z=int(sys.argv[2]) if len(sys.argv)>2 else 4;N=sys.argv[3:] or list(importlib.import_module(mo).B_);bg=(126,130,140,255)
def row(sfx,z):
    I=[Image.open(f'out/{n}{sfx}.png') for n in N];I=[i.resize((i.width*z,i.height*z),0) for i in I];H=max(i.height for i in I);S=Image.new('RGBA',(sum(i.width+16 for i in I),H+10),bg);x=0
    for i in I:S.alpha_composite(i,(x,H-i.height));x+=i.width+16
    return S
a=row('',z);b=row('-fx',max(z//2,1));S=Image.new('RGBA',(max(a.width,b.width),a.height+b.height),bg);S.paste(a,(0,0));S.paste(b,(0,a.height));S.convert('RGB').save('v.png');print(S.size)
