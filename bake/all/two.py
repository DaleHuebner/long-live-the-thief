import sys
from PIL import Image
cls,z,out=sys.argv[1],int(sys.argv[2]),sys.argv[3];ts=sys.argv[4]
ims=[Image.open(f'/tmp/arm/out/{cls}-{t}-worn.png') for t in ts];w=max(i.width for i in ims)*z+16;h=max(i.height for i in ims)*z+16;S=Image.new('RGB',(3*w,-(-len(ims)//3)*h),(132,134,142))
for i,im in enumerate(ims):b=im.resize((im.width*z,im.height*z),0);S.paste(b,(i%3*w+(w-b.width)//2,(i//3+1)*h-8-b.height),b)
S.save(out);print(S.size)
