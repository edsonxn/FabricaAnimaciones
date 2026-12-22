# -*- coding: utf-8 -*-
"""Imágenes del reel: hoja 1 de la convocatoria 2027 SIN firmas ni pie (nada de nombres) y silueta de Inspector y La Arrolladora."""
import os, shutil, pymupdf
from PIL import Image
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = os.path.join(V, "fuente"); O = os.path.join(V, "..", "jch_feria_2027", "fuente")
p = pymupdf.open(os.path.join(F, "convocatoria_2027.pdf"))[0].get_pixmap(dpi=200); im = Image.frombytes("RGB", (p.width, p.height), p.samples)
k = p.width / 810; im = im.crop([int(k * x) for x in (18, 14, 698, 1144)]); im = im.resize((1360, int(im.height * 1360 / im.width))); im.save(os.path.join(F, "convoca.jpg"), quality=92)
os.makedirs(os.path.join(F, "sil"), exist_ok=True)
for n in ("s21", "s28"): shutil.copy(os.path.join(O, "sil", n + ".png"), os.path.join(F, "sil", n + ".png"))
print(im.size)
