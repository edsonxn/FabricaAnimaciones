# -*- coding: utf-8 -*-
"""Prepara el material REAL del informe (correr una vez desde videos/informe_fabrica):
  img/miniatura.jpg        miniatura de wow_ajustes_macros
  img/clips_tiles.png      190 fotogramas (uno por clip de medios/) en rejilla 19x10 de 96x54
  datos_contexto.json      tamaño del «cuaderno» (contexto) de Claude jefe en cada paso, con hora (min desde las 08:00)"""
import datetime as dt
import glob
import json
import os
import shutil

import cv2
import numpy as np

SRC = "../wow_ajustes_macros"
os.makedirs("img", exist_ok=True)
shutil.copy(os.path.join(SRC, "salida", "miniatura.jpg"), "img/miniatura.jpg")

# ---------------------------------------------------------------- mosaico de clips
vids = sorted(f for f in glob.glob(os.path.join(SRC, "medios", "**", "*"), recursive=True)
              if f.lower().endswith((".mp4", ".webm", ".mkv", ".mov")) and "overgear" not in f.lower())
tiles = []
for f in vids:
    cap = cv2.VideoCapture(f)
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, int(n * 0.35)))
    ok, fr = cap.read()
    cap.release()
    if ok and fr is not None and fr.mean() > 18 and fr.std() > 28:
        tiles.append(cv2.resize(fr, (96, 54), interpolation=cv2.INTER_AREA))
    if len(tiles) >= 190:
        break
print("videos:", len(vids), "fotogramas:", len(tiles))
while len(tiles) < 190:
    tiles.append(tiles[len(tiles) % max(1, len(tiles))])
rej = np.zeros((10 * 54, 19 * 96, 3), np.uint8)
for i, t in enumerate(tiles[:190]):
    r, c = divmod(i, 19)
    rej[r * 54:(r + 1) * 54, c * 96:(c + 1) * 96] = t
cv2.imwrite("img/clips_tiles.png", rej)

# ---------------------------------------------------------------- cuaderno (contexto por paso)
P = os.path.expanduser(r"~\.claude\projects\C--FabricaAnimaciones")
SID = "e7f04db1-2c83-4145-b811-884202b579c7"
seen, serie = set(), []
for line in open(os.path.join(P, SID + ".jsonl"), encoding="utf-8", errors="ignore"):
    try:
        d = json.loads(line)
    except Exception:
        continue
    if d.get("type") != "assistant":
        continue
    m = d["message"]
    u = m.get("usage")
    if not u or m.get("id") in seen:
        continue
    seen.add(m.get("id"))
    t = dt.datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00")) - dt.timedelta(hours=6)
    ctx = u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
    serie.append([round((t.hour - 8) * 60 + t.minute + t.second / 60, 2), ctx])
json.dump(serie, open("datos_contexto.json", "w"))
print("pasos:", len(serie), "máx:", max(c for _, c in serie))
