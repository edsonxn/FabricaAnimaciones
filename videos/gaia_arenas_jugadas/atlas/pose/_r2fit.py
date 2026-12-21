import json, numpy as np, cv2, sys
from scipy.optimize import least_squares
from _pnp5 import proy
P=json.load(open('col_pentagono.json')); K=list(P)
band=P[K[1]]; losa=P[K[0]]
which = sys.argv[1] if len(sys.argv)>1 else 'band'
pol = band if which=='band' else losa
C=pol['esquinas']; Y=pol['y']
PIL=(2253.75,2863.26)
def res(q):
    p=[q[0],q[1],3261.5,q[2],q[3],q[4],59.06,904.242]
    c2=proy([[C[2][0],Y,C[2][1]]],p)[0]
    a,b=proy([[C[1][0],Y,C[1][1]],[C[2][0],Y,C[2][1]]],p)
    o=np.array([650,590.]); n=np.array([-(b-a)[1],(b-a)[0]]); n/=np.linalg.norm(n)
    pl=proy([[PIL[0],3268.6,PIL[1]]],p)[0]
    return np.r_[c2-[1110,578], np.dot(o-a,n), pl-[785,340]]
best=None
for yaw in (170,180,190,200,160):
  for d in (15,25,35):
    for tz in (2840,2845,2850):
      r=least_squares(res,[2253,tz,d,yaw,30])
      if best is None or r.cost<best.cost: best=r
q=best.x; print(which, np.round(q,2), np.round(best.fun,1))
p=[q[0],q[1],3261.5,q[2],q[3],q[4],59.06,904.242]
I=cv2.imread('R2_juego.jpg')
for (k,d),col in zip(P.items(),[(255,0,255),(0,255,255),(255,255,0)]):
    pts=proy([[a[0],d['y'],a[1]] for a in d['esquinas']],p).astype(int); cv2.polylines(I,[pts.reshape(-1,1,2)],True,col,3)
for (px,pz) in ((2229.84,2809.79),(2253.75,2863.26),(2277.72,2809.55)):
    for (h,w,y0,y1) in ((8.6,3259.6,3268.6,0),(5.1,0,3266.2,3281.2)):
        pass
def caja(x0,x1,z0,z1,y0,y1,col):
    V=[[x,y,z] for x in (x0,x1) for y in (y0,y1) for z in (z0,z1)]
    v=proy(V,p).astype(int)
    for i in range(8):
        for j in range(i+1,8):
            if bin(i^j).count('1')==1: cv2.line(I,tuple(v[i]),tuple(v[j]),col,2)
for (px,pz) in ((2229.84,2809.79),(2253.75,2863.26),(2277.72,2809.55)):
    caja(px-6.25,px+6.25,pz-6.25,pz+6.25,3259.6,3268.6,(0,128,255))
    caja(px-1.85,px+1.85,pz-1.85,pz+1.85,3266.2,3281.2,(0,0,255))
json.dump({'pose':p,'res':best.fun.tolist()},open('r2_fit_%s.json'%which,'w'))
cv2.imwrite('r2_fit_%s.jpg'%which,cv2.resize(I,(960,540)))
