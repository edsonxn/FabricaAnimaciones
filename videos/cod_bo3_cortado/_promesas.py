# -*- coding: utf-8 -*-
"""Hoja de PROMESAS VISUALES de cod_bo3_cortado (regla 5-nov-2026): un cuadro del clip de cada beat que tiene que enseñar lo que
dice la voz -> previews/promesas_01.jpg (la tabla de promesas.md lleva el mismo número). python _promesas.py"""
import json
import os
import subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
P = [  # (beat, segundo dentro del clip, rótulo) — cod_bo3_cortado 9-dic-2026
    ("scene-001", 3, "1 Siervo Apoticon en mano"),
    ("scene-002", 3, "2 Siervo disparando"),
    ("scene-003", 3, "3 Morg City caja"),
    ("scene-007", 3, "4 Shadows of Evil"),
    ("scene-010", 3, "5 Morg City"),
    ("scene-016", 3, "6 Lil Arnie granada"),
    ("scene-020", 3, "7 Gorod Krovi"),
    ("scene-021", 3, "8 Revelations"),
    ("scene-023", 3, "9 menu pre-alfa dificultades"),
    ("scene-024", 3, "10 menu trajes pre-alfa"),
    ("scene-026", 3, "11 Pack-a-Punch municion"),
    ("scene-033", 3, "12 jardin Zetsubou"),
    ("scene-037", 3, "13 Der Eisendrache"),
    ("scene-039", 3, "14 castillo del inicio"),
    ("scene-041", 3, "15 pilones del PaP"),
    ("scene-045", 3, "16 Kino der Toten"),
    ("scene-046", 3, "17 Revelations"),
    ("scene-048", 3, "18 Revelations cielo"),
    ("scene-050", 3, "19 Gorod Krovi"),
    ("scene-052", 3, "20 dragon de Gorod Krovi"),
    ("scene-056", 3, "21 Revelations gallina"),
    ("scene-060", 3, "22 Revelations"),
    ("scene-061", 3, "23 escudo Gorod Krovi"),
    ("scene-063", 3, "24 Nightmares"),
    ("scene-065", 3, "25 aranas Zetsubou"),
    ("scene-066", 3, "26 arana madre"),
    ("scene-069", 3, "27 arco de Der Eisendrache"),
    ("scene-075", 3, "28 Revelations Kino oscuro"),
    ("scene-081", 3, "29 alfa con barreras"),
    ("scene-082", 3, "30 Hombre Sombra"),
    ("scene-083", 3, "31 Hombre Sombra gigante"),
    ("scene-087", 3, "32 Gorod Krovi mech"),
    ("scene-090", 3, "33 jefe mech de Nikolai"),
    ("scene-091", 3, "34 Siervo Apoticon"),
    ("scene-092", 3, "35 Siervo habla"),
    ("scene-096", 3, "36 corazon de Margwa"),
    ("scene-098", 3, "37 Kino de Wii"),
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
