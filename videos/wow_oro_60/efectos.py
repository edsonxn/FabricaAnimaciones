# -*- coding: utf-8 -*-
"""Oro al 60 v2 (9-dic-2026) · efectos.py BASE (hilo director).
Base = tomas Atlas + ventanas de clip sobre las tomas + barra fija de la lista (15→1, arriba-izq) + Overgear + PISTAS de
SFX de las tomas + ROTULOS. Lo demás vive en efectos_a.py (FX_A, 0-832,5 s) y efectos_b.py (FX_B, 832,5-1606,25 s).
FAB_FX_PARTE=a|b carga solo esa parte (sin la variable, las dos). Plan: PLAN_EFECTOS_V2.md.
Atlas ≤ 30 % y cargado al INICIO, nada después de 1124 s (el usuario, 9-dic): núcleo gancho, p15, regla, p14, p12, p11, p8, p5 (+ p13 y p3 si da el ritmo).
Toda toma que aún no existe cae sola al respaldo `si_no()` de las partes."""
import json as _json
import os
import subprocess as _sp

from fx_comun import *  # noqa: F401,F403
from fx_comun import _D, _fin, _fundido, _FV  # noqa: F401

CODIGO = ("Usa el código CRONICAS10", -1.75)        # el código del creativo coincide con la voz (como Bandas)
FIN_OG = ("Número doce: la Esencia de agua", -.4)   # primera frase de la escena siguiente − 0,4
_CON_BARRA = {"at_p15"}                              # tomas que traen la barra de la lista horneada (no se dibuja encima)

# ------------------------------------------------------------------ tomas Atlas (solo las renderizadas, en orden)
_LUGARES = {
    "at_gancho": "Tierras Devastadas pelea de farmeo Mollejas de buitre Destripadores negros",
    "at_regla": "leyenda de colores dos continentes oro gris rojo verde",
    "at_p15": "Cuna del Invierno Sables de hielo Vista Eterna Gigante Machacahielo",
    "at_p13": "rutas de hierbas Frondavil Peste del Este Monte Hyjal",
    "at_p12": "Peste del Este lago pesca Esencia de agua",
    "at_p11": "Desolace Maraudon Cetro de Celebras atajo",
    "at_p8": "Profundidades de Roca Negra pícaro robar bolsillos arcas",
    "at_p5": "Peste del Este torio enriquecido Cristal Arcano vetas",
    "at_p3": "Peste del Este noreste Zul'Mashar Fustamusgo explorador",
    "at_p1": "Feralas La Masacre Este sacerdote de las Sombras",
}
TOMAS = []
for _i, (_n, (_t0, _t1)) in enumerate(ORD):
    _e, _s = _fundido(_i)
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_D, "atlas", "render", _n + ".mp4"), de=_t0, a=_fin(_i), desde=0.0,
                      entra=_e, sale=_s, nombre=f"toma 3D {_n} {_LUGARES.get(_n, '')}".strip()))

# ------------------------------------------------------------------ ventanas de clip real SOBRE las tomas (U13, ≤ 40 % del cuadro)
# segundos y lado: atlas/tomas/_plan_ventanas.json (los pone la sesión de tomas). Clip: el de VENT_CLIP si está (mirado a mano),
# si no el beat de abajo desde su inicio. Leyenda corta en pantalla: VENT_LEY (si falta, la zona de la toma).
_PV = _json.load(open(os.path.join(_D, "atlas", "tomas", "_plan_ventanas.json"), encoding="utf-8"))
_BEATS = _json.load(open(os.path.join(_D, "beats.json"), encoding="utf-8"))
VENT_CLIP = {   # (toma, k) → (scene, desde); mirados el 9-dic (la 015 a 2,6 s es un furbolg: no sirve para «Sables de hielo»)
    ("at_gancho", 0): ("002", 0.22), ("at_gancho", 1): ("004", 1.32),
    ("at_p15", 0): ("016", 3.5), ("at_p15", 1): ("018", 0.3), ("at_p15", 2): ("018", 9.9), ("at_p15", 3): ("020", 0.5),
    ("at_regla", 0): ("032", 1.0), ("at_regla", 1): ("r02", 1.0),   # 9-dic: hierbas reales · grupo dentro de Stratholme
}
VENT_LEY = {("at_gancho", 0): "Buitres · Tierras Devastadas", ("at_gancho", 1): "El número uno, en el juego",
            ("at_p15", 0): "Sables de hielo · Cuna del Invierno", ("at_p15", 1): "Cuna del Invierno, en el juego",
            ("at_p15", 2): "Una vuelta de farmeo", ("at_p15", 3): "Camino a Vista Eterna",
            ("at_regla", 0): "Verde: recolección", ("at_regla", 1): "Stratholme · nivel 50+"}
_LARGO = {}


def _largo(esc):
    if esc not in _LARGO:
        r = _sp.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                     os.path.join(_D, "medios", f"scene-{esc}.mp4")], capture_output=True, text=True)
        _LARGO[esc] = float(r.stdout.strip() or 0)
    return _LARGO[esc]


VENTANAS = []
for _n in HAY:
    for _k, (_a, _b) in enumerate(_PV.get(_n + "__clip", [])):
        _lado = (_PV.get(_n + "__clip_lado") or ["der"] * 99)[_k]
        if (_n, _k) in VENT_CLIP:
            _esc, _desde = VENT_CLIP[(_n, _k)]
        else:
            _bt = max((b for b in _BEATS if b["t0"] <= _a), key=lambda b: b["t0"])
            _esc, _desde = _bt["id"][6:], round(_a - _bt["t0"], 2)
        _desde = max(0.0, min(_desde, _largo(_esc) - (_b - _a) - .05))
        _x, _y = LADO.get(_lado, LADO["der"])
        VENTANAS.append(ventC(_a, _b, "scene-" + _esc, _desde, f"{_n} W{_k + 1} ({_esc})",
                              VENT_LEY.get((_n, _k), _LUGARES.get(_n, "").split(" ")[0]), x=_x, y=_y))

# ------------------------------------------------------------------ barra FIJA de la lista (rombos 15→1), todo el video
PUESTOS = [(15, 122.5, 177.5), (14, 177.5, 242.5), (13, 242.5, 335.0), (12, 412.5, 495.0), (11, 495.0, 572.5),
           (10, 572.5, 637.5), (9, 637.5, 710.0), (8, 710.0, 780.0), (7, 780.0, 832.5), (6, 832.5, 907.5),
           (5, 907.5, 992.5), (4, 992.5, 1072.5), (3, 1072.5, 1157.5), (2, 1157.5, 1247.5), (1, 1247.5, 1337.5)]


def _barra(act, entra):
    """dib(im, dt, du, m) de la barra con el puesto `act` encendido; `entra` = viene de un hueco sin barra (se desliza)."""
    import mg_atlas as _MA
    from PIL import Image as _Im, ImageDraw as _ID

    def dib(im, dt, du, m):
        a = min(1.0, dt / .45) if entra else 1.0
        a = min(a, max(0.0, (du - dt) / .35)) if du - dt < .35 and _sale_barra(act) else a
        if a <= 0:
            return
        k = _MA.suave(dt / .45)
        lado, sep, n_total = 26, 14, 15
        w = n_total * (lado + sep) + 30
        c = _Im.new("RGBA", (w, 104), (0, 0, 0, 0))
        d = _ID.Draw(c)
        d.rounded_rectangle((0, 8, w - 1, 58), radius=10, fill=(8, 6, 10, 170), outline=_MA.ORO + (200,), width=2)
        for i in range(n_total):
            num = n_total - i
            cx, cy = 22 + i * (lado + sep) + lado / 2, 33
            hecho, on = num > act, num == act
            r = lado / 2 * (1.0 + (.55 * k if on else 0))
            col = (150, 28, 22) if hecho else (ORO_M if on else (60, 52, 44))
            if on:
                for g in range(5, 0, -1):
                    d.polygon([(cx, cy - r - g * 2), (cx + r + g * 2, cy), (cx, cy + r + g * 2), (cx - r - g * 2, cy)],
                              fill=(255, 200, 80, 18))
            d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=col + (255,), outline=(20, 14, 8, 255))
            if on or hecho:
                f = _MA.fuente("friz", 15 if on else 11)
                s = str(num)
                d.text((cx - _MA.texto_ancho(f, s) / 2, cy - (10 if on else 8)), s, font=f,
                       fill=(30, 18, 6, 255) if on else (255, 220, 200, 255))
        f2 = _MA.fuente("morpheus", 30)
        d.text((14, 62), f"N.º {act} de {n_total}", font=f2, fill=_MA.ORO_C + (int(255 * k),), stroke_width=2,
               stroke_fill=(0, 0, 0, int(255 * k)))
        _MA.pegar(im, c, 34 - (1 - _MA.suave(dt / .45)) * 60 * (1 if entra else 0), 26, a)
    return dib


def _sale_barra(act):
    """la barra se va (fundido) al final de su tramo si después viene un hueco sin barra (Overgear, «lo que no paga»)."""
    sig = [p for p in PUESTOS if p[0] == act - 1]
    fin = [p for p in PUESTOS if p[0] == act][0][2]
    return not sig or sig[0][1] > fin + .05


BARRA = []
for _j, (_num, _a, _b) in enumerate(PUESTOS):
    if any(n in _CON_BARRA and abs(t0 - _a) < 1 for n, (t0, t1) in ORD):
        continue                                          # la toma ya la trae horneada
    _prev = PUESTOS[_j - 1] if _j else None
    _horneada = _prev is not None and any(n in _CON_BARRA and abs(t0 - _prev[1]) < 1 for n, (t0, t1) in ORD)
    _ent = (_prev is None or _prev[2] < _a - .05) and not _horneada   # tras un hueco se desliza; tras la horneada, sigue quieta
    BARRA.append(atlm(_a, _b - _a, _barra(_num, _ent), f"barra de la lista N.º {_num}"))

# ------------------------------------------------------------------ OVERGEAR (335,5-412,5): fondo de marca debajo de todo
OVERGEAR = [
    dict(tipo="video", ruta=OG + r"background\Background.mp4", bucle=True, de=("Y si no tienes tiempo de farmear", -.4),
         a=FIN_OG, entra=.4, nombre="og fondo de marca"),
    pv(("Y si no tienes tiempo de farmear", .3), "o_oro", "Cuidar tu oro", dur=4.7, x=.76, y=.46, tam=340),   # 9-dic: 5 s de fondo vacío (detectores)
    pv(("morir menos y sacarle", -.2), "o_reparar", "Reparaciones", dur=5.0, x=.24, y=.46, tam=340),
    pv(("Un coach mira tus talentos", 3.9), "logo_wow_forever", "La versión de hoy", dur=3.6, x=.72, y=.46, tam=360),   # 9-dic: hueco 366-369,5
    rot(("Para eso existe el patrocinador", -.2), "Morir menos también es oro", sello="!", dur=3.6),
    rot(("Este video lo patrocina Overgear", 3.25), "Coaching para WoW Forever", sello="G", dur=2.9),   # 9-dic: hueco 351-353,8
    dict(tipo="video", ruta=OGF + "white-og-small-logo.mp4", croma=True, bucle=True,
         de="Este video lo patrocina Overgear", a="El enlace está en la descripción, y hay", entra=.3, sale=.3, nombre="og logo esquina"),
    dict(tipo="video", ruta=OGF + "cards-1-coaching_green-screen_wow-forever.mp4", croma=True, en=("Este video lo patrocina Overgear", .3),
         dur=4.0, sale=.25, nombre="og coaching"),
    pant("og_coaching_25nov", ("Son sesiones individuales", -.1), ("Un coach mira tus talentos", -.2), zoom=(1.0, 1.07),
         pan=(0, 0, -.02, .04)),
    dict(tipo="video", ruta=OGF + "2 pair_green_wow-forever.mp4", croma=True, en="Un coach mira tus talentos", dur=4.0, sale=.25,
         nombre="og pros"),
    pant("og_coaching_wins", ("Porque las guías no siempre", -.1), ("Y si todavía vas camino", -.2), zoom=(1.0, 1.08),
         pan=(-.6, 0, -.25, .1), ruta=OG + "coaching_pagina_25nov_completa.jpg", nombre="og coaching (página completa)"),
    dict(tipo="video", ruta=OGF + "cards-2_green-screen_wow-forever.mp4", croma=True, en="Y si todavía vas camino del", dur=3.6,
         sale=.25, nombre="og leveling"),
    rot(("En un video de oro, esto", -.2), "Cada muerte = una reparación", sello="×2", dur=5.8),
    dict(tipo="video", ruta=OGF + "Reviews_v3_redscreen_march_wow-forever.mp4", croma="rojo", en=("cada muerte que te ahorras", -.2),
         dur=4.0, sale=.25, nombre="og reseñas"),
    pant("og_coaching_precio", ("Si reservas dos horas", -.3), ("El enlace está en la descripción", -.2), zoom=(1.0, 1.06)),
    dict(tipo="video", ruta=OGF + "packshot-text_greenscreen_wow-forever.mp4", croma=True, en="El enlace está en la descripción, y hay",
         a=CODIGO, entra=.2, nombre="og packshot", ver=2.5),
    dict(tipo="video", ruta=CREATIVO, croma=True, de=CODIGO, a=FIN_OG, entra=.15, nombre="og CODIGO", ver=3.0),
]

# el clip 058 (495,4-501,2) trae un cuadro de chat negro abajo-izq (x 2-31 %, y 65-86 %): lo tapa la postal de Desolace
PARCHES = si_no("at_p11", [pv(495.3, os.path.join(_D, "mapas", "desolace.jpg"), "Desolace", dur=6.0, x=.17, y=.71, tam=600,
                               marco="polaroid")])
# 9-dic: N.º 12 = Azshara (Blunc pesca en la Bahía de la Tempestad; Wowhead: «Pescado en» solo Azshara)
PARCHES += [pv(415.9, os.path.join(_D, "mapas", "azshara.jpg"), "Azshara · Bahía de la Tempestad", dur=6.4, x=.79, y=.40, tam=600, marco="polaroid")]

# ------------------------------------------------------------------ partes
_PARTE = (os.environ.get("FAB_FX_PARTE") or "ab").lower()
FX_A = FX_B = []
if "a" in _PARTE:
    from efectos_a import FX_A  # noqa: E402
if "b" in _PARTE:
    from efectos_b import FX_B  # noqa: E402

CAMARA = {}
FUNDIDO = {}
FX = [TOMAS, VENTANAS, OVERGEAR, FX_A, FX_B, PARCHES, BARRA]
FX = [d for grupo in FX for x in grupo for d in (x if isinstance(x, list) else [x])]

ROTULOS = [   # solo énfasis, atemporales (nada de fechas); fuera de la esquina de la barra
    dict(texto="BRÚJULA, NO CONTRATO", en="como brújula, no como contrato", dur=2.8, tam=120, color="amarillo", y=.80),
    dict(texto="EQUITACIÓN GRATIS", en="te sale gratis", dur=2.8, tam=130, color="amarillo", y=.16),
    dict(texto="10 % DE DESCUENTO", en=("un diez por ciento de descuento", .1), dur=2.8, tam=130, color="amarillo", y=.16),
    dict(texto="SUSCRÍBETE · COMPÁRTELA", en="suscríbete y compártela con tu", dur=3.0, tam=130, color="amarillo", y=.16),
]

# ------------------------------------------------------------------ SFX de las tomas (atlas/render/<toma>_sfx.json, s relativos)
SFX = {}
PISTAS = []
for _n, (_t0, _t1) in ORD:
    _js = os.path.join(_D, "atlas", "render", _n + "_sfx.json")
    if not os.path.exists(_js):
        continue
    for _t, _ruta, _v in _json.load(open(_js, encoding="utf-8")):
        _nom = f"{_n}_{os.path.splitext(os.path.basename(_ruta))[0]}"
        _mp3 = os.path.join(_D, "sfx", _nom + ".mp3")
        if not os.path.exists(_mp3) and os.path.exists(_ruta):
            _sp.run(["ffmpeg", "-v", "error", "-y", "-i", _ruta, "-ar", "44100", _mp3])
        if os.path.exists(_mp3):
            PISTAS.append(dict(sfx=_nom, en=round(_t0 + _t, 3), vol=round(_v * .5, 2)))   # debajo del narrador
APOYOS = []
