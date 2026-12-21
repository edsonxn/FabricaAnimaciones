import json, numpy as np
from scipy.optimize import least_squares
from _pnp5 import proy
P=json.load(open('col_pentagono.json')); K=list(P)
for k in K[:2]:
    C=P[k]['esquinas']; Y=P[k]['y']; W=lambda i:[C[i][0],Y,C[i][1]]
    OBS=[(W(2),(1110,580),1.),(W(1),(458,588),.4),([2253.75,3259.8,2857.6],(782,450),.7),([2253.75,3266.2,2860.0],(782,315),.7)]
    def res(q):
        p=[q[0],q[1],q[5],q[2],q[3],q[4],59.06,904.242]
        pr=proy([o[0] for o in OBS],p)
        return np.r_[((pr-np.array([o[1] for o in OBS]))*np.array([o[2] for o in OBS])[:,None]).ravel(),(q[5]-3261.5)*3]
    best=None
    for yaw in (170,180,190,200):
      for d in (25,35,45):
        for pit in (20,35,50):
          r=least_squares(res,[2250,2848,d,yaw,pit,3261.5])
          if best is None or r.cost<best.cost: best=r
    print(k[-8:], np.round(best.x,2).tolist(), np.round(best.fun,1).tolist())
