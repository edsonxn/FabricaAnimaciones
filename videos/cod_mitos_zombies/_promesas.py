# -*- coding: utf-8 -*-
"""Hoja de PROMESAS VISUALES de cod_mitos_zombies (regla 5-nov-2026): un cuadro del clip de cada beat que tiene que enseñar lo que
dice la voz -> previews/promesas_01.jpg (la tabla de promesas.md lleva el mismo número). python _promesas.py"""
import json
import os
import subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
P = [  # (beat, segundo dentro del clip, rótulo) — cod_mitos_zombies 12-dic-2026
    ("scene-002", 3, "1 telefono/Five intro"),
    ("scene-004", 3, "2 Kino der Toten"),
    ("scene-006", 3, "3 p20 Wunderwaffe"),
    ("scene-011", 3, "4 p19 Five Pentagono"),
    ("scene-013", 3, "5 p19 sala de guerra"),
    ("scene-015", 3, "6 p18 Shi No Numa"),
    ("scene-018", 3, "7 p18 monos"),
    ("scene-020", 3, "8 p17 nevera TranZit"),
    ("scene-023", 3, "9 p16 TranZit"),
    ("scene-025", 3, "10 p16 bus"),
    ("scene-028", 3, "11 p15 GAME OVER Buried"),
    ("scene-032", 3, "12 p14 Double Tap"),
    ("scene-035", 3, "13 p13 Deadshot"),
    ("scene-038", 3, "14 p13 Deadshot Ascension"),
    ("scene-039", 3, "15 p12"),
    ("scene-044", 3, "16 p11 escalera Kino"),
    ("scene-049", 3, "17 p10 Die Rise PhD"),
    ("scene-052", 3, "18 p09 FEAR"),
    ("scene-056", 3, "19 p08 Der Riese 2008"),
    ("scene-058", 3, "20 p08 Luna"),
    ("scene-064", 3, "21 p07 Olympia"),
    ("scene-068", 3, "22 p06 osito"),
    ("scene-070", 3, "23 p06 caja Shi No Numa"),
    ("scene-075", 3, "24 p05 perro"),
    ("scene-079", 3, "25 p04 Nuketown"),
    ("scene-081", 3, "26 p04 Alpha Omega"),
    ("scene-084", 3, "27 p03 telefono rojo"),
    ("scene-085", 3, "28 p03 telefono BO3"),
    ("scene-087", 3, "29 p02 salida Kino"),
    ("scene-089", 3, "30 p02 GAME OVER 50"),
    ("scene-093", 3, "31 p01 ronda 163"),
    ("scene-097", 3, "32 p01b Black Ops 3"),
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
