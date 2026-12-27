import sys,pickle;from cpages import *
O=sys.argv[1];R=pickle.load(open('r.pkl','rb'));I=[i for _,i in R];z=4;pad=60
crop=lambda i:i.crop(i.getbbox());A=[crop(i) for i in I[:12]]
for k,q in((0,'melee'),(4,'ranged'),(8,'magic')):A[k]=crop(Image.open('/mnt/project-files/design/class-sprites/3-halfway-detailed-v9/game-size/'+q+'.png').convert('RGBA'))
A=A[:];A=[a.resize((a.width*z,a.height*z),0) for a in A]
cw=max(a.width for a in A)+40;hs=[max(a.height for a in A[r*4:r*4+4])+70 for r in range(3)];S=Image.new('RGBA',(cw*4+pad*2,170+sum(hs)+20),(134,138,150,255));d=ImageDraw.Draw(S)
d.text((pad,44),'Same three classes, different people',font=fb(54),fill=INK);d.text((pad,112),'Skin, hair, eyes, facial hair and outfit color all change. The gear stays the same.',font=fr(30),fill=INK);y=170
for r,h in enumerate(hs):
    for c in range(4):
        a=A[r*4+c];cx=int(pad+cw*(c+.5));by=y+h-66;ground(S,a,cx,by,12);S.alpha_composite(a,(cx-a.width//2,by-a.height));d=ImageDraw.Draw(S)
        if c==0:d.text((cx,by+36),('Melee','Ranged','Magic')[r]+' (yours now)',font=fb(30),fill=INK,anchor='mm')
    y+=h
S.convert('RGB').save(O+'/1-same-classes-different-people.png');print(S.size)
def headbox(c):   # same spot on every sprite
    i=I[0] if c=='melee' else I[4];b=i.getbbox();return b
n=12;T=[];zz=4
mb=I[0].getbbox();rb=I[4].getbbox()
w=78*zz;lab=270;RH=lambda i,t:(76 if i==1 else 74 if t.startswith('Outfit') else 60)*zz
S=Image.new('RGBA',(lab+8*(w+16)+pad-16,196+sum(RH(i,o[0])+58 for i,o in enumerate(OPT))+10),(134,138,150,255));d=ImageDraw.Draw(S)
d.text((pad,44),'What a player could pick',font=fb(54),fill=INK);d.text((pad,112),'Hats and hoods cover part of the hair, so Ranged and Magic show less of it.',font=fr(30),fill=INK);y=176
for ri,(t,c,L) in enumerate(OPT):
    h=RH(ri,t);x0=mb[2]-97;y0=mb[1]-(20 if ri==1 else 4)
    if t:
        for k,q in enumerate(t.split(' ')):d.text((pad,y+h/2-24-(len(t.split(' '))-1)*21+k*42),q,font=fb(36),fill=INK)
    for k,(nm,_) in enumerate(L):
        i=I[n];n+=1
        if t=='Eye color':q=i.crop((mb[2]-66,mb[1]+22,mb[2]-27,mb[1]+52)).resize((w,h),0)
        elif c=='ranged':q=i.crop((rb[0]-1,rb[1]-3,rb[0]+77,rb[1]+71)).resize((w,h),0)
        else:q=i.crop((x0,y0,x0+78,y0+h//zz)).resize((w,h),0)
        x=lab+k*(w+16);M=Image.new('L',(w,h),0);ImageDraw.Draw(M).rounded_rectangle((0,0,w-1,h-1),14,fill=255);tile=Image.new('RGBA',(w,h),(156,160,172,255));tile.alpha_composite(q);S.paste(tile,(x,y),M);d=ImageDraw.Draw(S);d.text((x+w/2,y+h+22),nm.capitalize(),font=fr(26),fill=INK,anchor='mm')
    y+=h+58
S.convert('RGB').save(O+'/2-what-a-player-could-pick.png');print(S.size)
