# -*- coding: utf-8 -*-
"""Raros 20-50 (10-dic-2026) · efectos. Tiempos = segundos ABSOLUTOS de timeline.json (voz del 10-dic, 24:09).
Cada raro: FICHA nueva (mg_botin.ficha_raro: oro = raro, rojo = élite raro, huella = domesticable; la leyenda de `regla`),
MAPA M original de su zona con el retrato en sus coordenadas de Wowhead Forever, TOOLTIP real (fuente/objetos.json, es-MX;
entre corchetes = sin traducción oficial), BOLSAS de probabilidad (solo con muestra ≥ 30) y tarjetas de comentario.
Animaciones NUEVAS (§R48, nucleo/mg_botin.py): ficha_raro · bolsas · conjunto · reloj · barra_lista (20→1 con tipos).
Atlas: si existe atlas/render/at_gancho.mp4 entra en el gancho (≤ 30 %, cargado al inicio); si no, el gancho va con MG."""
import json as _json
import os
import textwrap

from PIL import Image, ImageDraw

import mg_atlas as A
import mg_botin as B
from fx_comun import *  # noqa: F401,F403
from fx_comun import _D, _fin, _fundido  # noqa: F401

BL, GR, VE, AZ = (240, 236, 226), (170, 170, 170), (30, 255, 0), (0, 112, 221)
CAL = {0: GR, 1: (255, 255, 255), 2: VE, 3: AZ}
S_VERDE, S_GRIS, S_ORO = (36, 132, 48), (96, 96, 100), (176, 128, 30)
ROJO_PNJ = (255, 48, 32)
OBJ = _json.load(open(os.path.join(_D, "fuente", "objetos.json"), encoding="utf-8"))
CODIGO = ("Usa el código CRONICAS10", -1.75)
FIN_OG = ("Número diecisiete", -.4)


# ------------------------------------------------------------------ atajos (tiempos ABSOLUTOS en `en`)
def pz(en, dur, pieza, _etq, **kw):
    import cv2 as _cv2
    import numpy as _np

    def fn(dt, du, m):
        im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        pieza(im, dt, dur=du, **kw)
        return _cv2.cvtColor(_np.array(im), _cv2.COLOR_RGBA2BGRA)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=.5, y=.5, sale=.01, nombre="atlas " + _etq, ver=1.0)


def _img(src):
    if src is None or isinstance(src, Image.Image):
        return src
    if os.path.exists(str(src)):
        return Image.open(src).convert("RGBA")
    return pil(src)


def dato(en, ico_, texto, xy, dur=3.0, lado="der", tam=78):
    return pz(en, dur, A.icono_dato, "dato " + texto, xy=xy, icono=_img(ico_), texto=texto, tam=tam, lado=lado)


def sello(en, texto, xy, dur=2.6, color=(178, 30, 24), giro=-10, tam=1.0):
    return pz(en, dur, A.sello, "sello " + texto, xy=xy, texto=texto, color=color, giro=giro, tam=tam)


def veredicto(en, texto, xy, dur=3.0):
    return pz(en, dur, A.placa_veredicto, "veredicto " + texto, xy=xy, texto=texto)


def placa(en, nombre, xy, sub="", dur=3.0, color=ROJO_PNJ):
    return pz(en, dur, A.placa_nombre, "placa " + nombre, xy=xy, nombre=nombre, sub=sub, color=color)


_SALTA = ("Nivel de objeto", "Durabilidad", "Precio de venta", "(", "La bendición de Kalimdor", "Sello de las zhebras",
          "Capa de pellejo de raptor", "Botín de", "Probabilidad de Botín")


def tt(en, item, x=1130, y=250, dur=6.0, extra=()):
    """tooltip REAL del objeto (fuente/objetos.json, Wowhead Forever es-MX). Nombre sin corchetes; líneas largas partidas."""
    o = OBJ[str(item)]
    nombre = o["lineas"][0].strip("[]")
    lin = []
    for s in o["lineas"][1:]:
        if s.startswith(_SALTA) and not s.startswith("(2) Conjunto"):
            continue
        s = s.replace("[", "").replace("]", "")
        verde = s.startswith(("Equipar:", "Uso:", "Probabilidad al acertar:", "(2) Conjunto"))
        amarillo = s.startswith('"')
        for k, trozo in enumerate(textwrap.wrap(s, 44)):
            lin.append((trozo, VE if verde else ((255, 209, 0) if amarillo else BL)))
    lin += [(s, c) for s, c in extra]
    return pz(en, dur, A.tooltip, "tooltip " + nombre, x=x, y=y, icono_img=pil(o["icono"]), nombre=nombre, lineas=lin,
              calidad=CAL[o["calidad"]])


CARA = {m: os.path.join(_D, "caras", f"{m}.png") for m in (6371, 11011, 7975, 4424)}   # cabeza recortada (§R44)


def _ret(model):
    if model in CARA:
        return Image.open(CARA[model]).convert("RGBA")
    return npc(model) if isinstance(model, int) else pil(model)


def ficha(en, model, nombre, nivel, elite, dom, sub, dur=5.0, xy=(300, 330)):
    ret = _ret(model)
    return pz(en, dur, B.ficha_raro, f"ficha {nombre}", xy=xy, retrato=ret, nombre=nombre, nivel=nivel, elite=elite,
              domesticable=dom, sub=sub)


# 10-dic (§R69): raro SIN NINGÚN VIDEO (Mosh'gra, Trepazoso, Alma de Tanaris) → su modelo grande ENCIMA del clip de la zona,
# como en las miniaturas del canal: contorno blanco brillante, sombra, respira y se acerca despacio, placa roja de élite/raro.
_GRANDE = os.path.join(_D, "caras", "grandes")


def _modelo_grande(model, alto):
    from PIL import ImageFilter
    r = os.path.join(_GRANDE, f"{model}.png")
    im = Image.open(r).convert("RGBA") if os.path.exists(r) else npc(model)
    im = im.crop(im.getbbox())
    im = im.resize((round(im.width * alto / im.height), alto), Image.LANCZOS)
    m = 26
    base = Image.new("RGBA", (im.width + 2 * m, im.height + 2 * m), (0, 0, 0, 0))
    a = Image.new("L", base.size, 0); a.paste(im.getchannel("A"), (m, m))
    borde = a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3)).point(lambda v: min(255, int(v * 1.6)))
    glow = a.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * .55))
    base.alpha_composite(Image.merge("RGBA", (*[Image.new("L", base.size, 255)] * 3, glow)))
    base.alpha_composite(Image.merge("RGBA", (*[Image.new("L", base.size, 255)] * 3, borde)))
    base.alpha_composite(im, (m, m))
    return base


def raro_grande(en, dur, model, nombre, sub, x=430, alto=640, y_pie=1000, ancho_max=760):
    import cv2 as _cv2
    import numpy as _np
    cap = _modelo_grande(model, alto)
    if cap.width > ancho_max:
        cap = cap.resize((ancho_max, round(cap.height * ancho_max / cap.width)), Image.LANCZOS)
    capa, mg_ = A.sombra(cap, r=18, op=.6, dy=14)

    def fn(dt, du, m):
        im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        al = A.env(dt, du, .45, .4)
        if al > 0:
            k = A.suave(dt / .55)
            esc = (.86 + .14 * k) * (1.0 + .035 * dt / max(du, 1)) * (1 + .008 * _np.sin(dt * 2.1))
            w, h = capa.width * esc, capa.height * esc
            A.pegar(im, capa, x - w / 2, y_pie - h + mg_ * esc + 40 * (1 - k), al, esc)
            A.placa_nombre(im, dt - .3, (x, y_pie - cap.height * esc - 8), nombre, sub, dur=min(du - .3, 3.4), color=ROJO_PNJ)
        return _cv2.cvtColor(_np.array(im), _cv2.COLOR_RGBA2BGRA)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=.5, y=.5, sale=.01, nombre=f"atlas raro grande {nombre}", ver=1.0)


def bol(en, n, item, texto, nota="", xy=(960, 840), dur=5.0):
    return pz(en, dur, B.bolsas, f"bolsas {texto}", xy=xy, n=n, icono=pil(OBJ[str(item)]["icono"]), texto=texto, nota=nota)


def mapa_r(nom, puntos, de, a, marcas, titulo=None, sub=None, zmax=1.45, estilo=None):
    """puntos = [(x, y, nombre, sub, modelo|"ico:…")] en coordenadas de Wowhead (0-100 = mapa M de la zona).
    Con título: estilo "oro" (título centrado; en los demás cae debajo de la barra de la lista)."""
    fot = lambda f: (CARA.get(f) or npcR(f)) if isinstance(f, int) else f
    if titulo and not estilo:
        estilo = "oro"
    return mapa(nom, [(x, y, n, s, fot(f)) for x, y, n, s, f in puntos], de, a, marcas, titulo, sub, zmax=zmax, estilo=estilo)


# ------------------------------------------------------------------ BARRA 20→1 (tipo de cada puesto)
TIPO = {20: (0, 0), 19: (0, 1), 18: (1, 0), 17: (0, 0), 16: (0, 1), 15: (0, 1), 14: (0, 1), 13: (1, 0), 12: (1, 0),
        11: (1, 0), 10: (1, 0), 9: (1, 0), 8: (1, 0), 7: (1, 0), 6: (1, 0), 5: (0, 1), 4: (1, 0), 3: (0, 1), 2: (1, 0), 1: (1, 1)}
PUESTOS_B = [(n, bool(TIPO[n][0]), bool(TIPO[n][1])) for n in range(20, 0, -1)]
TRAMOS = [(20, 95.0, 150.0), (19, 150.0, 207.5), (18, 207.5, 255.0), (17, 332.5, 395.0), (16, 395.0, 462.5),
          (15, 462.5, 525.0), (14, 525.0, 597.5), (13, 597.5, 662.5), (12, 662.5, 710.0), (11, 710.0, 775.0),
          (10, 775.0, 825.0), (9, 825.0, 880.0), (8, 880.0, 937.5), (7, 937.5, 997.5), (6, 997.5, 1062.5),
          (5, 1062.5, 1130.0), (4, 1130.0, 1192.5), (3, 1192.5, 1255.0), (2, 1255.0, 1322.5), (1, 1322.5, 1410.0)]


def _barra(act, entra):
    return lambda im, dt, du, m: B.barra_lista(im, dt, PUESTOS_B, act, entra, dur=du)


BARRA = []
for _j, (_n, _a, _b) in enumerate(TRAMOS):
    _ent = _j == 0 or TRAMOS[_j - 1][2] < _a - .05
    BARRA.append(atlm(_a, _b - _a, _barra(_n, _ent), f"barra de la lista N.º {_n}"))


def _leyenda(im, dt, du, m):
    """leyenda del mapa (regla): rombo dorado, rombo rojo, huella; cada fila entra en su marca."""
    a = A.env(dt, du, .3, .4)
    if a <= 0:
        return
    filas = [("RARO", "lo matas solo", B.ORO_R, None), ("ÉLITE RARO", "con cuidado o con alguien", B.ROJO_R, None),
             ("DOMESTICABLE", "un cazador lo puede domesticar", None, B.HUELLA)]
    pl = A.placa(700, 330, op=232)
    d = ImageDraw.Draw(pl)
    f1, f2 = A.fuente("cinzel", 34, "Black"), A.fuente("friz", 24)
    for i, (t1, t2, col, ico_) in enumerate(filas):
        k = A.suave((dt - m[i]) / .35) if i < len(m) else 0
        if k <= 0:
            continue
        y = 40 + i * 96
        if col:
            r = 26
            d.polygon([(60, y + 26 - r), (60 + r, y + 26), (60, y + 26 + r), (60 - r, y + 26)], fill=col + (int(255 * k),),
                      outline=(20, 14, 8, 255))
        else:
            pl.alpha_composite(B._ico(B.A_ico(ico_), 56), (32, y - 2))
        d.text((120, y - 4), t1, font=f1, fill=A.ORO_C + (int(255 * k),))
        d.text((120, y + 42), t2, font=f2, fill=(214, 200, 170, int(255 * k)))
    A.pegar(im, A.sombra(pl, 8, .6)[0], 1180, 300, a)


# ================================================================== GANCHO 0-55
GANCHO = [
    pz(5.6, 4.6, A.icono_dato, "dato verde", xy=(1240, 830), icono=pil("inv_misc_pelt_wolf_02"), texto="UN VERDE… AL VENDEDOR",
       tam=78, lado="der"),
    sello(9.0, "Y DE REGRESO, A PIE", (1300, 420), dur=2.4, color=S_GRIS, tam=.8),
    pv(12.0, "logo_wow_forever", "World of Warcraft Forever", dur=4.4, x=.76, y=.40, tam=440),
    *[dato(14.4 + i * .55, OBJ[str(it)]["icono"], "", (330 + i * 150, 860), dur=4.2 - i * .4, tam=96)
      for i, it in enumerate((284386, 285190, 282778, 286556, 282007))],
    tt(18.4, 284386, x=1120, y=230, dur=3.4),
    atlm(22.5, 3.9, lambda im, dt, du, m: [A.medallon(im, dt - k * .55, (520 + k * 440, 640), npc(mo), no, "Los Baldíos",
                                                       dur=du - k * .55, color=B.ROJO_R)
                                           for k, (mo, no) in enumerate(((4424, "Humar"), (6084, "Velocrín"), (1337, "Takk")))],
         "tres raros de Los Baldíos"),
    ficha(26.6, "inv_misc_head_dragon_01", "Escaldaron", 43, True, False, "nuevo de Forever", dur=3.6),
    dato(28.4, "inv_misc_head_dragon_01", "CABEZA = MISIÓN", (1250, 820), dur=2.0),
    ficha(30.3, 140469, "Mosh'gra", 41, False, False, "Claros del Río", dur=4.6),
    sello(32.5, "NO SOLTABA NADA", (1380, 760), dur=2.6),
    atlm(35.8, 10.0, _barra(20, True), "barra presentación 20"),
    dato(42.3, "inv_misc_map_01", "SU ZONA", (1250, 520), dur=3.6),
    dato(43.4, "ability_tracking", "SUS COORDENADAS", (1250, 640), dur=2.5),
    dato(44.6, "inv_misc_bag_10", "LO QUE SUELTA", (1250, 760), dur=1.4),
    ficha(46.2, 4424, "Humar el Señor Orgulloso", 23, True, True, "el N.º 1", dur=7.8),
    sello(50.8, "SIN MATARLO", (1300, 760), dur=3.3),
]

# ================================================================== REGLA 55-95
REGLA = [
    atlm(58.4, 13.0, _leyenda, "leyenda del mapa", marcas=[58.6, 62.7, 67.8]),
    mapa_r("ocaso", [(21.8, 26, "Lupos", "punto 1", 11412), (33.8, 29.8, "Lupos", "punto 2", 11412)], 72.0, 77.0,
           [72.9, 74.0], "Varios puntos por raro", "y muchos patrullan"),
    sello(77.3, "SIN TIEMPOS OFICIALES", (960, 520), dur=3.6),
    veredicto(81.2, "¿una hora exacta? desconfía", (1300, 880), dur=3.6),
    dato(85.6, "inv_misc_note_01", "LO QUE REGISTRAN LOS JUGADORES", (330, 840), dur=4.0),
    sello(90.2, "MUESTRA PEQUEÑA = TE AVISO", (1300, 520), dur=2.8, tam=.8),
]

# ================================================================== N.º 20-18
P20 = [
    ficha(95.5, 14257, "Señor Pescador", 44, False, False, "Marjal Revolcafango", dur=5.8),
    mapa_r("marjal", [(54.4, 62.6, "Señor Pescador", "54, 63 · nivel 44", 14257)], 101.6, 106.4, [102.6]),
    sello(107.4, "SIN ÉLITE", (1380, 420), dur=2.6, color=S_ORO),
    tt(113.4, 285094, dur=8.2),
    bol(118.2, 4.46, 285094, "≈ 4-5 DE CADA 10", "casi la mitad de las veces", dur=4.0),
    dato(124.4, "trade_fishing", "PESCA +15", (330, 830), dur=3.6),
    veredicto(128.0, "pesca mejor que la tuya", (1320, 880), dur=3.2),
    sello(135.0, "SORPRENDENTEMENTE RESISTENTE", (960, 460), dur=3.4, tam=.8),
    dato(139.0, "trade_fishing", "SUBE PESCA AL SUBIR", (330, 830), dur=4.6),
]
P19 = [
    ficha(151.0, 2850, "Bestia de cloaca", 50, False, True, "canales de Ventormenta", dur=5.6),
    sello(157.6, "EN VENTORMENTA", (1380, 760), dur=2.6),
    veredicto(164.0, "el guardia: «es decorativo»", (1320, 380), dur=4.0),
    mapa_r("ventormenta", [(47.1, 59.5, "Bestia de cloaca", "47, 60 · nivel 50", 2850)], 172.8, 181.6, [174.6],
           "Ventormenta", "decenas de puntos de aparición"),
    tt(182.6, 282047, dur=6.6),
    bol(185.8, 8.89, 282047, "≈ 9 DE CADA 10", dur=3.8),
    dato(190.6, B.HUELLA, "CAMINO AL BANCO", (330, 830), dur=5.2),
    sello(200.3, "CAZA EN PANTUFLAS", (760, 780), dur=4.4),
]
P18 = [
    ficha(208.2, 4600, "Supervisor Rigger", 24, True, False, "Sierra Espolón · 64, 51", dur=5.8),
    mapa_r("espolon", [(64.4, 50.6, "Supervisor Rigger", "64, 51 · élite 24", 4600)], 211.4, 217.6, [212.6]),
    tt(218.6, 284400, dur=7.2),
    dato(224.4, "trade_mining", "MINERÍA +5", (330, 830), dur=3.4),
    veredicto(229.0, "muere y te hereda el puesto", (1320, 880), dur=4.0),
    bol(234.2, 3.19, 284400, "≈ 1 DE CADA 3", "nivel 21 · se liga al recogerlo", dur=5.4),
    dato(240.9, "classicon_warrior", "GUERRERO", (330, 640), dur=4.6),
    dato(241.9, "classicon_paladin", "PALADÍN", (330, 760), dur=3.6),
    sello(248.0, "ÉLITE: LLEVA VENDAS", (1300, 520), dur=4.2, color=S_VERDE),
]

# ================================================================== OVERGEAR 255-332,5 (fondo de marca debajo de todo)
OVERGEAR = [
    dict(tipo="video", ruta=OG + r"background\Background.mp4", bucle=True, de=("Y si un élite como el Supervisor", -.4),
         a=FIN_OG, entra=.4, nombre="og fondo de marca"),
    ficha(255.6, 4600, "Supervisor Rigger", 24, True, False, "dos veces seguidas", dur=9.3, xy=(330, 460)),
    sello(261.4, "¿EL RARO… O LA PELEA?", (1300, 520), dur=3.4),
    rot(("Para eso existe el patrocinador", -.2), "Jugar mejor la pelea", sello="!", dur=4.4),
    dict(tipo="video", ruta=OGF + "white-og-small-logo.mp4", croma=True, bucle=True,
         de="Este video lo patrocina Overgear", a="El enlace está en la descripción, y hay", entra=.3, sale=.3, nombre="og logo esquina"),
    dict(tipo="video", ruta=OGF + "cards-1-coaching_green-screen_wow-forever.mp4", croma=True, en=("Este video lo patrocina Overgear", .3),
         dur=4.0, sale=.25, nombre="og coaching"),
    pant("og_coaching_25nov", ("Son sesiones individuales", -3.0), ("Un coach mira tus talentos", .7), zoom=(1.0, 1.07),
         pan=(0, 0, -.02, .04)),
    dict(tipo="video", ruta=OGF + "2 pair_green_wow-forever.mp4", croma=True, en="Un coach mira tus talentos", dur=4.0, sale=.25,
         nombre="og pros"),
    pv(("con la versión del juego", -.3), "logo_wow_forever", "La versión de hoy", dur=4.4, x=.72, y=.46, tam=540),
    pant("og_coaching_wins", ("Porque las guías no siempre", -.1), ("Y si todavía vas camino", .7), zoom=(1.0, 1.08),
         pan=(-.6, 0, -.25, .1), ruta=os.path.join(_D, "medios", "_overgear", "coaching_pagina_25nov_completa.jpg"), nombre="og coaching (página completa)"),
    dict(tipo="video", ruta=OGF + "cards-2_green-screen_wow-forever.mp4", croma=True, en="Y si todavía vas camino del", dur=3.6,
         sale=.25, nombre="og leveling"),
    E.rotulo_e(("Contra un élite raro", -1.6), "Su botín… o la reparación", sello="×2", dur=7.0, izq=150, y=.72),
    dict(tipo="video", ruta=OGF + "Reviews_v3_redscreen_march_wow-forever.mp4", croma="rojo", en=("una rotación limpia", -.2),
         dur=4.0, sale=.25, nombre="og reseñas"),
    pant("og_coaching_precio", ("Si reservas dos horas", -2.9), ("El enlace está en la descripción", .4), zoom=(1.0, 1.06)),
    dict(tipo="video", ruta=OGF + "packshot-text_greenscreen_wow-forever.mp4", croma=True, en="El enlace está en la descripción, y hay",
         a=CODIGO, entra=.2, nombre="og packshot", ver=2.5),
    dict(tipo="video", ruta=CREATIVO, croma=True, de=CODIGO, a=FIN_OG, entra=.15, nombre="og CODIGO", ver=3.0),
]

# ================================================================== N.º 17-14
P17 = [
    ficha(333.1, 140469, "Mosh'gra", 41, False, False, "Claros del Río", dur=5.2),
    sello(340.4, "ZONA NUEVA DE FOREVER", (1340, 760), dur=3.4, tam=.85),
    dato(344.2, "inv_bannerpvp_01", "NIVEL 36-44 · EN DISPUTA", (330, 840), dur=3.0),
    mapa_r("claros", [(62.2, 35.8, "Mosh'gra", "62, 36 · nivel 41", 140469)], 347.4, 356.2, [350.2], "Claros del Río",
           "facción de Orgrimmar: presa de la Alianza"),
    raro_grande(343.3, 4.0, 140469, "Mosh'gra", "nivel 41", x=1500, alto=600),
    raro_grande(359.4, 36.0, 140469, "Mosh'gra", "nivel 41", x=400, alto=660),
    sello(361.5, "NUNCA. NI UNA VEZ.", (1300, 520), dur=5.0),
    dato(367.6, "inv_misc_note_02", "AJUSTE OFICIAL", (1300, 840), dur=4.0),
    tt(375.9, 281676, dur=6.0),
    bol(381.1, 2.08, 281676, "≈ 1 DE CADA 5", "se ligan al equiparlas: se venden", dur=5.6),
    veredicto(389.0, "para la leyenda, no tanto", (1320, 880), dur=3.8),
]
P16 = [
    ficha(395.6, 11414, "Viejo Saltariscos", 42, False, True, "Tierras del Interior", dur=6.0),
    mapa_r("interior", [(15.6, 53, "Viejo Saltariscos", "16, 53 · nivel 42", 11414)], 401.8, 408.4, [402.8]),
    tt(408.7, 284040, dur=8.0),
    sello(418.6, "BOTAS PARA SALTAR RISCOS", (960, 470), dur=3.0, color=S_ORO, tam=.8),
    veredicto(422.0, "alguien se divirtió mucho ese día", (1320, 880), dur=3.4),
    bol(425.8, .67, 284040, "MENOS DE 1 DE CADA 10", "algunos reinos: más de 10 de oro", dur=11.6),
    com(438.1, "UgywniOrkcVDD-bjMu54AaABAg", dur=22.8),
    sello(452.6, "PARA TI, PSIC", (1360, 760), dur=3.4, color=S_VERDE),
    dato(456.0, "inv_misc_map_01", "MIRA EL MAPA", (1300, 900), dur=4.6),
]
P15 = [
    ficha(463.2, 1091, "Trepazoso", 24, False, True, "Laderas de Trabalomas", dur=5.2),
    mapa_r("trabalomas", [(23.4, 53.8, "Trepazoso", "23, 54 · patrulla enorme", 1091)], 469.0, 476.8, [471.0]),
    tt(477.4, 282720, dur=6.8),
    bol(477.9, 5.04, 282720, "≈ 5 DE CADA 10", dur=4.2, xy=(960, 870)),
    raro_grande(487.8, 37.4, 1091, "Trepazoso", "nivel 24", x=1480, alto=430, ancho_max=720),
    dato(488.0, "spell_nature_web", "10 MIN · CADA MEDIA HORA", (330, 830), dur=4.6),
    sello(493.4, "GUARDAESPALDAS DE 8 PATAS", (820, 300), dur=5.0, color=S_ORO, tam=.85),
    com(499.0, "UgwszumJ_ehLAa_H9Z54AaABAg", dur=18.9),
    dato(512.0, "spell_holy_dispelmagic", "MACRO: LIMPIARTE A TI", (330, 900), dur=5.6),
    ficha(518.3, 1091, "Trepazoso", 24, False, True, "también para cazadores", dur=4.4),
]
P14 = [
    ficha(525.5, 11412, "Lupos", 23, False, True, "Bosque del Ocaso", dur=5.0),
    mapa_r("ocaso", [(21.8, 26, "Lupos", "22, 26", 11412), (33.8, 29.8, "Lupos", "34, 30", 11412)], 531.0, 538.7,
           [533.6, 535.6], "Lupos · Bosque del Ocaso", "nivel 23"),
    tt(539.1, 3227, dur=10.6),
    sello(544.4, "NUEVO EN FOREVER", (1300, 760), dur=3.4, color=S_VERDE, tam=.85),
    bol(550.3, 2.48, 3227, "≈ 1 DE CADA 4", "nivel 20 · se puede vender", dur=5.6),
    dato(556.8, "classicon_warlock", "BRUJO · MAGO · SACERDOTE", (330, 830), dur=5.2),
    com(562.7, "Ugwf1OE0lUIwumR9u994AaABAg", dur=29.1),
    sello(584.6, "DOS VECES", (1360, 760), dur=2.6),
    dato(588.0, "inv_staff_12", "NIVEL PARA ESTE BASTÓN", (330, 760), dur=3.6),
    ficha(592.0, 11412, "Lupos", 23, False, True, "solo es uno", dur=4.4),
]

# ================================================================== N.º 13-11
P13 = [
    ficha(598.1, 6371, "Narillasanz", 44, True, False, "dragonante", dur=5.4),
    mapa_r("trabalomas", [(66.0, 8.5, "Narillasanz", "66, 8 · noreste, junto al río", 6371)], 604.0, 608.0, [605.4]),
    mapa_r("alterac", [(47.2, 22.6, "Narillasanz", "47, 23 · Montañas de Alterac", 6371)], 608.0, 612.0, [609.0]),
    tt(612.4, 282778, dur=11.4),
    bol(625.0, 1.88, 282778, "CASI 1 DE CADA 5", dur=5.0),
    sello(630.4, "TE SALVA LA VIDA", (1300, 520), dur=3.4, color=S_VERDE),
    com(634.5, "UgxPHmXfNLt-fEWjk9x4AaABAg", dur=6.0),
    placa(642.8, "Narillasanz", (700, 420), sub="dragón", dur=3.2, color=(255, 209, 0)),
    placa(645.4, "Dro'zem el Blasfemo", (1250, 560), sub="otro raro", dur=3.2, color=(255, 209, 0)),
    sello(649.2, "ANOTADO", (1340, 760), dur=3.2, color=S_GRIS),
    dato(653.0, "spell_fire_flamebolt", "ÉLITE · PEGA CON FUEGO", (330, 830), dur=4.2),
    veredicto(657.4, "solo, con nivel de sobra", (1320, 880), dur=3.2),
]
P12 = [
    ficha(663.1, 13869, "Gólem de asedio", 40, True, False, "Tierras Inhóspitas", dur=5.6),
    mapa_r("inhospitas", [(12.2, 64.4, "Gólem de asedio", "oeste · 12, 64", 13869),
                          (34.9, 44.1, "Gólem de asedio", "centro · 35, 44", 13869)], 669.8, 678.8, [672.6, 675.6]),
    tt(679.3, 282561, dur=9.4),
    bol(689.4, 3.56, 282561, "MÁS DE 1 DE CADA 3", "nivel 37", dur=4.4),
    dato(694.2, "classicon_hunter", "CAZADOR: SIN MAZMORRA", (330, 830), dur=5.6),
    sello(703.2, "DESARMA AL ASEDIO", (1300, 520), dur=4.2),
]
P11 = [
    ficha(710.6, "inv_misc_head_dragon_01", "Escaldaron", 43, True, False, "nuevo de Forever", dur=6.0),
    sello(716.6, "NUEVO DE FOREVER", (1340, 760), dur=3.0, tam=.85),
    mapa_r("claros", [(30.4, 72.2, "Escaldaron", "cueva · 30, 72", "ico:inv_misc_head_dragon_01")], 719.6, 724.2, [721.0],
           "Claros del Río"),
    tt(724.6, 281650, dur=7.6),
    bol(731.0, 2.82, 281650, "MÁS DE 1 DE CADA 4", dur=5.2),
    tt(737.0, 271613, x=1130, y=300, dur=8.0),
    bol(739.6, 4.01, 271613, "≈ 4 DE CADA 10", "inicia una misión élite", dur=5.4),
    veredicto(750.6, "el ciclo de la vida en Azeroth", (1320, 720), dur=4.2),
    com(755.3, "UgzQtbKbVPh1cZPrfIx4AaABAg", dur=8.4),
    sello(764.0, "GRACIAS, PARCERO", (1360, 760), dur=3.0, color=S_VERDE),
    dato(767.6, "inv_misc_head_dragon_01", "CABEZA · MISIÓN · ESCUDO", (330, 830), dur=3.2),
    sello(771.0, "PIEDAD: 0", (1300, 520), dur=2.4),
]

# ================================================================== N.º 10-8
P10 = [
    ficha(775.4, 9023, "Líder de guerra Krazzilak", 45, True, False, "Tanaris", dur=6.4),
    mapa_r("tanaris", [(36.8, 24.6, "Krazzilak", "37, 25", 9023), (42.4, 23, "Krazzilak", "42, 23", 9023)], 782.0, 789.0,
           [782.8, 784.0], "Tanaris · al norte"),
    tt(789.1, 286554, dur=8.6),
    bol(794.6, 3.75, 286554, "MÁS DE 1 DE CADA 3", dur=3.6),
    sello(800.2, "12 DE FUERZA A NIVEL 42", (1300, 520), dur=3.4, color=S_VERDE, tam=.85),
    veredicto(804.0, "anillos verdes que nadie recuerda", (1320, 880), dur=3.6),
    dato(808.2, "classicon_warrior", "PARADA OBLIGADA", (330, 830), dur=7.6),
    sello(818.6, "GUÁRDALO", (1340, 760), dur=4.4),
]
P9 = [
    ficha(825.6, 7976, "Lord capitán Wyrmak", 45, True, False, "Pantano de las Penas", dur=8.6),
    mapa_r("penas", [(43, 53.4, "Wyrmak", "43, 53 · oeste", 7976),
                     (57.8, 48, "Wyrmak", "58, 48 · este", 7976)], 835.0, 846.2, [838.0, 841.6], "Patrulla el pantano entero",
           "cientos de puntos registrados"),
    tt(846.7, 282008, dur=9.0),
    bol(853.4, 3.02, 282008, "CASI 1 DE CADA 3", dur=3.4),
    com(856.2, "UgwGT51QPfhopLzmJW94AaABAg", dur=4.2),
    dato(861.4, "inv_chest_plate11", "PETO DE PLACAS · +21 AGUANTE", (330, 830), dur=5.6),
    sello(866.6, "EL GUERRERO ERES TÚ", (1300, 520), dur=3.8),
    veredicto(871.0, "deja que él te encuentre", (1320, 880), dur=6.4),
]
P8 = [
    ficha(880.6, 2533, "Alma de Tanaris", 51, True, False, "el más alto de la lista", dur=7.0),
    mapa_r("tanaris", [(48.8, 38, "Alma de Tanaris", "49, 38 · élite 51", 2533)], 888.0, 895.4, [890.4], "Tanaris",
           "centro del desierto"),
    raro_grande(895.6, 42.0, 2533, "Alma de Tanaris", "élite · nivel 51", x=420, alto=600),
    tt(895.8, 286556, dur=11.6),
    veredicto(906.5, "−50 % de velocidad · 10 s", (1320, 760), dur=6.2),
    veredicto(913.0, "en desierto: −80 %", (1320, 880), dur=3.0),
    sello(917.2, "MÁS ARENA, MÁS FUERTE", (1250, 420), dur=4.0, tam=.85),
    veredicto(922.0, "Tanaris es casi toda arena", (1320, 880), dur=4.0),
    bol(926.5, 4.0, 286556, "≈ 4 DE CADA 10", "5 min de reutilización", dur=9.0),
]

# ================================================================== N.º 7-5
P7 = [
    ficha(938.1, 487, "Capataz Latimillo", 22, True, False, "Sierra Espolón · 61, 51", dur=5.0),
    mapa_r("espolon", [(61.4, 50.8, "Latimillo", "61, 51 · élite 22", 487)], 943.0, 948.0, [944.4]),
    sello(948.6, "EL MÁS BAJO DE LA LISTA", (1300, 520), dur=3.6, color=S_VERDE, tam=.85),
    tt(952.6, 284386, dur=11.0),
    dato(967.4, "inv_misc_groupneedmore", "MAZMORRA + DESCONOCIDOS", (330, 760), dur=5.0),
    sello(974.4, "AQUÍ: UN CAPATAZ", (1300, 520), dur=3.8, color=S_VERDE),
    bol(979.1, 3.36, 284386, "1 DE CADA 3", "pícaro · chamán · guerrero", dur=8.8),
    veredicto(989.6, "no negocia horarios", (1320, 880), dur=5.4),
]
P6 = [
    ficha(998.1, 11011, "Cuorevaja", 32, True, False, "Mil Agujas · 15, 40", dur=5.4),
    mapa_r("agujas", [(15, 39.6, "Cuorevaja", "15, 40 · élite 32", 11011)], 1003.6, 1009.0, [1005.0], "Mil Agujas",
           "al oeste del cañón"),
    tt(1009.4, 285190, dur=11.0),
    sello(1021.0, "UNA BARBARIDAD", (1300, 520), dur=3.0),
    bol(1024.6, 3.29, 285190, "1 DE CADA 3", "más de 100 muertes registradas", dur=6.0),
    com(1031.1, "Ugw3Xf4D1bjncX6I4394AaABAg", dur=20.3),
    atlm(1041.2, 6.6, lambda im, dt, du, m: [A.icono_dato(im, dt - k * .45, (300, 640 + k * 110), pil(ic), tx, dur=du - k * .45)
                                             for k, (ic, tx) in enumerate((("inv_misc_map_01", "COORDENADAS"),
                                                                          ("ability_tracking", "NIVEL 32"),
                                                                          ("inv_misc_bag_10", "1 DE CADA 3")))],
         "coordenadas nivel porcentaje"),
    sello(1048.0, "¿LA CONTRASEÑA DEL WIFI?", (1350, 760), dur=3.2, tam=.85),
    veredicto(1052.0, "compártelos tú", (1320, 880), dur=4.0),
    sello(1056.6, "SÍ LOS LEEMOS", (1340, 760), dur=3.8, color=S_VERDE),
]
P5 = [
    ficha(1063.1, 6082, "Diente partido", 37, False, True, "Tierras Inhóspitas", dur=5.6),
    mapa_r("inhospitas", [(44.4, 36.6, "Diente partido", "44, 37", 6082), (53.4, 17.2, "Diente partido", "53, 17 · al norte", 6082)],
           1068.8, 1077.2, [1071.0, 1074.6]),
    dato(1077.8, "ability_hunter_pet_cat", "DE LAS QUE MÁS RÁPIDO ATACAN", (330, 830), dur=6.0),
    sello(1084.0, "SIEMPRE HAY ALGUIEN ESPERANDO", (1300, 520), dur=3.2, tam=.8),
    tt(1087.8, 282557, dur=12.0),
    sello(1103.6, "MEJOR AMIGO… O CHALECO", (1300, 520), dur=5.0, color=S_VERDE, tam=.85),
    com(1110.4, "UgwAiEbXwu0qrp-51lx4AaABAg", dur=17.2),
    dato(1116.0, "inv_misc_coin_02", "UNAS CUANTAS MONEDAS DE ORO", (330, 830), dur=5.0),
    dato(1123.0, "ability_mount_ridinghorse", "SOLO TE FALTA EL CABALLO", (1300, 900), dur=4.4),
]

# ================================================================== N.º 4-2
P4 = [
    ficha(1130.6, 7975, "Jade", 47, True, False, "Pantano de las Penas", dur=5.4),
    mapa_r("penas", [(69.2, 55.6, "Jade", "69, 56 · al este", 7975)], 1136.0, 1141.8, [1138.0]),
    tt(1142.2, 282007, dur=11.0),
    sello(1155.0, "56 DE PODER CON HECHIZOS", (1300, 520), dur=3.2, tam=.85),
    veredicto(1158.4, "bastones de 60 te miran con envidia", (1320, 880), dur=3.2),
    sello(1162.0, "MUESTRA PEQUEÑA", (960, 460), dur=6.0, color=S_GRIS),
    dato(1167.4, "inv_misc_bag_10", "SE HA VISTO CAER MÁS DE UNA VEZ", (330, 830), dur=3.8),
    com(1171.8, "UgwLBYSIqGAZ03IIIL54AaABAg", dur=18.9),
    dato(1177.0, "classicon_mage", "MAGO · NIVEL 44 · 0 MAZMORRAS", (330, 830), dur=6.4),
    sello(1185.4, "UNA MAZMORRA CON ALAS", (1350, 720), dur=5.0, tam=.85),
]
P3 = [
    ficha(1193.1, 7569, "Arash-ethis", 49, False, True, "Feralas · al norte", dur=5.6),
    mapa_r("feralas", [(39, 22.4, "Arash-ethis", "39, 22 · nivel 49", 7569)], 1199.0, 1205.8, [1201.0]),
    tt(1206.1, 284866, dur=7.4),
    sello(1214.0, "SE LIGA AL EQUIPARLA: SE VENDE", (1300, 520), dur=3.4, tam=.8),
    dato(1218.6, "inv_misc_coin_01", "12-33 DE ORO SEGÚN EL REINO", (330, 830), dur=6.6),
    bol(1225.8, 2.63, 284866, "1 DE CADA 4", "raro normal, sin élite", dur=9.0),
    com(1235.2, "UgxgFbdX0h4NDLBepC94AaABAg", dur=18.3),
    dato(1243.8, "ability_hunter_pet_windserpent", "SERPIENTE PARA DOMESTICAR", (330, 760), dur=5.0),
    dato(1245.4, "inv_misc_cape_17", "CAPA PARA VENDER", (330, 880), dur=3.6),
    sello(1249.6, "OBRIGADO", (1340, 760), dur=3.6, color=S_VERDE),
]
P2 = [
    sello(1257.0, "NO ES UN RARO: SON CUATRO", (960, 470), dur=3.4, tam=.9),
    atlm(1260.0, 9.0, lambda im, dt, du, m: [A.medallon(im, dt - k * .5, (330 + k * 420, 700), npc(mo), no, "élite 24-25",
                                                         dur=du - k * .5, color=B.ROJO_R)
                                             for k, (mo, no) in enumerate(((4347, "Marcus Bel"), (4346, "Thora Plumaluna"),
                                                                          (4348, "Hannah Filohoja"), (4345, "Aean Río Veloz")))],
         "cuatro élites de la Avanzada"),
    mapa_r("baldios", [(45.5, 61, "Avanzada de la Alianza", "patrulla", 4347), (45.8, 66, "Thora Plumaluna", "sur de Los Baldíos", 4346),
                       (45.2, 70, "Aean Río Veloz", "45-46, 61-70", 4345)], 1269.2, 1277.8, [1270.0, 1271.6, 1273.0], "Los Baldíos · sur",
           "facción de Darnassus: presa de la Horda"),
    tt(1281.0, 285350, x=1130, y=230, dur=6.6),
    tt(1287.8, 285346, x=1130, y=200, dur=3.6),
    tt(1291.6, 285348, x=1130, y=200, dur=4.8),
    tt(1296.6, 285347, x=1130, y=200, dur=3.4),
    sello(1300.5, "UN JEFE EN MITAD DEL MUNDO", (1300, 520), dur=5.2, color=S_VERDE, tam=.85),
    dato(1311.2, "inv_bannerpvp_01", "HORDA: JUNTA A TU GRUPO", (330, 830), dur=4.6),
    sello(1316.6, "NO LOS SALUDES", (1340, 760), dur=3.6),
]

# ================================================================== N.º 1 1322,5-1410
_PIEZAS = [(pil("inv_jewelry_necklace_04"), "Marca de líder de la manada", npc(4424), "Humar"),
           (pil("inv_jewelry_ring_03"), "Sello de las zhebras", npc(6084), "Velocrín"),
           (pil("inv_misc_cape_17"), "Capa de pellejo de raptor", npc(1337), "Takk el Saltarín")]
P1 = [
    ficha(1323.1, 4424, "Humar el Señor Orgulloso", 23, True, True, "el felino negro de Los Baldíos", dur=6.4),
    mapa_r("baldios", [(62, 33.4, "Humar", "62, 33 · élite 23", 4424)], 1329.6, 1336.6, [1331.6], "Los Baldíos",
           "el sueño de todo cazador"),
    tt(1337.0, 285331, dur=6.0),
    pz(1343.2, 41.4, B.conjunto, "conjunto Bendición de Kalimdor", xy=(960, 410), titulo="LA BENDICIÓN DE KALIMDOR",
       piezas=_PIEZAS, bono="(2) +5 % de velocidad · Los Baldíos y Sierra Espolón",
       marcas=[1.2, 10.2, 13.0, 21.0, 33.8]),
    bol(1360.6, 9.0, 285330, "LAS DOS: CASI SIEMPRE", "Sello 91 % · Capa 80 %", xy=(960, 960), dur=2.6),
    sello(1370.0, "A NIVEL 20, ESO ES ORO", (1560, 150), dur=4.4, color=S_VERDE, tam=.8),
    sello(1378.8, "CON DOS BASTA", (1560, 150), dur=3.4, tam=.85),
    pz(1385.3, 11.6, B.reloj, "reloj de Humar", xy=(1440, 470), h0=12, h1=18, texto="12-18 H", nota="+50 H SIN VERLO"),
    ficha(1385.4, 4424, "Humar", 23, True, True, "reaparición reportada", dur=11.4, xy=(300, 300)),
    atlm(1397.3, 8.0, lambda im, dt, du, m: [A.icono_dato(im, dt - k * .32, (330 + k * 120, 820), pil("inv_jewelry_ring_03"), "",
                                                          dur=du - k * .32, tam=90) for k in range(5)],
         "cinco Velocrín"),
    sello(1401.6, "AL COMERCIANTE", (1300, 520), dur=3.0, color=S_GRIS),
    veredicto(1404.6, "la verdadera economía de Los Baldíos", (1320, 880), dur=3.6),
]

# ================================================================== CIERRE 1410-1449,4
CIERRE = [
    atlm(1410.6, 8.8, _barra(1, False), "barra final"),
    sello(1415.6, "ALGO QUE EL ORIGINAL NO TENÍA", (1300, 520), dur=3.8, tam=.8),
    dato(1419.9, "inv_letter_15", "TODOS LOS COMENTARIOS SE LEEN", (1350, 760), dur=7.2),
    ficha(1434.0, 4424, "Humar", 23, True, True, "seis horas junto al árbol", dur=7.0),
    sello(1439.0, "DÉJALE AGUA", (1300, 520), dur=2.6, color=S_VERDE),
]

# ------------------------------------------------------------------ tomas Atlas (solo las renderizadas; _lista.json las pone la sesión de tomas)
TOMAS = []
for _i, (_n, (_t0, _t1)) in enumerate(ORD):
    _e, _s = _fundido(_i)
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_D, "atlas", "render", _n + ".mp4"), de=_t0, a=_fin(_i), desde=0.0,
                      entra=_e, sale=_s, nombre=f"toma 3D {_n}"))
# donde hay toma manda la toma: los MG 2D que se le cruzan son su respaldo (si_no) y se quitan
_HUECOS = [(t["de"], t["a"]) for t in TOMAS]


def _libre(d):
    t0 = d.get("en", 0)
    t1 = t0 + d.get("dur", 0)
    return not any(t0 < b and t1 > a for a, b in _HUECOS)


GANCHO = [d for d in GANCHO if _libre(d)]
REGLA = [d for d in REGLA if _libre(d)]

CAMARA = {}
FUNDIDO = {}
FX = [TOMAS, GANCHO, REGLA, P20, P19, P18, OVERGEAR, P17, P16, P15, P14, P13, P12, P11, P10, P9, P8, P7, P6, P5, P4, P3, P2, P1,
      CIERRE, BARRA]
FX = [d for grupo in FX for x in grupo for d in (x if isinstance(x, list) else [x])]

ROTULOS = [   # solo énfasis, atemporales; fuera de la esquina de la barra
    dict(texto="20 RAROS · NIVEL 20-50", en="Son veinte monstruos raros", dur=3.0, tam=120, color="amarillo", y=.16),
    dict(texto="10 % DE DESCUENTO", en=("Usa el código CRONICAS10", .1), dur=2.8, tam=130, color="amarillo", y=.16),
    dict(texto="SUSCRÍBETE · COMPÁRTELA", en="suscríbete y compártela con tu", dur=3.0, tam=130, color="amarillo", y=.16),
]
SFX = {}
# sonido debajo del narrador (§R16/R17): golpe en cada sello (2 variantes alternadas), monedas al llenarse las bolsas,
# sonidos del juego (sfx_juego/wow) donde la voz habla de misión / subasta / subir de nivel.
PISTAS = []
_k = 0
for _d in FX:
    _n = _d.get("nombre", "")
    if _n.startswith("atlas sello"):
        PISTAS.append(dict(sfx="sello" if _k % 2 else "sello_a", en=round(_d["en"] + .25, 2), vol=.35)); _k += 1
    elif _n.startswith("atlas bolsas"):
        PISTAS.append(dict(sfx="monedas", en=round(_d["en"] + .5, 2), vol=.3))
PISTAS += [dict(sfx="wow_mision_aceptada", en=28.5, vol=.4), dict(sfx="wow_mision_aceptada", en=739.7, vol=.4),
           dict(sfx="wow_subasta", en=1218.7, vol=.35), dict(sfx="wow_subasta", en=426.0, vol=.35),
           dict(sfx="wow_subir_nivel", en=1243.9, vol=.3)]
# SFX de las tomas Atlas (atlas/render/<toma>_sfx.json, s relativos a la toma; mismo trato que wow_oro_60)
for _n, (_t0, _t1) in ORD:
    _js = os.path.join(_D, "atlas", "render", _n + "_sfx.json")
    if not os.path.exists(_js):
        continue
    PISTAS = [p for p in PISTAS if not (_t0 <= p["en"] <= _t1)]      # la toma trae los suyos (p. ej. la misión de 28,5)
    for _t, _ruta, _v in _json.load(open(_js, encoding="utf-8")):
        _nom = f"{_n}_{os.path.splitext(os.path.basename(_ruta))[0]}"
        _mp3 = os.path.join(_D, "sfx", _nom + ".mp3")
        if not os.path.exists(_mp3) and os.path.exists(_ruta):
            import subprocess as _sp
            _sp.run(["ffmpeg", "-v", "error", "-y", "-i", _ruta, "-ar", "44100", _mp3])
        if os.path.exists(_mp3):
            PISTAS.append(dict(sfx=_nom, en=round(_t0 + _t, 3), vol=round(_v * .5, 2)))   # debajo del narrador
APOYOS = []
