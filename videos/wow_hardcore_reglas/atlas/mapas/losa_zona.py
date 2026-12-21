# -*- coding: utf-8 -*-
"""Textura de losa de UNA zona (capaLosa usa UV = coordenadas del MUNDO): el mundo a 8k con el mapa M de la zona
(zonas4k/<m>.jpg, recortado por su máscara) llenando el rectángulo [u0,v0,u1,v1] (+6 % de bisel). Generaliza losa_elwynn.py.
  PYTHONUTF8=1 python videos/wow_hardcore_reglas/atlas/mapas/losa_zona.py <nombre> <mapaM> u0 v0 u1 v1 [px py ...]
→ mapas/mundo_losa_<nombre>_8k.jpg; con px py (fracción 0-1 del mapa M ENTERO, como se ve en zonas4k) imprime su (u, v) del mundo."""
import os, sys
from PIL import Image
AQ = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQ, *[".."] * 4))
K = os.path.join(RAIZ, "videos/_kit_atlas3d/mapas")
nom, mm = sys.argv[1], sys.argv[2]; u0, v0, u1, v1 = map(float, sys.argv[3:7]); pts = list(map(float, sys.argv[7:]))
W, H = 8192, 5464
zm = Image.open(os.path.join(K, f"zonas4k/{mm}.jpg")).convert("RGB")
mk = Image.open(os.path.join(K, f"zonas4k/{mm}_mascara.png")).convert("L")
bb = mk.point(lambda x: 255 if x > 128 else 0).getbbox(); ZW, ZH = zm.size
x0, y0, x1, y1 = u0 * W, v0 * H, u1 * W, v1 * H
m = .06; dx, dy = (x1 - x0) * m, (y1 - y0) * m
x0, y0, x1, y1 = int(x0 - dx), int(y0 - dy), int(x1 + dx), int(y1 + dy)
for i in range(0, len(pts), 2):                       # punto del mapa M → mundo
    px, py = pts[i] * ZW, pts[i + 1] * ZH
    print("punto", pts[i], pts[i + 1], "→ uv", round((x0 + (px - bb[0]) / (bb[2] - bb[0]) * (x1 - x0)) / W, 4),
          round((y0 + (py - bb[1]) / (bb[3] - bb[1]) * (y1 - y0)) / H, 4))
dst = os.path.join(AQ, f"mundo_losa_{nom}_8k.jpg")
if not os.path.exists(dst) or "--forzar" in sys.argv:
    mundo = Image.open(os.path.join(K, "mundo/azeroth_mundo_4k.jpg")).convert("RGB").resize((W, H), Image.LANCZOS)
    mundo.paste(zm.crop(bb).resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))
    mundo.save(dst, quality=90)
    mundo.crop((x0 - 200, y0 - 200, x1 + 200, y1 + 200)).resize(((x1 - x0 + 400) // 2, (y1 - y0 + 400) // 2)).save(os.path.join(AQ, f"_losa_{nom}_check.jpg"), quality=80)
print("ok", bb, (x0, y0, x1, y1))
