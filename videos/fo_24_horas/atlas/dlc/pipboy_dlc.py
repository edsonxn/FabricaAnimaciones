# -*- coding: utf-8 -*-
"""Papel Pip-Boy de un DLC (mismo teñido que mapas/pipboy.py, sin repintar: sigue siendo el mapa original de la wiki).
  python videos/fo_nv_enemigos/atlas/dlc/pipboy_dlc.py zion      (zion_4k.jpg → zion_pip.jpg)
zion_4k.jpg = ×4 Real-ESRGAN de zion_original.png (Map:FNVHH de la wiki, ver ../../mapas/_fuentes.txt)."""
import os, sys
import cv2, numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "mapas"))   # fo_lugares_perturbadores: atlas/mapas
from pipboy import rampa
n = sys.argv[1]
im = cv2.imread(os.path.join(AQUI, f"{n}_4k.jpg"), cv2.IMREAD_COLOR)
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
# el mapa del DLC es más claro que el del Mojave: gamma para igualar su mediana (zion: 65 → 23 de 255, como mojave_6k)
g = g ** {"zion": 1.76, "sierra_madre": 1.37, "big_mt": 1.09, "divisoria": 3.4}.get(n, 1.0)   # medianas 15-dic: 44 · 28 · 141
g = np.clip((g - .02) / .9, 0, 1) ** .85
cv2.imwrite(os.path.join(AQUI, f"{n}_pip.jpg"), np.clip(rampa(g)[..., ::-1], 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
print(n, "ok")
