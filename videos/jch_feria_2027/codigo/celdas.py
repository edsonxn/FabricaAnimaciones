# -*- coding: utf-8 -*-
"""Recorta las 16 celdas del cartel oficial (con fecha y letrero) → fuente/celdas/cNN.png. Coordenadas sobre 1636x2048."""
import os
from PIL import Image
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CELDAS = {16: (78, 415, 432, 748), 17: (452, 440, 808, 748), 18: (812, 440, 1168, 748), 19: (1176, 415, 1530, 748),
          20: (95, 765, 434, 1122), 21: (408, 755, 872, 1122), 22: (836, 755, 1182, 1122), 23: (1205, 775, 1542, 1122),
          24: (72, 1142, 466, 1486), 25: (476, 1140, 828, 1486), 26: (792, 1186, 1208, 1486), 27: (1208, 1182, 1548, 1486),
          28: (52, 1500, 438, 1826), 29: (468, 1495, 828, 1826), 30: (848, 1500, 1192, 1826), 31: (1162, 1532, 1562, 1826)}
if __name__ == "__main__":
    im = Image.open(os.path.join(V, "fuente", "fb", "cartel_oficial.jpg")).convert("RGB")
    H = Image.new("RGB", (4 * 330, 4 * 330))
    for i, (d, b) in enumerate(CELDAS.items()):
        c = im.crop(b); c.save(os.path.join(V, "fuente", "celdas", f"c{d}.png")); c.thumbnail((326, 326)); H.paste(c, (i % 4 * 330, i // 4 * 330))
    H.save(os.path.join(V, "previews", "celdas.jpg"), quality=88)
