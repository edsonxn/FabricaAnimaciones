# -*- coding: utf-8 -*-
"""Fuentes de gameplay REAL por escena para fo_yermo_capital (30-nov-2026).
Tramos elegidos mirando las hojas `previews/_ref_<id>.jpg` (20 cuadros) y, donde hacía falta, hojas finas del tramo.
Fuera: menús, Pip-Boy, pantallas de carga, tarjetas de título, intros de youtuber, facecam y marcas de agua grandes.
Descartadas al mirar: XnJAYP28efY y VZyJuLk94BU (facecam), PpUPOUUiv8g (imagen fija + PowerDirector),
knmWSeUqLlA (logo NGW), RHno9Umt4QM (Bandicam), bj0gDxwusq0 (pinta a mod), s9GFJaBwplo (visión nocturna, a oscuras),
SXNf8zMuohE (no se ve a Li), 7IbKAjg5LMw (no se ve a Travis), 1b453ZvwS9A (no baja).
Notas: en los diálogos sale el subtítulo/las opciones del propio juego (inglés) — es del juego, no texto de youtuber.
1OemSPLuKNA viene en 4:3 con bandas; X0macBmKw5o es pantalla partida (Pip-Boy + Travis) montada por el canal.
`python _fuentes.py` comprueba que cada `hasta` ≤ duración − 10 s y que cada escena suma ≥ 60 s.
"""

FUENTES = {   # escena: [(id, desde_s, hasta_s)]
    "intro": [
        ("-aHLOGEO5-4", 2, 56),       # cinemática inicial de FO3: radio, ruinas de Washington, soldado en servoarmadura
        ("ou2kfqzCgus", 5, 200),      # FO3 de noche, del Lincoln al Capitolio: Monumento a Washington (~90 s), ruinas
        ("ou2kfqzCgus", 330, 392),    # FO3 el Capitolio en ruinas y sus escalinatas
        ("2IVSteq0tYU", 55, 230),     # FO3 explanada del Capitolio a pleno día (combate con supermutantes)
        ("EmGMKo_2ntc", 0, 56),       # FO4 el Prydwen llega sobre Boston
    ],
    "linea": [
        ("S92a5oNcyFw", 320, 440),    # FO3 (2277) el Jefferson Memorial y la Cuenca Tidal
        ("SEP9Y5-54UI", 36, 53),      # FO3 primera vista del Yermo Capital al salir del Refugio 101
        ("3hVgye18d1g", 74, 115),     # FO4 (2287) el Prydwen sobre Boston al atardecer
        ("3hVgye18d1g", 130, 165),    # FO4 panorámica de Boston
        ("uuiqt3U3i8E", 18, 32),      # serie T2 (2296): vertibird en el hangar y dirigibles sobre el desierto (tráiler oficial Prime Video)
    ],
    "c1": [
        ("DvTgaeuhXY4", 760, 990),    # FO3 «Take it Back!»: la Tropa de Lyons y Liberty Prime en el Memorial; Sarah Lyons (~977)
        ("qjikpeWUprI", 118, 135),    # FO3 la centinela Sarah Lyons en el purificador (subtítulo del juego)
        ("U1DfsiKP1qY", 110, 135),    # FO3 diapositivas del final (Sarah) — logo pequeño arriba a la derecha
        ("XN1nUoKJvkc", 4, 50),       # FO4 el procurador Quinlan en su puesto del Prydwen
        ("186w_C50ZaQ", 20, 80),      # FO4 pasillos y escaleras del Prydwen
    ],
    "c2": [
        ("cAcqMofTh70", 5, 215),      # FO3 el escudero Arthur Maxson en la Ciudadela (diálogo)
        ("cAcqMofTh70", 228, 355),    # FO3 la terminal/diario de Maxson en la Ciudadela
        ("lNVw3Uy3M08", 5, 200),      # FO4 el Maestre Maxson en el puente de mando del Prydwen (cicatriz visible ~153)
        ("SbRMEV2suFk", 185, 345),    # FO4 el discurso de Maxson ante la tropa
    ],
    "c3": [
        ("Tk9g1L6fHe8", 15, 35),      # Broken Steel: terminal del satélite con los objetivos (la Ciudadela entre ellos)
        ("rivNBoPOrmE", 28, 57),      # Broken Steel: el ataque orbital cae sobre la base móvil en Adams
        ("5bbYGyoTqB8", 744, 945),    # FO3 camino a la Ciudadela; la Ciudadela por la mira (918-945)
        ("SbRMEV2suFk", 5, 120),      # FO4 Danse en la cubierta del Prydwen de noche
        ("FyUIrR_B3xo", 3, 100),      # FO4 Kells cuenta la historia del Prydwen (chatarra de Adams)
        ("wWJkXJ7mB78", 0, 70),       # FO4 la cubierta exterior del Prydwen y Kells
        ("5MAYCvb7F_Q", 10, 170),     # FO4 llegada del Prydwen vista desde la servoarmadura
    ],
    "c4": [
        ("eiEESvv7GoQ", 3, 40),       # FO3 activación del Proyecto Pureza: teclado, cámara, destello
        ("eiEESvv7GoQ", 50, 175),     # FO3 diapositivas del final con el agua limpia
        ("8MYPI-Ccu6g", 0, 200),      # Broken Steel: caravana de agua de la Hermandad con brahmin
        ("vm2tGxTfgdU", 0, 170),      # Broken Steel: otra caravana de agua, emboscada
        ("5qucUyDINKg", 0, 23),       # FO4 Deacon habla del Yermo Capital y el Proyecto Pureza
    ],
    "c5": [
        ("Opp7_xHqwQU", 740, 820),    # FO3 laboratorio científico de Rivet City
        ("Opp7_xHqwQU", 860, 1110),   # FO3 la doctora Li en Rivet City (diálogo)
        ("p4ZozCmBXLE", 515, 605),    # FO3 la doctora Li en su laboratorio (sin HUD)
        ("Opp7_xHqwQU", 385, 500),    # FO3 el doctor Zimmer en Rivet City
        ("Pt7NA_yaV2A", 85, 260),     # FO4 Madison Li en Sistemas Avanzados del Instituto
        ("8llPXbqTCd0", 150, 255),    # FO4 Li en su laboratorio del Instituto
        ("8llPXbqTCd0", 330, 392),    # FO4 el patio central del Instituto
    ],
    "c6": [
        ("p4ZozCmBXLE", 0, 190),      # FO3 el puente hacia el portaaviones de Rivet City (sin HUD)
        ("p4ZozCmBXLE", 300, 480),    # FO3 Rivet City por fuera y por dentro; Harkness (~394)
        ("Opp7_xHqwQU", 140, 160),    # FO3 Harkness, jefe de seguridad
        ("UIpXZkPEYWo", 10, 89),      # FO3 «El hombre replicado»: Harkness frente a Zimmer en la cubierta
        ("X30zfaKzGJI", 0, 160),      # FO4 Justin Ayo en el Instituto
    ],
    "c7": [
        ("Bf-1X2ZrqJQ", 240, 480),    # FO3 el Refugio 87 por dentro
        ("Bf-1X2ZrqJQ", 1270, 1300),  # FO3 supermutante en V.A.T.S. dentro del Refugio 87
        ("2IVSteq0tYU", 400, 470),    # FO3 pelea con el gigante supermutante (behemoth) en el Capitolio
        ("24diFwqHYnA", 0, 99),       # FO4 Ingram en su servoarmadura cuenta cómo perdió las piernas
        ("jfv11tD-lJo", 5, 200),      # FO4 Danse cuenta la historia de Cutler (bandas negras arriba/abajo)
    ],
    "c8": [
        ("vKqSThPW5gE", 38, 72),      # Broken Steel: ataque orbital nocturno sobre la base móvil de Adams
        ("OE9HngXr-i4", 410, 450),    # Broken Steel: la Base Aérea Adams por fuera
        ("OE9HngXr-i4", 160, 210),    # Broken Steel: dentro de la base móvil del Enclave
        ("O6Bb_U0fLmw", 1422, 1460),  # FO4 (Club de Creación) remanentes del Enclave y la X-02
        ("O6Bb_U0fLmw", 1460, 1515),  # FO4 (Club de Creación) terminal de los remanentes del Enclave
        ("x89BFm23NO0", 540, 640),    # FO4 (Club de Creación) X-02 y terminales del Enclave (ojo: 673 trae consola)
        ("O6Bb_U0fLmw", 2400, 2580),  # FO4 la servoarmadura X-02 en la Commonwealth
    ],
    "c9": [
        ("M0FZEHSHQNw", 200, 300),    # FO3 el señor Burke en Megatón («El poder del átomo»)
        ("M0FZEHSHQNw", 330, 385),    # FO3 la bomba en el centro de Megatón
        ("M0FZEHSHQNw", 760, 800),    # FO3 Megatón estalla vista desde la Torre Tenpenny
        ("e-ZLycuRLwc", 44, 76),      # FO3 el hongo nuclear sobre Megatón (otro ángulo)
        ("FCLAkdN9_Hs", 80, 211),     # FO4 Far Harbor: el Núcleo de los Hijos de Átomo y Tektus
        ("UcayFZRi_iM", 0, 60),       # FO4 el Mar Brillante y el Cráter de Átomo
        ("UcayFZRi_iM", 180, 280),    # FO4 los Hijos de Átomo del cráter (Madre Isolde)
        ("vbWQA7npzVc", 90, 200),     # FO4 el museo de brujería y el bosque de detrás
    ],
    "c10": [
        ("NSVRtHdVJjY", 5, 109),      # FO3 el alcalde MacCready (niño) a la entrada de Little Lamplight
        ("dzXu23IaweE", 165, 330),    # FO3 MacCready niño, otro diálogo
        ("p-ofUjqj6Yw", 1280, 1320),  # FO3 Little Lamplight por dentro
        ("aB4YL17uaZk", 20, 85),      # FO4 los Artilleros en la sala VIP del Third Rail
        ("aB4YL17uaZk", 130, 215),    # FO4 MacCready adulto en el Third Rail
        ("dzXu23IaweE", 380, 515),    # FO4 MacCready adulto (diálogo junto al agua)
        ("fgHW9jWuxfs", 1, 6),        # FO4 iglesia Trinity: MacCready recuerda la obra de Píramo y Tisbe
    ],
    "c11": [
        ("M0FZEHSHQNw", 10, 60),      # FO3 Megatón por dentro
        ("oJf6Itu5dQQ", 5, 200),      # FO3 Moira Brown en Craterside Supply; aparece «Wasteland Survival Guide» (~138)
        ("v4vatYl_T3Y", 165, 300),    # FO4 revistas de la Guía de supervivencia del Yermo
        ("v4vatYl_T3Y", 350, 410),    # FO4 más revistas de la guía (defensa, caza)
    ],
    "c12": [
        ("_tDdlpBTbmo", 50, 215),     # FO3 Three Dog en el estudio de Galaxy News Radio
        ("_tDdlpBTbmo", 220, 233),    # FO3 interior de GNR
        ("X0macBmKw5o", 0, 43),       # FO4 Travis en la cabina de Diamond City Radio (pantalla partida con la radio)
        ("a_BHl_W69rQ", 105, 120),    # FO4 Travis Miles
        ("a_BHl_W69rQ", 200, 254),    # FO4 Travis Miles tras «Confidence Man»
        ("SCDJpZvrm84", 1855, 2045),  # FO4 (Club de Creación) Washington en 2287 junto a GNR, «The Good Fight»
        ("vMxl--PPQ9c", 340, 500),    # FO4 (Club de Creación) GNR por dentro, apagada
    ],
    "subs": [
        ("-aHLOGEO5-4", 2, 15),       # FO3 la radio encendida de la cinemática inicial
        ("uh2f1isx-Bc", 215, 345),    # FO3 ruinas de Washington de día
    ],
    "c13": [
        ("pW0uyLHyqxU", 0, 50),       # FO3 el túnel de salida del Refugio 101
        ("SEP9Y5-54UI", 30, 53),      # FO3 la puerta se abre: destello y primera vista del Yermo
        ("pW0uyLHyqxU", 66, 82),      # FO3 la salida, otro jugador
        ("xL-Npo-yNvU", 410, 560),    # Broken Steel: despiertas en la Ciudadela, el Elder Lyons a tu lado
        ("qjikpeWUprI", 240, 379),    # FO3 diapositivas del final en sepia
        ("-93prbT7dmY", 27, 62),      # FO4 la moto «Lone Wanderer»
    ],
    "c14": [
        ("DvTgaeuhXY4", 600, 760),    # FO3 Liberty Prime marcha sobre el Jefferson Memorial
        ("1OemSPLuKNA", 25, 72),      # FO3 Liberty Prime en «Take it Back!» (4:3 con bandas)
        ("c0TilnYGgZQ", 10, 146),     # Broken Steel: Liberty Prime avanza y el ataque orbital lo destruye (~136)
        ("NRdGIyKtxfk", 860, 960),    # FO4 la procuradora Ingram en «Liberty Reprimed»
        ("NRdGIyKtxfk", 1590, 1750),  # FO4 Liberty Prime Mk II en su andamio del aeropuerto de Boston
        ("K6nHc5RuGpo", 60, 160),     # FO4 Liberty Prime activado sale del aeropuerto
        ("K6nHc5RuGpo", 290, 360),    # FO4 Liberty Prime dispara el láser en la marcha al Instituto
    ],
    "epilogo": [
        ("ukudNVrXsJQ", 0, 113),      # serie T2 (clip oficial Prime Video): dirigible clase Prydwen, cubierta, Elders
        ("uuiqt3U3i8E", 10, 135),     # serie T2 «This season on» (oficial Prime Video): vertibird, dirigibles, personajes
        ("qMnBdW_MjLU", 0, 175),      # serie T1 (clip oficial Prime Video): la Hermandad dentro del dirigible
        ("0kQ8i2FpRDk", 60, 80),      # serie T1 tráiler oficial: vertibird y servoarmadura
        ("EmGMKo_2ntc", 0, 56),       # FO4 el Prydwen llegando (paralelo del juego)
    ],
    "cierre": [
        ("p4ZozCmBXLE", 720, 820),    # FO3 el Potomac desde el puente de Rivet City
        ("S92a5oNcyFw", 320, 440),    # FO3 el Jefferson Memorial
        ("ou2kfqzCgus", 330, 392),    # FO3 el Capitolio
        ("-aHLOGEO5-4", 183, 236),    # FO3 ruinas de Washington (cinemática; antes del rótulo FALLOUT de 237 s)
    ],
}

MOMENTOS = {   # escena: [(id, segundo, "qué se ve")]
    "intro": [("ou2kfqzCgus", 90, "Monumento a Washington en ruinas"), ("ou2kfqzCgus", 352, "el Capitolio"),
              ("EmGMKo_2ntc", 27, "el Prydwen llegando sobre Boston")],
    "linea": [("S92a5oNcyFw", 379, "Jefferson Memorial"), ("3hVgye18d1g", 89, "el Prydwen sobre Boston")],
    "c1": [("DvTgaeuhXY4", 977, "la centinela Sarah Lyons en el Memorial"), ("qjikpeWUprI", 126, "Sarah Lyons en el purificador"),
           ("XN1nUoKJvkc", 21, "el procurador Quinlan en su terminal del Prydwen")],
    "c2": [("cAcqMofTh70", 9, "el escudero Maxson de niño en la Ciudadela"), ("cAcqMofTh70", 249, "la terminal/diario de Maxson"),
           ("lNVw3Uy3M08", 153, "el Maestre Maxson de cerca, con la cicatriz"), ("SbRMEV2suFk", 213, "Maxson dando el discurso")],
    "c3": [("Tk9g1L6fHe8", 24, "terminal del satélite: la Ciudadela como objetivo"), ("rivNBoPOrmE", 42, "el ataque orbital impacta"),
           ("EmGMKo_2ntc", 27, "el Prydwen llegando"), ("FyUIrR_B3xo", 31, "Kells cuenta la historia del Prydwen"),
           ("5bbYGyoTqB8", 925, "la Ciudadela vista por la mira")],
    "c4": [("eiEESvv7GoQ", 24, "el purificador encendiéndose"), ("8MYPI-Ccu6g", 59, "caravana de agua de la Hermandad"),
           ("5qucUyDINKg", 18, "Deacon habla del Yermo Capital")],
    "c5": [("Opp7_xHqwQU", 868, "la doctora Li en Rivet City"), ("Opp7_xHqwQU", 389, "el doctor Zimmer en Rivet City"),
           ("Pt7NA_yaV2A", 173, "Madison Li en Sistemas Avanzados del Instituto")],
    "c6": [("p4ZozCmBXLE", 394, "Harkness"), ("UIpXZkPEYWo", 37, "Harkness frente a Zimmer"), ("X30zfaKzGJI", 56, "Justin Ayo")],
    "c7": [("2IVSteq0tYU", 438, "el gigante supermutante (behemoth)"), ("24diFwqHYnA", 35, "Ingram en su servoarmadura"),
           ("jfv11tD-lJo", 101, "Danse cuenta lo de Cutler")],
    "c8": [("vKqSThPW5gE", 54, "el ataque orbital sobre Adams"), ("O6Bb_U0fLmw", 1451, "remanentes del Enclave en servoarmadura"),
           ("O6Bb_U0fLmw", 1476, "terminal de los remanentes del Enclave")],
    "c9": [("M0FZEHSHQNw", 340, "la bomba de Megatón"), ("e-ZLycuRLwc", 56, "el hongo nuclear de Megatón"),
           ("UcayFZRi_iM", 44, "el Cráter de Átomo"), ("FCLAkdN9_Hs", 175, "Tektus en el Núcleo"), ("vbWQA7npzVc", 93, "museo de brujería")],
    "c10": [("NSVRtHdVJjY", 27, "MacCready niño, alcalde de Little Lamplight"), ("aB4YL17uaZk", 137, "MacCready en el Third Rail"),
            ("aB4YL17uaZk", 36, "los Artilleros en el Third Rail"), ("fgHW9jWuxfs", 4, "MacCready en la iglesia Trinity")],
    "c11": [("oJf6Itu5dQQ", 17, "Moira Brown en Craterside Supply"), ("oJf6Itu5dQQ", 138, "«Wasteland Survival Guide» en pantalla"),
            ("v4vatYl_T3Y", 173, "revista de la Guía de supervivencia en FO4")],
    "c12": [("_tDdlpBTbmo", 67, "Three Dog en GNR"), ("a_BHl_W69rQ", 204, "Travis Miles"),
            ("SCDJpZvrm84", 1857, "Washington en 2287 junto a GNR (The Good Fight)")],
    "c13": [("SEP9Y5-54UI", 39, "la salida del Refugio 101: primera vista del Yermo"), ("xL-Npo-yNvU", 416, "despertar en la Ciudadela con Lyons"),
            ("-93prbT7dmY", 39, "la moto Lone Wanderer")],
    "c14": [("DvTgaeuhXY4", 606, "Liberty Prime caminando"), ("c0TilnYGgZQ", 136, "Liberty Prime destruido"),
            ("NRdGIyKtxfk", 1714, "Liberty Prime Mk II en su andamio"), ("K6nHc5RuGpo", 145, "Liberty Prime Mk II caminando"),
            ("K6nHc5RuGpo", 337, "el láser de Liberty Prime")],
    "epilogo": [("ukudNVrXsJQ", 21, "dirigible clase Prydwen en la serie"), ("uuiqt3U3i8E", 26, "dirigibles sobre el desierto (serie T2)"),
                ("ukudNVrXsJQ", 95, "un Elder de la Hermandad en la serie")],
    "cierre": [("p4ZozCmBXLE", 768, "el Potomac")],
}

if __name__ == "__main__":
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    dur = {}
    for l in open(os.path.join(here, "_meta.txt"), encoding="utf-8"):
        p = [x.strip() for x in l.split("|")]
        if len(p) >= 4 and p[2] != "ERR":
            dur[p[1]] = float(p[3])
    mal = 0
    for esc, tr in FUENTES.items():
        tot = sum(h - d for _, d, h in tr)
        for i, d, h in tr:
            if i not in dur:
                print("SIN META", esc, i); mal += 1
            elif h > dur[i] - 10 or d >= h:
                print("FUERA", esc, i, d, h, "dur", dur[i]); mal += 1
        print(f"{esc:8s} {len(set(i for i, _, _ in tr))} fuentes  {tot:5.0f} s" + ("  <60!" if tot < 60 else ""))
    for esc, ms in MOMENTOS.items():
        for i, t, _ in ms:
            if i not in dur or t > dur[i] - 1:
                print("MOMENTO FUERA", esc, i, t); mal += 1
    print("OK" if not mal else f"{mal} problemas")
