import sys,os;sys.path.insert(0,'/tmp/boss')
from sheets import *
D='/mnt/project-files/design/boss-sprites'
for i,n in enumerate(('briarwood','greyfog-ridge','loomdeep','ghostwood','sunhold','starfall')):
    if str(i+1) in sys.argv[1]:print(n,sheet('mix',i,f'{D}/{i+1}-{n}.png'))
