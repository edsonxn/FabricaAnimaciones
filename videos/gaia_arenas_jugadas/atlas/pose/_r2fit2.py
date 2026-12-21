import json, numpy as np, sys
from scipy.optimize import least_squares
from _pnp5 import proy
P=json.load(open('col_pentagono.json')); K=list(P)
PIL=(2253.75,2863.26)
def online(o,a,b):
    n=np.array([-(b-a)[1],(b-a)[0]]); n/=np.linalg.norm(n); return np.dot(np.array(o,float)-a,n)
for k in K:
    C=P[k]['esquinas']; Y=P[k]['y']; W=lambda i:[C[i][0],Y,C[i][1]]
    def res(q):
        p=[q[0],q[1],3261.5,q[2],q[3],q[4],59.06,904.242]
        c1,c2,c3=proy([W(1),W(2),W(3)],p)
        ax=proy([[PIL[0],3272,PIL[1]]],p)[0]
        return np.r_[c2-[1110,578], online((650,590),c1,c2), online((1274,890),c2,c3), online((1406,1052),c2,c3), (ax[0]-785)*.5]
    best=None
    for yaw in (170,180,190):
      for d in (20,30,45):
        for tz in (2840,2850):
          for pit in (25,35,45):
            r=least_squares(res,[2253,tz,d,yaw,pit])
            if best is None or r.cost<best.cost: best=r
    print(k, np.round(best.x,2).tolist(), np.round(best.fun,1).tolist())
