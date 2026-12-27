import sys;from bake import *
from sheets import fb,fr,INK
from PIL import Image,ImageDraw
NM=['Messy','Short','Combed over','Buzz cut','Mohawk','Curly','Viking','Ponytail','Bob','Long','Braids','Bun','Bald'];z=2;cw=250;S=Image.new('RGB',(170+13*cw+20,170+3*350),(134,138,150));d=ImageDraw.Draw(S);d.text((50,36),'Every hair style on every class',font=fb(50),fill=INK);SK=list(SKIN);HC=list(HAIR)
BB=['full','goatee','tache','stubble','full','none','viking','none','none','none','none','none','long']
for r,(c,cl) in enumerate((('melee',['red','blue','purple']),('ranged',['green','wine','teal']),('magic',['purple','blue','orange']))):
    R=pickle.load(open(f'bake-{c}.pkl','rb'));y=150+r*350;d.text((40,y+150),c.capitalize(),font=fb(34),fill=INK)
    for i,h in enumerate(HS):
        b=BB[i] if r!=2 or i in(6,12) else 'none';im=color(R[(c,h,b,0,0)],colors(c,SK[(i*2+r)%6],HC[(i*3+r*2+1)%8],list(EYES)[(i+r)%6],cl[i%3]));im=im.crop((30 if c=='melee' else 50,40,205 if c=='melee' else 200,200)).resize(((175 if c=='melee' else 150)*z,160*z),0)
        x=170+i*cw+(cw-im.width)//2;S.paste(im,(x,y),im)
        if r==0:d.text((170+i*cw+cw/2+10,130),NM[i],font=fr(26),fill=INK,anchor='mm')
S.save(sys.argv[1]);print(S.size)
