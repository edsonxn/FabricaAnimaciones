# -*- coding: utf-8 -*-
"""hoja del reparto en CPU: python -X utf8 atlas/catalogo.py <salida.jpg> nombre:clip:t:giro …"""
import os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); os.chdir(RAIZ); sys.path.insert(0, "nucleo/atlas3d/bethesda")
import actor as A
from PIL import Image, ImageDraw
S = 330; L = sys.argv[2:]; C = 6; F = (len(L) + C - 1) // C; H = Image.new("RGB", (C * S, F * (S + 16)), "#6d7a70"); d = ImageDraw.Draw(H)
for i, q in enumerate(L):
    n, c, t, g = q.split(":"); im = A.pinta(f"videos/_kit_atlas3d/modelos_tes/a_{n}.glb", c, float(t), float(g), px=S, ss=1); x, y = i % C * S, i // C * (S + 16); H.paste(im, (x + (S - im.width) // 2, y + 14 + (S - im.height)), im); d.text((x + 4, y + 2), q, fill="#fff")
H.save(sys.argv[1], quality=88)
