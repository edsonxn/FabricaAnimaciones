# -*- coding: utf-8 -*-
"""Siluetas de los artistas del cartel oficial (sin fondo) para el kit face3d. Entra el cartel reescalado; todo en CPU.
python codigo/siluetas.py → fuente/sil/sNN.png + previews/siluetas.jpg"""
import os, sys
import numpy as np
from PIL import Image
from rembg import new_session, remove
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(V, "codigo"))
from celdas import CELDAS
# parte de la celda donde esta la persona (sin fecha ni letrero), en coordenadas del cartel 1636x2048
GENTE = {16: (160, 415, 425, 660), 18: (850, 435, 1165, 670), 19: (1235, 415, 1480, 600), 20: (140, 765, 400, 1030),
         21: (462, 755, 872, 985), 22: (905, 755, 1172, 1060), 23: (1275, 775, 1475, 1030), 24: (76, 1190, 460, 1375),
         25: (535, 1140, 785, 1400), 26: (840, 1200, 1208, 1392), 27: (1255, 1215, 1548, 1392), 28: (105, 1510, 432, 1735),
         29: (545, 1495, 750, 1680), 30: (915, 1500, 1080, 1735), 31: (1205, 1530, 1560, 1700)}
im = Image.open(os.path.join(V, "fuente", "cartel_x.jpg")).convert("RGB"); k = im.width / 1636
s = new_session("isnet-general-use", providers=["CPUExecutionProvider"])
os.makedirs(os.path.join(V, "fuente", "sil"), exist_ok=True)
H = Image.new("RGB", (5 * 330, 3 * 330), (40, 160, 90))
for i, (d, b) in enumerate(GENTE.items()):
    c = im.crop(tuple(int(x * k) for x in b)); r = remove(c, session=s, post_process_mask=True)
    r.save(os.path.join(V, "fuente", "sil", f"s{d}.png")); m = r.copy(); m.thumbnail((326, 326)); H.paste(m, (i % 5 * 330, i // 5 * 330), m)
H.save(os.path.join(V, "previews", "siluetas.jpg"), quality=88); print("siluetas", len(GENTE))
