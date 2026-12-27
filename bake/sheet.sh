# contact sheet: front, side with a grid. sheet.sh out names...
out=$1;shift;L=$(for n in "$@"; do echo -n "raw/$n,"; done);/home/user/gd.sh -- --view=${L%,} --yaw=0,90 --pitch=0 --scale=2 --cw=290 --ch=250 --zoom=1 --foot=12 --shadow=0 --out=$out >/dev/null
python3 - "$out" "$@" <<'P'
import sys
from PIL import Image,ImageDraw
out=sys.argv[1];N=sys.argv[2:];im=Image.open(out).convert('RGB');cw,ch=290,250;d=ImageDraw.Draw(im)
for r,n in enumerate(N):
    for c in range(2):
        x0=c*cw+cw/2;y0=(r+1)*ch-12
        for u in range(-70,71,10):
            x=x0+u*2*(1 if c==0 else 1)
            if c*cw<=x<(c+1)*cw:d.line([(x,r*ch),(x,(r+1)*ch)],fill=(150,60,60) if u==0 else (92,96,106) if u%20 else (40,40,60))
        for u in range(0,121,10):
            y=y0-u*2
            if y>=r*ch:d.line([(c*cw,y),((c+1)*cw,y)],fill=(150,60,60) if u==0 else (92,96,106) if u%20 else (40,40,60))
    d.text((4,r*ch+4),n,fill=(255,255,0))
# put rows side by side
k=(len(N)+1)//2 if len(N)>3 else len(N)
if len(N)>3:
    S=Image.new('RGB',(cw*4,ch*k))
    for r in range(len(N)):S.paste(im.crop((0,r*ch,cw*2,(r+1)*ch)),((r//k)*cw*2,(r%k)*ch))
    im=S
im.save(out)
P
