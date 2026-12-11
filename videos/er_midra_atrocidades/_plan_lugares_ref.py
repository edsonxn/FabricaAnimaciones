# -*- coding: utf-8 -*-
"""Plan de clips POR FRASE (4-dic-2026) de «5 atrocidades de Elden Ring que PISASTE sin saberlo». Escribe plan_frases.json
(lo lee asignar_clips.py).    python _plan.py      ·   python _plan.py --ver <lista.json>  (filas para la hoja de comprobación)

Método: cada opción se eligió MIRANDO sus cuadros (hojas de contacto sin descargar: ffmpeg busca en la url 240p de yt-dlp) y
al final se hizo la hoja de comprobación de TODAS (4 cuadros por opción a +0,5/+3/+6/+8 s), mirada entera; lo que salía mal
(menús, pantalla negra, teletransporte al mapa, avisos) se cambió y se volvió a mirar. 94 frases, 2-3 opciones (3 si > 9 s).
Ningún momento (misma fuente ±9 s) en dos frases distintas; nada de lo ya usado en los demás videos er_* (±3 s).

Fuentes: base SourceSpy91 (longplay de 81 h sin comentarios, jugador de camisa y capa rojas) + vídeos cortos sin comentarios
para lo que el longplay no enseña (cadáver de la doncella, Dominula, la Aldea de los albináuricos, Albus/Latenna, Nepheli,
Gideon, Ensha, Iji, Ymir, Boc, Sellen, Bayle/Midra). Las cuatro «Escúchalo» (p1_3, p1b_3, p1c_2, p1d_5): opción 1 de la MISMA
fuente que el diálogo y acabando justo donde empieza (desde = inicio del diálogo − duración de la frase), nota «DIÁLOGO».
OJO p1d_5: AL 93 enseña ~11 s de Albus a oscuras antes de que aparezca Latenna (107,5): la voz ya nombra a Latenna.

Descartadas: TheGuideofAmon y Invincible Heaven (jugador desnudo), Hamo (sin camisa), Santaeid y LordRonz (armaduras raras),
Soul Cat, Soulslike, 100% Guides y Stratek de Gideon 512-596 (rótulos del autor), Dritix (marca de agua), Thistle (facecam),
Gamechive (logo), Krystal109 (copia de GamingVibesBD), Lee Caesar (no es la capilla), Silverfin (oscuro), GamerNurse y
Dreddeus (Dominula no se ve clara). Ventanas a evitar: SS 700+ (aviso de tutorial a los ~705), SS 215700/216300 (menús),
SS 130220 (salta al mapa), SS 393 (negro), MT 100 (menú), SS 178436 (menú a los +7), PanyapiN 37+ y Terry 110+/206+ (logo).

No encontrado en vídeo: el alma varada de Dominula («no me desuellen») → la aldea y las bailarinas (p4b_3/p4b_4); Gideon
dictando la dirección → Gideon en su biblioteca + rótulo de la aldea + Latenna en su cueva (p1d_3); el Árbol Áureo de cerca
desde Leyndell → primer vistazo al árbol (SS 696) y tejados dorados de Leyndell.
"""
import json
import os

S = "HJ6EIysyst8"
F = {  # alias: (id, nota)
    "SS": (S, "SourceSpy91, longplay sin comentarios"),
    "AL": ("gcxjsITgfBA", "Stratek: Albus y Latenna (diálogos, audio del juego)"),
    "NE": ("kEbyJcUMPGk", "Terry Goodwin: Nepheli sobre Gideon y la masacre (Mesa Redonda)"),
    "CN": ("LMPxbx6kyqk", "GamerNitesh sin comentarios: Capilla de la Espera"),
    "CP": ("DbK6pTGCqzs", "PanyapiN: el Dedo marchito en la Capilla de la Espera"),
    "CV": ("x0huEeaAneo", "GamingVibesBD sin comentarios: Capilla de la Espera"),
    "TG": ("B7i9bD9nr6s", "TheGamesEntertainer: entrar en la Capilla de la Espera"),
    "EW": ("r4qlqNdu76U", "TheEvilWolf sin comentarios: Capilla de la Espera"),
    "WQ": ("QT_5JSU_Hb8", "WoW Quests: escribir un mensaje con el Dedo marchito"),
    "RG": ("WpCNzUUy7yk", "Rugg0064: escribir un mensaje en el suelo"),
    "CB": ("C5bKyH9Lkfg", "PanyapiN: portal de las Cuatro Campanas a la Capilla de la Espera (Liurnia)"),
    "DB": ("I2KNu5xofXw", "BonfireVN: las bailarinas de Dominula (sin HUD)"),
    "DJ": ("uRPJRFltgEg", "Jason's Video Games Source: Dominula, la aldea del molinar"),
    "DA": ("LzvBnavhGBM", "Hacx7: el Apóstol Sacrodermo de Dominula"),
    "DS": ("ASLUNI0HYkE", "Sen: Dominula (planos fijos)"),
    "DE": ("cEw6iMyL0pc", "Stratek: el Zampaheces"),
    "GI": ("QiBbpaIssO0", "Stratek: Sir Gideon Ofnir en la Mesa Redonda"),
    "IJ": ("8No7XP-cnWg", "Stratek: Iji"),
    "EN": ("3W_Is9Lz2G8", "Unlimited Battle Fantasy: Ensha embosca en la Mesa Redonda"),
    "EA": ("aq7joLP1u8w", "areadhead: Ensha invade la Mesa Redonda"),
    "VK": ("U-IMQVYeI8s", "kenny HD sin comentarios: la Aldea de los albináuricos"),
    "VO": ("az2SBS2fFNU", "OniDal's Gaming: la Aldea y el Asesino de augurios con Nepheli"),
    "VN": ("10dpBUHsIyM", "NoFurtherComment: el Asesino de augurios con Nepheli"),
    "VS": ("Ogs11ER9u34", "syltefar sin comentarios: la Aldea de los albináuricos"),
    "SJ": ("GE7410sQbio", "Jason's Video Games Source: el alma de la Iglesia del Eclipse (Castillo de Sól)"),
    "SP": ("eyuUgEMKIAQ", "PlaystationSaurus Wrecks: Castillo de Sól hasta la Iglesia del Eclipse"),
    "RT": ("a1AtTWU3gz4", "Terry Goodwin: la Hoja dactilocida para Ranni"),
    "GF": ("fbfuJKMgoaA", "Games from Mars: Nokron y la Hoja dactilocida"),
    "BO": ("wxCRL22Nve8", "Stratek: Boc"),
    "SE": ("N9AH7Nn3db0", "Terry Goodwin: Sellen"),
    "YM": ("QqmUvolxf9g", "Stratek: el conde Ymir"),
    "BA": ("RLetVZ4eDWw", "Veloketh: Bayle el Pavoroso (sin HUD)"),
    "MI": ("jTMOQgJiwuc", "Veloketh: Midra (sin HUD)"),
    "NX": ("Yh2Cr54k_E4", "SlowlyMan: monje y espadachina Nox"),
    "NH": ("RFNmjB8qUos", "HereiBeTV: el atuendo de monje Nox"),
    "MT": ("yUqk8aA8jRc", "jackson sin comentarios: la Lágrima mimética"),
}

P = {
    "intro_0": "VK 10, VS 1680, VK 151",
    "intro_1": "VN 56, GI 140, VO 131",
    "intro_2": "GI 240, VS 2440",
    "introb_0": "SS 61119, SS 58479, SS 93240",
    "introb_1": "SS 242632, DS 160, SS 130262",
    "introb_2": "CB 30, SS 60399, SS 2500",
    "introc_0": "SS 103768, SS 270105, SS 103540",
    "introc_1": "VK 30, SS 129021, SS 245717",
    "introc_2": "YM 20, YM 120, YM 300",
    "introc_3": "CN 425, CN 435",
    "p5_0": "CV 347, SS 346",
    "p5_1": "CV 307, CP 1, SS 357",
    "p5_2": "CN 409, CP 26, CV 335",
    "p5_3": "CV 317, SS 259545",
    "p5b_0": "CN 391, WQ 84, RG 40",
    "p5b_1": "CV 326, SS 321, CN 382",
    "p5b_2": "CV 356, SS 366, CN 400",
    "p5b_3": "CP 11, EW 600, WQ 64",
    "p5b_4": "SS 384, CV 377, SS 375",
    "p5b_5": "CB 94, CB 120, CB 60",
    "p4_0": "DB 4, DJ 580",
    "p4_1": "SS 170636, DB 26, DA 22",
    "p4_2": "DB 37, DJ 630",
    "p4_3": "DB 48, DB 15, DS 150",
    "p4_4": "DJ 155, DB 57",
    "p4b_0": "DJ 205, DJ 255, DS 200",
    "p4b_1": "SS 177530, SS 170650, SS 222450",
    "p4b_2": "SS 696, SS 217500",
    "p4b_3": "DJ 305, DJ 405, DS 240",
    "p4b_4": "DJ 455, DS 270",
    "p4b_5": "DA 60, DA 90, DJ 530",
    "p4b_6": "DJ 105, DE 150, DJ 30",
    "p3_0": "GF 1, SS 129250",
    "p3_1": "SS 104255, SS 104287, SS 104267",
    "p3_2": "SS 129241, NX 20, SS 129043",
    "p3_3": "NH 105, NX 40",
    "p3_4": "SS 130248, SS 131380, SS 129307",
    "p3_5": "SS 129109, SS 130276, SS 128999",
    "p3b_0": "MT 45, MT 60, MT 80",
    "p3b_1": "SS 130290, SS 131400, SS 130315",
    "p3b_2": "GF 80, RT 10, SS 144652",
    "p3b_3": "GF 30, GF 60, SS 132400",
    "p3b_4": "RT 22, SS 144700, RT 50",
    "p3c_0": "IJ 60, IJ 300, IJ 460",
    "p3c_1": "IJ 560, IJ 640",
    "p3c_2": "SS 129153, SS 129417, SS 130304",
    "p3c_3": "SS 104300, SS 105127, SS 105217",
    "p2_0": "SS 131350, SS 106387, SS 107107",
    "p2_1": "SS 242540, SP 14",
    "p2_2": "SS 242767, SS 244730, SP 140",
    "p2_3": "SS 245106, SS 245170",
    "p2_4": "SS 243680, SJ 27, SP 100",
    "p2_5": "SJ 40, SP 150",
    "p2b_0": "SS 245082, SS 245095, SS 245072",
    "p2b_1": "SS 242590, SS 243172, SS 260200",
    "p2b_2": "SS 243400, SS 243890",
    "p2b_3": "SS 244708, SS 244752",
    "p2b_4": "SS 244775, SS 244850, SS 244906",
    "p2b_5": "SS 244820, SS 244873, SS 244940",
    "p2b_6": "SS 243750, SP 160, SJ 52",
    "p2c_0": "SS 242860, SS 243037, SP 30",
    "p2c_1": "SE 30, SE 100, SE 150",
    "p2c_2": "SS 245020, SS 243700, SP 60",
    "p2c_3": "SE 60, SE 180",
    "p2c_4": "VS 2000, VK 60, SS 245150",
    "p1_0": "VK 1, VN 1",
    "p1_1": "VK 46, VS 2280, VN 70",
    "p1_2": "VK 166, VS 2320, VK 91",
    "p1_3": "AL 24, VS 1720",
    "p1b_0": "AL 42, VK 121",
    "p1b_1": "AL 56, AL 70, VK 136",
    "p1b_2": "SS 260150, SS 261000, VK 181",
    "p1b_3": "NE 31, VN 36, VO 140",
    "p1c_0": "NE 58, VO 150",
    "p1c_1": "GI 340, GI 410, SS 290788",
    "p1c_2": "NE 13, NE 3",
    "p1d_0": "NE 67, VN 90, VO 160",
    "p1d_1": "VN 47, VO 120, VS 2120",
    "p1d_2": "EN 16, EA 58, EN 26",
    "p1d_3": "GI 600, VS 1640, SS 141896",
    "p1d_4": "SS 290800, GI 680, SS 290850",
    "p1d_5": "AL 93, SS 141920, AL 140",
    "p1e_0": "AL 122, SS 141950",
    "p1e_1": "GI 780, SS 290900, GI 100",
    "p1e_2": "VK 106, NE 77, SS 141980",
    "p1e_3": "VK 76, VS 2520",
    "cierre_0": "VS 2640, SS 242677, SS 129263",
    "cierre_1": "SS 242722, SS 91260, SS 132910",
    "cierre_2": "BO 30, BO 422, BO 600",
    "cierreb_0": "SS 60879, SS 246677, SS 170680",
    "cierreb_1": "BA 50, MI 150, BA 200",
    "cierreb_2": "SS 125599, SS 270195, SS 291750",
    "cierreb_3": "SS 61839, SS 178400",
    "cierreb_4": "TG 11, EW 610, TG 2",
}

NOTAS = {k: v.split(" | ") for k, v in {  # qué se ve en cada opción, en orden
    "intro_0": "aldea de noche, casas rotas y figura pálida | acantilado de la aldea con su torre | albináuricos atacando entre el fuego",
    "intro_1": "el Asesino de augurios en llamas (el jefe) | Gideon en su biblioteca de la Mesa Redonda | pelea en la aldea con Nepheli",
    "intro_2": "Gideon de pie entre sus libros | cuesta de tablas camino del pueblo",
    "introb_0": "cabalgas por Necrolimbo y peleas al paso | el mapa y luego a caballo de noche | cabalgata por Liurnia, ruinas al fondo",
    "introb_1": "Castillo de Sól entre la nieve | Dominula: bailarinas en corro, plano fijo | ruinas de Nokron bajo el cielo estrellado",
    "introb_2": "cabalgando por Liurnia hacia el campanario | cabalgata por Necrolimbo | a caballo por el bosque de Necrolimbo",
    "introc_0": "Ranni en la Torre de Ranni (subtítulos del juego) | la flor escarlata de Malenia | Ranni de nuevo en su torre",
    "introc_1": "la aldea de los albináuricos, oscura | cueva de Nokron | Campo sacroníveo, ventisca",
    "introc_2": "el conde Ymir en su catedral | Ymir, otro tramo | Ymir, plano fijo",
    "introc_3": "sales por la puerta de la capilla | la puerta abierta y el exterior",
    "p5_0": "puerta y rótulo «Chapel of Anticipation» | rótulo de la capilla y la terraza",
    "p5_1": "de pie en la capilla ante la puerta | despiertas en la capilla | sales a la terraza de la capilla",
    "p5_2": "el cadáver de la doncella contra el muro y su mensaje | lees el mensaje junto al cadáver | el cuerpo en el suelo y la estatua",
    "p5_3": "recoges el dedo (aviso de objeto) | Mohg, el del video anterior",
    "p5b_0": "en la capilla oscura, recoges algo | escribes un mensaje en el suelo | el editor de mensajes y el mensaje en el suelo",
    "p5b_1": "el menú con la descripción del Dedo marchito | descripción del dedo en el inventario | menú del inventario en la capilla",
    "p5b_2": "sales al exterior de la capilla | cruzas el puente de la capilla | dedo recogido junto al cuerpo",
    "p5b_3": "aviso del dedo y mensaje junto al cuerpo | la doncella pálida contra el muro | mensajes en el suelo",
    "p5b_4": "el Vástago injertado al salir | el Vástago en la explanada | terraza con el Vástago al fondo",
    "p5b_5": "el portal del campanario con la llave | el portal de las Cuatro Campanas | cabalgata por Liurnia hacia el campanario",
    "p4_0": "los molinos de Dominula entre la niebla | molinos y Apóstol",
    "p4_1": "rótulo «Altus Plateau» y el mapa | una bailarina de cerca | el Apóstol pelea entre los molinos",
    "p4_2": "bailarinas en corro | pelea con una bailarina",
    "p4_3": "el traje de bailarina de cerca | bailarinas entre flores | bailarinas en el pueblo",
    "p4_4": "caminas por Dominula | pies de las bailarinas",
    "p4b_0": "recorres la aldea | entre las casas de la aldea | la aldea desde un plano fijo",
    "p4b_1": "la Meseta Altus dorada camino de Leyndell | campos dorados de Altus | tejados dorados de Leyndell",
    "p4b_2": "el primer vistazo al Árbol Áureo | calles de Leyndell",
    "p4b_3": "el sur de la aldea | a caballo junto a la torre | bailarinas junto a la torre",
    "p4b_4": "junto a la torre de la aldea | bailarinas bailando alrededor de la hoguera",
    "p4b_5": "pelea con el Apóstol | el Apóstol | el Apóstol entre los molinos",
    "p4b_6": "la aldea de Dominula | el Zampaheces (subtítulos del juego) y su invasión | escaleras de la aldea",
    "p3_0": "rótulo «Nokron, Eternal City» y el camino | ruinas de Nokron",
    "p3_1": "ascensor a Siofra con el cielo estrellado | rótulo «Siofra River» | el cielo estrellado bajo tierra",
    "p3_2": "ruinas de Nokron de noche | monje Nox | ruinas de Nokron",
    "p3_3": "el atuendo de monje Nox | pelea con monjes Nox",
    "p3_4": "ruinas de Nokron | ruinas de Nokron | edificios de Nokron",
    "p3_5": "plataforma de Nokron | ruinas bajo el cielo estrellado | cueva de Nokron",
    "p3b_0": "la lágrima mimética te copia | la lágrima mimética | pelea con la lágrima mimética",
    "p3b_1": "Nokron bajo el cielo falso | ruinas y cielo estrellado | ruinas de Nokron",
    "p3b_2": "Tierra sagrada nocturna, la hoja | Ranni recibe la hoja | Ranni en su torre",
    "p3b_3": "Nokron bajo las estrellas | Tierra sagrada nocturna | ruinas de Nokron",
    "p3b_4": "Ranni | Ranni con su espada | Ranni",
    "p3c_0": "Iji con su yelmo | Iji | Iji",
    "p3c_1": "Iji | Iji",
    "p3c_2": "Nokron | Nokron | Nokron bajo las estrellas",
    "p3c_3": "el río Siofra | río Siofra | río Siofra",
    "p2_0": "ruinas de Nokron | Siofra | río Siofra",
    "p2_1": "Castillo de Sól en la nieve | patio nevado de Sól",
    "p2_2": "patio y escaleras del castillo | el Comandante Niall | la iglesia de Sól",
    "p2_3": "el alma de la azotea y la mitad del medallón | el medallón y de vuelta a la Mesa Redonda",
    "p2_4": "el alma de la Iglesia del Eclipse (subtítulos del juego) | el alma de la iglesia | iglesia de Sól",
    "p2_5": "el alma en la iglesia | el cuadro del eclipse",
    "p2b_0": "el alma de la azotea (subtítulos del juego) | el alma de la azotea | subes a la azotea",
    "p2b_1": "camino nevado a Sól | el castillo | el Árbol Hierático",
    "p2b_2": "interior del castillo | murallas del castillo",
    "p2b_3": "mapa y entrada a Niall | pelea con Niall",
    "p2b_4": "Niall | Niall | Niall",
    "p2b_5": "Niall | Niall | Niall",
    "p2b_6": "coges el Shotel del eclipse del altar | la iglesia del eclipse | el Shotel del eclipse",
    "p2c_0": "patio nevado de Sól | castillo de Sól | castillo de Sól",
    "p2c_1": "Sellen | Sellen | Sellen",
    "p2c_2": "azotea de Sól | el alma de la iglesia | escaleras de Sól",
    "p2c_3": "Sellen | Sellen",
    "p2c_4": "puente de cuerda de la aldea | la aldea | azotea de Sól",
    "p1_0": "rótulo «Village of the Albinaurics» | rótulo de la aldea",
    "p1_1": "cuesta de la aldea | albináuricos | el Asesino de augurios con Nepheli",
    "p1_2": "albináuricos | aldea en ruinas | vasijas de la aldea",
    "p1_3": "Albus sale de su vasija | figura pálida en la aldea",
    "p1b_0": "Albus | albináurico de la aldea",
    "p1b_1": "Albus te da el medallón | Albus | aldea en ruinas",
    "p1b_2": "el Árbol Hierático | el Árbol Hierático | la aldea arrasada",
    "p1b_3": "Nepheli en la Mesa Redonda | el Asesino de augurios | pelea con Nepheli",
    "p1c_0": "Nepheli | Nepheli peleando a tu lado",
    "p1c_1": "Gideon | Gideon | Gideon",
    "p1c_2": "Nepheli | Nepheli",
    "p1d_0": "Nepheli | el Asesino de augurios cae | el Asesino de augurios cae",
    "p1d_1": "el Asesino de augurios | el Asesino de augurios | la aldea en llamas",
    "p1d_2": "Ensha embosca en la Mesa Redonda | Ensha invade | Ensha",
    "p1d_3": "Gideon | rótulo de la aldea | Latenna y su lobo",
    "p1d_4": "jefe Gideon | Gideon | jefe Gideon",
    "p1d_5": "Albus y luego Latenna | Latenna y su lobo | Latenna",
    "p1e_0": "Latenna | Latenna",
    "p1e_1": "Gideon | jefe Gideon | Gideon",
    "p1e_2": "la aldea arrasada | Nepheli | Latenna",
    "p1e_3": "la aldea | pelea en la aldea",
    "cierre_0": "la aldea en llamas | Castillo de Sól | Nokron",
    "cierre_1": "el mapa | el mapa | el mapa",
    "cierre_2": "Boc | Boc | Boc",
    "cierreb_0": "cabalgata por Necrolimbo | Campo sacroníveo | Meseta Altus",
    "cierreb_1": "Bayle | Midra | Bayle",
    "cierreb_2": "Radahn | Malenia | Radagon",
    "cierreb_3": "cabalgata por Necrolimbo | dragón en Altus",
    "cierreb_4": "la doncella en la capilla | el cuerpo y el dedo | puerta de la capilla",
}.items()}
DIALOGO = {"p1_3": "AL", "p1b_3": "NE", "p1c_2": "NE", "p1d_5": "AL"}

MIN_SEP = 9
DUR = {"SS": 292441, "AL": 393, "NE": 101, "CN": 1036, "CP": 52, "CV": 422, "TG": 99, "EW": 4416, "WQ": 97, "RG": 50,
       "CB": 162, "DB": 78, "DJ": 697, "DA": 117, "DS": 315, "DE": 417, "GI": 951, "IJ": 751, "EN": 70, "EA": 220,
       "VK": 205, "VO": 180, "VN": 107, "VS": 3061, "SJ": 65, "SP": 185, "RT": 116, "GF": 90, "BO": 771, "SE": 210,
       "YM": 466, "BA": 425, "MI": 395, "NX": 90, "NH": 128, "MT": 124}


def lista():
    """[(alias, segundo, clave)] de todo el plan."""
    return [(a, int(s), k) for k, v in P.items() for a, s in (t.split() for t in v.split(","))]


def opciones():
    out = {}
    for k, v in P.items():
        ops = []
        for i, t in enumerate(v.split(",")):
            a, s = t.split()
            vid, nota = F[a]
            n = nota + (" · " + NOTAS[k][i] if k in NOTAS and i < len(NOTAS[k]) and NOTAS[k][i] else "")
            if i == 0 and DIALOGO.get(k) == a:
                n = "DIÁLOGO: " + n
            ops.append({"url": f"https://youtu.be/{vid}", "desde": int(s), "nota": n})
        out[k] = ops
    return out


def usados_antes():
    """url+segundo que ya usaron los demás videos del canal (videos/er_*/plan_frases.json y busquedas.json)."""
    import glob
    u = []
    for f in sorted(glob.glob("../er_*/plan_frases.json") + glob.glob("../er_*/busquedas.json")):
        if "er_lugares" in f:
            continue
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        pila = [d]
        while pila:
            x = pila.pop()
            if isinstance(x, dict):
                if x.get("url") and x.get("desde") is not None:
                    u.append((x["url"][-11:], float(x["desde"]), os.path.basename(os.path.dirname(f))))
                pila.extend(x.values())
            elif isinstance(x, list):
                pila.extend(x)
    return u


def verificacion(ruta):
    """Filas [etiqueta, id, desde] para la hoja de comprobación (4 cuadros por clip a +0,5/+3/+6/+8 s)."""
    filas = [[f"{k}#{i + 1} {a} {s}", F[a][0], s] for k, v in P.items()
             for i, (a, s) in enumerate((t.split()[0], int(t.split()[1])) for t in v.split(","))]
    json.dump(filas, open(ruta, "w", encoding="utf-8"), ensure_ascii=False)
    return len(filas)


if __name__ == "__main__":
    import sys
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    if len(sys.argv) > 2 and sys.argv[1] == "--ver":
        print(verificacion(sys.argv[2]), "filas")
        sys.exit()
    out = opciones()
    json.dump(out, open("plan_frases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    usos = lista()
    for i, a in enumerate(usos):
        for b in usos[i + 1:]:
            if F[a[0]][0] == F[b[0]][0] and a[2] != b[2] and abs(a[1] - b[1]) < MIN_SEP:
                print("  MISMO PLANO:", a, b)
    antes = usados_antes()
    for a, s, k in usos:
        for vid2, s2, f in antes:
            if F[a][0] == vid2 and abs(s - s2) <= 3:
                print("  YA USADO EN", f, ":", k, a, s, "~", s2)
    for a, s, k in usos:
        d = DUR.get(a)
        if d and s + 9 > d:
            print("  PASA DEL FINAL:", k, a, s, "dur", d)
    tl = json.load(open("timeline.json", encoding="utf-8"))
    dur = {f["key"]: f["t1"] - f["t0"] for e in tl["escenas"] for f in e["frases"]}
    for k, v in out.items():
        if dur.get(k, 0) > 9 and len(v) < 3:
            print("  FRASE LARGA CON < 3 OPCIONES:", k, round(dur[k], 1))
        if len(v) < 2:
            print("  < 2 OPCIONES:", k)
    import guion
    claves = [f"{e['id']}_{i}" for e in guion.ESCENAS for i in range(len(e["frases"]))]
    print(sum(len(v) for v in out.values()), "opciones;", len({F[a][0] for a, _, _ in usos}), "fuentes")
    print(len(out), "frases con plan; faltan:", [c for c in claves if c not in out], "sobran:", [c for c in out if c not in claves])
