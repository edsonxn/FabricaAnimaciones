# -*- coding: utf-8 -*-
"""Fuentes de clips COMPROBADAS para navi_secretos (18-dic-2026; formato de oot_borro/fuentes_clips.py). Altura con yt-dlp y
segundos mirados en hojas propias (cuadros sacados por seek del stream de 360p, hojas de 640x360 con el segundo impreso, fuera
del repo en %TEMP%/claude/navi_scan/). Cada clip elegido revisado en 3 cuadros (+0,5 s, +4,3 s, +8,1 s). Catálogo por frase:
clips_catalogo.md.

§R69: cada frase muestra lo que narra: Ocarina of Time N64 (LPA) o remake de Switch 2 (CINE/GLP) según cuál lo enseña mejor;
Majora's Mask N64 (MMA) para Taya/Tael/Skull Kid/Bombers/prólogo; Four Swords Adventures (NTR/NTD) para Navi Trackers y Tetra.
§R71: solo gameplay; ninguna fuente trae cara ni voz de youtuber. Lo que sí traen y hay que cortar va en RECORTE.

RECORTE = fracción que el motor recorta POR LADO (igual en x e y; luego cubre 16:9), o caja (izq, arr, der, abj) en fracciones
del cuadro cuando el marco no es simétrico. RECORTE_ESPECIAL = excepciones por (fuente, segundo de inicio) que pisan a RECORTE.
Ojo: en el longplay N64 (LPA) el jugador se llama «LPA», y sale así en los diálogos («LPA, get up!»).
"""

FUENTES_ID = {
    # Ocarina of Time N64 (original)
    "LPA": "_KO2a83jfas",      # LongplayArchive: Longplay of OoT (1080p, 33692 s, capítulos): limpio, 4:3 estirado a 16:9 con borde
                               #   negro fino arriba/abajo. Intro con «Each Kokiri has his or her own guardian fairy» 61-80, Navi
                               #   despierta a Link 215-262, Saria 282-298, tutoriales de Navi en el Árbol Deku 805-831, fijado
                               #   amarillo 1071-1083 / 2020-2060 / 4975-4980, Rey Dodongo 5725-5830, Ganondorf + «I can't get
                               #   close!» 31878-31902, regreso de Navi contra Ganon 32578-32586, Navi sale por la ventana 33582-33610.
                               #   NUNCA en clip: 1924-1935 (Kaepora: tema excluido), 33620-33632 («Presented by Nintendo»),
                               #   33676+ (logo del título), 85-110 (pesadilla de Ganondorf)
    "KH": "puJKoNtjEbE",       # StephenPlays: Hookshotting Keese (1080p, 47 s): Keese fijado en amarillo 15-25; marco NSO con
                               #   medallones a los lados -> caja; 30-34 menú de objetos (NO)
    # Ocarina of Time remake (Switch 2, 2026)
    "CINE": "L45cq1H2d1s",     # Gamer's Little Playground: OoT REMAKE All Cutscenes (2160p, 19508 s, capítulos): limpio. Navi en el
                               #   bosque 200-330, Saria y los kokiri con hada 418-453, Retoño del Árbol Deku 10900-10990, jardín
                               #   del castillo con Zelda 2746-3410, final: Link niño y Navi se va 19295-19335
    "GLP": "oLHiQX2wxrE",      # Gamer's Little Playground: OoT REMAKE 100 % No Commentary (2160p, 68087 s, 99 capítulos): HUD del
                               #   juego (minimapa abajo a la der.). Caverna de Hielo 41236-42593, Templo del Fuego 36811-40481,
                               #   barca del Templo de las Sombras 52556-52690 (se hunde 52674-52686), Ganondorf 65995-66070.
                               #   NUNCA: 52550 y 52672 (menús/partitura), 66071 (menú «Fairy Bow»)
    # Majora's Mask N64
    "MMA": "tvmMygmDSX4",      # LongplayArchive: Longplay of Majora's Mask (1080p, 42428 s): mismo marco que LPA. Prólogo con texto
                               #   175-210, bosque con niebla 210-240, Skull Kid con Taya y Tael 255-310 y 440-460, Taya con Link
                               #   Deku 585-615, Bombers 1077-1145 y 1395-1425
    # Four Swords Adventures (GameCube, Japón): Navi Trackers
    "NTR": "eKYg0xysz8g",      # Eurasia_M: Tetra's Trackers, hardware original, dos vistas (1080p, 3496 s): a la izq. la tele (GCN),
                               #   a la der. la GBA y un panel del autor; barra «TETRA'S TRACKERS / GCN / VS TINGLE» arriba -> caja
                               #   con solo la vista de la tele. 0-16 menú quieto (NO); 104 negro
    "NTD": "cnHtWLP-c94",      # PyoroX: Navi Trackers Demo Gameplay (720p, 44 s): demo OFICIAL de Nintendo (GBA + tele, rótulo
                               #   «ナビトラッカーズ» del juego); insignia promocional de Nintendo abajo a la der. (no del youtuber)
}

RECORTE = {
    "LPA": (0.0, 0.06, 0.0, 0.06),          # borde negro fino de la captura N64
    "MMA": (0.0, 0.06, 0.0, 0.06),
    "KH": (0.135, 0.0, 0.135, 0.0),         # fuera las columnas de medallones del marco
    "CINE": 0.0,
    "GLP": 0.0,
    "NTR": (0.0, 0.115, 0.34, 0.0),         # solo la vista de la tele (fuera barra superior, GBA y panel del autor)
    "NTD": 0.06,                            # fondo azul oscuro del montaje de la demo
}

# excepciones por (fuente, segundo de inicio)
RECORTE_ESPECIAL = {}

# NO sirven o no se usan: solo para mirar
DESCARTADAS = {
    "5c2Kb2RI2es": "Desilent49 MM intro: el stream no abrió (ERR en todas las hojas); el prólogo está en MMA",
    "Pr9pi6RhGZs": "Navi Trackers con mod de fans al inglés (RECREACIÓN de texto): hay NTR original japonés",
    "nZoEfjhTNB0 / XYLDD-7qh_o / m-D_E3X7Awo": "Navi Trackers con comentario/cara: sin mirar (NTR y NTD bastan)",
    "GZdQnp97FE0": "Keese con flechas de luz: 360p y 26 s (KH es 1080p)",
    "2J3rtihD58E": "Navi «Listen!» del remake en japonés: 10 s, demasiado corto para el motor",
    "rUZXFLqwblc": "sonidos de Navi en japonés: 20 s, Kakariko con niebla; no enseña nada que no tenga CINE",
    "__L2ecHKXJA / A-03sY_Btp8": "voces de Navi: imagen fija con logo y bandera (NO)",
    "GmxkUNP-Xv0": "ZeldaCentral NSO: ya lo usaron oot_borro y oot_mitos_reales; aquí LPA",
}
