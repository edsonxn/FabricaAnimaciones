# -*- coding: utf-8 -*-
"""Fuentes de clips COMPROBADAS para mario64_eliminado (9-dic-2026). Altura con yt-dlp (todas >= 720p) y segundos mirados en
las hojas de previews/_scan/ (escaneo a 360p). Catálogo por frase: clips_catalogo.md.

RECORTE = fracción que el motor recorta POR LADO (igual en x e y; luego cubre 16:9), o caja (izq, arr, der, abj) en fracciones
del cuadro cuando el marco no es simétrico. RECORTE_ESPECIAL = excepciones por (fuente, segundo de inicio) que pisan a RECORTE.
"""

FUENTES_ID = {
    # longplays / tráileres de siempre (ids de mario64_secretos)
    "SM64": "CRzjAKE2Zns",      # Ninbanyan: SM64 Switch Online 100 % (1080p, 16324 s, capítulos por nivel)
    "SM3D": "m9PcTN_vSVo",      # Ninbanyan: SM64 en 3D All-Stars (1080p, 16754 s)
    "SHOSHIN": "nChnAtz6RGU",   # Ultra64 ARCHIVES: demo Shoshinkai 1995 (1080p, 545 s): vidas x2, marcador plano, MINIMAPA 252-276
    "YOSHI": "KVnhgyZN-wE",     # YTSunny: 120 estrellas, Yoshi en el tejado (1080p)
    # material nuevo de este video
    "BETALV": "8Z-r3YbajZY",    # The Obsessive Gamer: Beta Levels (1080p, 488 s): Stage 1 castle 24-104, test 104-153, stage 38 223-250
    "UNUSED": "KLvHa3QryzM",    # The Obsessive Gamer: Beta Unused Content (1080p, 698 s)
    "MODELS": "odKEVi8j4R0",    # The Obsessive Gamer: Beta Models (1080p, 738 s): Yoshi beta 140-149, MIPS rosa 161-176, llaves 543-576, huevo 650-690
    "YOSHIB": "KTgSQyBQ8f0",    # The Obsessive Gamer: Removed Playable Yoshi (1080p, 419 s): huevo en nivel de prueba 109-139
    "CUTMAP": "VFJx9hJrEjY",    # The Obsessive Gamer: Cut and Altered Maps (1080p, 989 s) — casi todo comparativas con fondo azul: reserva
    "GMD": "rUKlKHT0KHI",       # gmdblue: The Unused Content of SM64 (1080p, 2418 s): MIPS lanzado 172-180, Ukiki 196-204, pastel 333-345,
                                #   stage select «ファイアーバブル» 375-387, test stages 1100-1270, cuadros JP/US 2040-2055, pilar JRB 2068-2080
    "VERDIF": "TW_aI7D7MvM",    # Kaons: SM64 Version Differences (1080p, 425 s): marco morado alrededor del 4:3
    "PINTA": "pOp_OG6Vx1Q",     # Looygi Bros: cuadros acuáticos (1080p): cartel rojo de texto abajo -> caja
    "MZMZ": "1Y6Et7ZrLgk",      # MzMz: The Super Mario 64 We Never Got (1080p, 4319 s): SOLO cuadros de juego sin su texto
    "DS4K": "SKGXpJ7EvTI",      # Retro Games Nostalgia: SM64 DS longplay (2160p): pantalla de arriba a la izq. + táctil (mapa) abajo a la der.;
                                #   logo del canal arriba a la der. -> siempre con caja
    "DSNIN": "GisFVELxZAA",     # Ninbanyan: SM64 DS (Wii U VC) 100 % (1080p): solo pantalla de arriba, reserva
}

RECORTE = {
    "SM64": 0.131,                          # marco gris de Switch Online (4:3)
    "SM3D": 0.125,                          # barras negras laterales (4:3)
    "SHOSHIN": 0.0,                         # cuadro completo
    "YOSHI": 0.0,
    "BETALV": 0.12,                         # 4:3 con barras negras (~0,10-0,12 por lado)
    "UNUSED": 0.125,
    "MODELS": 0.0,                          # los tramos de juego usados llenan el cuadro
    "YOSHIB": 0.125,
    "CUTMAP": 0.125,
    "GMD": 0.125,                           # 4:3 con barras negras / fondo desenfocado
    "VERDIF": (0.16, 0.05, 0.16, 0.06),     # marco morado de Kaons alrededor del 4:3
    "PINTA": (0.125, 0.0, 0.125, 0.17),     # barras + cartel rojo de texto del youtuber abajo
    "MZMZ": 0.125,                          # 4:3 con barras negras (tramos de juego)
    "DS4K": (0.0, 0.0, 0.25, 0.0),          # solo la pantalla de arriba (fuera el logo y la columna derecha)
    "DSNIN": 0.0,
}

# excepciones por (fuente, segundo de inicio)
RECORTE_ESPECIAL = {
    ("DS4K", 1840): (0.75, 0.60, 0.0, 0.0),     # pantalla táctil con el MAPA (abajo a la der.), sin el logo de arriba
    ("GMD", 172): (0.50, 0.05, 0.02, 0.05),     # MIPS lanzado: solo el recuadro azul; fuera la cita de Miyamoto en texto
    ("GMD", 333): (0.125, 0.0, 0.125, 0.30),    # pastel caminable: fuera la tabla «Japanese / Translation» de abajo
    ("GMD", 338): (0.125, 0.0, 0.125, 0.27),    # pastel caminable: fuera el rótulo rojo «Delicious Cake» del youtuber
    ("GMD", 1124): (0.125, 0.0, 0.125, 0.10),   # stage99: fuera la notita «(only footage I could find of stage99)»
    ("MZMZ", 1154): 0.125,                      # piso de la feria Shoshinkai 1995 (gente jugando)
    ("MZMZ", 3221): (0.125, 0.0, 0.125, 0.14),  # cajas de Gorra de Metal (TCRF): fuera «Images via TCRF»
    ("MODELS", 662): (0.0, 0.0, 0.0, 0.17),   # huevo con el búho: fuera el rótulo «BIRD_EGG» del youtuber
    ("MZMZ", 713): (0.125, 0.0, 0.125, 0.14),   # DS de E3 2004: fuera «E3 2004 B-Roll»
}

# NO sirven (< 720p, el motor exige bv*[height>=720]): solo para mirar
DESCARTADAS = {
    "zyOEdhGEU5A": "480p — llave de Boo con GameShark",
    "GjgaRzI853o": "470p — B-roll Space World 1995 (castillo Stage1): usar MZMZ 3517 en su lugar",
    "W8LUbJqnwpU": "224p — Stage 1 (Castle)",
    "ys723F9wiwU": "480p — Shoshinkai 1995 con minimapa: usar SHOSHIN 254",
    "bYYoXhOa1ro": "480p — MIPS unused animation",
    "1ZXA2pzrLlo": "360p — 64DD Space World 96",
    "vFQBUZeg-2s": "720p pero ventana de emulador estirada y sin MIPS visible: no usar",
    "h87LdQPL7B0 / CP_2H5sgCtA / oV1lhiqrfcQ / heaBNAomluo / E5KuvQUg8vA / Um0YN5clCKE": "promos SW95 todas <= 480p",
}
