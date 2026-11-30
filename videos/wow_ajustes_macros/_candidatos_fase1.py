# -*- coding: utf-8 -*-
"""FASE 1 del subagente A (30-nov-2026): fuentes de YouTube MIRADAS y VETADAS por escena del guion → _candidatos.json
({escena: [{url, desde, que_se_ve, recorte?}]}) y _fuentes_meta.json ({id: {canal, titulo, veredicto, motivo}}).
Cómo: `_buscar_fuentes.py` (149 búsquedas yt-dlp → _busqueda_yt.txt) → `_muestras.py` (12 cuadros sin bajar, ~150 fuentes →
previews/_muestras/<id>.jpg) → subtítulos automáticos (`_subs/`, `_subs_txt.py`) para el segundo exacto → `_cuadros.py`
(cuadros sueltos a 320 px en ese segundo: previews/_muestras/_c_*.jpg). Todo `desde` de abajo cae en un cuadro visto o en una
frase del subtítulo dentro de un tramo visto. `recorte` = (izq, arriba, der, abajo) sugerido para SECUENCIA["recorte_por"]
cuando hay cámara/logo en una esquina (medirlo a tamaño real en la fase 2). Ningún id de aquí está en busquedas.json de otros
videos/wow_* salvo los anotados en `reciclar_evitar` (otros tramos).
FASE 2 (tras beats): elegir 1 por beat, sin repetir tramos, → busquedas.json con _busquedas.py."""
import json
import os
import re
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def Y(i):
    return "https://www.youtube.com/watch?v=" + i


def c(i, desde, que, recorte=None):
    d = {"url": Y(i), "desde": float(desde), "que_se_ve": que}
    if recorte:
        d["recorte"] = list(recorte)
    return d


CAM_IZQ = (0.25, 0, 0, 0.25)   # cámara abajo a la izquierda (~24 % x 33 %): DPT, NORG, Xaryu, Cras, Zikorik mago
CHIP_BEL = (0.13, 0, 0, 0.13)  # rótulo «B» de Bellular abajo-izq solo al empezar cada capítulo

C = {
    "intro": [
        c("4cr64M6vhis", 0, "enano guerrero pega en la nieve y suena el error de recurso (clip de 10 s, limpio)"),
        c("exAWw1pc9uA", 380, "mazmorra Ciudad de Dalaran desde el sanador: pelea con marcos de grupo y barras de maná (limpio)"),
        c("ikc0w2K6x98", 621, "tanque jala un grupo en Dalaran, números de daño (limpio)"),
        c("wT5_HHreR-s", 140, "Xaryu: la oveja de la X se está acabando y la vuelve a poner (marco de foco arriba-izq)", CAM_IZQ),
    ],
    "reglas": [
        c("js-5FrAx1g0", 548, "Opciones con el BUSCADOR arriba a la derecha y «camera» escrito, resultados filtrados (zoom, limpio)"),
        c("js-5FrAx1g0", 541, "Menú del juego (Esc) con el botón «Macros» (limpio)"),
        c("o-0L2pwrZXg", 17, "ventana de macros grande: nombre, ícono, texto de la macro y botón Guardar (limpio)"),
        c("8dP_JQsc7F8", 668, "Twinz3n (cliente en español): menú de Opciones abierto mientras explica macros y bindeos", (0.22, 0, 0, 0.22)),
    ],
    "p30": [
        c("nP7ZKNTAorQ", 262, "DonPipeloTV, cliente es-MX: Opciones › Audio abierto (Sonidos de error)", CAM_IZQ),
        c("D7LQdqi8JEU", 795, "Bellular: Audio con «Error Speech» resaltado", CHIP_BEL),
        c("4vVYWQksJIM", 263, "buscador de Opciones con «error speech» escrito y la casilla (limpio)"),
        c("HK7wA6t3Y9M", 226, "buscador de Opciones con «error», resultados de audio (limpio, oscuro)"),
    ],
    "p29": [
        c("4OgI99NbzQU", 200, "cazador con Disparo automático en combate, barra del temporizador (limpio)"),
        c("vVC5Uj_HErA", 40, "cazador de noche con macros de disparo en la barra (limpio)"),
        c("yEed_40hISE", 395, "NorgannonHH (español): macro #showtooltip Disparar / /cast !Disparar en la ventana", CAM_IZQ),
        c("7IrwKGe1aW8", 20, "Zikorik: libro de hechizos, saca la varita y la pone en la barra", CAM_IZQ),
    ],
    "p28": [
        c("nP7ZKNTAorQ", 236, "DPT es-MX: Interfaz › Texto de estado con el desplegable abierto", CAM_IZQ),
        c("D7LQdqi8JEU", 156, "Bellular: Interface › Status Text desplegable Numeric/Percentage/Both"),
        c("js-5FrAx1g0", 138, "zoom a «Show Numbers for Cooldowns» marcada en Barras de acción (limpio)"),
        c("nP7ZKNTAorQ", 330, "DPT es-MX: Barras de acción › mostrar números para tiempos de reutilización", CAM_IZQ),
    ],
    "p27": [
        c("yEed_40hISE", 340, "NorgannonHH: macro de pociones (sanación / superior) en la ventana de macros", CAM_IZQ),
        c("Qp524ZkqGEQ", 718, "sacerdote en el Templo Sumergido usa una poción en plena pelea (limpio)"),
        c("iQz1-lwn3LU", 236, "sacerdote en Profundidades de Roca Negra busca la poción de maná (limpio)"),
    ],
    "p26": [
        c("0gYPk_wFPzk", 594, "Kunen (es-ES): panel del personaje, Alt sobre la ranura de guantes y los que trae en las bolsas — "
          "cámara abajo-izq, rótulo «ALT sobre una pieza» y reloj arriba: solo con recorte fuerte", (0.0, 0.14, 0.45, 0.31)),
        c("D7LQdqi8JEU", 597, "(apoyo) panel de personaje/ventana lateral abierta junto al mundo (Bellular)", CHIP_BEL),
    ],
    "p25": [
        c("xr_fq5GVL64", 36, "rueda de pings sobre la nieve: En camino / Atacar / Ayuda / Advertencia (limpio)"),
        c("dKBOQq0_3xc", 90, "pings y marcadores de mundo sobre el suelo (limpio)"),
        c("JGQGlzldnqc", 48, "SemperWoW (español): rueda de pings en Los Baldíos con grupo", (0, 0, 0.18, 0.18)),
        c("nP7ZKNTAorQ", 395, "DPT es-MX: sistema de marcas / rueda de gestos en el camino", CAM_IZQ),
    ],
    "p24": [
        c("js-5FrAx1g0", 125, "zoom al menú Barras de acción: Action Bar 2…8 con sus casillas (limpio)"),
        c("tgBfA2lEPtk", 22, "Opciones › Barras de acción y luego Modo de edición con las barras nuevas (limpio)"),
        c("cVJ46Q4fmlw", 20, "Opciones › Barras de acción marcando 2, 3, 4… (cámara chica abajo-izq)", (0.11, 0, 0, 0.11)),
        c("nP7ZKNTAorQ", 300, "DPT es-MX: barras de acción en español", CAM_IZQ),
    ],
    "p23": [
        c("se_v8UVue5U", 150, "Cynara: guerrero en combate se pone la venda; macro abierta a la izquierda (limpio)"),
        c("10aS7-ogFbw", 1595, "pícaro: Gubia y se venda en medio de la pelea (Zikorik, limpio)"),
        c("EAzfsdolhl8", 420, "primeros auxilios: cazador con mascota curándose en la costa", (0, 0, 0.0, 0.2)),
    ],
    "p22": [
        c("nP7ZKNTAorQ", 182, "DPT es-MX: Controles › Estilo de seguimiento de cámara › Nunca ajustar", CAM_IZQ),
        c("D7LQdqi8JEU", 105, "Bellular: «Camera Following Style» con el texto de ayuda de cada opción", CHIP_BEL),
        c("HK7wA6t3Y9M", 296, "Opciones › Cámara, desplegable de seguimiento (limpio, oscuro)"),
        c("0gYPk_wFPzk", 160, "Kunen: Options › Controls › Camera Following Style › Never Adjust (rótulo arriba)", (0.25, 0.12, 0, 0.13)),
    ],
    "p21": [
        c("vVC5Uj_HErA", 330, "ventana de macros del cazador: curar / revivir / llamar mascota en una (limpio, bosque de noche)"),
        c("UnjFIH7g8eA", 100, "cazador con su mascota en la nieve, peleando (limpio)"),
        c("0F-A0iYEfMg", 3511, "cazador de bestias con su mascota en la pradera (limpio)"),
    ],
    "p20": [
        c("nP7ZKNTAorQ", 612, "DPT es-MX: Placas de nombre › Apilar placas", CAM_IZQ),
        c("nP7ZKNTAorQ", 666, "DPT es-MX: Placas de nombre › aviso de amenaza y color de clase", CAM_IZQ),
        c("js-5FrAx1g0", 334, "zoom: Aggro Display › Flash, Nameplate Class Color (limpio)"),
        c("D7LQdqi8JEU", 700, "Bellular: menú Nameplates con el desplegable de color", CHIP_BEL),
        c("D0a3Dv0rRjo", 22, "medidor de amenaza integrado sobre la placa del bicho en Los Baldíos (limpio entre rótulos)"),
    ],
    "p19": [
        c("8dP_JQsc7F8", 450, "Twinz3n (español): escribe /castsequence en la macro y la prueba", (0.22, 0, 0, 0.22)),
        c("OdgmkcWTLzc", 490, "mago lanza Nova de Escarcha en la granja (cámara abajo-der)", (0, 0, 0.18, 0.18)),
        c("wT5_HHreR-s", 535, "Xaryu: Nova de Escarcha y Cono de frío en pelea", CAM_IZQ),
    ],
    "p18": [
        c("js-5FrAx1g0", 55, "zoom: Party Frames › «Use Raid Style Party Frames» (limpio)"),
        c("js-5FrAx1g0", 66, "zoom: Raid frames › Display Power Bars / Class Colors (limpio)"),
        c("D7LQdqi8JEU", 225, "Bellular: Modo de edición con los marcos de grupo estilo banda"),
        c("exAWw1pc9uA", 1030, "gameplay: marcos de grupo estilo banda con las barras de maná, en Dalaran (limpio)"),
    ],
    "p17": [
        c("BHJRxcZ1L6s", 60, "macro de seleccionar al enemigo y pegar: ventana a la izquierda, combate (limpio)"),
        c("o-0L2pwrZXg", 30, "selecciona el bicho más cercano y empieza a pegar (limpio)"),
        c("VuUKBulAdNA", 270, "macro /targetenemy explicada en español, campamento de bichos", (0.16, 0, 0, 0.16)),
    ],
    "p16": [
        c("D7LQdqi8JEU", 364, "Bellular: Combat › «Target of Target» marcada", CHIP_BEL),
        c("js-5FrAx1g0", 88, "Opciones › Combate con la casilla de Objetivo del objetivo (limpio)"),
        c("xUK7MjlLgMk", 99, "Opciones › Combate › Target of Target (limpio)"),
        c("ikc0w2K6x98", 640, "tanque en Dalaran: marco del objetivo y su objetivo durante la pelea (limpio)"),
    ],
    "p15": [
        c("se_v8UVue5U", 96, "Cynara: macro que te pone en Actitud defensiva con arma y escudo, en combate (limpio)"),
        c("n1Rb_8Y7XLE", 35, "macro que cambia a Actitud de batalla y pega (Fairbanks; avatar abajo-izq)", (0.11, 0, 0, 0.11)),
        c("1kFSo7PcciQ", 366, "Phobyac (español): guerrero peleando con sus macros de actitud", (0.14, 0, 0, 0.14)),
    ],
    "p14": [
        c("0joMKJiOYfc", 5, "Opciones avanzadas › activar el temporizador de golpes y colocarlo en Modo de edición (limpio)"),
        c("carXAtO3pVI", 5, "Opciones avanzadas › activar el medidor de daño, luego Modo de edición (limpio)"),
        c("js-5FrAx1g0", 380, "zoom: ventana del medidor de daño con su menú Damage Done / DPS / Healing (limpio)"),
        c("D7LQdqi8JEU", 640, "Bellular: barra del temporizador de golpes en combate"),
    ],
    "p13": [
        c("yEed_40hISE", 58, "NorgannonHH: /stopcasting + Miedo en la tecla F, explicado en español", CAM_IZQ),
        c("dbPoGOcNTQg", 5371, "brujo peleando con su abisario en Los Baldíos (logo abajo-izq)", (0.23, 0, 0, 0.23)),
        c("wT5_HHreR-s", 617, "Xaryu: un brujo enemigo lanza Miedo en la escolta", CAM_IZQ),
    ],
    "p12": [
        c("js-5FrAx1g0", 225, "zoom al gestor de reutilizaciones con Inmolar y los DoTs del brujo contando (limpio)"),
        c("irtAokEkNu0", 6, "Opciones avanzadas › activar el gestor; luego los íconos junto al personaje (limpio)"),
        c("D7LQdqi8JEU", 597, "Bellular: Cooldown Settings (elegir qué habilidades se muestran)", CHIP_BEL),
        c("nP7ZKNTAorQ", 460, "DPT es-MX: administrador de habilidades en el camino", CAM_IZQ),
    ],
    "p11": [
        c("HebWxv-o1Vw", 290, "sacerdote de las sombras en la Catedral Escarlata, canalizando sobre el bicho", (0.21, 0, 0, 0.21)),
        c("NpFWInbwbnU", 961, "sacerdote de las sombras nivel 40 en mazmorra, números de daño (cámara chica)", (0.18, 0, 0, 0.18)),
        c("yEed_40hISE", 420, "NorgannonHH: macro [nochanneling] para no cortar la canalización", CAM_IZQ),
        c("pACDyOEWAJk", 81, "sacerdote de las sombras subiendo en Los Baldíos (limpio)"),
    ],
    "p10": [
        c("Wo4bqFE5s2A", 54, "lado a lado: el mismo gnomo con el modelo de 2004 y el actualizado (limpio)"),
        c("AjdE8b3oX78", 19, "selección de personaje alternando STANDARD / HIGH DEF (rótulo del creador)"),
        c("hLvKcw_ZTMA", 245, "xenulias (español): Gráficos › Modelos de personaje", (0.2, 0, 0, 0.2)),
        c("HK7wA6t3Y9M", 330, "campo de visión al máximo en Opciones (limpio, oscuro)"),
    ],
    "p09": [
        c("10aS7-ogFbw", 1880, "SOLO LA MECÁNICA: macro /cast [@cursor] Distracción del pícaro (no es Bengala) — ventana de macros"),
        c("0F-A0iYEfMg", 5129, "(apoyo) cazador en la pradera, sin Bengala a la vista (limpio)"),
    ],
    "p08": [
        c("hLvKcw_ZTMA", 946, "xenulias (español): comandos de consola y la cámara se aleja (desde 962 limpio)", (0.2, 0, 0, 0.2)),
        c("D7LQdqi8JEU", 121, "Bellular: Max Camera Distance y la cámara lejos en el bosque"),
        c("HK7wA6t3Y9M", 274, "Opciones › Cámara › Distancia máxima (limpio)"),
    ],
    "p07": [
        c("o-0L2pwrZXg", 17, "ZybakTV: la macro /tar + calavera + ping escrita, y el bicho marcado al pulsarla (48 s, limpio)"),
        c("o-0L2pwrZXg", 33, "el bicho con la calavera y el ping encima tras pulsar la macro (limpio)"),
        c("yEed_40hISE", 265, "NorgannonHH: macro que busca al bicho, lo marca y lo pinguea", CAM_IZQ),
    ],
    "p06": [
        c("D7LQdqi8JEU", 42, "Bellular: tecla de interacción, el personaje habla/recoge sin clic"),
        c("nP7ZKNTAorQ", 106, "DPT es-MX: Opciones › Despojar automáticamente", CAM_IZQ),
        c("N_VGGie-7VA", 10, "activa Despojar automáticamente en Controles y saquea en la nieve (limpio)"),
        c("6oACYUixhVQ", 36, "tecla de interacción para objetos de misión (cámara abajo-izq)", (0.26, 0, 0, 0.26)),
    ],
    "p05": [
        c("iQz1-lwn3LU", 300, "sacerdote cura con Sanación relámpago y escudo en Roca Negra (limpio)"),
        c("Qp524ZkqGEQ", 350, "sacerdote disciplina cura y pega en el Templo Sumergido (limpio)"),
        c("0IpbxY9cV9A", 456, "sacerdote cura y castiga en la Excavación de los Humedales (limpio)"),
    ],
    "p04": [
        c("D9jottfrJVE", 200, "ventana «Buscar grupo» con la lista de mazmorras (limpio)"),
        c("t13nQA8UDzs", 65, "Buscar grupo abierto en la ciudad, grupos publicados (limpio)"),
        c("D7LQdqi8JEU", 803, "Bellular: Languages and Social › Preferred Online Language (≤ 8 s: a los 812 sale su logo)", CHIP_BEL),
        c("0gYPk_wFPzk", 20, "Kunen: menú, rótulo «Pon el juego en español» (cámara + rótulo: recorte fuerte)", (0.25, 0.14, 0, 0.13)),
    ],
    "p03": [
        c("yEed_40hISE", 225, "NorgannonHH: pone al tanque de foco y /assist a su objetivo", CAM_IZQ),
        c("ikc0w2K6x98", 621, "vista del tanque en Dalaran con el grupo pegando a su objetivo (limpio)"),
        c("3ZCuNEbPdUY", 1336, "grupo en el Castillo de Colmillo Oscuro pegándole al mismo bicho (limpio)"),
    ],
    "p02": [
        c("D7LQdqi8JEU", 420, "Bellular: menú Combat (mouseover / autolanzamiento) sobre la ciudad"),
        c("D7LQdqi8JEU", 470, "Bellular: «Focus Cast Key» con su desplegable"),
        c("ZXl5zHUQalk", 24, "Opciones › Combate (lanzamiento sobre el ratón, autolanzamiento) (limpio)"),
    ],
    "p01": [
        c("wT5_HHreR-s", 118, "Xaryu: oveja a la X por el foco mientras pega a la calavera; marco de foco arriba", CAM_IZQ),
        c("wT5_HHreR-s", 62, "Xaryu: clic derecho › Poner foco y la macro /focus", CAM_IZQ),
        c("yEed_40hISE", 226, "NorgannonHH: marco de foco junto al de objetivo", CAM_IZQ),
        c("wT5_HHreR-s", 297, "Xaryu: escolta con foco puesto en el sacerdote enemigo (evitar el ícono ▶ del 310)", CAM_IZQ),
    ],
    "overgear": [],
    "burla0": [
        c("jwfy0H72Fv0", 4159, "Loopy Longplays: cazador elfo de la noche en Teldrassil, paseo (limpio)"),
        c("wc47Kzmj-p0", 10005, "pícaro humano por el camino de Elwynn (limpio)"),
    ],
    "gracias1": [
        c("0F-A0iYEfMg", 5937, "pradera con ciudad al fondo, cazador montado (limpio)"),
        c("8QIsTMwj1hs", 1300, "brujo trol en Durotar entre otros jugadores (limpio)"),
    ],
    "burla1": [
        c("Ka5ryVOt9yc", 715, "grupo en las Ruinas de Lordaeron (limpio, oscuro)"),
        c("sjqfqxelxaY", 20533, "pícaro trol en el bosque (limpio)"),
    ],
    "gracias2": [
        c("jwfy0H72Fv0", 22761, "cazador en la ciudad (limpio)"),
        c("GiWYM0uZpSg", 3915, "cazador por la pradera (limpio)"),
    ],
    "burla2": [
        c("hLvKcw_ZTMA", 962, "cámara muy alejada en la selva: ves todo alrededor (limpio desde aquí)"),
        c("dbPoGOcNTQg", 9960, "brujo en un pueblo de la Horda (logo abajo-izq)", (0.23, 0, 0, 0.23)),
    ],
    "cierre": [
        c("3ZCuNEbPdUY", 1977, "grupo cerrando el Castillo de Colmillo Oscuro (limpio)"),
        c("exAWw1pc9uA", 1679, "grupo en Dalaran tras la pelea (limpio)"),
        c("GMal7M01l84", 2191, "Monasterio Escarlata, grupo peleando (limpio; NO el tramo 300 usado en ruta_forever)"),
    ],
}

NOTAS = {
    "sin_buen_candidato": {
        "p09": "Bengala: ningún clip limpio de la Bengala del cazador en Forever (búsquedas 'flare' devuelven Classic/SoD). "
               "→ Flow (cazador lanza Bengala, círculo de luz en el suelo) o pantallazo del círculo de suelo + ficha.",
        "p26": "Alt sobre la ranura: solo Kunen (cámara, rótulo y reloj encima). → recorte fuerte del panel o captura/Flow del "
               "panel del personaje con la columna de guantes al lado.",
        "p04": "Idioma preferido: solo Bellular 803-811 (8 s antes de su logo) y Kunen con rótulo; Buscar grupo sí hay limpio.",
        "p11": "Tortura mental: sombras en mazmorra solo con cámara (DannyGaminGnC, Toleduck) — recortar; ninguno limpio y en primer plano.",
        "p13": "Miedo del brujo en primer plano: solo NorgannonHH (explicado) y Xaryu (enemigo); brujo limpio sin el Miedo a la vista.",
    },
    "reciclar_evitar": {"GMal7M01l84": [300], "UZ7tLg_H-6c": [300, 600, 1500], "CSv7bEPMW0U": [300],
                        "sdAXLJUlags": "muy usado en errores_60/ruta_forever", "dlGeYLM0RI8": "muy usado en 4 videos"},
    "idioma": "Cliente en español: DonPipeloTV (es-MX), NorgannonHH, Twinz3n, xenulias, SemperWoW, Phobyac, Kunen (es-ES). "
              "Lo demás en inglés con el menú legible.",
}

# Veredicto de cada fuente MIRADA (12 cuadros + cuadros sueltos). ok = limpio · recorte = cámara/logo en una esquina ·
# parcial = solo algunos tramos sirven · vetada = no usar.
V = {
    # limpias
    "D7LQdqi8JEU": ("ok", "menús en inglés + gameplay; rótulo «B» abajo-izq al empezar capítulo; cabeza parlante 300/575/725; logo 812+"),
    "js-5FrAx1g0": ("ok", "Drygos: zoom a cada menú, sin cámara; botón SUBSCRIBE 99/481"),
    "HK7wA6t3Y9M": ("ok", "RampageWoW ajustes, sin cámara, oscuro"),
    "4vVYWQksJIM": ("ok", "Jurpi ajustes, sin cámara"), "xUK7MjlLgMk": ("ok", "menús quietos, sin cámara"),
    "YsUbbdDV4CA": ("ok", "menús + modo edición, sin cámara"), "mytMHTO66nk": ("ok", "modo edición, sin cámara"),
    "Mq005nBQUCw": ("parcial", "Bellular UI: cabeza parlante 568/773"), "2DTp8WfRmj4": ("ok", "modo edición; cabeza parlante 383"),
    "tgBfA2lEPtk": ("ok", "barras de acción"), "irtAokEkNu0": ("ok", "gestor de reutilizaciones"),
    "carXAtO3pVI": ("ok", "medidor de daño (Bue)"), "pClw7W5hJZ4": ("ok", "medidor de daño"),
    "0joMKJiOYfc": ("ok", "temporizador de golpes"), "6BlecAR89sA": ("ok", "temporizador de golpes, nieve"),
    "xr_fq5GVL64": ("ok", "pings (Bue)"), "dKBOQq0_3xc": ("ok", "pings; flechas rojas del creador 32/51"),
    "rl5J16tBZvk": ("ok", "modo edición"), "SNB5dUHxl3o": ("ok", "marco de objetivo en modo edición, 15 s"),
    "N_VGGie-7VA": ("ok", "despojar automáticamente"), "yRtnwaOrwrk": ("ok", "despojar; SUBSCRIBE al final"),
    "ZXl5zHUQalk": ("ok", "menú Combate"), "D0a3Dv0rRjo": ("parcial", "amenaza; textos del creador 15/35/82"),
    "Wo4bqFE5s2A": ("ok", "modelos lado a lado; rótulo de raza"), "AjdE8b3oX78": ("ok", "STANDARD/HIGH DEF rótulo"),
    "4cr64M6vhis": ("ok", "10 s, error en la nieve"), "jfo3lZ-ZRps": ("parcial", "texto de estado; cliente/canal polaco, revisar idioma"),
    "o-0L2pwrZXg": ("ok", "ZybakTV macro de marcar, sin cámara"), "BHJRxcZ1L6s": ("ok", "macro de objetivo"),
    "Kkg_NAdRbmw": ("ok", "macro en el desierto, plano quieto"), "RwYXRKXu8O8": ("ok", "macro brujo"),
    "ngkj8CNgv0M": ("recorte", "Fairbanks: avatar redondo arriba-der en algunos tramos"),
    "4OgI99NbzQU": ("ok", "Zikorik cazador, sin cámara"), "vVC5Uj_HErA": ("ok", "RampageWoW cazador, oscuro"),
    "UnjFIH7g8eA": ("ok", "PSVICE cazador mascota"), "se_v8UVue5U": ("ok", "Cynara guerrero, sin cámara"),
    "10aS7-ogFbw": ("ok", "Zikorik pícaro, sin cámara, oscuro"), "D9jottfrJVE": ("ok", "guía de mazmorras, Buscar grupo"),
    "t13nQA8UDzs": ("ok", "Buscar grupo; SUBSCRIBE 345"), "iQz1-lwn3LU": ("ok", "disc priest BRD; rótulos de hechizo chicos"),
    "Qp524ZkqGEQ": ("ok", "disc priest Templo Sumergido"), "0IpbxY9cV9A": ("ok", "sacerdote Excavación"),
    "exAWw1pc9uA": ("ok", "Dalaran vista del sanador"), "ikc0w2K6x98": ("ok", "Dalaran vista del tanque"),
    "3ZCuNEbPdUY": ("ok", "DankeyKong SFK"), "GMal7M01l84": ("ok", "DankeyKong Monasterio (300 usado en ruta_forever)"),
    "UZ7tLg_H-6c": ("ok", "DankeyKong Dalaran (300/600/1500 usados)"), "Ka5ryVOt9yc": ("ok", "Ruinas de Lordaeron"),
    "CSv7bEPMW0U": ("parcial", "Sala de los Thanes, muy oscuro (300 usado)"), "pACDyOEWAJk": ("parcial", "sombras; casi todo ventana de talentos"),
    "jwfy0H72Fv0": ("ok", "Loopy cazador"), "0F-A0iYEfMg": ("ok", "BM hunter longplay"), "GiWYM0uZpSg": ("ok", "cazador longplay, oscuro"),
    "sjqfqxelxaY": ("ok", "pícaro trol"), "wc47Kzmj-p0": ("ok", "pícaro humano 1-10"), "8QIsTMwj1hs": ("ok", "brujo trol 1 h"),
    "sdAXLJUlags": ("ok", "Loopy sacerdote — muy usado en otros videos"), "dlGeYLM0RI8": ("ok", "Loopy brujo — muy usado"),
    "qfCioiMsjWU": ("ok", "nieve, gráficos al máximo"), "3_dgpHg3S8E": ("parcial", "comparación de paisajes, no de modelos"),
    "EAzfsdolhl8": ("parcial", "primeros auxilios; cámara pequeña y láminas de mapa 534/591"),
    # con cámara/logo en una esquina
    "nP7ZKNTAorQ": ("recorte", "DonPipeloTV es-MX, cámara abajo-izq; ANUNCIO DE OVERGEAR 31-93 (no usar)"),
    "yEed_40hISE": ("recorte", "NorgannonHH, cámara abajo-izq"), "wT5_HHreR-s": ("recorte", "Xaryu, cámara abajo-izq"),
    "hLvKcw_ZTMA": ("recorte", "xenulias: cámara abajo-izq en menús, cabeza parlante 193/524/689/854; 937+ limpio"),
    "8dP_JQsc7F8": ("recorte", "Twinz3n, cámara abajo-izq; cabeza parlante al inicio"),
    "uhygRk2VYSY": ("recorte", "Cras, cámara abajo-izq"), "qSrUzkkrqGA": ("recorte", "cámara abajo, a la mitad izquierda"),
    "cVJ46Q4fmlw": ("recorte", "cámara chica abajo-izq"), "6oACYUixhVQ": ("recorte", "cámara abajo-izq"),
    "JGQGlzldnqc": ("recorte", "cámara chica abajo-der"), "SwCSI5o0WUM": ("recorte", "cámara redonda abajo-der"),
    "VClhdwcQ9aE": ("recorte", "Frostadamus, cámara abajo-izq"), "KGsChG2GAvo": ("recorte", "cámara abajo-izq grande"),
    "gTp3nM-RD2Q": ("recorte", "Zikorik mago, cámara abajo-izq"), "P-yVJLjrRBY": ("recorte", "Zikorik mago, cámara"),
    "7IrwKGe1aW8": ("recorte", "Zikorik varita, cámara"), "IeebkjoO894": ("recorte", "Fairbanks: avatar + carteles al inicio/fin"),
    "OHxMlPfj9_k": ("recorte", "Fairbanks: avatar + carteles"), "PqbTRBrEM1A": ("recorte", "Fairbanks: avatar + carteles"),
    "MQzVseBumtQ": ("recorte", "Fairbanks: avatar + carteles"), "uudrKNx7aFY": ("recorte", "Fairbanks: avatar + carteles"),
    "n1Rb_8Y7XLE": ("recorte", "Fairbanks: rótulos «#1 Charge» y carteles"), "TKp3YWK_6qc": ("recorte", "Fairbanks: carteles"),
    "_qf0TeMaHzA": ("recorte", "KORU, cámara izq"), "ngAXMbCujaw": ("recorte", "Xaryu mago, cámara abajo-izq"),
    "pH3Gs3NevEA": ("recorte", "emblema abajo-izq"), "1kFSo7PcciQ": ("recorte", "Phobyac es, cámara chica; cabeza parlante 197-281"),
    "VuUKBulAdNA": ("recorte", "perro-meme abajo-izq y textos «Como los autos…»"), "fw-3c3RJ7NE": ("recorte", "cámara abajo-der grande"),
    "xCd41aaIRP0": ("recorte", "cámara abajo-izq"), "d2htkYfXx-U": ("recorte", "Skook, cámara + recuadros de texto"),
    "UZg0c48jGaA": ("recorte", "cámara chica + logo de Twitch"), "FGFbubewuMk": ("recorte", "cámara abajo-izq"),
    "OdgmkcWTLzc": ("recorte", "cámara abajo-der"), "dbPoGOcNTQg": ("recorte", "logo «SOLE» abajo-izq"),
    "HebWxv-o1Vw": ("recorte", "DannyGaminGnC, cámara izq"), "8iwGoTkIgmQ": ("recorte", "DannyGaminGnC, cámara izq"),
    "W4fYgdgl-Hs": ("recorte", "DannyGaminGnC, cámara izq"), "tpCXcYpNyy8": ("recorte", "DannyGaminGnC, cámara izq"),
    "NpFWInbwbnU": ("recorte", "Toleduck, cámara chica abajo-izq"), "82JacaKJiKc": ("recorte", "cámara abajo-izq"),
    "e-NS-JgZV-o": ("recorte", "Skook, cámara abajo-izq + láminas 439/499"), "X8qhyteBCow": ("recorte", "Cliptis, cámara abajo-izq"),
    "tfx4z4NNS2I": ("recorte", "Cynara 1.ª versión, cámara arriba-der"), "SYKQna4qZww": ("recorte", "cámara abajo-izq + documentos"),
    "et0TBFpFGW4": ("recorte", "pantalla de personaje, cámara abajo-izq"), "S2Ce5Gzqtcw": ("parcial", "cámara + menús de un addon"),
    # parciales con cara o rótulos de otro canal
    "0gYPk_wFPzk": ("parcial", "Kunen es-ES: cámara + rótulos «CAPÍTULO» + reloj; único con Alt sobre la ranura"),
    "eczTHkHNMag": ("vetada", "Kunen bindeos: casi todo cabeza parlante con rótulos (solo 913-1038 juego con cámara)"),
    "TXA7yNm9jpw": ("parcial", "Kunen sacerdote: cabeza parlante + rótulos"), "0IeErqty910": ("parcial", "Kunen druida: cámara + rótulo con la macro"),
    "SdKGUDQkqyY": ("parcial", "Kunen guerrero: cabeza parlante + rótulos"), "pjTBIrhZKsw": ("parcial", "Kunen cazador: cámara + rótulos"),
    "-wFoqNarRQs": ("parcial", "Kunen brujo: cabeza parlante"), "twM65FYMIjc": ("parcial", "Kunen mago: cabeza parlante + rótulos"),
    "kIn3CXXb4fA": ("parcial", "Lahmia: casi todo cabeza parlante; juego con cámara 94/377/448/660"),
    "ck6xF85hlQ0": ("parcial", "JackFyah: tienda, cabeza parlante; algo de juego 266-565"),
    "I8rqqc2XedY": ("vetada", "láminas + cámara"),
    # vetadas
    "el3TGIbn2Oo": ("vetada", "Bellular-KB: láminas de teclado de otro canal y cabeza parlante (solo 408 juego)"),
    "mbE1MgbqVOo": ("vetada", "La Taberna del Gamer: todo láminas"), "Gu6EbS9WYpw": ("vetada", "La Taberna del Gamer: todo láminas"),
    "vSJbiYDqhwY": ("vetada", "La Taberna del Gamer: todo láminas"), "f0UwUpYNDMU": ("vetada", "Loru: cámara grande + bloc de notas"),
    "c4JoNaIBfko": ("vetada", "cámara grande que tapa"), "aPZkdZsUjpU": ("vetada", "cámara grande que tapa"),
    "_IBKev0Lsv4": ("vetada", "pantalla grabada con el teléfono"), "WUDkYP6zDUY": ("vetada", "pantalla grabada con el teléfono"),
    "cjre5j2KguE": ("vetada", "láminas"), "GCD1H31tpmg": ("vetada", "láminas que imitan el menú"),
    "-hobmFYocK0": ("vetada", "láminas"), "E0F061fAf9I": ("vetada", "láminas"), "7wvPD6yGHZI": ("vetada", "láminas + retail"),
    "gCo0nf9Ni9A": ("vetada", "página web + cámara"), "_W3hOy-hxK0": ("vetada", "documentos de texto"),
    "UIB37qaNDJc": ("vetada", "no es Forever (guía general/retail) + cámara + logo"), "hluNnUw8Ui4": ("vetada", "láminas sobre el juego"),
    "g4ROz-GN0dA": ("vetada", "subtítulos/rótulos quemados"), "7lyR3t3pJr8": ("vetada", "gráficos animados"),
    "jpa4WMyjWAs": ("vetada", "memes encima"), "nIab1LaCVjY": ("vetada", "Zaki Shen: logos «youtube/zakishen», «2K» + cámara"),
    "i--g61wnwl4": ("vetada", "cliente alemán + cámara"), "8zKz8n-kpXk": ("vetada", "cliente alemán"),
    "dCDisnG1aHM": ("vetada", "lanzador de Battle.net, no el juego"), "EO5t9anpTX0": ("vetada", "rótulos y gráficos encima"),
    "OxZqEgeUKRY": ("vetada", "cabeza parlante sobre el juego"), "fBAgArGOB-4": ("vetada", "cámara + páginas web"),
    "p4Lw8nMUyDs": ("vetada", "textos encima; variante «melón» de la oveja"), "7EgafKMO8Lg": ("parcial", "contador de FPS + cabeza parlante"),
    "FwDDZFysCks": ("vetada", "es NUESTRO video de add-ons"), "acz56z8t-DI": ("vetada", "no disponible"),
    "8xEfe7jpImI": ("vetada", "no se pudo leer (0/12 cuadros)"),
}

if __name__ == "__main__":
    busq = json.load(open("_busqueda_yt.json", encoding="utf-8"))
    meta = {}
    for g, qs in busq.items():
        for q, lst in qs.items():
            for i, d, ch, t in lst:
                meta.setdefault(i, {"canal": ch, "titulo": t, "dur": int(float(d or 0))})
    for f in os.listdir("."):
        if f.startswith("_muestras") and f.endswith(".log"):
            for ln in open(f, encoding="utf-8", errors="replace"):
                m = re.match(r"([\w-]{11}): (\d+)s \d+/\d+ · (.*)", ln.strip())
                if m and m.group(1) in meta and not meta[m.group(1)].get("titulo"):
                    meta[m.group(1)]["titulo"] = m.group(3)
    out = {}
    for i, (ver, mot) in sorted(V.items()):
        m = meta.get(i, {})
        out[i] = {"canal": m.get("canal", ""), "titulo": m.get("titulo", ""), "dur": m.get("dur", 0), "veredicto": ver, "motivo": mot}
    usados = set()
    for k, lst in C.items():
        for x in lst:
            vid = x["url"][-11:]
            usados.add(vid)
            if vid not in V:
                print("SIN VEREDICTO:", k, vid)
            elif V[vid][0] == "vetada":
                print("¡VETADA USADA!:", k, vid)
    cand = {"_nota": __doc__.strip().splitlines()[0], **NOTAS, **C}
    json.dump(cand, open("_candidatos.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(out, open("_fuentes_meta.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    n = sum(len(v) for v in C.values())
    print(f"{len(C)} escenas · {n} candidatos · {len(usados)} fuentes en candidatos · {len(out)} fuentes con veredicto "
          f"({sum(1 for v in V.values() if v[0] == 'vetada')} vetadas, {sum(1 for v in V.values() if v[0] == 'ok')} ok, "
          f"{sum(1 for v in V.values() if v[0] == 'recorte')} recorte, {sum(1 for v in V.values() if v[0] == 'parcial')} parcial)")
