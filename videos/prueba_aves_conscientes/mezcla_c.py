# -*- coding: utf-8 -*-
"""Mezcla de la muestra C «Nivel 1-1» (todo 8-bit sintetizado en sonido_c.py + el canto real del zanate)."""
import os
import subprocess
from comun import mezclar, SAL

S = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx")
w = lambda n: os.path.join(S, n + ".wav")
mudo = os.path.join(SAL, "c_c_zanate_mudo.mp4")
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mudo],
                           capture_output=True, text=True).stdout)
pistas = [
    (w("c_inicio"), 0.15, -4, ""),
    (w("c_musica"), 1.45, -5, "atrim=0:9.85,afade=t=out:st=9.55:d=0.3"),
    (w("c_pico"), 2.42, -4, ""), (w("c_moneda"), 2.45, -6, ""),
    (w("c_pico"), 3.27, -4, ""), (w("c_moneda"), 3.3, -6, ""),
    (w("c_salto"), 4.65, -6, ""), (w("c_salto"), 5.2, -6, ""),
    (w("c_boing"), 5.75, -3, ""), (w("c_power"), 6.12, -5, ""),
    (w("c_motor"), 6.45, -4, ""),
    (w("c_agacha"), 7.76, -4, ""), (w("c_cien"), 8.48, -5, ""),
    (w("c_salto"), 8.85, -6, ""),
    (w("c_pico"), 10.0, -3, ""), (w("c_bonus"), 10.04, -4, ""),
    (w("c_salto"), 10.42, -6, ""), (w("c_plaf"), 10.62, -1, ""),
    (w("c_victoria"), 11.3, -3, ""),
    (os.path.join(S, "zanate.mp3"), 11.65, 0, "atrim=0:1.4,afade=t=out:st=1.25:d=0.15"),
    (w("c_pierde"), 13.0, -3, ""),
]
mezclar(mudo, os.path.join(SAL, "c_c_zanate.mp4"), pistas, dur)
print("ok", dur)
