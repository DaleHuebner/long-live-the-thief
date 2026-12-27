# pack every picture the page needs into one file per class plus a shared one
import json,base64,io,glob,os
from PIL import Image
AS='/mnt/project-files/design/armor-sets/game-size/';EN='/mnt/project-files/design/enemy-sprites/game-size/';OUT='/home/user/class-ui/'
def uri(im,n=255):
    if im.mode!='RGBA':im=im.convert('RGBA')
    q=im.quantize(min(n,255),method=Image.Quantize.FASTOCTREE,dither=0) if len(im.getcolors(1<<20) or range(999))>255 else im.convert('P',palette=Image.Palette.ADAPTIVE,colors=256) if False else im
    b=io.BytesIO();im.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def ent(p,flip=False):
    im=Image.open(p).convert('RGBA');im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if flip else im;return [im.width,im.height,uri(im)]
c={}
for i in range(1,7):
    b=io.BytesIO();Image.open(f'out/scene-{i}.png').save(b,'PNG',optimize=True);c[f'scene-{i}']=[640,300,'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()]
for i,n in enumerate(['briar-boar','ridge-bear','silkweaver','shadow-stalker','sunscale-drake','comet-archer']):c[f'enemy-{i+1}']=ent(EN+n+'.png',True)
for k in range(4):
    for t in range(1,7):c[f'mat-{k}-{t}']=ent(f'out/mat-{k}-{t}.png')
for n in('key-l','key-r','ring1','ring2','neck'):c[n]=ent(f'out/{n}.png')
json.dump(c,open(OUT+'shared.json','w'),separators=(',',':'))
KIND={'melee':('sword','dagger','knucks'),'ranged':('slingshot','bow','blowgun'),'magic':('wand','tome','gloves')};BIG={'melee':'scythe','ranged':'crossbow','magic':'staff'}
bars=json.load(open('out/bars.json'))
for cl in KIND:
    d={};ax=json.load(open(f'out/hero-{cl}.json'))
    for t in range(1,7):
        for s in('full','lag','empty'):d[f'bar-{t}-{s}']=ent(f'out/bar-{cl}-{t}-{s}.png')
        d[f'bar-{t}']=bars[f'bar-{cl}-{t}']
        for k in KIND[cl]:
            h=ent(f'out/hero-{cl}-{t}-{k}.png')
            d[f'hero-{t}-{k}']=h+[ax[f'{cl}-{t}-{k}']]
            if k!='gloves':d[f'{k}-{t}']=ent(f'out/{k}-{t}.png')
        for p in('helm','chest','gloves','boots','shield'):d[f'{p}-{t}']=ent(f'{AS}{cl}-{t}-{p}.png')
        d[f'legs-{t}']=ent(f'out/{cl}-{t}-legs.png')
    for t,p in((5,f'out/held5-{cl}.png'),(6,f'{AS}{cl}-holding-big-weapon.png')):h=ent(p);d[f'hero-{t}-{BIG[cl]}']=h+[int(h[0]*{'melee':.44,'ranged':.40,'magic':.60}[cl])]
    d[BIG[cl]]=ent(f'out/big-{BIG[cl]}.png');d['cape']=ent(f'out/cape-{cl}.png')
    for s in('closed','open'):d['bag-'+s]=ent(f'out/bag-{cl}-{s}.png')
    d['badge']=ent(f'out/badge-{cl}.png');d['frame']=ent(f'out/frame-{cl}.png');d['slot']=ent(f'out/slot-{cl}.png')
    if cl=='ranged':d['tall']=ent('out/slot-tall.png')
    json.dump(d,open(f'{OUT}{cl}.json','w'),separators=(',',':'))
for f in glob.glob(OUT+'*'):print(f,os.path.getsize(f)//1024,'KB')
