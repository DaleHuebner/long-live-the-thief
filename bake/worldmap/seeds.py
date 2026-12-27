import rocks
from rocks import *
from PIL import Image
ims=[]
for k in range(8):
    rocks.SD=k*7;im,_=make(r6(True),2.72,tilt=16);ims.append(im)
W=Image.new('RGBA',(4*170*2,2*115*2),(163,169,214,255))
for i,im in enumerate(ims):
    im=im.resize((im.width*2,im.height*2),0);W.alpha_composite(im,(i%4*340,(i//4)*230+225-im.height))
W.save('/tmp/m.png')
