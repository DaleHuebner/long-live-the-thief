import sys;from multiprocessing import Pool
from custom import *
from sheets import fb,fr,fit,INK
from PIL import Image,ImageDraw,ImageFilter
from enemies import ground
G={'melee':[dict(beard='full',cloth='red'),dict(style='tail',hair='red',skin='fair',eyes='green',cloth='blue'),dict(style='short',hair='black',skin='deep',eyes='amber',beard='goatee',cloth='purple'),dict(style='viking',hair='blond',skin='tan',beard='viking',eyes='gray',cloth='green')],
'ranged':[dict(hair='red',eyes='green',cloth='green'),dict(skin='brown',hair='black',eyes='amber',mask=False,beard='goatee',cloth='wine'),dict(skin='fair',hair='blond',style='braids',eyes='blue',mask=False,cloth='blue'),dict(skin='tan',hair='silver',eyes='purple',cloth='black')],
'magic':[dict(style='long',hair='silver',eyes='purple',cloth='purple'),dict(style='short',hair='silver',beard='long',skin='olive',eyes='brown',cloth='blue'),dict(style='afro',hair='black',skin='deep',eyes='amber',cloth='orange'),dict(style='bob',hair='pink',skin='fair',eyes='green',cloth='teal')]}
OPT=[('Skin','melee',[(k,dict(skin=k,style='short',hair='brown',eyes='brown')) for k in SKIN]),
('Hair','melee',[(n,dict(style=k,hair='brown',eyes='green')) for k,n in(('messy','messy'),('short','short'),('swept','combed over'),('buzz','buzz cut'),('mohawk','mohawk'),('afro','curly'),('viking','viking'))]),
('','melee',[(n,dict(style=k,hair='brown',eyes='green')) for k,n in(('tail','ponytail'),('bob','bob'),('long','long'),('braids','braids'),('bun','bun'),('bald','bald'))]),
('Hair color','melee',[(k,dict(style='messy',hair=k,eyes='blue')) for k in HAIR]),
('Facial hair','melee',[(n,dict(style='short',hair='brown',beard=k,eyes='blue')) for k,n in(('none','none'),('stubble','stubble'),('tache','moustache'),('goatee','goatee'),('full','full beard'),('long','long beard'),('viking','viking braid'))]),
('Eye color','melee',[(k,dict(style='buzz',hair='brown',eyes=k)) for k in EYES]),
('Outfit color','ranged',[(k,dict(hair='brown',eyes='brown',cloth=k)) for k in CLOTH])]
def job(a):c,k=a;return look(c,**k)
if __name__=='__main__':
    O=sys.argv[1];jobs=[(c,k) for c in G for k in G[c]]+[(c,k) for _,c,L in OPT for _,k in L]
    with Pool(4) as p:R=p.map(job,jobs,chunksize=1)
    import pickle;pickle.dump([(j,i) for j,i in zip(jobs,R)],open('r.pkl','wb'));print(len(R))
