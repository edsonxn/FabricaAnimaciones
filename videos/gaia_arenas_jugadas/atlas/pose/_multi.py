import sys, json, numpy as np
sys.path.insert(0, '.')
from proyecta import Escena
import ajusta as AJ
from scipy.optimize import minimize
cuadro, glb, sal = sys.argv[1:4]
semillas = json.loads(sys.argv[4]); cen = json.loads(sys.argv[5])
E = Escena(glb, cen, 170); A = AJ.Ajuste(E, cen); G = AJ.mascara_juego(cuadro) & A.V
fijo = json.loads(sys.argv[6]) if len(sys.argv) > 6 else {}
def comp(q, s):
    p = list(q); 
    for k, v in fijo.items(): p.insert(int(k), v)
    return p
def libre(s): return [v for i, v in enumerate(s) if str(i) not in fijo]
res = []
for s in semillas:
    s = libre(s)
    r = minimize(lambda q: A.costo(comp(q, s), G), s, method="Nelder-Mead", options=dict(maxiter=2500, xatol=.05, fatol=1e-5))
    x = comp(r.x, s)
    res.append((float(r.fun), [float(v) for v in x])); print("%.3f" % r.fun, np.round(x, 2).tolist(), flush=True)
res.sort(key=lambda r: r[0])
json.dump(dict(mejores=res), open(sal, "w"), indent=1)
