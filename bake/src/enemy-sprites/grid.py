import sys
from PIL import Image
# grid.py z names...: big look at single pictures
z=int(sys.argv[1]);I=[Image.open(f'out/{n}.png') for n in sys.argv[2:]];I=[i.resize((i.width*z,i.height*z),0) for i in I];H=max(i.height for i in I);S=Image.new('RGBA',(sum(i.width+16 for i in I),H),(126,130,140,255));x=0
for i in I:S.alpha_composite(i,(x,H-i.height));x+=i.width+16
S.convert('RGB').save('g.png');print(S.size)
