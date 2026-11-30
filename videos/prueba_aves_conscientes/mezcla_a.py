# -*- coding: utf-8 -*-
"""Mezcla de la muestra A (los tiempos del guion están en tiempo de HISTORIA; v() los pasa a tiempo de video)."""
import os
import subprocess
from comun import mezclar, SAL

S = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx")
f = lambda n: os.path.join(S, n + ".mp3")
MUS = r"E:\FabricaAnimaciones\musica_biblioteca\cinco_bichos__lyria_tramo3.mp3"


def v(s):
    return s if s < 5.70 else (5.70 + (s - 5.70) / 0.35 if s < 6.40 else s + 1.3)


mudo = os.path.join(SAL, "c_a_toon_mudo.mp4")
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mudo],
                           capture_output=True, text=True).stdout)
pistas = [
    ("llamada_domingo__plaza.mp3", 0, -9, ""),
    (MUS, 0, -13, "atrim=0:5.7,afade=t=in:d=0.3,afade=t=out:st=5.6:d=0.08"),
    (MUS, v(12.95), -14, "atrim=start=40:end=44,asetpts=PTS-STARTPTS,afade=t=in:d=0.8"),
    (f("pasos"), 0, -13, "afade=t=out:st=3.0:d=1.0"),
    (f("coo_1"), 0.4, -4, ""),
    (f("picoteo"), 2.33, -7, "atrim=0:0.35"),
    (f("coo_2"), v(3.35), -3, ""),
    (f("pupila"), v(3.62), -7, ""),
    (f("patitas"), v(4.25), -4, ""),
    (f("caida"), v(5.2), -3, ""),
    (f("pisoton"), v(5.70), 0, "asetrate=48000*0.72,aresample=48000"),
    ("wow_estofado_poniente__aleteo.mp3", v(5.72), -6, "asetrate=48000*0.6,aresample=48000"),
    (f("aterriza"), v(6.40), -4, ""),
    (f("pluma"), v(8.35), -1, ""),
    (f("caida"), v(9.3), -10, "areverse"),
    (f("parvada_llega"), v(9.95), -3, ""),
    (f("picoteo"), v(10.9), -6, ""),
    (f("tic_ojo"), v(10.95), -3, ""),
    (f("nino"), v(11.3), -4, ""),
    (f("despegue"), v(11.85), -1, ""),
    (f("picoteo"), v(14.05), -6, "atrim=0:1.2"),
    (f("coo_feliz"), v(14.15), -3, ""),
]
mezclar(mudo, os.path.join(SAL, "c_a_toon.mp4"), pistas, dur)
print("ok", dur)
