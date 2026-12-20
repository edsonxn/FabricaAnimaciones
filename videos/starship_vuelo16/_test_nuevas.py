import os, sys, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo")); sys.path.insert(0, AQUI)
import cv2, numpy as np
import nuevas as N
from linea3d import Cam
filas = [("VUELO 5", "B12", "si"), ("VUELO 6", "B13", "mar"), ("VUELO 7", "B14", "si"), ("VUELO 8", "B15", "si"),
         ("VUELO 9", "B14-2", "no"), ("VUELO 15", "B22", "mar"), ("VUELO 16", "B23", "pend")]
cel = []
for i, (f, rv) in enumerate([(0.0, [1, 0, 0, 0, 0, 0, 0]), (1.0, [1, 1, 0, 0, 0, 0, 0]), (3.0, [1, 1, 1, 1, 0.5, 0, 0]), (6.0, [1] * 7)]):
    cel.append(N.marcador(i * 0.7, filas, f, rv, titulo=("CAPTURAS DEL PROPULSOR", "CADA VUELO CON INTENTO")).final(i))
for h, ks, kn in ((0.1, 0.6, 0), (6, 1.5, 0), (22.5, 1.5, 0.9)):
    cel.append(N.reloj22(1.0, h, ks, kn, rotulos=[(0.12, "PROPULSOR", "T+7 MIN", 1.0), (22.54, "NAVE", "T+22:32", 1.0 if kn > 0 else 0)]).final(1))
cam = Cam((-10, -440, 120), (-10, 0, 58), fov=40, cerca=0.5)
lz, _ = N.se_tira(0, cam, dict(sat=((1, 1, 1, 1), (0, 0, 0, 0)), stl=((1, 1, 1), (0, 0, 0)), f9=(1, 1), ss=(1, 1)))
cel.append(lz.final(0))
lz, _ = N.se_tira(0, cam, dict(sat=((0.3, 0.3, 0.3, 1), (0.5, 0.5, 0.5, 0)), stl=((1, 0.2, 1), (0, 0.6, 0)), f9=(1, 0.2), ss=(1, 1)))
cel.append(lz.final(0))
im = [cv2.resize((np.clip(np.asarray(c), 0, 1) * 255).astype(np.uint8)[..., ::-1], (640, 360)) for c in cel]
while len(im) % 3: im.append(np.zeros_like(im[0]))
cv2.imwrite("previews/t_nuevas.jpg", np.vstack([np.hstack(im[i:i + 3]) for i in range(0, len(im), 3)]))
print("ok")
