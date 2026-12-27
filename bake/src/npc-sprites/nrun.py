import sys,importlib,time,os,glob
from multiprocessing import Pool
def job(t):
    mo,n,ss=t;t0=time.time()
    try:
        from kit import paint
        P_,o=importlib.import_module(mo).B_[n]();o=dict(o);im=paint(P_,ss=ss,**o);b=im.getbbox();cut=[s for s,q in zip('LTRB',(b[0]==0,b[1]==0,b[2]==im.width,b[3]==im.height)) if q]
        im=im.crop((max(b[0]-3,0),max(b[1]-3,0),min(b[2]+3,im.width),min(b[3]+3,im.height)));im.save(f'out/{n}.png');return n,im.size,len(P_),'CUT '+''.join(cut) if cut else 'ok',round(time.time()-t0,1)
    except Exception:
        import traceback;return n,'ERROR',traceback.format_exc()[-700:]
if __name__=='__main__':
    os.makedirs('out',exist_ok=True);ss=int(sys.argv[1]);want=sys.argv[2:];J=[]
    for f in sorted(glob.glob('n[0-9].py')):
        mo=f[:-3];M=importlib.import_module(mo);J+=[(mo,n,ss) for n in M.B_ if mo in want or n in want or 'all' in want]
    with Pool(4) as p:
        for r in p.imap_unordered(job,J):print(*r,flush=True)
    from PIL import Image
    z=int(os.environ.get('Z','4'));bg=(126,130,140,255);I=[Image.open(f'out/{j[1]}.png') for j in J];I=[i.resize((i.width*z,i.height*z),0) for i in I];H=max(i.height for i in I);S=Image.new('RGBA',(sum(i.width+16 for i in I),H+8),bg);x=0
    for i in I:S.alpha_composite(i,(x,H-i.height));x+=i.width+16
    S.convert('RGB').save('v.png');print(S.size)
