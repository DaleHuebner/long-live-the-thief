# sheet.py out.png columns width step dir... : one overview picture of test pictures
from PIL import Image;import glob,sys
o,c,w,st=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);P=[]
for d in sys.argv[5:]:P+=sorted(glob.glob(d+'/*.png'))[::st]
h=int(w*9/16);s=Image.new('RGB',(c*w,-(-len(P)//c)*h))
for i,p in enumerate(P):s.paste(Image.open(p).convert('RGB').resize((w,h)),(i%c*w,i//c*h))
s.save(o);print(len(P),s.size)
