# -*- coding: utf-8 -*-
"""Respaldo (31-dic): donde YouTube no dejó bajar el clip propio, entra un tramo REAL de la misma zona ya bajado para wow_premios_viaje o
wow_oro_1_30 (mirados en previews/prestados.jpg). Solo se usa en frases SIN clip propio: correr después de _cortar.py y antes de _colocar.py.
  python _prestados.py"""
import json, os, shutil, subprocess
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
from _plan_clips import ANCLAS
V, O = "../wow_premios_viaje", "../wow_oro_1_30"
# frase: [(carpeta, escena, desde, hasta, qué se ve)]
P = {
    "p9_5": [(V, 75, 0, 4.3, "La playa del sur de Tanaris y el mar")], "p9_6": [(V, 75, 4.3, 8.7, "El mar de Tanaris desde la playa")],
    "p8_0": [(V, 17, 0, 7.8, "Praderas de Mulgore al atardecer")], "p8_1": [(O, 16, 0, 5, "Un tauren en Mulgore")],
    "p8_2": [(O, 1, 0, 5, "Un tauren camina por Mulgore")], "p8_4": [(O, 1, 5, 10, "Sigue por Mulgore")],
    "p8_5": [(O, 16, 5, 10, "Mulgore, con bestias al fondo")],
    "p7_0": [(V, 2, 0, 4.8, "El camino empedrado del Monte Hyjal")], "p7_3": [(V, 88, 0, 4.8, "Cresta del Monte Hyjal")],
    "p7_5": [(V, 88, 4.8, 9.6, "Baja del Monte Hyjal")],
    "p6_1": [(O, 152, 0, 5, "La excavación de Bael Modan"), (O, 153, 0, 4.4, "Los andamios de Bael Modan")],
    "p6_2": [(O, 154, 0, 6.6, "Bael Modan, entre los enanos caídos")], "p6_3": [(O, 156, 0, 5.5, "Saquea en Bael Modan"), (O, 159, 0, 5, "Pelea en Bael Modan")],
    "p6_4": [(O, 160, 0, 6, "La obra de Bael Modan")], "p2_4": [(V, 76, 0, 8.5, "Vista Eterna, en Cuna del Invierno")],
}
d = json.load(open("bodega/indice.json", encoding="utf-8"))
C = [c for c in d["clips"] if not c.get("prestado")]; propios = {c["frase"] for c in C}; n = 0
for fr, L in P.items():
    if fr in propios: continue
    for k, (car, esc, a, b, ve) in enumerate(L, 1):
        if fr in ANCLAS: k = min(k, len(ANCLAS[fr]))
        s = f"scene-{esc:03d}"; f = json.load(open(f"{car}/fuentes.json", encoding="utf-8")).get(s, {}); o = f"{fr}_9{k}.mp4"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(a), "-i", f"{car}/medios/{s}.mp4", "-t", str(b - a), "-an", "-c:v", "libx264", "-crf", "16",
                        "-preset", "veryfast", "-vf", "scale=1920:1080,fps=30,setsar=1", "bodega/" + o], check=True)
        ini = float(f.get("desde") or 0) + a
        C.append(dict(archivo=o, frase=fr, n=k, video=f.get("video") or f"{car[3:]}:{s}", canal=f.get("canal") or "", titulo=f"{car[3:]} {s}", ini=ini, fin=ini + b - a,
                      dur=b - a, alto_original="1080", se_ve=ve, recorte=[0, 0, 1, 1], prestado=True)); n += 1
d["clips"] = C; json.dump(d, open("bodega/indice.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("prestados", n, "· frases con clip", len({c["frase"] for c in C}))
