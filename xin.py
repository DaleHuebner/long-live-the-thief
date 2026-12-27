"""real mouse and keyboard for the game window: move x y | click x y [button] | key name [sec] | type text | wait s | shot name"""
import sys,time,subprocess,os
from Xlib import X,XK,display
from Xlib.ext import xtest
d=display.Display()
def mv(x,y): xtest.fake_input(d,X.MotionNotify,x=int(x),y=int(y));d.sync()
def btn(b,s=.08): xtest.fake_input(d,X.ButtonPress,b);d.sync();time.sleep(s);xtest.fake_input(d,X.ButtonRelease,b);d.sync()
def key(n,s=.08):
    sh=len(n)==1 and n.isupper();k=d.keysym_to_keycode(XK.string_to_keysym(n))
    if sh: xtest.fake_input(d,X.KeyPress,d.keysym_to_keycode(XK.XK_Shift_L))
    xtest.fake_input(d,X.KeyPress,k);d.sync();time.sleep(s);xtest.fake_input(d,X.KeyRelease,k)
    if sh: xtest.fake_input(d,X.KeyRelease,d.keysym_to_keycode(XK.XK_Shift_L))
    d.sync()
for l in open(sys.argv[1]):
    a=l.split()
    if not a or a[0][0]=='#': continue
    if a[0]=='move': mv(a[1],a[2])
    elif a[0]=='click': mv(a[1],a[2]);time.sleep(.15);btn(int(a[3]) if len(a)>3 else 1)
    elif a[0]=='down': xtest.fake_input(d,X.ButtonPress,1);d.sync()
    elif a[0]=='up': xtest.fake_input(d,X.ButtonRelease,1);d.sync()
    elif a[0]=='hold': btn(int(a[1]),float(a[2]))
    elif a[0]=='key': key(a[1],float(a[2]) if len(a)>2 else .08)
    elif a[0]=='type':
        for c in a[1]: key(c,.04);time.sleep(.04)
    elif a[0]=='wait': time.sleep(float(a[1]))
    elif a[0]=='shot': subprocess.run(['ffmpeg','-y','-loglevel','error','-f','x11grab','-video_size','1600x900','-i',os.environ['DISPLAY'],'-frames:v','1','/tmp/x-%s.png'%a[1]])
