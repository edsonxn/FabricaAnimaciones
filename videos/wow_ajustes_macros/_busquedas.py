# -*- coding: utf-8 -*-
"""Escribe busquedas.json: UNA entrada por beat ({"url","desde"}), en orden, pensada contra la FRASE de ese beat (lo que la voz
nombra se ve: el menú correcto, la ventana de macros, la clase que dice). Copiado de wow_oro_30_50/_busquedas.py (30-nov-2026,
subagente A de clips, FASE 2). Fuentes MIRADAS en la fase 1 (`_candidatos_fase1.py` → `_candidatos.json` + `_fuentes_meta.json`:
veredicto de 152 fuentes, 34 vetadas) y momentos exactos por subtítulos automáticos (`_subs/`) y cuadros sueltos (`_cuadros.py`).
Escena overgear (scene-024…032): SIN clip de gameplay → el clip del beat es el fondo de marca (medios/_overgear/background/
Background.mp4 recortado al beat, `_overgear_fondo()`), y efectos pone encima logo, capturas y código.
DonPipeloTV nP7ZKNTAorQ: 31-93 = anuncio de Overgear → NUNCA.
`python _busquedas.py --check` = nº de entradas = nº de beats, ids sin duración, offsets fuera, tramos repetidos < 15 s y tramos
< 15 s de uno usado en OTRO video (fuentes.json de los demás `videos/*`, regla «no reciclar escenas»)."""
import glob
import json
import os
import re
import subprocess
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def Y(i):
    return "https://www.youtube.com/watch?v=" + i


# Atajos (id · qué enseña · recorte en guion.py SECUENCIA["recorte_por"] si hace falta)
DPT = "nP7ZKNTAorQ"     # DonPipeloTV es-MX, menús de Forever en español; cámara abajo-izq (recorte); 31-93 Overgear NO
BEL = "D7LQdqi8JEU"     # Bellular, todos los ajustes con capítulos (inglés, limpio; chip «B» al cambiar de capítulo)
DRY = "js-5FrAx1g0"     # Drygos, zoom a cada menú (limpio)
RAM = "HK7wA6t3Y9M"     # RampageWoW, ajustes (limpio, oscuro)
NOR = "yEed_40hISE"     # NorgannonHH es, macros (cámara abajo-izq)
XAR = "wT5_HHreR-s"     # Xaryu, foco (cámara abajo-izq)
XEN = "hLvKcw_ZTMA"     # xenulias es: 245 modelos/campo de visión, 946+ comando de cámara y cámara lejos
TWZ = "8dP_JQsc7F8"     # Twinz3n es, /castsequence (cámara abajo-izq)
KUN = "0gYPk_wFPzk"     # Kunen es-ES: 20 idioma, 569-602 Alt sobre la ranura (cámara + rótulo + reloj → recorte fuerte)
ZYB = "o-0L2pwrZXg"     # ZybakTV 48 s: macro /tar + calavera + ping
HUM = "vVC5Uj_HErA"     # RampageWoW 15 macros de cazador (40 auto shot, 326-367 mascota)
CYN = "se_v8UVue5U"     # Cynara guerrero: 96 actitud defensiva, 150 venda en combate
QSR = "qSrUzkkrqGA"     # UI completa con capítulos (cámara abajo)
HEAL = "exAWw1pc9uA"    # Dalaran vista del sanador (marcos con maná)
TANK = "ikc0w2K6x98"    # Dalaran vista del tanque
SFK = "3ZCuNEbPdUY"     # DankeyKong, Castillo de Colmillo Oscuro
SM = "GMal7M01l84"      # DankeyKong, Monasterio Escarlata (300 usado en ruta_forever)
DAL = "UZ7tLg_H-6c"     # DankeyKong, Dalaran (300/600/1500 usados en otros videos)
DISC = "iQz1-lwn3LU"    # sacerdote disc en Roca Negra
ST = "Qp524ZkqGEQ"      # sacerdote disc en el Templo Sumergido
LOOPY = "jwfy0H72Fv0"   # Loopy, cazador elfo de la noche (longplay)
BMH = "0F-A0iYEfMg"     # cazador de bestias (longplay)
HUN2 = "GiWYM0uZpSg"    # cazador longplay
ROG = "sjqfqxelxaY"     # pícaro trol longplay
ROGH = "wc47Kzmj-p0"    # pícaro humano 1-10
WLK = "8QIsTMwj1hs"     # brujo trol en Durotar (con otros jugadores)
SOLE = "dbPoGOcNTQg"    # brujo POV (logo abajo-izq)
RUI = "Ka5ryVOt9yc"     # Ruinas de Lordaeron
TG = "t13nQA8UDzs"      # Buscar grupo
DG = "D9jottfrJVE"      # guía de mazmorras, Buscar grupo
BHJ = "BHJRxcZ1L6s"     # macro de objetivo (limpio)
TKP = "TKp3YWK_6qc"     # Fairbanks 8 macros (avatar abajo-izq)
OG = None               # overgear: fondo de marca

BEATS = [
    # intro
    (ST, 612),      # 001 pulsas tu mejor hechizo en una mazmorra… no tengo suficiente maná
    (HEAL, 380),    # 002 tu sanador se quedó sin maná y nadie lo vio
    (XAR, 150),     # 003 el bicho rompió su oveja: no veías cuánto le quedaba
    (BHJ, 130),     # 004 se arregla en el menú de opciones y en el editor de macros
    ("irtAokEkNu0", 41),  # 005 sin add-ons: todo viene dentro del juego (gestor en pantalla)
    (XAR, 240),     # 006 el número uno: algo que el WoW de 2004 no tenía (foco)
    # reglas
    (TG, 65),       # 007 Iván: cuál es el chat global para buscar mazmorras
    ("xUK7MjlLgMk", 156),  # 008 tres cosas para que esto te sirva (Controles)
    (DRY, 548),     # 009 buscador arriba a la derecha de Opciones
    ("ngkj8CNgv0M", 70),  # 010 las macros: nombre, ícono, texto y a la barra
    (NOR, 20),      # 011 juego en español → nombres de hechizos en español (ventana de macros en español)
    ("Kkg_NAdRbmw", 100),  # 012 macros que Blizzard permite: un pulsado, una acción
    ("RwYXRKXu8O8", 28),   # 013 la ficha al final de cada puesto; macros en la descripción
    # 30 voz de error
    ("4cr64M6vhis", 0),    # 014 apagar la voz «no tengo suficiente…» (error en combate)
    (DISC, 151),    # 015 en una mazmorra lo oyes cientos de veces
    (DPT, 262),     # 016 Opciones › Audio › Diálogo › Sonidos de error (es)
    (RAM, 476),     # 017 el aviso sigue en letras rojas; solo se calla la voz
    ("4vVYWQksJIM", 263),  # 018 cinco segundos (buscador «error speech» + casilla)
    # 29 varita / disparo automático
    ("7IrwKGe1aW8", 20),   # 019 varita y disparo automático
    (HUM, 40),      # 020 Disparar es un interruptor: dos veces y se apaga
    (DISC, 410),    # 021 spameas el botón en una mazmorra
    (NOR, 395),     # 022 la macro con ! pegado a Disparar (es)
    (HUM, 60),      # 023 las dos en la ficha (cazador)
    # overgear (024-032): fondo de marca
    OG, OG, OG, OG, OG, OG, OG, OG, OG,
    # 28 texto de estado + números
    (DRY, 138),     # 033 vida y maná en números; los segundos de cada botón
    (BEL, 150),     # 034 el texto de vida y maná viene oculto
    (RAM, 256),     # 035 Opciones, Interfaz…
    (DPT, 236),     # 036 Texto de estado › Ambos (es)
    (DPT, 330),     # 037 Barras de acción › números de los tiempos de reutilización (es)
    ("2DTp8WfRmj4", 160),  # 038 cada botón cuenta sus segundos
    # burla0 Ricardo
    (ROG, 20533),   # 039
    (ROGH, 10005),  # 040
    (LOOPY, 10359), # 041
    # 27 pociones
    (ST, 718),      # 042 número 27: pociones de vida en un botón (bebe poción)
    (DISC, 238),    # 043 buscar la nueva en la bolsa
    (NOR, 340),     # 044 una línea por poción, la mejor arriba (es)
    (TKP, 258),     # 045 ejemplo: macro de pociones
    (NOR, 356),     # 046 comparten tiempo de espera
    (ST, 442),      # 047 golpe. Número 26, casi nadie lo conoce
    # 26 Alt sobre la ranura → débil: escenas.md (pantallazo/Flow)
    (KUN, 575),     # 048 Alt con el ratón encima de una ranura (guantes)
    (KUN, 590),     # 049 los guantes de tus bolsas, al lado de la ranura
    (DPT, 125),     # 050 sin abrir cinco bolsas llenas (bolsas abiertas)
    (WLK, 2498),    # 051 sabes en un segundo si traes algo mejor
    # 25 pings
    ("JGQGlzldnqc", 48),   # 052 la señal con una tecla (es)
    (BEL, 515),     # 053 se le asigna una tecla en Atajos de teclado
    ("xr_fq5GVL64", 40),   # 054 rueda con cuatro avisos
    ("dKBOQq0_3xc", 90),   # 055 señalas al bicho que va primero
    (DPT, 400),     # 056 pegarle. Y gracias a quienes nos escriben
    # gracias1
    (BMH, 5937),    # 057
    (RUI, 715),     # 058
    (LOOPY, 4159),  # 059
    # 24 barras de acción
    (DRY, 120),     # 060 número 24: barras de acción, 48 botones
    ("tgBfA2lEPtk", 22),   # 061 Opciones › Barras de acción: 2, 3, 4 y 5
    ("cVJ46Q4fmlw", 20),   # 062 sitio para todo; doce teclas cómodas
    ("2DTp8WfRmj4", 460),  # 063 Mayúsculas, Control, Alt (atajos)
    (DPT, 300),     # 064 48 botones; la montura en Mayúsculas+Espacio
    (QSR, 120),     # 065 la A y la D ya no giran (teclas de movimiento)
    (RAM, 142),     # 066 ahora lo mueven de lado; número 23
    # 23 venda a ti mismo
    (CYN, 150),     # 067 vendarte sin soltar al enemigo
    (TKP, 275),     # 068 la macro: la venda siempre para ti
    ("10aS7-ogFbw", 1600),  # 069 Venda de seda (pícaro se venda)
    ("EAzfsdolhl8", 420),  # 070 la macro. Número 22: la cámara
    # 22 cámara
    (BEL, 99),      # 071 la cámara vuelve sola a la espalda
    (DPT, 182),     # 072 Controles › Estilo de seguimiento › Nunca ajustar (es)
    (RAM, 296),     # 073 un jugador dice que es obligatorio
    ("UnjFIH7g8eA", 100),  # 074 horrible. Número 21: tu mascota
    # 21 mascota
    (HUM, 330),     # 075 curar, llamar y revivir: tres botones → uno
    (BMH, 3511),    # 076 si está contigo la cura; si no, la llama
    (HUM, 352),     # 077 los nombres van en español
    # 20 placas
    ("D0a3Dv0rRjo", 22),   # 078 placas que avisan cuando un bicho te pega
    (BEL, 700),     # 079 sección propia en Opciones; el aviso viene apagado
    (DRY, 334),     # 080 la barra cambia de color cuando va por ti
    (DPT, 612),     # 081 Apilar (es)
    (DPT, 668),     # 082 color de clase (es)
    # burla1 Luisito
    (DAL, 900),     # 083
    (HUN2, 2401),   # 084
    # 19 castsequence
    ("gTp3nM-RD2Q", 786),  # 085 número 19, magos: dos hechizos con la misma tecla
    (TWZ, 450),     # 086 macro de secuencia: Nova de Escarcha (es)
    ("OdgmkcWTLzc", 490),  # 087 Nova y luego Descarga de Escarcha
    (TWZ, 500),     # 088 seis segundos o cambias de objetivo: vuelve al principio
    (XAR, 535),     # 089 primero esto, y luego aquello
    # 18 maná del sanador
    (HEAL, 1030),   # 090 ver el maná de tu sanador
    (TANK, 621),    # 091 si eres tanque…
    (DRY, 66),      # 092 Display Power Bars solo con estilo de banda
    (DRY, 50),      # 093 Modo de edición › estilo de banda
    (BEL, 225),     # 094 el maná del sanador a la vista de todos
    (HEAL, 395),    # 095 en cero. Número 17
    # 17 objetivo automático
    ("VuUKBulAdNA", 270),  # 096 te quedas seleccionando un cadáver
    (BHJ, 60),      # 097 la macro suelta al muerto o al aliado y agarra al enemigo
    ("fw-3c3RJ7NE", 130),  # 098 ejemplo de mago con Descarga de Escarcha
    (BHJ, 32),      # 099 no la pongas en tus botones de curar
    (TANK, 640),    # 100 enemigo. Número 16: a quién le pega el bicho
    # 16 objetivo del objetivo
    (BEL, 364),     # 101 el marco del objetivo de tu objetivo
    (DRY, 88),      # 102 Opciones › Combate
    ("xUK7MjlLgMk", 99),   # 103 vital para cualquier contenido
    (SFK, 1336),    # 104 razón. Y gracias a Jonathan
    # gracias2
    (SOLE, 9960),   # 105
    (DAL, 1200),    # 106
    (CYN, 250),     # 107 Felipe… número 15, guerreros
    # 15 actitud + habilidad
    ("n1Rb_8Y7XLE", 35),   # 108 Abrumar solo en Actitud de batalla
    ("1kFSo7PcciQ", 366),  # 109 primer pulsado cambia, segundo lanza (es)
    (CYN, 96),      # 110 la del pánico: Actitud defensiva con arma y escudo
    (CYN, 450),     # 111 el nombre exacto de tu arma y tu escudo
    ("xUK7MjlLgMk", 390),  # 112 número 14: dos cosas que antes eran add-ons
    # 14 temporizador + medidor
    ("0joMKJiOYfc", 5),    # 113 el temporizador de golpes y el medidor de daño
    (BEL, 640),     # 114 la barra del temporizador
    ("carXAtO3pVI", 5),    # 115 el medidor de daño (opciones avanzadas)
    ("0joMKJiOYfc", 38),   # 116 Modo de edición
    ("carXAtO3pVI", 36),   # 117 solo para el combate
    # 13 stopcasting
    (SOLE, 5371),   # 118 a media Descarga de las Sombras
    (NOR, 58),      # 119 /stopcasting + Miedo (es)
    ("OdgmkcWTLzc", 510),  # 120 el mago: Nova de Escarcha
    (XAR, 617),     # 121 Miedo del brujo
    # burla2
    (WLK, 2199),    # 122 reino JcJ, camperos
    (XEN, 1016),    # 123 el número ocho: cámara lejos
    # 12 gestor de reutilizaciones
    (XEN, 985),     # 124 ver al campero antes. Número 12
    ("irtAokEkNu0", 6),    # 125 el gestor de reutilizaciones
    (DRY, 222),     # 126 el brujo ve sus DoTs (Inmolar)
    (BEL, 597),     # 127 opciones avanzadas + Modo de edición
    (DPT, 460),     # 128 me morí con la burbuja lista (es)
    ("pACDyOEWAJk", 81),   # 129 número 11, sacerdotes
    # 11 Tortura mental
    ("HebWxv-o1Vw", 290),  # 130 Tortura mental que no se corta
    (NOR, 420),     # 131 macro [nochanneling] (es)
    ("NpFWInbwbnU", 961),  # 132 pulsas todo lo que quieras
    ("pACDyOEWAJk", 752),  # 133 cambiando el nombre
    # 10 modelos y campo de visión
    ("Wo4bqFE5s2A", 54),   # 134 modelos de 2004 o actualizados
    ("AjdE8b3oX78", 19),   # 135 la elección no es para siempre
    (XEN, 245),     # 136 Gráficos › Modelos de personaje · campo de visión (es)
    (RAM, 330),     # 137 sin mover la cámara (campo de visión)
    # 9 Bengala → sin clip real: escenas.md (Flow/pantallazo)
    (BMH, 5129),    # 138 cazador
    ("10aS7-ogFbw", 1880),  # 139 macro [@cursor] (mecánica)
    (HUN2, 3915),   # 140 cazador
    (BEL, 128),     # 141 cuenta. Número 8 (distancia de cámara)
    # 8 cámara lejos
    (RAM, 274),     # 142 Opciones › Controles › distancia máxima
    (XEN, 942),     # 143 el comando en el chat y la cámara se va hacia atrás (es)
    (XEN, 1000),    # 144 ves a la patrulla antes
    (SFK, 1015),    # 145 te matan. Número 7
    # 7 macro de marcar
    (WLK, 1300),    # 146 megaservidor: bichos rodeados de jugadores
    (ZYB, 17),      # 147 la macro con el nombre del bicho
    (ZYB, 33),      # 148 calavera y marca
    (NOR, 265),     # 149 no hace nada sola (es)
    (BEL, 42),      # 150 pulsas. Número 6: una sola tecla
    # 6 tecla de interacción
    ("6oACYUixhVQ", 36),   # 151 hablar, saquear, minar: la tecla de interacción
    (BEL, 60),      # 152 se le asigna una tecla
    (BEL, 80),      # 153 hablas, abres el buzón, sacas la hierba
    (QSR, 480),     # 154 el objeto de misión antes que otro
    ("N_VGGie-7VA", 10),   # 155 despojar automáticamente
    # 5 pegar y curar
    (DISC, 300),    # 156 pegar y curar con el mismo botón
    (ST, 350),      # 157 enemigo: pega · aliado: cura
    (QSR, 1765),    # 158 ratón encima de la barra de un compañero
    ("0IeErqty910", 1031),  # 159 druida: Rejuvenecimiento y Fuego lunar
    ("0IpbxY9cV9A", 456),   # 160 en una mazmorra donde te toca pegar
    (HEAL, 705),    # 161 mirando. Número 4: el chat vacío
    # 4 chat por capa, Buscar grupo, idioma
    (TG, 93),       # 162 el chat general va por capa
    (DG, 200),      # 163 la herramienta Buscar grupo
    (DG, 220),      # 164 publicas tu papel y la mazmorra
    (BEL, 803),     # 165 Idioma y social › Idioma preferido
    (KUN, 20),      # 166 un jugador lo tenía en francés (es: «pon el juego en español»)
    (LOOPY, 22761), # 167 pocos hispanos en su capa (ciudad)
    (WLK, 1600),    # 168 tú.
    # 3 assist al foco
    (NOR, 225),     # 169 pones al tanque de foco (es)
    (NOR, 245),     # 170 /assist focus
    (SFK, 1977),    # 171 nunca le pegas al bicho equivocado
    (TANK, 680),    # 172 campos de batalla. Número 2
    # 2 ajustes de combate
    ("ZXl5zHUQalk", 24),   # 173 Opciones › Combate: tres ajustes nuevos
    (BEL, 420),     # 174 lanzamiento sobre el ratón…
    (SOLE, 5420),   # 175 el brujo pone sus maldiciones
    (BEL, 470),     # 176 tecla de lanzamiento al foco
    (RAM, 226),     # 177 escribe ratón o foco en el buscador
    (XAR, 20),      # 178 opciones. Y el número uno
    # 1 foco
    (XAR, 62),      # 179 el foco: un segundo objetivo
    (XAR, 115),     # 180 la calavera y el otro bicho en su propio marco
    (XAR, 190),     # 181 /focus · Polimorfia al foco
    (XAR, 135),     # 182 la oveja al bicho del foco sin soltar la calavera
    (XAR, 297),     # 183 Miedo, Trampa congelante, interrupción
    (SM, 2191),     # 184 el nueve de diciembre abren las bandas
    (XAR, 600),     # 185 sabes antes de que se rompa
    # cierre
    (SFK, 1700),    # 186 los treinta ajustes y macros
    (HEAL, 1679),   # 187 macros en la descripción
    (ROG, 14940),   # 188 José María: en otro monitor
    (SM, 3573),     # 189 suscríbete y compártelo con tu hermandad
    (RUI, 1118),    # 190 nos vemos en Azeroth
]

# FIJADO A MANO tras mirar las hojas de `medios`: gana sobre BEATS. Motivo en _rehacer.txt.
FIJO = {
    # ronda 1 (cuadros a tamaño real `_rec_hoja.py` → previews/_rec/*.jpg): motivo en _rehacer.txt
    "scene-045": (NOR, 325), "scene-048": (DPT, 140), "scene-049": (ROGH, 6000), "scene-052": (DPT, 378),
    # ronda 2 (hojas previews/medios_01..10 + cuadros _c_dpt2/_c_bel2/_c_bel3/_c_bel4/_c_xar2/_c_tkp)
    "scene-012": (NOR, 100), "scene-017": ("4vVYWQksJIM", 280), "scene-038": (QSR, 425), "scene-043": (HEAL, 543),
    "scene-047": (SM, 1155), "scene-072": (DPT, 172), "scene-102": ("xUK7MjlLgMk", 99), "scene-103": (DRY, 88),
    "scene-114": (BEL, 628), "scene-150": (BEL, 36), "scene-152": (QSR, 497), "scene-153": ("6oACYUixhVQ", 70),
    "scene-173": (BEL, 380), "scene-174": (BEL, 335), "scene-185": (XAR, 640), "scene-127": (QSR, 1290), "scene-165": (BEL, 802),
    # ronda 4 (previews/_rec/_comprobar_recortes.jpg): 166 Kunen = webcam + metas del stream + reloj encima → ciudad con jugadores
    "scene-166": (TG, 225),
    # ronda 5 (aviso del agente de efectos: texto quemado ajeno): 042 «Mana potion», 105 logo SOLE + «Minion>» gigante,
    # 144 «DESACTIVADO» de xenulias, 157 «Shield → mage», 159 caja de Kunen con la macro en inglés
    "scene-042": (LOOPY, 8000), "scene-105": (WLK, 900), "scene-144": (XEN, 1046), "scene-157": (ST, 334),
    "scene-159": ("SYKQna4qZww", 900), "scene-134": ("Wo4bqFE5s2A", 51.5),
}


def _duraciones():
    d = {}
    for f in glob.glob("_muestras*.log"):
        for ln in open(f, encoding="utf-8", errors="replace"):
            m = re.match(r"([\w-]{11}): (\d+)s ", ln)
            if m:
                d[m.group(1)] = float(m.group(2))
    try:
        for qs in json.load(open("_busqueda_yt.json", encoding="utf-8")).values():
            for lst in qs.values():
                for x in lst:
                    try:
                        d.setdefault(x[0], float(x[1]))
                    except (TypeError, ValueError, IndexError):
                        pass
    except Exception:
        pass
    return d


DUR = _duraciones()


def _otros():
    out = []
    for f in glob.glob("../*/fuentes.json"):
        if os.path.abspath(f) == os.path.abspath("fuentes.json"):
            continue
        try:
            for k, r in json.load(open(f, encoding="utf-8")).items():
                if not k.startswith("_") and isinstance(r, dict) and r.get("video"):
                    out.append((r["video"], float(r.get("desde", 0)), f.replace("\\", "/").split("/")[-2]))
        except Exception:
            pass
    return out


def desde_seguro(i, desde):
    dur = DUR.get(i)
    if not dur:
        return float(desde)
    tope = max(0.0, dur - 15)
    return float(min(desde, tope)) if desde > tope else float(desde)


def lista():
    out = list(BEATS)
    for k, v in FIJO.items():
        n = int(k[-3:]) - 1
        if 0 <= n < len(out):
            out[n] = v
    return out


def comprobar():
    b = json.load(open("beats.json", encoding="utf-8"))
    L = lista()
    print(f"{len(L)} entradas · {len(b)} beats" + ("" if len(L) == len(b) else "  ← NO COINCIDEN"))
    Lr = [(n, x) for n, x in enumerate(L) if x]
    sin = sorted({i for _, (i, _) in Lr if i not in DUR})
    malos = [f"{n + 1:03d}:{i}@{d}>{DUR[i]:.0f}" for n, (i, d) in Lr if i in DUR and d > DUR[i] - 15]
    rep = []
    for a, (n, (i, d)) in enumerate(Lr):
        for m, (j, e) in Lr[:a]:
            if j == i and abs(e - d) < 15:
                rep.append(f"{m + 1:03d}/{n + 1:03d}:{i}@{d}")
    otros = _otros()
    recic = [f"{n + 1:03d}:{i}@{d}≈{v}@{dd:.0f}" for n, (i, d) in Lr for (vi, dd, v) in otros if vi == i and abs(dd - d) < 15]
    overg = [n for n, (i, d) in Lr if i == "nP7ZKNTAorQ" and 25 <= d <= 95]
    print("sin duración:", sin or "-")
    print("offset fuera (se corrige solo):", malos or "-")
    print("tramos repetidos (< 15 s):", rep or "-")
    print("tramos ya usados en otro video (< 15 s):", recic or "-")
    print("DonPipelo 31-93 (anuncio Overgear):", overg or "-")
    print(len({i for _, (i, _) in Lr}), "fuentes distintas ·", sum(1 for x in L if not x), "beats de fondo de marca")
    return len(L) == len(b) and not sin and not rep and not recic and not overg


def _overgear_fondo(b):
    """medios/scene-NNN.mp4 = el fondo de marca de Overgear recortado a la duración del beat (bajar no los toca)."""
    src = os.path.join("medios", "_overgear", "background", "Background.mp4")
    dst = os.path.join("medios", b["id"] + ".mp4")
    if os.path.exists(dst) and os.path.getsize(dst) > 2000:
        return
    L = b["t1"] - b["t0"] + 0.3
    k = int(b["id"][-3:]) - 24
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-ss", f"{(k * 7.3) % 20:.2f}", "-i", src,
                    "-t", f"{L:.3f}", "-an", "-vf", "scale=1920:1080,fps=30", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "18", "-pix_fmt", "yuv420p", dst], check=True)


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(0 if comprobar() else 1)
    b = json.load(open("beats.json", encoding="utf-8"))
    L = lista()
    if len(L) != len(b):
        raise SystemExit(f"BEATS tiene {len(L)} entradas y hay {len(b)} beats")
    out = {}
    for x, e in zip(b, L):
        if e:
            out[x["id"]] = {"url": Y(e[0]), "desde": desde_seguro(*e)}
        else:
            _overgear_fondo(x)
            out[x["id"]] = {"q": "overgear background", "_archivo": "medios/_overgear/background/Background.mp4 "
                            "(fondo de marca de Overgear; sin gameplay; NO --rehacer)"}
    json.dump(out, open("busquedas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "beats → busquedas.json ·", len({i for i in L if i}), "tramos")
