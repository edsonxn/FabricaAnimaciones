# -*- coding: utf-8 -*-
"""Hoja de promesas (§R33): un cuadro REAL del MASTER en la palabra de cada promesa → previews/promesas_01.jpg y _02.jpg."""
import importlib, os, subprocess, sys
sys.path.insert(0, "../../nucleo")
import cv2, numpy as np
V = "salida/corcho_botella_MASTER.mp4"
P = """a tLlan .6 x3 la llanta|a tAla .5 alambre|a tEnf .8 se enfria|a tRec .7 record|a tMet .4 Kuri se mete|a tPelo .4 cucharita, pelo
b tGas .8 gas disuelto|b tCaf .6 como azucar en cafe|b tCom .5 levaduras comen|b tPre .7 sidra a presion|b tApr .3 siete botellas|b tDie .6 mas de 10 kilos|b tCar .4 carcel
c tRev .5 reventaban|c tCar .8 careta|d tAla .3 fuera el alambre|d tPop .15 pop|d tLen .4 camara lenta|d tFri .5 fria 40|d tTib .5 tibia 55|d tMun .6 Koki
d tC5 .8 5 %|d tOnd .6 ondas de choque|d tCoh .7 cohete|d tCon .6 se congela|d tNov .6 -89|d tHie .5 hielo seco|d tCie .5 azul como el cielo|d tBla .6 fria blanca|d tBut .5 Fate|d tMir .5 secuencia real
e tMen .5 0,05 s|e tPar .3 parpadear|e tInc .6 45 grados|e tNad .3 a nadie|e tTra .6 trapo|e tGir .6 giras|e tSus .6 suspirar|e tTro .3 no tronar|e tAnt .5 Braulio|e tGol .3 sable|e tEsp .6 Miguel Angel
f tVid .5 del vidrio no|f tPel .4 pelusa|g tPop .3 popote|g tBol .5 bolsita|g tTre .7 30 por segundo|h tExc .4 Raul|h tMil .6 un millon|h tNar .3 gotitas nariz|h tPue .5 puerta de salida|h tAbr .6 todo de golpe
i tCue .5 cucharita|i tTap .6 cuatro botellas|i tDos .8 dos dias|i tDec .7 una decima|i tRef .5 el refri|i tFri .9 fria/tibia|i tFra .5 Rhinox|j tNad .4 repaso|j tTat .5 Charlie|j tUlt .4 ultimo corcho|j tSus .6 suscribete"""
im = []
for r in P.replace("\n", "|").split("|"):
    m, v, d, tx = r.split(" ", 3)
    t = float(getattr(importlib.import_module("plano_" + m), v)) + float(d)
    b = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", V, "-frames:v", "1", "-vf", "scale=480:270", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    q = np.frombuffer(b, np.uint8).reshape(270, 480, 3).copy()
    cv2.rectangle(q, (0, 246), (480, 270), (0, 0, 0), -1)
    cv2.putText(q, f"{t:.1f}s {tx}", (6, 264), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA)
    im.append(q)
for h in range(0, len(im), 36):
    x = im[h:h + 36]
    while len(x) % 6: x.append(np.zeros_like(x[0]))
    cv2.imwrite(f"previews/promesas_{h // 36 + 1:02d}.jpg", np.vstack([np.hstack(x[i:i + 6]) for i in range(0, len(x), 6)]), [cv2.IMWRITE_JPEG_QUALITY, 84])
print(len(im), "promesas")
