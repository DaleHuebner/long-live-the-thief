# view.py OUT NAME[@yaw] ...: a sheet of baked models without Godot. mob/x, player/x or a prop name; NAME@30, NAME#part
import struct,json,zlib,sys,numpy as np
from numba import njit
from PIL import Image,ImageDraw
R='/home/user/game/data/';im=np.array(Image.open(R+'palette.png').convert('RGB')).astype(float)
@njit(cache=True)
def ras(P,N,G,F,PAL,SH,W,H,L,NL):
    Z=np.full((H,W),-1e9);O=np.zeros((H,W,3));O[:]=np.array([70.,66.,80.])
    for a,b,c in F:
        A,B,D=P[a],P[b],P[c];ar=(B[0]-A[0])*(D[1]-A[1])-(D[0]-A[0])*(B[1]-A[1])
        if abs(ar)<1e-9 or ar<0:continue
        for y in range(max(0,int(min(A[1],B[1],D[1]))),min(H,int(max(A[1],B[1],D[1]))+2)):
            for x in range(max(0,int(min(A[0],B[0],D[0]))),min(W,int(max(A[0],B[0],D[0]))+2)):
                u=((x-A[0])*(D[1]-A[1])-(D[0]-A[0])*(y-A[1]))/ar;w=((B[0]-A[0])*(y-A[1])-(x-A[0])*(B[1]-A[1]))/ar
                if u<0 or w<0 or u+w>1:continue
                z=A[2]+u*(B[2]-A[2])+w*(D[2]-A[2])
                if z>Z[y,x]:
                    Z[y,x]=z;n=N[a]*(1-u-w)+N[b]*u+N[c]*w;l=(n[0]*L[0]+n[1]*L[1]+n[2]*L[2])*.5+.5;l=l*(SH[a]*(1-u-w)+SH[b]*u+SH[c]*w);g=G[a]
                    if NL[g]:l=.8
                    q=min(max(l*6.,0.),5.99);i=int(q);t=q-i
                    for k in range(3):O[y,x,k]=PAL[i,g,k]*(1-t)+PAL[i+1,g,k]*t
    return O
def load(name):
    n_=name if '/' in name else 'prop/'+name;b=open(R+'mesh/'+n_+'.msh','rb').read();n=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+n]);out=[]
    for k,p in h['parts'].items():
        raw=zlib.decompress(b[4+n+p['off']:4+n+p['off']+p['len']]);nv,ni=p['nv'],p['ni'];o=0;L=[]
        for c,d in((3,'<f4'),(3,'<f4'),(2,'<f4'),(4,'<i4'),(4,'<f4')):a=np.frombuffer(raw,d,nv*c,o).reshape(-1,c);o+=a.nbytes;L.append(a)
        L.append(np.frombuffer(raw,'<i4',ni,o).reshape(-1,3));out.append((k,L))
    return h,out
def view(name,yaw=25,pit=32,W=420,H=420,part=None,zoom=1.,cy=None,rng=None):
    h,ps=load(name);ps=[p for p in ps if part is None or p[0]==part];v=np.concatenate([p[1][0] for p in ps]).astype(float);nn=np.concatenate([p[1][1] for p in ps]).astype(float);uv=np.concatenate([p[1][2] for p in ps]);o=0;F=[]
    for p in ps:F.append(p[1][5]+o);o+=len(p[1][0])
    F=np.concatenate(F);a,q=np.radians(yaw),np.radians(pit);r=np.array([[np.cos(a),0,-np.sin(a)],[0,1,0],[np.sin(a),0,np.cos(a)]]);t=np.array([[1,0,0],[0,np.cos(q),-np.sin(q)],[0,np.sin(q),np.cos(q)]]);M=t@r;x=v@M.T;m=nn@M.T
    lo,hi=x.min(0),x.max(0);S=min(W*.94/(hi[0]-lo[0]),H*.94/(hi[1]-lo[1]))*zoom;ce=(lo+hi)/2
    if cy is not None:ce=(V_(cy)@M.T)
    P=np.c_[W/2+(x[:,0]-ce[0])*S,H/2-(x[:,1]-ce[1])*S,x[:,2]];g=(uv[:,0]-.5).round().astype(np.int64);L=np.array([-.45,.62,.64]);NL=(im[7,:,0]/16).astype(int)&4
    return Image.fromarray(np.clip(ras(P,m,g,F[:,[0,1,2]].astype(np.int64),im[:7],uv[:,1].astype(float),W,H,L,NL),0,255).astype('u1')),len(F)
V_=lambda q:np.array(q,float)
if __name__=='__main__':
    out,names=sys.argv[1],sys.argv[2:];n=len(names);cols=min(n,4 if n>3 else n);S=460 if n>1 else 900;sh=Image.new('RGB',(cols*S,((n+cols-1)//cols)*S));d=ImageDraw.Draw(sh)
    for i,q in enumerate(names):
        nm,*r=q.split('@');nm,*pt=nm.split('#');y=[float(x) for x in r[0].split(',')] if r else [25];cy=y[3:6] if len(y)>5 else None
        p,nf=view(nm,y[0],y[1] if len(y)>1 else 32,S,S,pt[0] if pt else None,y[2] if len(y)>2 else 1.,cy);sh.paste(p,(i%cols*S,i//cols*S));d.text((i%cols*S+4,i//cols*S+4),f'{q} {nf}',fill=(255,255,255))
    sh.save(out)
