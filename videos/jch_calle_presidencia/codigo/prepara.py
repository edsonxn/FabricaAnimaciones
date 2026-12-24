# -*- coding: utf-8 -*-
"""Página 20 del plan urbano (recorte del párrafo real del bacheo) para la escena `plan`."""
import os, pymupdf
from PIL import Image
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = pymupdf.open(os.path.join(V, "fuente", "plan_urbano_juchipila.pdf"))[19]
x = p.get_pixmap(dpi=300, clip=pymupdf.Rect(70, 58, 542, 330)); im = Image.frombytes("RGB", (x.width, x.height), x.samples)
im.save(os.path.join(V, "fuente", "plan_p20.jpg"), quality=93); print(im.size)
