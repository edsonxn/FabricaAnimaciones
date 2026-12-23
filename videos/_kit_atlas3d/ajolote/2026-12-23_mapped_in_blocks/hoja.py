"""hoja antes (MASTER publicado) / después (cuadro nuevo): python hoja.py salida.jpg T1n:20 T10n:9 …"""
import cv2, sys, numpy as np, os
OFF = {"T1": 0, "T2": 47.58, "T7": 251.805, "T9b": 439.346, "T10": 521.997}; c = cv2.VideoCapture("C:/FabricaAnimaciones/videos/mc_farlands/salida/mc_farlands_MASTER.mp4"); F = []
for a in sys.argv[2:]:
    n, t = a.split(":"); t = float(t); c.set(cv2.CAP_PROP_POS_MSEC, (OFF[n[:-1]] + t) * 1000); ok, v = c.read()
    F.append(np.hstack([cv2.resize(x, (800, 450), interpolation=cv2.INTER_AREA) for x in (v, cv2.imread(f"cuadros/a3d_{n}_{t:05.2f}.jpg"))]))
cv2.imwrite(sys.argv[1], np.vstack(F), [1, 90])
