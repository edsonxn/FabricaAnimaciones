# -*- coding: utf-8 -*-
"""La cala de noche por la portilla del camarote (30-dic): detrás del hueco hay una tapa lisa del modelo (relleno_7, x 6.6) y se veía negro. python portilla_noche.py → set/portilla_noche.glb
Lámina en x = 0 que mira hacia -x (adentro del cuarto): 2.6 de ancho en z, 2.3 de alto desde y = 0. La imagen es la boca de la cala de `canon` (nuestra), sin la antorcha."""
import os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A]
import numpy as np
from PIL import Image, ImageFilter
from sets1 import nuevo
OB = tuple(map(int, os.environ["OB"].split(","))) if "OB" in os.environ else None; s, v = nuevo(); im = Image.open(A + "/previews/d__t11_canon/a3d__t11_canon_410.60.jpg").convert("RGB").crop(OB or (1310, 14, 1904, 540)).filter(ImageFilter.GaussianBlur(1.2)).resize((1024, 906), Image.LANCZOS)
i = s.textura(im, "portilla_noche", 1.); m = s.J["materials"][i]; F = float(os.environ.get("F", .34)); m.update(emissiveFactor=[F, F, F], emissiveTexture=dict(index=m["pbrMetallicRoughness"]["baseColorTexture"]["index"]), doubleSided=True); m["pbrMetallicRoughness"]["baseColorFactor"] = [0, 0, 0, 1]
P = np.array([[0, 0, 1.3], [0, 0, -1.3], [0, 2.3, -1.3], [0, 2.3, 1.3]]); s.malla(P, np.tile((-1., 0, 0), (4, 1)), np.array([[1, 1.], [0, 1], [0, 0], [1, 0]]), np.array([[0, 2, 1], [0, 3, 2]]), i, "portilla_noche")
s.guarda(A + "/set/portilla_noche" + ("_ob" if OB else "") + ".glb")      # OB="x0,y0,x1,y1" → portilla_noche_ob: para el plano que la mira a 42° (la luna salía de huevo)
