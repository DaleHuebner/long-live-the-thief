import sys
from PIL import Image
F=sys.argv[3:];z=int(sys.argv[2]);ims=[Image.open(f).convert('RGBA') for f in F];W=sum(i.width for i in ims)*z+12*(len(F)+1);H=max(i.height for i in ims)*z+24
S=Image.new('RGB',(W,H),(140,136,154));x=12
for i in ims:
    i=i.resize((i.width*z,i.height*z),0);S.paste(i,(x,H-12-i.height),i);x+=i.width+12
S.save(sys.argv[1]);print(S.size)
