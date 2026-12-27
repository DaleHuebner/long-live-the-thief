# draw sets: python3 one.py <melee|ranged|magic> <tiers, e.g. 123456> <out folder>
import sys,importlib,os
from multiprocessing import Pool
MOD={'melee':'am','ranged':'ar','magic':'ag'}
def job(a):
    cls,i,what,out,ss=a;import base;md=importlib.import_module(MOD[cls]);f=md.make(i,what!='worn');k=dict(W=264,H=232,ss=ss)
    if what=='worn':im=base.finish(f,None,**k)
    elif what in('gloves','boots'):
        from PIL import Image
        ims=[base.finish(f,(what+str(s),),**k) for s in(-1,1)];ims=[q.crop(q.getbbox()) for q in ims];g=3;h=max(q.height for q in ims);im=Image.new('RGBA',(sum(q.width for q in ims)+g,h));x=0
        for q in ims:im.paste(q,(x,h-q.height),q);x+=q.width+g
    else:im=base.finish(f,(what,),**k)
    b=im.getbbox();im=im.crop(b);im.save(f'{out}/{cls}-{i+1}-{what}.png');return what,im.size
if __name__=='__main__':
    cls,ts,out=sys.argv[1:4];wh=sys.argv[4].split(',') if len(sys.argv)>4 else ['worn','helm','chest','gloves','boots','shield'];ss=int(sys.argv[5]) if len(sys.argv)>5 else 2;os.makedirs(out,exist_ok=True)
    with Pool(4) as p:
        for r in p.imap_unordered(job,[(cls,int(t)-1,w,out,ss) for t in ts for w in wh]):pass
    from PIL import Image
    rows=[]
    for t in ts:
        ims=[Image.open(f'{out}/{cls}-{t}-{w}.png') for w in wh];z=3;W=sum(i.width for i in ims)*z+20*len(ims);H=max(i.height for i in ims)*z+20;r=Image.new('RGBA',(W,H),(132,134,142,255));x=10
        for i in ims:b=i.resize((i.width*z,i.height*z),0);r.paste(b,(x,H-10-b.height),b);x+=b.width+20
        rows.append(r)
    S=Image.new('RGB',(max(r.width for r in rows),sum(r.height for r in rows)),(132,134,142));y=0
    for r in rows:S.paste(r,(0,y));y+=r.height
    S.save(f'{out}/check-{cls}-{ts}.png');print(S.size)
