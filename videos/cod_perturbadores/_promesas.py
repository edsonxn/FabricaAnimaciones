# -*- coding: utf-8 -*-
"""Hoja de PROMESAS VISUALES de cod_perturbadores (regla 5-nov-2026; plantilla de cod_sin_resolver/_promesas.py): un cuadro del clip de
cada beat que tiene que enseñar lo que dice la voz -> previews/promesas_01.jpg (la tabla de promesas.md lleva el mismo número).
python _promesas.py"""
import os
import subprocess

from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
P = [  # (beat, segundo dentro del clip, rótulo)
    ("scene-001", 3, "1 Sophia, la máquina de Gorod Krovi"),
    ("scene-003", 5, "2 El de espaldas en Zetsubou"),
    ("scene-003", 10, "3 Maniquí de Kino"),
    ("scene-004", 3, "4 Elevador de Terminus"),
    ("scene-006", 4, "5 Colgado de Shi No Numa"),
    ("scene-009", 4, "6 Caída en Stalingrado (BO3)"),
    ("scene-011", 5, "7 Escritura en la pared, Verrückt"),
    ("scene-014", 4, "8 Zombis por la ventana"),
    ("scene-016", 2, "9 Mancha del maniquí"),
    ("scene-017", 6, "10 Pizarra de Kino"),
    ("scene-018", 6, "11 Cuadro con la silueta"),
    ("scene-020", 5, "12 Contador bajo Alcatraz"),
    ("scene-021", 7, "13 115 marcado"),
    ("scene-022", 6.5, "14 666 solo"),
    ("scene-025", 4, "15 Susto de Alcatraz"),
    ("scene-027", 2, "16 Francotirador en Origins"),
    ("scene-027", 8, "17 Muelles de Shadows of Evil"),
    ("scene-028", 4, "18 Classified"),
    ("scene-029", 5, "19 Mira en TranZit"),
    ("scene-032", 4, "20 Letrero NOW DIE"),
    ("scene-034", 4, "21 Zombi con ropa de paciente"),
    ("scene-035", 6, "22 Criatura de la niebla"),
    ("scene-038", 4, "23 Tubo con sujeto"),
    ("scene-039", 4, "24 El doble de espaldas"),
    ("scene-043", 5, "25 Ojos a oscuras en el elevador"),
    ("scene-044", 3, "26 Caras / muro del elevador"),
    ("scene-046", 4, "27 Firebase Z"),
    ("scene-047", 3, "28 Cabeza de Sergei en el soporte"),
    ("scene-048", 4, "29 Despacho del coronel"),
    ("scene-049", 4, "30 Faro de Call of the Dead"),
    ("scene-055", 4, "31 Proyector de Kino"),
    ("scene-060", 4, "32 Piezas del dron"),
    ("scene-061", 1.5, "33 Cerebro en la mesa"),
    ("scene-059", 9, "34 Dron volando"),
    ("scene-064", 4, "35 Verrückt WaW"),
    ("scene-065", 4, "36 Revelations / Verrückt"),
    ("scene-069", 4, "37 Tag der Toten"),
    ("scene-072", 3, "38 Televisión de Die Rise"),
    ("scene-076", 5, "39 Radio de Der Riese"),
    ("scene-081", 4, "40 Radio de Shangri-La"),
    ("scene-084", 5, "41 Shangri-La BO3 / Revelations"),
    ("scene-085", 2, "42 Gigante de Buried"),
    ("scene-087", 4, "43 Avión en la azotea"),
    ("scene-088", 1, "44 Vuelo a Golden Gate"),
    ("scene-090", 5, "45 Los presos pelean"),
    ("scene-091", 4, "46 Fuera del mapa, Mob"),
    ("scene-094", 7, "47 Teletransporte de Der Riese"),
    ("scene-096", 3, "48 Ronda de perros"),
    ("scene-097", 5, "49 Munición máxima"),
    ("scene-098", 2, "50 Pirámide de Moon"),
    ("scene-100", 5, "51 Tanques llenándose"),
    ("scene-104", 4, "52 Sala de Sophia"),
    ("scene-105", 2, "53 Pantalla SOPHIA"),
    ("scene-108", 3, "54 Sophia da órdenes"),
    ("scene-109", 5, "55 Sophia se libera"),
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
