# pose por chamfer: aristas del pentágono (GLB) proyectadas contra los bordes Canny del cuadro (sin HUD)
import cv2, numpy as np, json, sys
from scipy.optimize import minimize
from _pnp5 import proy
I = cv2.imread(sys.argv[1]); g = cv2.GaussianBlur(cv2.cvtColor(I, cv2.COLOR_BGR2GRAY), (5, 5), 0)
E = cv2.Canny(g, 30, 80)
HUD = json.loads(sys.argv[2])            # [[x0,y0,x1,y1],...]
V = np.ones(E.shape, bool); V[:, :57] = 0; V[:, 1811:] = 0
for x0, y0, x1, y1 in HUD: V[y0:y1, x0:x1] = 0
E[~V] = 0
DT = cv2.distanceTransform(255 - E, cv2.DIST_L2, 3)
P = json.load(open('col_pentagono.json'))
seg = []
for k, d in P.items():
    c = d['esquinas']; y = d['y']
    for i in range(len(c)):
        a, b = np.array(c[i]), np.array(c[(i + 1) % len(c)])
        for s in np.linspace(0, 1, 40): q = a + (b - a) * s; seg.append([q[0], y, q[1]])
seg = np.array(seg)
FIX = dict(ty=3262.3, vfov=59.06, ppx=904.242)
def pose(q): return [q[0], q[1], FIX['ty'], q[2], q[3], q[4], q[5] if len(q) > 5 else FIX['vfov'], FIX['ppx']]
def costo(q):
    xy = proy(seg, pose(q)); x, y = xy[:, 0], xy[:, 1]
    ok = (x >= 0) & (x < 1920) & (y >= 0) & (y < 1080)
    xi, yi = np.clip(x, 0, 1919).astype(int), np.clip(y, 0, 1079).astype(int)
    vis = ok & V[yi, xi]
    if vis.sum() < 60: return 1e3
    d = np.minimum(DT[yi[vis], xi[vis]], 40)
    return d.mean() + 20 * (1 - vis.sum() / len(seg)) * 0   # solo lo visible
mejor = None
for s in json.loads(sys.argv[3]):
    r = minimize(costo, s, method='Nelder-Mead', options=dict(maxiter=3000, xatol=1e-3, fatol=1e-4))
    print(round(r.fun, 2), np.round(r.x, 2))
    if mejor is None or r.fun < mejor.fun: mejor = r
p = pose(mejor.x); print('MEJOR', round(mejor.fun, 2), [round(v, 3) for v in p])
json.dump(dict(costo_px=float(mejor.fun), pose=p, claves="tx tz ty d yaw pitch vfov ppx (glTF; ppx efectivo)"), open(sys.argv[4], 'w'), indent=1)
J = I.copy(); xy = proy(seg, p)
for x, y in xy.astype(int):
    if 0 <= x < 1920 and 0 <= y < 1080: cv2.circle(J, (x, y), 3, (255, 0, 255), -1)
cv2.imwrite(sys.argv[4].replace('.json', '.jpg'), cv2.resize(J, (1280, 720)))
