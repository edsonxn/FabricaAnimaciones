# -*- coding: utf-8 -*-
"""Hoja de PROMESAS VISUALES de cod_cambios_zombies (regla 5-nov-2026; plantilla de cod_sin_resolver/_promesas.py): un cuadro del clip de
cada beat que tiene que enseñar lo que dice la voz -> previews/promesas_01.jpg (la tabla de promesas.md lleva el mismo número).
python _promesas.py"""
import os
import subprocess

from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
P = [  # (beat, segundo dentro del clip, rótulo) — cod_cambios_zombies 18-dic-2026
    ("scene-001", 3, "1 intro meteorito Shi No Numa"),
    ("scene-004", 2, "2 intro_b Alcatraz / Blood"),
    ("scene-006", 4, "3 p20 Pack-a-Punch WaW"),
    ("scene-007", 3, "4 p20 Pack-a-Punch rombos"),
    ("scene-011", 3, "5 p19 pared del Thompson"),
    ("scene-016", 4, "6 p18 mono iPhone"),
    ("scene-018", 3, "7 p18 lanzallamas iPhone"),
    ("scene-019", 3, "8 p18 Shi No Numa iPhone"),
    ("scene-022", 3, "9 p17 Kar98k Verruckt BO1"),
    ("scene-026", 3, "10 p16 potenciador sin reloj"),
    ("scene-027", 3, "11 p16 caja Thundergun"),
    ("scene-030", 3, "12 p15 Deadshot"),
    ("scene-035", 3, "13 p14 nevera Die Rise"),
    ("scene-041", 3, "14 p13b Nacht BO3"),
    ("scene-042", 3, "15 p12 PhD Flopper"),
    ("scene-044", 3, "16 p12 Widow's Wine"),
    ("scene-048", 3, "17 p11 PaP Wii amarillo"),
    ("scene-049", 3, "18 p11 AUG Kino Wii"),
    ("scene-053", 3, "19 p10 puente Mob"),
    ("scene-056", 3, "20 p10 Mule Kick grua"),
    ("scene-061", 3, "21 p09 Der Riese WaW"),
    ("scene-062", 3, "22 p09 The Giant nieve"),
    ("scene-067", 3, "23 p08 Moon"),
    ("scene-072", 3, "24 p07 ladron Five"),
    ("scene-073", 3, "25 p07 perros Classified"),
    ("scene-078", 3, "26 p06 Call of the Dead"),
    ("scene-079", 3, "27 p06 CotD movil"),
    ("scene-082", 3, "28 p05 Wunderwaffe"),
    ("scene-084", 3, "29 p05 Wunderwaffe dorada"),
    ("scene-087", 3, "30 p04 Kino iPhone"),
    ("scene-089", 3, "31 p04 tienda COD Points"),
    ("scene-092", 3, "32 p03 meteorito rojo"),
    ("scene-093", 3, "33 p03 meteorito azul"),
    ("scene-097", 3, "34 p02 mapas DS"),
    ("scene-101", 3, "35 p01 intro WaW"),
    ("scene-102", 3, "36 p01 intro BO3"),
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
