# -*- coding: utf-8 -*-
"""Capa de EFECTOS del reel «Juchipila concentra casi todo el dengue de Zacatecas» (Noticias de Juchipila, 29-nov-2026).
La imagen entera es el MUNDO DE PAPEL en three.js (papel3d/papel.mp4, render de papel3d/render.py); aquí van encima los
subtítulos grandes (excepción a R13 solo para esta página), las cifras, los rótulos, el logo, los créditos y la tarjeta de cierre.
Zona segura de Facebook Reels: nada importante debajo de y≈.78 ni pegado a la derecha en la mitad baja.
  python fab.py jchn_261129_dengue fx --seco   ·   fx   ·   FAB_FX_FINAL=1 fx hoja
"""
import json
import os
import re
import kit_nj as K

W, H = K.W, K.H
AQUI = os.path.dirname(os.path.abspath(__file__))
PALETA = {"amarillo": (255, 204, 0), "crema": (241, 240, 230), "marino": (13, 24, 41), "rojo": (200, 35, 29)}
FIN = "scene-019:fin"

# ------------------------------------------------------------------ créditos (arriba a la derecha)
MAPA = "Mapa: © OpenStreetMap · relieve Terrarium"
ILUS = "Animación ilustrativa"
CREDITOS = {**{f"scene-{i:03d}": MAPA for i in range(1, 8)}, **{f"scene-{i:03d}": ILUS for i in range(8, 18)}, "scene-018": MAPA}


def _creditos():
    out = []
    for b, txt in CREDITOS.items():
        fn = K.credito(txt)
        w, h = fn(0, 1, []).shape[1::-1]
        out.append(dict(tipo="mg", fn=fn, de=b, a=f"{b}:fin", x=(W - 24 - w / 2) / W, y=(150 + h / 2) / H, sale=0, entra=0,
                        nombre="crédito " + b))
    return out


# ------------------------------------------------------------------ subtítulos (de timeline.json, palabra por palabra)
NUMEROS = [("veintisiete", "27"), ("veintitrés", "23"), ("diecinueve", "19"), ("diecisiete", "17"), ("cuatro", "4"), ("dos", "2")]
SUB_HASTA = 63.0          # desde «los comentarios» manda la tarjeta de cierre


def _palabras():
    tl = json.load(open(os.path.join(AQUI, "timeline.json"), encoding="utf-8"))
    ws = [[w["w"], w["s"], w["e"]] for e in tl["escenas"] for f in e["frases"] for w in f["words"]]
    out, i = [], 0
    while i < len(ws):
        for frase, cifra in NUMEROS:          # cifras en número, se leen más rápido
            n = len(frase.split())
            if " ".join(re.sub(r"[^\wáéíóúñ]", "", w[0].lower()) for w in ws[i:i + n]) == frase:
                out.append([cifra + re.sub(r"^[\wáéíóúÁÉÍÓÚñÑ]+", "", ws[i + n - 1][0]), ws[i][1], ws[i + n - 1][2]])
                i += n
                break
        else:
            out.append(list(ws[i]))
            i += 1
    return out


def _subtitulos():
    pal = [p for p in _palabras() if p[1] < SUB_HASTA]
    grupos, g = [], []
    for p in pal:
        g.append(p)
        largo = sum(len(x[0]) + 1 for x in g)
        if len(g) >= 4 or largo > 20 or p[0][-1] in ".,?!:" or p is pal[-1]:
            grupos.append(g)
            g = []
    out = []
    for k, g in enumerate(grupos):
        de = g[0][1] - .04
        a = grupos[k + 1][0][1] - .04 if k + 1 < len(grupos) and grupos[k + 1][0][1] - g[-1][2] < .6 else g[-1][2] + .35
        fn = K.subtitulo([(t, s - de, e - de) for t, s, e in g])
        out.append(dict(tipo="mg", fn=fn, de=round(de, 3), a=round(min(a, SUB_HASTA), 3), x=.5, y=.705, sale=.0,
                        nombre="sub " + " ".join(t for t, _, _ in g)))
    return out


def cifra(num, etiqueta, de, a, sub=None, desde=0, y=.27, miles=True):
    return dict(tipo="mg", fn=K.cifra(num, etiqueta, sub, desde, miles=miles), de=de, a=a, x=.5, y=y, sale=.05,
                nombre=f"cifra {num} {etiqueta.lower()}")


CAMARA = {}
FUNDIDO = {}

FX = [
    # el mundo de papel a cuadro entero, de principio a fin (la cámara y los cambios de página ya vienen en el render)
    dict(tipo="video", ruta=os.path.join(AQUI, "papel3d", "papel.mp4"), de=0, a=FIN, desde=0, vel=1.0, entra=0, sale=0,
         nombre="mundo de papel 3D"),
    dict(tipo="abre", en=0, dur=.4),
    dict(tipo="imagen", ruta="arte/logo_esquina.png", de=0, a="scene-019", x=.105, y=.07, ancho=182, entra=.4),
    # ---------------- contexto
    cifra(27, "CASOS EN EL ESTADO", ("suma", -.05), "scene-003:fin", sub="al 27 de noviembre", y=.25),
    cifra(19, "CASOS EN JUCHIPILA", ("eran", -.1), "scene-006:fin", sub="a mediados de mes eran 17", desde=17, miles=False, y=.25),
    # ---------------- cierre
    dict(tipo="pantalla", fn=K.cierre("¿Usted ya revisó / su patio esta semana?",
                                      ["Fuentes: Secretaría de Salud de Zacatecas",
                                       "vía Imagen Zacatecas, 27 de noviembre de 2026",
                                       "Mapa: © OpenStreetMap · animación ilustrativa"]),
         de="scene-019", a=FIN, entra=.4, sale=0, nombre="tarjeta cierre"),
    dict(tipo="cierra", en=(FIN, -.4), dur=.4),
] + _creditos() + _subtitulos()


def _ajusta(rotulos, maxw=960):
    """«A / B» = dos líneas; cada línea se achica hasta caber en `maxw` px (Poppins Black)."""
    from PIL import ImageFont
    ruta = next((p for p in (os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "Windows", "Fonts", "Poppins-Black.ttf"),
                             "C:/Windows/Fonts/Poppins-Black.ttf", "C:/Windows/Fonts/seguibl.ttf") if os.path.exists(p)))
    out = []
    for r in rotulos:
        lineas = [l.strip() for l in r["texto"].split(" / ")]
        tam = r.get("tam", 150)
        for l in lineas:
            while tam > 40:
                x0, _, x1, _ = ImageFont.truetype(ruta, tam).getbbox(l)
                if x1 - x0 + (tam * 1.4 if r.get("caja") else 0) <= maxw:
                    break
                tam -= 4
        paso = tam * 1.15 / H if not r.get("caja") else tam * 2.0 / H
        y0 = r.get("y", .5) - paso * (len(lineas) - 1) / 2
        for i, l in enumerate(lineas):
            out.append(dict(r, texto=l, tam=tam, y=round(y0 + i * paso, 4)))
    return out


ROTULOS = _ajusta([
    # gancho
    dict(texto="DENGUE · ZACATECAS", en=.3, a="scene-001:fin", tam=46, color="marino", caja="amarillo", y=.17, pop=0),
    dict(texto="JUCHIPILA", en="Juchipila", a="scene-002", tam=170, color="amarillo", y=.25),
    dict(texto="CONCENTRA CASI / TODO EL DENGUE", en="concentra", a="scene-002", tam=100, color="crema", y=.35),
    # contexto
    dict(texto="23 SE CONTAGIARON AQUÍ", en="se contagiaron", a="scene-004:fin", tam=56, color="marino", caja="amarillo", y=.20, pop=0),
    dict(texto="4 LLEGARON DE FUERA", en="llegaron de fuera", a="scene-004:fin", tam=50, color="crema", caja="marino", y=.265, pop=0),
    dict(texto="19 DE 23", en=("diecinueve", -.05), a="scene-005:fin", tam=220, color="amarillo", y=.24),
    dict(texto="SON DE JUCHIPILA", en="son de Juchipila", a="scene-005:fin", tam=46, color="marino", caja="crema", y=.33, pop=0),
    dict(texto="+2 APOZOL · +2 FRESNILLO", en="dos más", a="scene-007:fin", tam=50, color="crema", caja="marino", y=.20, pop=0),
    # jugoso
    dict(texto="LA BUENA NOTICIA", en="buena noticia", a=("todos recibieron", -.05), tam=46, color="marino", caja="amarillo",
         y=.17, pop=0),
    dict(texto="TODOS ATENDIDOS", en="todos recibieron", a="scene-008:fin", tam=110, color="amarillo", y=.135),
    dict(texto="0 HOSPITALIZADOS", en="ninguno", a="scene-009", tam=56, color="crema", caja="rojo", y=.20, pop=0),
    dict(texto="NO SE CONTAGIA / DE PERSONA A PERSONA", en="no se pasa", a="scene-009:fin", tam=52, color="crema", caja="marino", y=.17, pop=0),
    dict(texto="MOSCO", en="mosco", a="scene-010:fin", tam=170, color="amarillo", y=.17),
    dict(texto="Aedes aegypti", en="Aedes aegypti", a="scene-010:fin", tam=48, color="marino", caja="crema", fuente="semi", y=.245, pop=0),
    dict(texto="HUEVOS EN / AGUA QUIETA", en="agua quieta", a="scene-011:fin", tam=110, color="amarillo", y=.19),
    dict(texto="LAVA", en="lava", a="scene-014", tam=140, color="amarillo", y=.14),
    dict(texto="TAPA", en="tapa", a="scene-014", tam=140, color="amarillo", y=.21),
    dict(texto="VOLTEA", en="voltea", a="scene-014", tam=140, color="amarillo", y=.28),
    dict(texto="TIRA", en="tira", a=("Si tiene", -.1), tam=140, color="amarillo", y=.35),
    dict(texto="FIEBRE ALTA", en="fiebre alta", a=("vaya al", -.05), tam=130, color="amarillo", y=.15),
    dict(texto="DOLOR DE HUESOS / O DETRÁS DE LOS OJOS", en="huesos", a=("vaya al", -.05), tam=46, color="crema", caja="marino", y=.235, pop=0),
    dict(texto="VAYA AL / CENTRO DE SALUD", en="vaya al centro", a=("no se automedique", -.05), tam=110, color="amarillo", y=.17),
    dict(texto="NO SE AUTOMEDIQUE", en="no se automedique", a="scene-016:fin", tam=60, color="crema", caja="rojo", y=.17, pop=0),
    # cierre
    dict(texto="BRIGADAS EN LAS / ZONAS CON CASOS", en="brigadas", a="scene-017:fin", tam=54, color="marino", caja="amarillo", y=.17, pop=0),
    dict(texto="¿USTED YA REVISÓ / SU PATIO?", en="Usted ya", a="scene-018:fin", tam=110, color="amarillo", y=.22),
])

# ------------------------------------------------------------------ sonido: SFX y cama NUEVOS de ElevenLabs (prefijo nj_)
SFX = {
    "nj_cama_papel": ("Gentle warm instrumental background music, soft marimba and plucked pizzicato strings with light "
                      "glockenspiel, curious and hopeful, informative news feature mood, steady tempo, seamless loop", 22),
    "nj_hojas": ("Many sheets of paper flipping and fluttering in a quick cascade, paper cards turning over on a table, crisp", 3),
    "nj_pagina": ("Single large book page turning, crisp paper whoosh", 1.2),
    "nj_mosco": ("Close mosquito buzzing flying around, high pitched whine, realistic", 4),
    "nj_pop_papel": ("Small soft paper pop-up card snapping open, light cardboard flick", .6),
    "nj_golpe": ("Deep soft cinematic boom hit, short warm low impact", 2),
    "nj_contador": ("Fast soft mechanical counter ticking, numbers rolling, short", 1.2),
    "nj_espuma": ("Scrubbing a plastic bowl with soapy water and a brush, foamy bubbles, short", 1.5),
    "nj_tapa": ("Plastic bucket lid snapped shut, single click", .7),
    "nj_plato": ("Small ceramic plate flipped over on a tiled floor, light clink and water splash", 1),
    "nj_bolsa": ("Rubber tire tossed into a plastic garbage bag, thud and plastic rustle", 1.2),
    "nj_perro": ("A single friendly small dog bark, short, realistic", 1),
    "nj_pasos": ("Two people walking on a cobblestone street, footsteps, calm, outdoors", 4),
    "nj_grillos": ("Calm night ambience in a small Mexican town, crickets, faint distant dog, soft", 6),
}
PISTAS = [
    dict(sfx="nj_cama_papel", de=0, a=FIN, vol=.15),
    dict(sfx="nj_mosco", en=0, vol=.22),
    dict(sfx="nj_hojas", en=1.0, vol=.45),
    dict(sfx="nj_hojas", en=("Al veintisiete", .1), vol=.4),
    dict(sfx="nj_contador", en=("suma", -.05), vol=.3),
    dict(sfx="nj_pop_papel", en="Veintitrés se", vol=.4),
    dict(sfx="nj_pop_papel", en="cuatro", vol=.35),
    dict(sfx="nj_golpe", en=("diecinueve", -.05), vol=.45),
    dict(sfx="nj_contador", en=("eran", -.1), vol=.3),
    dict(sfx="nj_pop_papel", en="Apozol", vol=.35),
    dict(sfx="nj_pop_papel", en="Fresnillo", vol=.35),
    dict(sfx="nj_pagina", en=("La buena", -.75), vol=.55),
    dict(sfx="nj_hojas", en=("La buena", -.2), vol=.35),
    dict(sfx="nj_pop_papel", en="todos recibieron", vol=.4),
    dict(sfx="nj_pop_papel", en="persona a persona", vol=.35),
    dict(sfx="nj_mosco", en=("Lo transmite", -.1), vol=.3),
    dict(sfx="nj_hojas", en="que pone", vol=.35),
    dict(sfx="nj_pop_papel", en="cubeta", vol=.4),
    dict(sfx="nj_pop_papel", en="llanta", vol=.4),
    dict(sfx="nj_pop_papel", en="maceta", vol=.4),
    dict(sfx="nj_pop_papel", en="bebedero", vol=.4),
    dict(sfx="nj_perro", en="perro", vol=.35),
    dict(sfx="nj_espuma", en="lava", vol=.45),
    dict(sfx="nj_tapa", en="tapa", vol=.5),
    dict(sfx="nj_plato", en="voltea", vol=.45),
    dict(sfx="nj_bolsa", en="tira", vol=.45),
    dict(sfx="nj_pop_papel", en="fiebre", vol=.35),
    dict(sfx="nj_pasos", en="vaya al centro", vol=.3),
    dict(sfx="nj_golpe", en="no se automedique", vol=.35),
    dict(sfx="nj_pasos", en="brigadas", vol=.35),
    dict(sfx="nj_pagina", en=("Usted ya", -.45), vol=.55),
    dict(sfx="nj_grillos", de=("Usted ya", -.2), a=FIN, vol=.35),
    dict(sfx="nj_golpe", en="scene-019", vol=.35),
]
