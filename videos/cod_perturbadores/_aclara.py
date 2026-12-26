# -*- coding: utf-8 -*-
"""Aclara (gamma, sin quemar luces) los clips demasiado oscuros. Correr DESPUÉS de `bajar`/_compuestos.py; no repite un clip ya aclarado.
python _aclara.py [--seco]"""
import json, os, subprocess, sys
import cv2, numpy as np
from concurrent.futures import ThreadPoolExecutor
NO = {"scene-043", "scene-044"}                       # aquí la oscuridad ES el secreto
REG = "medios/_aclarados.json"; reg = json.load(open(REG)) if os.path.exists(REG) else {}
def mide(b):
    c = cv2.VideoCapture(f"medios/{b['id']}.mp4"); q = []
    for k in range(6):
        c.set(cv2.CAP_PROP_POS_MSEC, 1000 * (b["t1"] - b["t0"]) * (k + .5) / 6); ok, f = c.read()
        if ok: q.append(cv2.cvtColor(cv2.resize(f, (320, 180)), cv2.COLOR_BGR2GRAY).astype("f4") / 255)
    return np.concatenate(q)
def uno(b):
    r = f"medios/{b['id']}.mp4"
    if b["id"] in NO or reg.get(b["id"]) == os.path.getmtime(r): return None
    g = mide(b); m0 = float(g.mean()); meta = .22 if b["t0"] < 90 else .18
    if m0 >= meta - .03: return None
    k = 1.0
    while k < 1.7 and float((g ** (1 / k)).mean()) < meta: k += .05
    if "--seco" not in sys.argv:
        t = f"medios/_a_{b['id']}.mp4"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "3", "-i", r, "-vf", f"hqdn3d=2:1.5:3:3,eq=gamma={k:.2f}:contrast=1.04:saturation={1 + (k - 1) * .3:.2f}", "-an",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", t], check=True)
        os.replace(t, r); reg[b["id"]] = os.path.getmtime(r)
    return f"{b['id']} luz {m0:.2f} → gamma {k:.2f}"
with ThreadPoolExecutor(3) as ex: L = [x for x in ex.map(uno, json.load(open("beats.json", encoding="utf-8"))) if x]
if "--seco" not in sys.argv: json.dump(reg, open(REG, "w"))
print("\n".join(L)); print(len(L), "clips")
