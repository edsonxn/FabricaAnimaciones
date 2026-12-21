import sys, json, math, cv2, numpy as np
sys.path.insert(0, '.')
from proyecta import Escena
glb, cuadro, sal = sys.argv[1:4]
poses = json.loads(sys.argv[4])      # [[tx,tz,ty,d,yaw,pitch,vfov,ppx], ...]  ppx en px del cuadro 1920
cen = json.loads(sys.argv[5]) if len(sys.argv) > 5 else [1655, 1290]
E = Escena(glb, cen, 170)
G = cv2.imread(cuadro)
W, H = 960, 540
g = cv2.resize(G, (W, H))
filas = []
for p in poses:
    tx, tz, ty, d, yaw, pitch, vfov, ppx = p
    yr, pr = math.radians(yaw), math.radians(pitch)
    fwd = np.array([math.sin(yr) * math.cos(pr), -math.sin(pr), -math.cos(yr) * math.cos(pr)])
    C = np.array([tx, ty, tz]) - fwd * d
    f = (H / 2) / math.tan(math.radians(vfov) / 2)
    im = E.render(C, yaw, pitch, f, W, H, pp=(ppx / 2, H / 2))
    mix = cv2.addWeighted(g, .55, im, .45, 0)
    cv2.putText(mix, str(p), (6, 20), 0, .5, (0, 255, 255), 1)
    filas.append(np.hstack([im, mix]))
cv2.imwrite(sal, np.vstack(filas))
