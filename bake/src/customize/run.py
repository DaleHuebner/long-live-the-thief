import sys,importlib,time,os
from blib import *
from multiprocessing import Pool
MODS=['a1','a2','a3','a4','a5','a6','e1','e2','e3','e4','e5','e6']
def job(t):
    try:return job_(t)
    except Exception as e:
        import traceback;return 'ERROR',t[1],traceback.format_exc()[-600:]
def job_(t):
    mod,n,ss,fx=t;t0=time.time();r=importlib.import_module(mod).B_[n]();P_,F_,o=r[:3];post=o.get('post');e_=mod[0]=='e';fW=max(o.get('fW',0),470 if e_ else 580);fH=o.get('fH',300 if e_ else 400)
    for q in F_:q.nocast=mod in('a2','a6') or mod[0]=='e' or (not callable(q.mat) and q.mat in FLAT)
    if fx:im,_=draw(P_+F_,o['yaw'],fW,fH,ox=o.get('fox',o.get('ox',0))-30,ss=ss,oy=o.get('foy',-fH/2+62))
    else:im,_=draw(P_,o['yaw'],o['W']+60,o['H']+30,ox=o.get('ox',0),ss=ss)
    if post and fx:base,_=draw(P_,o['yaw'],fW,fH,ox=o.get('fox',o.get('ox',0))-30,ss=ss,oy=o.get('foy',-fH/2+62));im=post(im,base)
    b=im.getbbox();cut=[s for s,t in zip('LTRB',(b[0]==0,b[1]==0,b[2]==im.width,b[3]==im.height)) if t];im=im.crop((max(b[0]-3,0),max(b[1]-3,0),min(b[2]+3,im.width),min(b[3]+3,im.height)))
    if cut:print('CUT OFF',n,fx,cut)
    im.save(f'out/{n}{"-fx" if fx else ""}.png');return n,fx,im.size,im.getbbox(),len(P_),round(time.time()-t0,1)
if __name__=='__main__':
    os.makedirs('out',exist_ok=True);ss=int(sys.argv[1]);fxs=[int(c) for c in sys.argv[2]];want=sys.argv[3:]
    J=[(mo,n,ss,f) for mo in MODS if os.path.exists(mo+'.py') for n in importlib.import_module(mo).B_ if mo in want or n in want for f in fxs]
    with Pool(4) as p:
        for r in p.imap_unordered(job,J):print(*r,flush=True)
    bg=(122,126,136,255);ims=[]
    for mo,n,_,f in J:
        i=Image.open(f'out/{n}{"-fx" if f else ""}.png');b=Image.new('RGBA',i.size,bg);b.alpha_composite(i);ims.append(b)
    H=max(i.height for i in ims);S=Image.new('RGBA',(sum(i.width+8 for i in ims),H),bg);x=0
    for i in ims:S.paste(i,(x,H-i.height));x+=i.width+8
    S=S.resize((S.width*2,S.height*2),0) if S.width<1000 else S;S.convert('RGB').save('out/_sheet.png');print(S.size)
