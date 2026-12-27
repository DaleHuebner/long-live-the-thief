import sys,time,json,os
from multiprocessing import Pool
import build
from build import *
import build2,build3
def job(a):
    n,sc,yaw,tl,flip=a;t=time.time();P_,o=MODEL[n]();im,ft=make((P_,[],o),sc,tilt=tl,yaw=yaw if yaw is not None else o.get('yaw',30));f=n+(f'_{yaw}' if yaw is not None else '');im.save(f'out/{f}.png');return f,im.size,ft,round(time.time()-t,1)
if __name__=='__main__':
    sc=float(os.environ.get('SC','1.35'));want=sys.argv[1:];J=[(n,sc,None,30,False) for n in MODEL if not want or any(n.startswith(w) for w in want)];ft=json.load(open('out/foot.json')) if os.path.exists('out/foot.json') else {};R_=[]
    with Pool(4) as p:
        for r in p.imap_unordered(job,J):ft[r[0]]=r[2];R_.append(r)
    json.dump(ft,open('out/foot.json','w'));R_.sort();print('; '.join(f'{r[0]} {r[1]} {r[3]}' for r in R_))
    z=2;x=y=8;hh=0;S=Image.new('RGBA',(1500,2400),(112,136,104,255));d=ImageDraw.Draw(S)
    for r in R_:
        im=Image.open(f'out/{r[0]}.png');im=im.resize((im.width*z,im.height*z),0)
        if x+im.width>1490:x=8;y+=hh+20;hh=0
        S.alpha_composite(im,(x,y));d.text((x,y+im.height+2),r[0],fill=(255,255,255));x+=im.width+14;hh=max(hh,im.height)
    S.crop((0,0,1500,min(2400,y+hh+24))).convert('RGB').save('out/_sheet.png')
