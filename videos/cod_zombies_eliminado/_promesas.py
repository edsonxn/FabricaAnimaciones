# -*- coding: utf-8 -*-
"""Hoja de PROMESAS VISUALES de cod_zombies_eliminado (regla 5-nov-2026): un cuadro del clip de cada beat que tiene que enseñar lo que
dice la voz -> previews/promesas_01.jpg (la tabla de promesas.md lleva el mismo número). python _promesas.py"""
import json
import os
import subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
P = [  # (beat, segundo dentro del clip, rótulo) — cod_zombies_eliminado 29-nov-2026
    ("scene-002", 3, "1 Verruckt con Jet Gun"), ("scene-008", 3, "2 textura Amm-O-Matic"), ("scene-010", 3, "3 Nikolai cita"),
    ("scene-015", 3, "4 Sabertooth"), ("scene-019", 3, "5 Fire Sale Kino"), ("scene-026", 3, "6 Avogadro en Blackout"),
    ("scene-031", 3, "7 codigo del cohete"), ("scene-035", 3, "8 Five Pentagono"), ("scene-042", 3, "9 el Ingeniero"),
    ("scene-044", 3, "10 Dead Ops Arcade"), ("scene-046", 3, "11 piramide BO7"), ("scene-053", 3, "12 defensa de torres"),
    ("scene-054", 3, "13 menu de torretas"), ("scene-057", 3, "14 Town sin lava"), ("scene-061", 3, "15 Mob alfa"),
    ("scene-063", 3, "16 New Industries"), ("scene-066", 3, "17 MW zombies cancelado"), ("scene-070", 3, "18 sala Voyage"),
    ("scene-075", 3, "19 Ojo de Apofis"), ("scene-078", 3, "20 Der Wunderfizz dev"), ("scene-079", 3, "21 Outbreak zonas"),
    ("scene-084", 3, "22 catacumbas"), ("scene-085", 3, "23 Moon"), ("scene-090", 3, "24 Origins pueblo"),
    ("scene-092", 3, "25 casas bajo tormenta"), ("scene-095", 3, "26 build filtrada"), ("scene-096", 2, "27 Verruckt Jet Gun"),
    ("scene-096", 6, "28 Nacht Ballista"), ("scene-097", 2, "29 caja Der Riese"), ("scene-097", 6, "30 Five tiza"),
    ("scene-098", 2, "31 Moon HUD BO2"), ("scene-101", 3, "32 Origins torre"),
]
if __name__ == "__main__":
    tmp = os.path.join(AQUI, "previews", "_prom")
    os.makedirs(tmp, exist_ok=True)
    fs = []
    for i, (b, s, r) in enumerate(P):
        out = os.path.join(tmp, f"{i:02d}.jpg")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(s), "-i", os.path.join(AQUI, "medios", b + ".mp4"), "-frames:v", "1",
                        "-vf", f"scale=384:216,drawbox=y=186:w=384:h=30:color=black@0.7:t=fill,"
                               f"drawtext=text='{b[-3:]} {r}':x=6:y=192:fontsize=18:fontcolor=white", out], check=True)
        fs.append(out)
    args = sum([["-i", f] for f in fs], [])
    n = len(fs)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args, "-filter_complex",
                    "".join(f"[{k}]" for k in range(n)) + f"xstack=inputs={n}:grid=8x4", os.path.join(AQUI, "previews", "promesas_01.jpg")],
                   check=True)
    print("previews/promesas_01.jpg", n)
