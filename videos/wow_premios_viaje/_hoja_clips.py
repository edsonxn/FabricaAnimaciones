# -*- coding: utf-8 -*-
"""hoja de clips: 3 cuadros (inicio/medio/fin de lo que SE VE) por escena.  python _hoja_clips.py salida.jpg scene-028 scene-033 …"""
import json, os, sys, cv2, numpy as np
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b = json.load(open("busquedas.json", encoding="utf-8")); b = b if isinstance(b, dict) else {x["id"]: x for x in b}
B = {x["id"]: x for x in json.load(open("beats.json", encoding="utf-8"))}
def fila(k):
    v = b[k].get("_ver", [B[k]["t0"], B[k]["t1"]]); o = B[k]["t0"]; r = []
    c = cv2.VideoCapture(f"medios/{k}.mp4")
    for t in (v[0] + .15, (v[0] + v[1]) / 2, v[1] - .25):
        c.set(cv2.CAP_PROP_POS_MSEC, max(0, t - o) * 1000); ok, im = c.read()
        im = cv2.resize(im, (424, 238), interpolation=cv2.INTER_AREA) if ok else np.zeros((238, 424, 3), np.uint8)
        cv2.putText(im, f"{k[6:]} {b[k].get('_frase','copia')} {t:.0f}s", (5, 16), 0, .5, (0, 255, 255), 1); r.append(im)
    return np.hstack(r)
with ThreadPoolExecutor(6) as ex: F = list(ex.map(fila, sys.argv[2:]))
F += [np.zeros_like(F[0])] * (len(F) % 2); n = len(F) // 2
cv2.imwrite(sys.argv[1], np.hstack([np.vstack(F[:n]), np.vstack(F[n:])]), [1, 85])
