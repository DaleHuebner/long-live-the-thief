from PIL import Image
S=Image.new('RGB',(1920,1010),(122,124,132));y=[340,660,1000]
for t in range(6):
    for r,n in enumerate((f'cape-alone-{t+1}',f'cape-melee-{t+1}-sword-back',f'cape-melee-{t+1}-sword')):
        im=Image.open(f'out/{n}.png');b=im if r==0 and im.height>300 else im.resize((im.width*2,im.height*2),0) if im.height<170 else im;S.paste(b,(t*320+160-b.width//2,y[r]-b.height),b)
S.save('out/capes.png')

S=Image.new('RGB',(1920,2010),(122,124,132))
import json
for r,(cl,k) in enumerate((('melee','sword'),('ranged','slingshot'),('magic','wand'))):
    for t in range(6):
        for v,n in enumerate((f'cape-{cl}-{t+1}-{k}-back',f'cape-{cl}-{t+1}-{k}')):
            try:im=Image.open(f'out/{n}.png')
            except Exception:continue
            b=im.resize((im.width*2,im.height*2),0);S.paste(b,(t*320+160-b.width//2,(2*r+v+1)*333-b.height+6),b)
S.save('out/capes-all.png')
