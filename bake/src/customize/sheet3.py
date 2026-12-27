import sys;from bake import *
from PIL import Image
c,hat,out=sys.argv[1],int(sys.argv[2]),sys.argv[3];R=pickle.load(open(f'bake-{c}.pkl','rb'));hs=HU if c=='ranged' and hat else HS;HC=list(HAIR);SK=list(SKIN);x,y=74,(28 if hat and c=='magic' else 40);S=Image.new('RGB',(13*190,7*190),(150,140,160))
for j,b in enumerate(BS):
    for i,h in enumerate(hs):
        im=color(R[(c,h,b,0,hat)],colors(c,SK[(i+j)%6],HC[(i+2*j)%8],list(EYES)[(i+j)%6],list(CLOTH)[(i*3+j)%8])).crop((x,y,x+95,y+95)).resize((190,190),0);S.paste(im,(i*190,j*190),im)
S.crop((0,0,len(hs)*190,1330)).save(out)
