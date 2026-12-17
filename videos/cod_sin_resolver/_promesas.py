# -*- coding: utf-8 -*-
"""Hoja de PROMESAS VISUALES de cod_sin_resolver (regla 5-nov-2026; copia de cod_mitos_zombies/_promesas.py): un cuadro del clip de
cada beat que tiene que enseñar lo que dice la voz -> previews/promesas_01.jpg (la tabla de promesas.md lleva el mismo número).
python _promesas.py"""
import os
import subprocess

from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
P = [  # (beat, segundo dentro del clip, rótulo) — cod_sin_resolver 17-dic-2026
    ("scene-002", 2, "1 intro 847.01 de Five"),
    ("scene-005", 3, "2 intro robot de Origins"),
    ("scene-008", 3, "3 p20 zombi verde BO7"),
    ("scene-011", 3, "4 p19 pantallas 847.01"),
    ("scene-016", 3, "5 p18 panel de Final Reich"),
    ("scene-019", 3, "6 p17 proyector de Kino"),
    ("scene-023", 3, "7 p16 maquina Brew"),
    ("scene-027", 3, "8 p15 fotos de boxeadores"),
    ("scene-030", 3, "9 p14 maquina de Pruebas"),
    ("scene-034", 3, "10 p13 Infinite Warfare"),
    ("scene-038", 3, "11 p12 Town"),
    ("scene-043", 3, "12 p11 mesa del Tesla"),
    ("scene-048", 3, "13 p10 Der Eisendrache"),
    ("scene-052", 3, "14 p09 Revelations"),
    ("scene-057", 3, "15 p08 torre de Mittelburg"),
    ("scene-062", 3, "16 p07 mujer de ceniza"),
    ("scene-065", 3, "17 p06 dibujo de Richtofen"),
    ("scene-066", 3, "18 p06 dibujo de Nikolai"),
    ("scene-071", 3, "19 p05 Arthur de Buried"),
    ("scene-076", 3, "20 p04 Shangri-La"),
    ("scene-080", 3, "21 gracias4 Verruckt"),
    ("scene-081", 3, "22 p03 puerta de Kino"),
    ("scene-086", 3, "23 p02 grieta de Moon"),
    ("scene-088", 3, "24 p02b Moon"),
    ("scene-091", 3, "25 p01 cuarto robot"),
    ("scene-092", 5, "26 p01 Tyr en BO7"),
    ("scene-094", 3, "27 p01 robot en el suelo"),
]
if __name__ == "__main__":
    tmp = os.path.join(AQUI, "previews", "_prom")
    os.makedirs(tmp, exist_ok=True)
    W, H, COLS = 384, 216, 6
    filas = (len(P) + COLS - 1) // COLS
    hoja = Image.new("RGB", (W * COLS, H * filas))
    for i, (b, s, r) in enumerate(P):
        out = os.path.join(tmp, f"{i:02d}.jpg")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(s), "-i", os.path.join(AQUI, "medios", b + ".mp4"),
                        "-frames:v", "1", "-vf", f"scale={W}:{H}", out], check=True)
        im = Image.open(out).convert("RGB")
        d = ImageDraw.Draw(im)
        d.rectangle((0, H - 26, W, H), fill="black")
        d.text((6, H - 20), f"{b[-3:]} {r}", fill="white")
        hoja.paste(im, ((i % COLS) * W, (i // COLS) * H))
    hoja.save(os.path.join(AQUI, "previews", "promesas_01.jpg"), quality=85)
    print("previews/promesas_01.jpg", len(P))
