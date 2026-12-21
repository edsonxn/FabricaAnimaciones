import json, numpy as np, sys
from scipy.optimize import least_squares
from _pnp5 import proy
P=json.load(open('col_pentagono.json')); K=list(P)
def online(o,a,b):
    n=np.array([-(b-a)[1],(b-a)[0]]); n/=np.linalg.norm(n); return np.dot(np.array(o,float)-a,n)
OBS=[([2253.75,3266.2,2861.4],(780,315)),([2253.75,3259.8,2857.6],(780,450)),([2251.9,3272,2861.4],(740,270)),([2255.6,3272,2861.4],(820,270))]
usa_band = sys.argv[1] if len(sys.argv)>1 else '1'
for k in ([K[0],K[1],K[2]] if usa_band!='0' else [None]):
    def res(q):
        p=[q[0],q[1],3261.5,q[2],q[3],q[4],59.06,904.242]
        r=[]
        pr=proy([o[0] for o in OBS],p); r+=list((pr-np.array([o[1] for o in OBS])).ravel())
        if k:
            C=P[k]['esquinas']; Y=P[k]['y']; W=lambda i:[C[i][0],Y,C[i][1]]
            c1,c2=proy([W(1),W(2)],p); r+=list(c2-[1110,578]); r.append(online((650,590),c1,c2))
        return np.array(r)
    best=None
    for yaw in (170,180,190):
      for d in (20,30,45):
        for tz in (2835,2845,2850):
          for pit in (20,35,50):
            rr=least_squares(res,[2253,tz,d,yaw,pit])
            if best is None or rr.cost<best.cost: best=rr
    print(k, np.round(best.x,2).tolist(), np.round(best.fun,1).tolist())
