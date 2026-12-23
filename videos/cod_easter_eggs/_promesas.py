# -*- coding: utf-8 -*-
"""Hoja de PROMESAS VISUALES de cod_easter_eggs (regla 5-nov-2026; plantilla de cod_sin_resolver/_promesas.py): un cuadro del clip de
cada beat que tiene que enseñar lo que dice la voz -> previews/promesas_01.jpg (la tabla de promesas.md lleva el mismo número).
python _promesas.py"""
import os
import subprocess

from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
P = [  # (beat, segundo dentro del clip, rótulo) — cod_easter_eggs 22-dic-2026
    ("scene-001", 3, "1 intro Classified"),
    ("scene-002", 3, "2 intro ronda alta"),
    ("scene-005", 3, "3 intro_b Der Riese fabrica"),
    ("scene-007", 3, "4 p20 panel callejon PaP"),
    ("scene-008", 3, "5 p20 osito / mono horno"),
    ("scene-010", 4, "6 p20 The Giant objetos"),
    ("scene-013", 3, "7 p19 Moon bola flotante"),
    ("scene-014", 3, "8 p19 Simon dice colores"),
    ("scene-020", 3, "9 p18 bastones Origins"),
    ("scene-021", 3, "10 p18 robot gigante"),
    ("scene-026", 3, "11 p17 Call of the Dead faro"),
    ("scene-027", 3, "12 p17 diales faro"),
    ("scene-029", 3, "13 p17 George Romero"),
    ("scene-031", 3, "14 p16 TranZit niebla"),
    ("scene-032", 3, "15 p16 sin luz / EMP"),
    ("scene-036", 3, "16 p15 Radioactive Thing"),
    ("scene-038", 3, "17 p15 filtro de color"),
    ("scene-041", 3, "18 p14 telefono metro"),
    ("scene-042", 3, "19 p14 ratas / Llave"),
    ("scene-046", 3, "20 p13 dragones Gorod"),
    ("scene-047", 3, "21 p13 cilindros"),
    ("scene-050", 3, "22 p12 diales Shangri-La"),
    ("scene-052", 3, "23 p12 Brock y Gary"),
    ("scene-055", 3, "24 p11 anillos ascensores"),
    ("scene-056", 3, "25 p11 fichas mahjong"),
    ("scene-061", 3, "26 p10 Titanic simbolos"),
    ("scene-063", 3, "27 p10 barco se hunde"),
    ("scene-067", 3, "28 p09 Tesla / gramofono"),
    ("scene-068", 3, "29 p09 luz parpadea"),
    ("scene-071", 3, "30 p08 arcos Eisendrache"),
    ("scene-074", 3, "31 p08 Luna en pedazos"),
    ("scene-076", 3, "32 p07 interruptores Ascension"),
    ("scene-077", 3, "33 p07 Death Machine"),
    ("scene-081", 3, "34 p06 Tessie / guantelete"),
    ("scene-083", 3, "35 p06 carrera BO7"),
    ("scene-087", 3, "36 p05 Buried"),
    ("scene-092", 3, "37 p04 pajaro espectral"),
    ("scene-094", 3, "38 p04 cuarto secreto"),
    ("scene-097", 3, "39 p03 rituales Shadows"),
    ("scene-098", 3, "40 p03 pluma grua / Bestia"),
    ("scene-102", 3, "41 p02 lapidas Revelations"),
    ("scene-103", 3, "42 p02 Margwas"),
    ("scene-108", 3, "43 p01 Classified Pentagono"),
    ("scene-110", 3, "44 p01 ronda 150 / cinematica"),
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
