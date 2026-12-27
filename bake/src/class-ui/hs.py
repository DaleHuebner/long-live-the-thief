from PIL import Image
for c,ks in {'melee':('sword','dagger','knucks'),'ranged':('slingshot','bow','blowgun'),'magic':('wand','tome','gloves')}.items():
    S=Image.new('RGB',(1900,1000),(150,140,130))
    for r,k in enumerate(ks):
        for t in range(6):
            im=Image.open(f'/tmp/ui/out/hero-{c}-{t+1}-{k}.png');z=2;b=im.resize((im.width*z,im.height*z),0);S.paste(b,(t*315+157-b.width//2,(r+1)*332-b.height),b)
    S.save(f'/tmp/ui/out/heroes-{c}.png')
S=Image.new('RGB',(1000,130),(150,140,130));x=10
for n in [f'mat-3-{t}' for t in range(1,7)]+['key-l','key-r']:
    im=Image.open(f'/tmp/ui/out/{n}.png');b=im.resize((im.width*3,im.height*3),0);S.paste(b,(x,5),b);x+=b.width+12
S.save('/tmp/ui/out/chk.png')
