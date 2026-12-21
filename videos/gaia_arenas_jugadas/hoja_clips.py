# -*- coding: utf-8 -*-
"""Hoja de cuadros de un clip de trabajo con rejilla al 10 % y el segundo del clip en cada cuadro.
Uso: python hoja_clips.py <clip> [paso_s=1] [desde] [hasta]  → previews/hoja_<clip>.jpg"""
import os, sys
import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
clip = sys.argv[1]
paso = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
cap = cv2.VideoCapture(os.path.join(AQUI, "segmentos", "clips", clip + ".mp4"))
dur = cap.get(cv2.CAP_PROP_FRAME_COUNT) / cap.get(cv2.CAP_PROP_FPS)
a = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
b = float(sys.argv[4]) if len(sys.argv) > 4 else dur
TW, TH = 480, 270
cel = []
t = a
while t < b and len(cel) < 20:
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
    ok, f = cap.read()
    if not ok:
        break
    f = cv2.resize(f, (TW, TH), interpolation=cv2.INTER_AREA)
    for k in range(1, 10):
        cv2.line(f, (k * TW // 10, 0), (k * TW // 10, TH), (90, 90, 90), 1)
        cv2.line(f, (0, k * TH // 10), (TW, k * TH // 10), (90, 90, 90), 1)
    cv2.putText(f, "%.1f" % t, (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 4)
    cv2.putText(f, "%.1f" % t, (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    cel.append(f)
    t += paso
while len(cel) % 4:
    cel.append(np.zeros_like(cel[0]))
filas = [np.hstack(cel[i:i + 4]) for i in range(0, len(cel), 4)]
os.makedirs(os.path.join(AQUI, "previews"), exist_ok=True)
ruta = os.path.join(AQUI, "previews", "hoja_%s.jpg" % clip)
cv2.imwrite(ruta, np.vstack(filas), [cv2.IMWRITE_JPEG_QUALITY, 82])
print(ruta, "%.1f s" % dur)
