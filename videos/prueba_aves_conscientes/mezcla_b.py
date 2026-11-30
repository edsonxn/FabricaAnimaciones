# -*- coding: utf-8 -*-
"""Mezcla de la muestra B «El coleccionista» (tiempo de video = tiempo de historia; solo se dibuja a 15 cps)."""
import os
import subprocess
from comun import mezclar, SAL

S = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx")
f = lambda n: os.path.join(S, n + ".mp3")
MUS = r"E:\FabricaAnimaciones\musica_biblioteca\videollamada_falsa__lyria_tramo2.mp3"
ALETEO = "wow_estofado_poniente__aleteo.mp3"
CAW_A, CAW_B = "atrim=0:0.62,asetpts=PTS-STARTPTS", "atrim=1.08:1.68,asetpts=PTS-STARTPTS"

mudo = os.path.join(SAL, "c_b_cuervo_mudo.mp4")
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mudo],
                           capture_output=True, text=True).stdout)
pistas = [
    (f("tarde"), 0, -11, f"afade=t=in:d=0.6,afade=t=out:st={dur - 0.8}:d=0.8"),
    (MUS, 0, -15, f"afade=t=in:d=1.0,afade=t=out:st={dur - 1.2}:d=1.2"),
    (ALETEO, 1.55, -7, ""),
    (f("cable"), 2.12, -6, ""),
    (f("aterriza"), 2.2, -5, ""),
    (f("pupila"), 4.05, -6, ""),
    (f("brillo"), 4.1, -2, ""),
    (ALETEO, 5.05, -10, "atrim=0:1.0"),
    (f("aterriza"), 6.0, -5, ""),
    (f("picoteo"), 6.3, -9, "atrim=0:0.12"),
    (f("picoteo"), 6.65, -9, "atrim=0:0.12"),
    (f("picoteo"), 8.15, -4, "atrim=0:0.25"),
    (f("clink"), 8.24, -3, ""),
    (ALETEO, 9.05, -4, ""),
    (f("aterriza"), 10.15, -4, ""),
    (f("clink"), 10.78, -2, ""),
    (f("tesoro"), 10.8, -13, "atrim=0:0.9,afade=t=out:st=0.6:d=0.3"),
    (f("brillo"), 10.95, -7, ""),
    (f("graznido"), 11.35, -2, CAW_A),
    (f("graznido"), 11.85, -3, CAW_B),
    (f("graznido"), 12.6, 0, CAW_A + ",asetrate=44100*1.05,aresample=44100"),
    (f("campana"), 12.85, -11, ""),
]
mezclar(mudo, os.path.join(SAL, "c_b_cuervo.mp4"), pistas, dur)
print("ok", dur)
