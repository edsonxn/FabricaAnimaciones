# chamfer contra SOLO las aristas largas (Hough) del suelo, fuera del personaje; vfov libre en [45, 75]
import cv2, numpy as np, json, sys
from scipy.optimize import minimize
from _pnp5 import proy
L = json.load(open('r3_lineas.json'))
E = np.zeros((1080, 1920), np.uint8)
for x0, y0, x1, y1 in L:
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    if 880 < mx < 1210 and 340 < my < 730: continue          # el personaje y su hechizo
    if mx > 1480: continue                                    # huesos de la valla (abajo a la derecha)
    if mx < 245 and my < 320: continue                        # huesos arriba a la izquierda
    cv2.line(E, (x0, y0), (x1, y1), 255, 2)
cv2.imwrite('r3_aristas.png', E)
DT = cv2.distanceTransform(255 - E, cv2.DIST_L2, 3)
P = json.load(open('col_pentagono.json'))
polis = []
for k, d in P.items():
    c = d['esquinas']; y = d['y']; pts = []
    for i in range(5):
        a, b = np.array(c[i]), np.array(c[(i + 1) % 5])
        for s in np.linspace(0, 1, 60, endpoint=False): q = a + (b - a) * s; pts.append([q[0], y, q[1]])
    polis.append(np.array(pts))
E_on = E > 0
def pose(q): return [q[0], q[1], 3262.0, q[2], q[3], q[4], q[5], 904.242]
def costo(q, info=False):
    tot = []; cub = 0
    # cada arista del cuadro debe tener un polígono cerca (cubrir) y lo proyectado que cae en zona libre debe caer en arista
    for pts in polis:
        xy = proy(pts, pose(q)); x, y = xy[:, 0], xy[:, 1]
        ok = (x >= 60) & (x < 1800) & (y >= 230) & (y < 820)
        if ok.sum() < 20: tot.append(np.full(20, 60.0)); continue
        tot.append(np.minimum(DT[y[ok].astype(int), x[ok].astype(int)], 60))
    d = np.concatenate(tot)
    # además: cuántos píxeles de arista quedan lejos de toda proyección
    return np.mean(np.sort(d)[: int(len(d) * .6)])           # el 60 % mejor (el resto puede ir bajo el HUD)
mejor = None
sem = json.loads(sys.argv[1])
for s in sem:
    for vf in (50, 60, 70):
        r = minimize(costo, s + [vf], method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-3, fatol=1e-4))
        if r.x[5] < 40 or r.x[5] > 80: continue
        if mejor is None or r.fun < mejor.fun: mejor = r
        print(round(r.fun, 2), np.round(r.x, 2))
p = pose(mejor.x); print('MEJOR', round(mejor.fun, 2), [round(v, 3) for v in p])
json.dump(dict(costo_px=float(mejor.fun), pose=p), open(sys.argv[2], 'w'), indent=1)
I = cv2.imread('R3_juego.jpg'); I[E > 0] = (0, 255, 255)
for pts in polis:
    for x, y in proy(pts, p).astype(int):
        if 0 <= x < 1920 and 0 <= y < 1080: cv2.circle(I, (x, y), 3, (255, 0, 255), -1)
cv2.imwrite(sys.argv[2].replace('.json', '.jpg'), cv2.resize(I, (1280, 720)))
