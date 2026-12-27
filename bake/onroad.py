"""onroad.py [ids]: finds houses, shops and other large solid things that stand on a way, on every wild map. Builds each map in memory exactly as maps.py does (and writes the same files). Prints: map, object, place, how far it reaches into the way in meters."""
import sys,math
import numpy as np
import maps,mapdefs
from multiprocessing import Pool
OK={'bridge','arch','seal','web','fountain','bars'}|{f'gate{i}' for i in range(7)}   # these belong on or over a way, or end it
def corners(x,z,hx,hz,yaw,n=9):
    a=math.radians(yaw);u=np.linspace(-1,1,n);P=np.array([(p*hx,q*hz) for p in u for q in u]);return np.stack([x+P[:,0]*math.cos(a)+P[:,1]*math.sin(a),z-P[:,0]*math.sin(a)+P[:,1]*math.cos(a)],1)
def ashore(m,n,x,z):   # the same as in world.gd: on an island the game moves things in from the edge
    if m.border!='drop' and n!='tableset' or n in('bridge','post'):return x,z
    w=-3.4 if n.startswith(('house','shop')) else -1.5 if n in('tableset','stoneh') or n.startswith('boulder') else -.6
    for _ in range(50):
        if m.S(x,z)<=w:break
        gx,gz=m.S(x+.6,z)-m.S(x-.6,z),m.S(x,z+.6)-m.S(x,z-.6);l=math.hypot(gx,gz)
        if l<.01:break
        x-=gx/l*.4;z-=gz/l*.4
    return x,z
def check(id):
    m=mapdefs.MS[id];r=maps.build(m);PJ=maps.PROPJ();out=[]
    for n,x,z,yaw,sc in m.props:
        c=PJ.get(n,{}).get('col',0);c=[c,c] if isinstance(c,(int,float)) else c;hx,hz=c[0]*.04*sc,c[1]*.04*sc
        if n in OK or max(hx,hz)<.55:continue
        x0,z0=x,z;x,z=ashore(m,n,x,z);big=n.startswith(('house','shop','tower','healing','myhouse'))
        P=corners(x,z-(.8 if big else 0),hx,hz+(.8 if big else 0),yaw);d=min(float(maps.seg(P[:,0],P[:,1],a[:2],b[:2]).min()) for L in m.paths for a,b in zip(L,L[1:]))
        deep=m.pw-.15-d
        if deep>.1:out.append((n,round(x,1),round(z,1),round(deep,2),'' if abs(x-x0)+abs(z-z0)<.5 else f'(set at {x0} {z0}, moved in from the edge)'))
    import json;from scipy import ndimage as ND   # and every way out can be walked to
    j=json.load(open(maps.OUT+id+'.json'));sd=(np.fromfile(maps.OUT+id+'.sdf',np.uint8).reshape(j['nz'],j['nx']).astype(float)-128)/16;lab,_=ND.label(sd<-.3);at=lambda x,z:lab[int(round((z+j['gh']/2)*2)),int(round((x+j['gw']/2)*2))]
    L=[('way to '+e['to'],e['x']-e['dx']*2.5,e['z']-e['dz']*2.5) for e in j['exits']]+[('spot '+k,*v) for k,v in j['spots'].items()];main=at(*L[0][1:])
    for n,x,z in L:
        if at(x,z)!=main or main==0:out.append(('CUT OFF:',n,x,z))
    return id,r,out
if __name__=='__main__':
    ids=sys.argv[1:] or [k for k,m in mapdefs.MS.items() if m.kind=='wild'];bad=0
    with Pool(2) as p:
        for id,r,o in p.imap(check,ids):
            if 'ERROR' in r:print(r)
            for q in o:bad+=1;print(id,*q)
    print(len(ids),'maps looked at,',bad,'things on a way')
    sys.exit(bad>0)
