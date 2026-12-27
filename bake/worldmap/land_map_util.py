import numpy as np
W,H=2400,1560;hx=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5));Y,X=np.mgrid[0:H,0:W].astype(np.float32)
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]],np.float32)/16.;BY=np.tile(B4,(H//4+1,W//4+1))[:H,:W]
import numba as nb
@nb.njit(parallel=True,fastmath=True,cache=True)
def _vn(g,fx,fy):
    h,w=fx.shape;o=np.empty((h,w),np.float32)
    for y in nb.prange(h):
        for x in range(w):
            a,b=fx[y,x],fy[y,x];ix=int(np.floor(a));iy=int(np.floor(b));tx=a-ix;ty=b-iy;tx=tx*tx*(3-2*tx);ty=ty*ty*(3-2*ty);i0=iy%97;i1=(iy+1)%97;j0=ix%97;j1=(ix+1)%97
            o[y,x]=(g[i0,j0]*(1-tx)+g[i0,j1]*tx)*(1-ty)+(g[i1,j0]*(1-tx)+g[i1,j1]*tx)*ty
    return o
def vn(seed,fx,fy):return _vn(np.random.default_rng(seed).random((97,97)).astype(np.float32),np.asarray(fx,np.float32),np.asarray(fy,np.float32))
def noise(seed,sx,sy=None):sy=sy or sx;return .55*vn(seed,X/sx,Y/sy)+.29*vn(seed+1,X/sx*2.3,Y/sy*2.3)+.16*vn(seed+2,X/sx*5.1,Y/sy*5.1)
