import json, numpy as np, itertools
from scipy.optimize import least_squares
from _pnp5 import proy
P=json.load(open('col_pentagono.json')); K=list(P)
cen=np.array([2253.8,2831.7])
def online(o,a,b):
    n=np.array([-(b-a)[1],(b-a)[0]]); n/=np.linalg.norm(n); return np.dot(np.array(o,float)-a,n)
PIL=[(2229.84,2809.79),(2253.75,2863.26),(2277.72,2809.55)]
res_all=[]
for pi_,(px,pz) in enumerate(PIL):
  # cara del pilar que mira al centro del pentágono
  dvec=cen-np.array([px,pz]); dvec/=np.linalg.norm(dvec)
  side=np.array([-dvec[1],dvec[0]])
  fc=np.array([px,pz])+dvec*1.85; fb=np.array([px,pz])+dvec*5.65
  for k in K:
    C=P[k]['esquinas']; Y=P[k]['y']
    for ci in range(5):
      cj=(ci+4)%5  # la arista lejana va de cj a ci
      for sgn in (1,-1):
        OBS=[([fc[0],3266.2,fc[1]],(780,315)),([fb[0],3259.8,fb[1]],(780,450)),
             ([*(fc-side*1.85*sgn)][0:1]+[3272]+[(fc-side*1.85*sgn)[1]],(740,270)),
             ([*(fc+side*1.85*sgn)][0:1]+[3272]+[(fc+side*1.85*sgn)[1]],(820,270))]
        def res(q):
            p=[q[0],q[1],q[5],q[2],q[3],q[4],59.06,904.242]
            pr=proy([o[0] for o in OBS],p); r=list((pr-np.array([o[1] for o in OBS])).ravel())
            a,b=proy([[C[cj][0],Y,C[cj][1]],[C[ci][0],Y,C[ci][1]]],p)
            r+=list(b-[1110,578]); r.append(online((650,590),a,b)); r.append((q[5]-3261.5)*5)
            return np.array(r)
        best=None
        for yaw in range(0,360,45):
          for d in (25,40):
            for pit in (25,45):
              y=np.radians(yaw); x0=[px - np.sin(y)*20, pz + np.cos(y)*20, d, yaw, pit, 3261.5]
              try: rr=least_squares(res,x0,bounds=([2150,2730,8,-720,5,3255],[2360,2930,60,720,80,3268]))
              except Exception: continue
              if best is None or rr.cost<best.cost: best=rr
        res_all.append((best.cost, pi_, k[-6:], ci, sgn, np.round(best.x,2).tolist(), np.round(best.fun,0).tolist()))
res_all.sort(key=lambda t:t[0])
for r in res_all[:6]: print(r)
