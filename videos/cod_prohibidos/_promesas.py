# -*- coding: utf-8 -*-
"""Hoja de PROMESAS VISUALES de cod_prohibidos (regla 5-nov-2026; plantilla de cod_sin_resolver/_promesas.py): un cuadro del clip de
cada beat que tiene que enseñar lo que dice la voz -> previews/promesas_01.jpg (la tabla de promesas.md lleva el mismo número).
python _promesas.py"""
import os
import subprocess

from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
P = [  # (beat, segundo dentro del clip, rótulo)
    ("scene-001", 3, "1 Cabeza en el lavabo, Mob"),
    ("scene-002", 4, "2 Cuartos de Kino flotando"),
    ("scene-003", 3, "3 Claves en el piso de la torre"),
    ("scene-003", 8, "4 Gusanos bajo la puerta"),
    ("scene-005", 3, "5 Detrás de la ventana de Five"),
    ("scene-007", 4, "6 Sala de archiveros"),
    ("scene-008", 3, "7 Etiquetas de los cajones"),
    ("scene-012", 2, "8 Buzones Woods y Mason"),
    ("scene-013", 3, "9 Buzones con otros nombres"),
    ("scene-014", 3, "10 Buzón Hoggatt"),
    ("scene-015", 4, "11 Palabra dentro del buzón"),
    ("scene-016", 3, "12 La bomba de Nuketown"),
    ("scene-018", 3, "13 Librero que se mueve"),
    ("scene-019", 3, "14 Libreros secretos"),
    ("scene-020", 4, "15 Cruzas y te caes"),
    ("scene-024", 3, "16 Quirófano de Kino"),
    ("scene-025", 3, "17 Dormitorio rojo con oso"),
    ("scene-026", 4, "18 Cuartos sueltos en la nada"),
    ("scene-027", 5, "19 Cajas negras del túnel"),
    ("scene-028", 4, "20 El estacionamiento"),
    ("scene-030", 4, "21 Cuarto en blanco y negro"),
    ("scene-031", 4, "22 La copia sin color"),
    ("scene-032", 3, "23 Cúpula de la arena"),
    ("scene-033", 4, "24 Nieve adentro"),
    ("scene-037", 3, "25 Ventajas flotando"),
    ("scene-038", 4, "26 Ventaja en la explosión"),
    ("scene-041", 3, "27 Bajar a la arena"),
    ("scene-042", 3, "28 El jefe ya está ahí"),
    ("scene-044", 4, "29 Zetsubou, alucinación"),
    ("scene-047", 3, "30 Ametralladoras en fila"),
    ("scene-049", 3, "31 MG sobre bloque negro"),
    ("scene-050", 3, "32 La torreta"),
    ("scene-055", 4, "33 Sombra del osito"),
    ("scene-056", 4, "34 Osito con cuchillo"),
    ("scene-057", 6, "35 Piernas colgando"),
    ("scene-058", 2, "36 Teddy is a liar"),
    ("scene-064", 3, "37 Piezas bajo la puerta"),
    ("scene-065", 3, "38 Los cuatro gusanos"),
    ("scene-066", 2, "39 Recoger un gusano"),
    ("scene-067", 3, "40 Lugar sagrado"),
    ("scene-077", 3, "41 Área 51 y base lunar"),
    ("scene-078", 4, "42 De la Tierra a la Luna"),
    ("scene-079", 3, "43 Planeta en el cielo"),
    ("scene-080", 3, "44 Atravesar el planeta"),
    ("scene-081", 2, "45 La Tierra es plana"),
    ("scene-084", 4, "46 Elevador de Die Rise"),
    ("scene-085", 3, "47 Piso sin luz"),
    ("scene-087", 4, "48 Piso con alfombra"),
    ("scene-091", 3, "49 Town"),
    ("scene-092", 3, "50 Salir de Town"),
    ("scene-093", 3, "51 La cafetería"),
    ("scene-094", 2, "52 Caja descompuesta"),
    ("scene-095", 5, "53 Bloques negros de la central"),
    ("scene-098", 5, "54 Casa de Monty"),
    ("scene-100", 3, "55 Cuarto de Samantha"),
    ("scene-101", 3, "56 Cuarto a medio terminar"),
    ("scene-104", 3, "57 Avogadro al encender"),
    ("scene-105", 2, "58 Encerrado en el núcleo"),
    ("scene-106", 3, "59 El mismo movimiento"),
    ("scene-107", 3, "60 Cuchillo y descarga"),
    ("scene-109", 3, "61 Detrás del cristal"),
    ("scene-112", 3, "62 Cabeza del robot"),
    ("scene-113", 3, "63 Cuarto bajo la montaña"),
    ("scene-114", 3, "64 Freya, Thor y Odín"),
    ("scene-115", 3, "65 El robot se hunde"),
    ("scene-116", 3, "66 Hasta desaparecer"),
    ("scene-119", 4, "67 Gorod Krovi"),
    ("scene-120", 3, "68 Papeles en el piso"),
    ("scene-121", 3, "69 Puntos de braille"),
    ("scene-123", 3, "70 Todos juntos"),
    ("scene-127", 2, "71 Retrato de Richtofen"),
    ("scene-128", 4, "72 Cuarto con sillas y periódico"),
    ("scene-129", 3, "73 Retrato de Dempsey"),
    ("scene-130", 3, "74 La puerta encima"),
    ("scene-135", 3, "75 Zombi sin cabeza"),
    ("scene-136", 3, "76 Suspendido"),
    ("scene-141", 3, "77 Celdas vacías"),
    ("scene-142", 3, "78 Velas y cráneos"),
    ("scene-143", 3, "79 Sangre y cabeza"),
    ("scene-144", 3, "80 Ojos en rojo"),
    ("scene-146", 2, "81 Gota por gota"),
    ("scene-147", 3, "82 Los presos, el puente"),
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
