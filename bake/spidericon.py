# spidericon.py: the bag pictures of the Web Designer hat and shield with a cat or a blob in place of the spider (setting "spiders")
import sys;sys.path.insert(0,'/home/user/bake/all');sys.path.insert(0,'/home/user/bake');sys.argv=['x']
import os,ag,one
from smooth import go
from PIL import Image
U='/home/user/game/art/ui/icons/';T='/tmp/spi';os.makedirs(T,exist_ok=True);F=[]
for i,n in((1,'cat'),(2,'blob')):
    ag.SP[0]=(i,)
    for w in('helm','shield'):one.job(('magic',2,w,T,2));p=U+f'magic-3-{w}-{n}.png';Image.open(f'{T}/magic-3-{w}.png').save(p);F.append(p)
for p,im in zip(F,go(F)):im.save(p.replace('/ui/','/ui4/'))
for p in F:
    for q in(p,p.replace('/ui/','/ui4/')):open(q+'.import','w').write('[remap]\n\nimporter="keep"\n')
