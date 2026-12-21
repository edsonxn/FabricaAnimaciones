import sys, json, math, cv2, numpy as np
sys.path.insert(0, '.')
from proyecta import Escena
import ajusta as AJ
cuadro, glb, aj, sal = sys.argv[1:5]
k = int(sys.argv[5]) if len(sys.argv) > 5 else 4
cen = json.loads(sys.argv[6]) if len(sys.argv) > 6 else [1655, 1290]
E = Escena(glb, cen, 170)
A = AJ.Ajuste(E, cen)
res = json.load(open(aj))['mejores'][:k]
G = cv2.imread(cuadro)[:, AJ.X0:AJ.X1]
W, H = AJ.GW // 2, AJ.GH // 2
g = cv2.resize(G, (W, H))
filas = []
for c, p in res:
    tx, tz, d, yaw, pitch, hfov, L = p
    yr, pr = math.radians(yaw), math.radians(pitch)
    fwd = np.array([math.sin(yr) * math.cos(pr), -math.sin(pr), -math.cos(yr) * math.cos(pr)])
    C = np.array([tx, L + 2, tz]) - fwd * d
    f = (W / 2) / math.tan(math.radians(hfov) / 2)
    im = E.render(C, yaw, pitch, f, W, H)
    mix = cv2.addWeighted(g, .5, im, .5, 0)
    cv2.putText(im, '%.3f %s' % (c, np.round(p, 1).tolist()), (6, 20), 0, .5, (0, 255, 255), 1)
    filas.append(np.hstack([g, im, mix]))
cv2.imwrite(sal, np.vstack(filas))
