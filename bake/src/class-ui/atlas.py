# one picture sheet per class and one shared sheet, plus where each sprite sits in it
import json,os,glob
from PIL import Image
AS='/mnt/project-files/design/armor-sets/game-size/';EN='/mnt/project-files/design/enemy-sprites/game-size/';R='/home/user/ui-canvas/up/';os.makedirs(R,exist_ok=True)
op=lambda p,f=False:(lambda i:i.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if f else i)(Image.open(p).convert('RGBA'))
KIND={'melee':('sword','dagger','knucks'),'ranged':('slingshot','bow','blowgun'),'magic':('wand','tome','gloves')};BIG={'melee':'scythe','ranged':'crossbow','magic':'staff'}
def pack(d,fn,W=1400):
    x=y=h=0;pos={}
    for n,im in sorted(d.items(),key=lambda k:-k[1].height):
        if x+im.width+2>W:x,y,h=0,y+h+2,0
        pos[n]=[x,y,im.width,im.height];x+=im.width+2;h=max(h,im.height)
    S=Image.new('RGBA',(W,y+h))
    for n,im in d.items():S.paste(im,pos[n][:2])
    S.save(R+fn+'.png',optimize=True);return pos,[W,y+h]
sp={};size={}
s={f'mat-{k}-{t}':op(f'out/mat-{k}-{t}.png') for k in range(4) for t in range(1,7)}|{n:op(f'out/{n}.png') for n in('key-l','key-r','ring1','ring2','neck')}|{f'cape-{t}':op(f'out/capeicon-{t}.png') for t in range(1,7)}|{f'enemy-{i+1}':op(EN+n+'.png',True) for i,n in enumerate(['briar-boar','ridge-bear','silkweaver','shadow-stalker','sunscale-drake','comet-archer'])}
sp['x'],size['x']=pack(s,'shared');bars=json.load(open('out/bars.json'));bx={};ax={}
for cl in KIND:
    d={};k0=cl[0] if cl!='magic' else 'g';a=json.load(open('out/cape-ax.json'))
    for t in range(1,7):
        for st in('full','lag','empty'):d[f'bar-{t}-{st}']=op(f'out/bar-{cl}-{t}-{st}.png')
        bx[f'{k0}{t}']=bars[f'bar-{cl}-{t}']
        for k in KIND[cl]:
            d[f'hero-{t}-{k}']=op(f'out/cape-{cl}-{t}-{k}.png');ax[f'{k0}-{t}-{k}']=a[f'{cl}-{t}-{k}']
            if k!='gloves':d[f'{k}-{t}']=op(f'out/{k}-{t}.png')
            if cl=='ranged':d[f'tall-{k}-{t}']=op(f'out/tall-{k}-{t}.png')
        for p in('helm','chest','gloves','boots','shield'):d[f'{p}-{t}']=op(f'{AS}{cl}-{t}-{p}.png')
        d[f'legs-{t}']=op(f'out/{cl}-{t}-legs.png')
    B=BIG[cl]
    for t in(5,6):d[f'hero-{t}-{B}']=op(f'out/cape-held-{cl}-{t}.png');ax[f'{k0}-{t}-{B}']=json.load(open(f'out/cape-held-{t}.json'))[cl]
    d[B]=op(f'out/big-{B}.png');d['badge']=op(f'out/badge-{cl}.png');d['bag-closed']=op(f'out/bag-{cl}-closed.png');d['bag-open']=op(f'out/bag-{cl}-open.png');d['slot']=op(f'out/slot-{cl}.png')
    if cl=='ranged':d['tall-crossbow']=op('out/tall-crossbow-6.png');d['slot-tall']=op('out/slot-tall.png');d['slot-pocket']=op('out/slot-pocket.png')
    sp[k0],size[k0]=pack(d,cl);op(f'out/frame-{cl}.png').save(R+f'frame-{cl}.png')
for i in range(1,7):Image.open(f'out/scene-{i}.png').save(R+f'scene-{i}.png',optimize=True)
json.dump(dict(sp=sp,size=size,bars=bx,ax=ax),open('/home/user/ui-canvas/map.json','w'),separators=(',',':'))
for f in sorted(glob.glob(R+'*')):print(os.path.basename(f),os.path.getsize(f)//1024,'KB',Image.open(f).size)
print(os.path.getsize('/home/user/ui-canvas/map.json'))
