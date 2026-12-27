# the one color table for every model in the game
import sys;sys.path.insert(0,'/home/user/bake/all');_a=sys.argv;sys.argv=['x']
import importlib,json,os
import numpy as np
from PIL import Image
import blib,hd
for n in 'kit base am ar ag wp wp2 capes ui3d icons a1 a2 a3 a4 a5 a6 e1 e2 e3 e4 e5 e6 n1 n2 n3 rocks trees flora mob hero'.split():importlib.import_module(n)
sys.argv=_a
from blib import MATS,ID,RAMP,FLAT,METAL,CL,NOL,m
def reg(d,metal=(),flat=()):
    for n,r in d.items():
        MATS[n]=r
        if n not in ID:ID[n]=max(ID.values())+1
        RAMP[ID[n]]=r
        if len(r)==1:FLAT.add(ID[n])
        if n.startswith('g_'):NOL.add(ID[n])
    METAL.update(ID[n] for n in metal)
reg({'brow':['#1a2440']*5,'xhair':MATS['hairM'],'iris':['#34507e'],'fade':MATS['hairM'],'buzzm':MATS['hairM'],'cloth':MATS['red'],'clothD':MATS['redD'],
 'thatch':['#3a2716','#6e4c26','#a87c3e','#d8b062','#f6dc98'],'thatchD':['#2a1b10','#4e351c','#7c5a2e','#a88048','#d0ac70'],'plaster':['#5a4a40','#94806c','#c8b498','#ebdcc0','#fff8e4'],'plank':['#22150f','#4a2f1f','#7a5232','#a87a4c','#d6aa74'],'plankD':['#170e0b','#321f16','#573924','#7e5a38','#a88058'],
 'roofR':['#3c1216','#702226','#a83c34','#d2684c','#f2a47c'],'roofB':['#111a30','#20325a','#365488','#5c82b4','#a0c0de'],'roofV':['#140e24','#2a1c48','#48327a','#7052a8','#ae90da'],'roofG':['#12241c','#22463a','#3a6c54','#64987a','#a6cea6'],'roofS':['#5a3412','#9a6220','#d49a34','#f4cc66','#fff2b4'],
 'stoneA':['#2a2a34','#4c4c5a','#767682','#a2a2aa','#d2d2d4'],'stoneB':['#1b1d28','#343846','#565c6c','#808896','#b4bac4'],'stoneW':['#6a5a50','#a4927e','#d2c4a8','#f0e6cc','#ffffff'],'stoneK':['#0d0c18','#1c1a2e','#322e4c','#524c76','#8882b0'],
 'glassY':['#c87a1c','#f0b038','#ffd868','#fff0a8','#ffffff'],'g_lamp':['#ffe08a'],'g_lamp2':['#fff6d0'],'ironK':['#0c0c12','#1c1d26','#343642','#565a68','#8c92a0'],'ropeC':['#3a2a1a','#6a5030','#a08050','#ccae7c','#f0dcb0'],
 'waterD':['#0c2438','#143c58','#20607c','#3c94a8','#90d8d4'],'dirtC':['#2a1c14','#4a3222','#6e4e34','#94704c','#bc9870'],'carrot':['#6a2408','#a8440e','#e07420','#f8a850','#ffdca0'],'cabbage':['#16341c','#2c5c2c','#4e8c40','#86ba60','#cce49c'],'apple':['#4a0a10','#8a1a1a','#ca3a2a','#f07050','#ffc0a0'],
 'dark_v':['#050409'],'bannerR':MATS['red'],'bannerG':['#5a3a0c','#9c6c18','#d8a434','#f6d874','#fff6c8']},metal=('ironK',))
# boss weapons: the darker blood red set
R2={}
try:
    import wp2 as _w
    R2=dict(_w.DARK)
except Exception:pass
for n,r in list(R2.items()):reg({n+'_b':r},metal=((n+'_b',) if ID.get(n) in METAL else ()))
import wp3 as _w3   # the star weapons, last so that no older number moves
reg({'mint':['#0c4a3a','#1c8a62','#48cc8c','#9af0bc','#e8fff0'],'g_mint':['#7af0b0'],'icew':['#5a7ca0','#94b8d8','#cfe6f6','#f2faff','#ffffff'],'g_ice':['#e4f4ff'],
 'canR':['#2a0a14','#561424','#8c2436','#b84450','#dc7c7c'],'canV':['#0f0a1e','#221638','#3c2a5c','#5a4484','#8a74b4'],'cutw':['#4a3524','#75573a','#a08058','#c4a67a','#dfc89e'],'heart':['#2c1c12','#4a3020','#6c4a30','#8c6844','#ac8860'],
 'clayW':['#7a5438','#a87c54','#d0a478','#eacaa0','#faeacb'],'clayD':['#4a2f20','#70492f','#966844','#ba8c62','#d8b48c'],'palmG':['#1a3418','#2f5a26','#548438','#84ac54','#b8d088'],'rugT':['#0e3a3c','#1a5c5c','#2f8a84','#62b8ac','#a8e0d0'],
 'pitR':['#090a16','#151830','#262c4c','#404a72','#7680a8'],'pitD':['#05060e','#0d0f20','#181c34','#282e4e','#444c74'],'brickR':['#2e1410','#5a2a20','#8a4632','#b06a4c','#d09a78'],'soot':['#060506','#0e0c0e','#181518','#262126','#383138'],'mossS':['#1c2c18','#33482a','#50693c','#738c54','#9cb078'],'ink2':['#2a2436'],'chalk':['#d8d2c4'],'g_name':['#b478ff'],'g_cold':['#ffd27a'],'silv':['#5c6478','#8a94a8','#bcc6d4','#e2e8f0','#ffffff']},metal=('silv',))
for n in 'thatch roofR roofB roofV roofG roofS'.split():CL[ID[n]]=(0,5)   # roof tones stay deep even in full light
NAMES={i:n for n,i in ID.items()}
SAME={'hairM':'xhair','hairR':'xhair','hairG':'xhair','irisM':'iris','irisR':'iris','irisG':'iris','beardM':'xhair'}
ORDER=sorted(ID,key=lambda n:ID[n]);PAL={n:i for i,n in enumerate(ORDER)}
for a,b in SAME.items():PAL[a]=PAL[b]
def build(out='/home/user/game/data/palette.png'):
    from eng2 import up7,hx
    W=len(ORDER);im=np.zeros((9,W,4),np.uint8);im[...,3]=255
    for n,i in PAL.items():
        if n in SAME:continue
        r=MATS[n];c=up7(r) if len(r)>1 else np.repeat(hx(r[0])[None],7,0);im[:7,i,:3]=np.clip(c.round(),0,255);k=ID[n]
        fl=(1 if k in METAL else 0)|(2 if len(r)==1 else 0)|(4 if (k in NOL or n.startswith('g_')) else 0);lo,hi=CL.get(k,(0,6));im[7,i,:3]=(fl*16,lo*32,hi*32);im[8,i,:3]=hx(r[0])*.3+hx('#17111f')*.7
    os.makedirs(os.path.dirname(out),exist_ok=True);Image.fromarray(im[...,:3]).save(out);return W
if __name__=='__main__':
    print(build())
    import custom as cu,hairs   # only for their lists
    json.dump({'names':ORDER,'pal':PAL,'skin':{k:[*v] for k,v in cu.SKIN.items()},'hair':cu.HAIR,'eyes':cu.EYES,'cloth':{k:[*v] for k,v in cu.CLOTH.items()},'styles':list(hairs.STYLE),'beards':list(cu.BEARD)},open('/home/user/game/data/palette.json','w'))
