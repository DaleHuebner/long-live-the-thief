import sys
from PIL import Image
g=sys.argv[2:];I=[Image.open(f'/tmp/boss/out/{k}.png') for k in g];z=int(sys.argv[1][1:] or 3);H=max(i.height for i in I);S=Image.new('RGBA',(sum(i.width+6 for i in I),H),(122,126,136,255));x=0
for i in I:S.alpha_composite(i,(x,H-i.height));x+=i.width+6
S.resize((S.width*z,S.height*z),0).convert('RGB').save(f'/tmp/boss/out/_v{sys.argv[1][0]}.png')
