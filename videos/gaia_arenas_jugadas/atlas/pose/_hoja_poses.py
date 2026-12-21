import sys, json, math, cv2, numpy as np
sys.path.insert(0, '.')
from proyecta import Escena
glb, cuadro, sal = sys.argv[1:4]
poses = json.loads(sys.argv[4]); cen = json.loads(sys.argv[5]) if len(sys.argv) > 5 else [1655, 1290]
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 3
E = Escena(glb, cen, 170)
W, H = 480, 270
g = cv2.resize(cv2.imread(cuadro), (W, H))
import ajusta as AJ
mk = (AJ.mascara_juego(cuadro) & AJ.valido()).astype(np.uint8)
cnt, _ = cv2.findContours(mk, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
ims = [g]
for p in poses:
    tx, tz, ty, d, yaw, pitch, vfov, ppx = p
    yr, pr = math.radians(yaw), math.radians(pitch)
    fwd = np.array([math.sin(yr) * math.cos(pr), -math.sin(pr), -math.cos(yr) * math.cos(pr)])
    C = np.array([tx, ty, tz]) - fwd * d
    f = (H / 2) / math.tan(math.radians(vfov) / 2)
    im = E.render(C, yaw, pitch, f, W, H, pp=(ppx / 4, H / 2))
    cv2.drawContours(im, cnt, -1, (255, 0, 255), 1)
    cv2.putText(im, ' '.join(str(round(v)) for v in p[:6]), (4, 14), 0, .42, (0, 255, 255), 1)
    ims.append(im)
while len(ims) % cols: ims.append(np.zeros_like(g))
cv2.imwrite(sal, np.vstack([np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)]))
