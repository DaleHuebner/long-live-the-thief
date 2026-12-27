import sys
from PIL import Image
f,x,y,w,h=sys.argv[1],*map(int,sys.argv[2:6]);z=float(sys.argv[6]) if len(sys.argv)>6 else 2
im=Image.open(f).convert('RGB').crop((x,y,x+w,y+h));im.resize((int(w*z),int(h*z)),0).save(sys.argv[7] if len(sys.argv)>7 else '/tmp/c.png')
