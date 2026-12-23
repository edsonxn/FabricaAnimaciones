"""hoja antes (toma publicada) / después (cuadro nuevo): python hoja.py salida.jpg T1n:20 T10n:9 …"""
import cv2, sys, numpy as np
F = []
for a in sys.argv[2:]:
    n, t = a.split(":"); t = float(t); c = cv2.VideoCapture(f"C:/FabricaAnimaciones/videos/mc_farlands/atlas/render/{n[:-1]}.mp4")
    c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, v = c.read(); assert ok, a
    F.append(np.hstack([cv2.resize(x, (800, 450), interpolation=cv2.INTER_AREA) for x in (v, cv2.imread(f"cuadros/a3d_{n}_{t:05.2f}.jpg"))]))
cv2.imwrite(sys.argv[1], np.vstack(F), [1, 90])
