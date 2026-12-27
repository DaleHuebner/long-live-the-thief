import sys
from PIL import Image
q=[Image.open(f'out/{n}.png').convert('RGBA') for n in sys.argv[1:]];s=4;q=[i.resize((i.width*s,i.height*s),0) for i in q];W=Image.new('RGBA',(sum(i.width+20 for i in q),max(i.height for i in q)),(163,169,214,255));x=0
for i in q:W.alpha_composite(i,(x,W.height-i.height));x+=i.width+20
W.save('/tmp/m.png');print(W.size)
