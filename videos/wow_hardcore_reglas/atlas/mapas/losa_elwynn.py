# -*- coding: utf-8 -*-
"""Textura de la losa de Elwynn (capaLosa usa UV = coordenadas del MUNDO): el mapa del mundo a 8k con el mapa M de Elwynn
(zonas4k/elwynn.jpg, recorte por su máscara) encajado en el rectángulo del polígono de Elwynn de zonas_mundo.json.
  PYTHONUTF8=1 python videos/wow_hardcore_reglas/atlas/mapas/losa_elwynn.py  → mapas/mundo_losa_elwynn_8k.jpg"""
import json, os
import numpy as np
from PIL import Image, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQ, *[".."] * 4))
K = os.path.join(RAIZ, "videos/_kit_atlas3d/mapas")
W, H = 8192, 5464
mundo = Image.open(os.path.join(K, "mundo/azeroth_mundo_4k.jpg")).convert("RGB").resize((W, H), Image.LANCZOS)
zm = Image.open(os.path.join(K, "zonas4k/elwynn.jpg")).convert("RGB")
mk = Image.open(os.path.join(K, "zonas4k/elwynn_mascara.png")).convert("L")
bb = mk.point(lambda x: 255 if x > 128 else 0).getbbox()
zm, mk = zm.crop(bb), mk.crop(bb)
pol = json.load(open(os.path.join(AQ, "zonas_mundo.json"), encoding="utf-8"))["elwynn"]["poligono"]
us, vs = [p[0] for p in pol], [p[1] for p in pol]
x0, y0, x1, y1 = int(min(us) * W), int(min(vs) * H), int(max(us) * W), int(max(vs) * H)
# la losa (polígono) recorta: aquí el mapa M LLENA el rectángulo del polígono (con 6 % de sobra para el bisel)
m = .06; dx, dy = int((x1 - x0) * m), int((y1 - y0) * m)
x0, y0, x1, y1 = x0 - dx, y0 - dy, x1 + dx, y1 + dy
mundo.paste(zm.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))
mundo.save(os.path.join(AQ, "mundo_losa_elwynn_8k.jpg"), quality=90)
mundo.crop((x0 - 200, y0 - 200, x1 + 200, y1 + 200)).save(os.path.join(AQ, "_losa_elwynn_check.jpg"), quality=80)
print("ok", bb, (x0, y0, x1, y1))
