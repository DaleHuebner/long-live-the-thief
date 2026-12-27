# tiling noise picture for the ground and the colors of every place
import numpy as np,json
from PIL import Image
N=512
def per(seed,cx,cy):   # tiling value noise with cx by cy cells
    g=np.random.RandomState(seed).rand(cy,cx);y,x=np.mgrid[0:N,0:N];fx,fy=x*cx/N,y*cy/N;ix,iy=fx.astype(int),fy.astype(int);tx,ty=fx-ix,fy-iy;tx,ty=tx*tx*(3-2*tx),ty*ty*(3-2*ty);q=lambda a,b:g[a%cy,b%cx]
    return (q(iy,ix)*(1-tx)+q(iy,ix+1)*tx)*(1-ty)+(q(iy+1,ix)*(1-tx)+q(iy+1,ix+1)*tx)*ty
n=.55*per(1,7,12)+.30*per(2,21,34)+.15*per(3,73,110);p=.6*per(4,12,24)+.4*per(5,56,92)
r=np.random.RandomState(7);T=np.zeros((N,N),np.uint8);P=np.zeros((N,N),np.uint8)
for _ in range(620):   # little blades of grass
    x,y=r.randint(N,size=2);nb=r.randint(3,6)
    for j in range(nb):
        L=r.randint(2,6);ln=(j-nb/2)*.4
        for t in range(L):T[(y-t)%N,int(round(x+j+ln*t/max(L,1)*1.6))%N]=min(1+int(t/max(L-1,1)*2.9),3)
for _ in range(330):   # pebbles
    x,y=r.randint(N,size=2);w=r.randint(2,5)
    for j in range(w):
        for t in range(2):P[(y+t)%N,(x+j)%N]=1 if t else (3 if j<w-1 and w>2 else 2)
Image.fromarray(np.stack([n*255,T*60,P*60,p*255],-1).astype(np.uint8)).save('/home/user/game/art/ground.png')
A={
'1':dict(g=['#1f5136','#2c6a3a','#3f8442','#5a9c49','#7cb552'],p=['#8a6440','#a47c4c','#bd965c','#d3b075','#e4c98e'],w=['#16465e','#1f6a82','#3597a4','#74c8bf','#c9f0d8'],t=['#1b4a32','#2f743c','#58a04a','#9ccc62'],pb=['#6e5638','#b9a07a','#e8d8b4'],rim='#4d5a30',r=['#2a2018','#463626','#6a543a','#8e7450','#b49a70'],void='#10241c',haze='#c4d690',sun='#fffaf0',shade='#b9cbe6',hz=236),
'2':dict(g=['#56646a','#69797a','#7f8f88','#97a598','#b2bca9'],p=['#73727a','#8a8a90','#a1a2a6','#b8babc','#d0d2d1'],w=['#3a4a5c','#52687c','#7890a2','#a6bac6','#dfe9ee'],t=['#4a5a58','#6c7f74','#93a48c','#c6d0ae'],pb=['#4a5660','#8996a0','#ccd5da'],rim='#56605f',r=['#2c323e','#454e5c','#647080','#8c98a4','#c0c8ce'],void='#a9b6c2',haze='#cfd9e1',sun='#fbfcff',shade='#bcc8e2',hz=262),
'3':dict(g=['#18233f','#22325a','#30467a','#43609a','#6283ba'],p=['#3d4670','#4d5888','#626ea0','#7d8aba','#a0add4'],w=['#0c1c3a','#143c68','#20709c','#4cc0dc','#c0f6ff'],t=['#1a2a50','#2f5590','#4c9ccc','#a4ecff'],pb=['#141c34','#4a62a0','#93b0e0'],rim='#151d36',r=['#10172e','#1b2748','#2b3d6a','#43598e','#6a84ba'],void='#090d1c',haze='#2c4a7a',sun='#dfeaff',shade='#8f9ad0',hz=258),
'4':dict(g=['#231a48','#31265f','#43357a','#5a4a96','#7a6ab4'],p=['#4b426c','#5f5582','#766c9a','#9389b2','#b6add0'],w=['#0a0616','#140c28','#24164a','#4a3488','#a88cf0'],t=['#271d50','#4a3b88','#7a68bc','#b7a6ee'],pb=['#241b46','#7468a4','#c4bbe4'],rim='#1f173c',r=['#130e28','#221a42','#382c64','#54448c','#8270bc'],void='#0b0818',haze='#51408e',sun='#efe6ff',shade='#9a90d4',hz=254),
'5':dict(g=['#8a8a3a','#a9a144','#c6b850','#dfd068','#f2e88e'],p=['#d2b694','#e2caa8','#f0dfc2','#f8ecd6','#fff8ea'],w=['#2a6a8a','#3c94a8','#68c0c4','#a8e4d8','#f0fff4'],t=['#7d8036','#a8a03e','#d4c454','#f8f09a'],pb=['#a08058','#dcc6a0','#ffffff'],rim='#b88a4a',r=['#6a4a2a','#a07a48','#cda870','#ecd2a0','#fff2d4'],void='#3a2a1c',haze='#ffe09a',sun='#fff8e4',shade='#d2bcd8',hz=250),
'6':dict(g=['#0d0e30','#181a48','#262a68','#3a408e','#5a63bc'],p=['#34357c','#45479a','#5a5db6','#787ed2','#a3a9ee'],w=['#0a0a2a','#1c1c5a','#4040a8','#8a80f0','#ffe2a0'],t=['#1a1a4c','#34388a','#5e66c4','#a9b0f6'],pb=['#0a0a26','#5a5db6','#c0c4ff'],rim='#0a0a26',r=['#0a0a26','#16184a','#2a2e72','#484ea6','#8a90e6'],void='#0a0a26',haze='#2d3084',sun='#eeeaff',shade='#8c8cdc',hz=248)}
D=lambda b,**k:{**A[b],**k}
A['d1']=D('1',g=['#2a2418','#3a3220','#4e4428','#645832','#7c6e40'],p=['#3a4426','#4c5a30','#62723a','#7a8c48','#98a85c'],t=['#223020','#3a5a30','#5c8a3e','#8cb850'],rim='#1e2014',r=['#1e140e','#362418','#583c26','#7e5a38','#a8825a'],void='#0c0a08',sun='#ffe6c0',shade='#8a7ab0')
A['d2']=D('2',g=['#4a4a58','#5c5c6a','#72727e','#8a8a94','#a4a4aa'],p=['#6a5a50','#7e6c5e','#94826e','#ac9a84','#c6b69e'],r=['#262630','#3a3a48','#565666','#7c7c8a','#aaaab2'],void='#0e0f16',sun='#ffeed8',shade='#8a8cb8')
A['d3']=D('3',void='#070a16')
A['d4']=D('4',g=['#2a2140','#382d54','#483b6a','#5b4d82','#73659c'],p=['#5a1a4a','#742460','#8e3278','#aa4a92','#c86eae'],t=['#2a2140','#382d54','#483b6a','#5b4d82'],r=['#150f26','#251c3e','#3b2f5e','#564888','#8574b8'],void='#07050f')
A['d5']=D('5',g=['#b8a07c','#cdb692','#dfcba8','#ecdcbe','#f8eed6'],p=['#b0561c','#cc7426','#e29436','#f2b650','#ffd87c'],t=['#cdb692','#cdb692','#dfcba8','#ecdcbe'],r=['#6a4a2a','#a07a48','#cda870','#ecd2a0','#fff2d4'],void='#1c120c')
A['d6']=D('6')
wood=dict(g=['#4a2f1f','#5e3e28','#744e32','#8a603e','#a2754c'],p=['#7a1f1f','#93302a','#ab4236','#c25a48','#d87a62'],t=['#4a2f1f','#5e3e28','#744e32','#8a603e'],pb=['#4a2f1f','#5e3e28','#744e32'],rim='#3a2418')
A['i1']=D('1',**wood,r=['#5a4a40','#94806c','#c8b498','#dfcfb0','#efe2c8'],void='#0d0a0a',sun='#fff0d4',shade='#a890b0')
A['i2']=D('2',**wood,r=['#343846','#4c4c5a','#767682','#92929c','#b4b4ba'],void='#0b0c10',sun='#ffeed4',shade='#9a90b4')
A['i3']=D('3',**{**wood,'g':['#1c2644','#28365c','#384a76','#4a5e90','#6078ac'],'t':['#1c2644','#28365c','#384a76','#4a5e90']},r=['#4a5a80','#6a7ca4','#93a4c6','#b8c6e0','#dce6f4'],void='#070a16',sun='#e6eeff',shade='#8a90c8')
A['i4']=D('4',**{**wood,'g':['#251b33','#33273f','#443650','#574764','#6c5b7a']},r=['#1c1a2e','#322e4c','#524c76','#6a6290','#8882b0'],void='#07050f',sun='#ffe8d8',shade='#8a80c0')
A['i5']=D('5',**wood,r=['#a4927e','#c2b09a','#dccfb2','#ece0c4','#fbf4e0'],void='#160f0a',sun='#fff4dc',shade='#b09ab8')
A['i6']=D('6',**{**wood,'g':['#20204a','#2c2e60','#3b3e78','#4d5292','#646aac']},r=['#1c1a3e','#322e5c','#524c86','#6a62a0','#8882c4'],void='#060614',sun='#f2eaff',shade='#8c8cd0')
json.dump(A,open('/home/user/game/data/areas.json','w'))
