# Packs the baked drawings for the page: one byte per pixel (a color slot), so the page can swap colors itself
import sys,json,zlib,base64,pickle
from bake import *
GR={'skin':'skin','face':'face','lip':'lip','lash':'lash','white':'white','iris':'iris','stub':'stub','fade':'fade','buzzm':'buzz','hairM':'hair','hairR':'hair','hairG':'hair','beardM':'hair','xhair':'hair','brow':'hair','tacheM':'tache'}
CLO={'melee':{'red':'cloth','redD':'clothD'},'ranged':{'green':'cloth','greenD':'clothD'},'magic':{'purple':'cloth','purpleD':'clothD'}}
hexs=lambda a:['#%02x%02x%02x'%tuple(int(v) for v in r) for r in a]
def pack(c):
    R=pickle.load(open(f'bake-{c}.pkl','rb'));J=jobs(c);A=np.stack([R[j][0] for j in J]);T_=np.stack([R[j][1] for j in J]);an=(A>0).any(0);ys=np.where(an.any(1))[0];xs=np.where(an.any(0))[0];y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1
    A=A[:,y0:y1,x0:x1].astype(int);T_=T_[:,y0:y1,x0:x1];grp={**GR,**CLO[c]};pal=colors(c,'light','blue','blue','red');slots=[None];ix={};code=np.unique(A*16+T_);lut=np.zeros(code.max()+1,np.uint8)
    for q in code:
        k,t=divmod(int(q),16)
        if not k:continue
        n=MATSN.get(k) or next(a for a,b in ID.items() if b==k);key=(grp[n],t) if n in grp else (hexs(pal[k][t:t+1])[0],)
        if key not in ix:ix[key]=len(slots);slots.append(list(key))
        lut[q]=ix[key]
    assert len(slots)<=256,len(slots)
    D=lut[A*16+T_];z=zlib.compress(D.tobytes(),9);o=dict(w=int(x1-x0),h=int(y1-y0),x=int(x0),y=int(y0),keys=['-'.join(map(str,j[1:])) for j in J],slots=slots[1:],data=base64.b64encode(z).decode());json.dump(o,open(f'page/{c}.json','w'),separators=(',',':'))
    print(c,D.shape,len(slots),len(z)//1024,'KB')
if __name__=='__main__':
    P_={k:{} for k in('skin','face','lip','lash','white','iris','stub','fade','buzz','hair','tache','cloth','clothD')};inv={v:k for k,v in GR.items()}
    for s in SKIN:
        for e in EYES:C_=colors('melee',s,'blue',e,'red');P_['iris'][s+'/'+e]=hexs(C_[ID['iris']])
        for g in('skin','face','lip','lash','white'):P_[g][s]=hexs(C_[ID[g]])
        for h in HAIR:
            C_=colors('melee',s,h,'blue','red')
            for g,n in(('stub','stub'),('fade','fade'),('buzz','buzzm')):P_[g][s+'/'+h]=hexs(C_[ID[n]])
            P_['hair'][h]=hexs(C_[ID['xhair']]);P_['tache'][h]=hexs(C_[ID['tacheM']])
    for k in CLOTH:C_=colors('melee','light','blue','blue',k);P_['cloth'][k]=hexs(C_[ID['red']]);P_['clothD'][k]=hexs(C_[ID['redD']])
    json.dump(P_,open('page/colors.json','w'),separators=(',',':'))
    for c in sys.argv[1:]:pack(c)
