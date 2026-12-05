# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «ORO al 60 en WoW Forever: 15 FARMEOS para tu ÉPICA» (SECUENCIA YT + KIT ATLAS 3D, Crónicas de Warcraft;
5-dic-2026). Modelo: videos/wow_bandas_9dic/efectos.py (helpers, kit de 4 estilos, tomas Atlas con ventanas U13).
- TRAMO 1 (5-dic, para que el usuario vea el kit funcionando): intro 0-85 s + toma Atlas sil_1 (85-167,5) + arranque de sil_2.
  El resto (Overgear con fondo de marca, 11 tomas, comentarios, fx_voces) va el mar 8.
- Animaciones NUEVAS (R48) en nucleo/mg_wow.py: `factura` (recibo de pergamino: equitación + montura = 1 200), `transmuta`
  (hierro → oro, enfriamiento 24 h tachado → 1 h). La tercera, el mar 8.
- scene-004 es retail: el mapa del mundo la tapa entera (f2 de la intro). scene-015 ya está en la 010 (no usarla en ventanas).
  python fab.py wow_oro_60 fx --seco | python fab.py wow_oro_60 chequeo
"""
import json as _json
import os

import mg_tes as T  # noqa: F401
import mg_wow as M
import mg_wow_estilos as E

_D = os.path.dirname(os.path.abspath(__file__))
_PEG, _PAN, _CAR = (os.path.join(_D, c) for c in ("pegatinas", "pantallas", "caras"))
TEMA_PEG = "wow"
V, RJ = "verde", "#ff3b3b"


def F(slug):
    return os.path.join(_PEG, slug + ".png")


def Fc(slug):
    """Retrato recortado a cara y hombros (caras/<slug>.png): toda tarjeta de personaje enseña su CARA (regla 25-nov)."""
    c = os.path.join(_CAR, str(slug) + ".png")
    return c if os.path.exists(c) else slug


_MARCO_ICO = ("polaroid", "carta", "estampilla", "naipe", "museo", "clasico")
_MARCO_FOTO = ("polaroid", "museo", "carta", "rasgado", "naipe", "estampilla", "cristal", "clasico", "pergamino")
_rot_marco = dict(ico=0, foto=0, cara=0)
_EST_CARA = ("flota", "inclina", "brillo", "pulso")


def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    """Pegatina variada (peg_anim): marcos en rotación; personajes desde caras/ (se les ve la cara)."""
    import peg_anim as PA
    base = os.path.splitext(os.path.basename(str(slug)))[0]
    if "marco" not in anim:
        k = "ico" if base.startswith(("o_", "ico_", "vuelo_")) else "foto"
        lista = _MARCO_ICO if k == "ico" else _MARCO_FOTO
        anim["marco"] = lista[_rot_marco[k] % len(lista)]
        _rot_marco[k] += 1
    if base.startswith(("o_", "ico_", "vuelo_")):
        tam = min(tam, 340)                                   # íconos de 320 px: no estirarlos
    if os.path.exists(str(slug)):
        ruta = slug
    else:
        c = Fc(slug)
        ruta = c if c != slug else F(slug)
    if os.path.dirname(os.path.abspath(ruta)) == os.path.abspath(_CAR) and "estancia" not in anim:
        anim["estancia"] = _EST_CARA[_rot_marco["cara"] % len(_EST_CARA)]
        _rot_marco["cara"] += 1
    return dict(tipo="mg", fn=PA.variado(ruta, titulo, tam, tema=TEMA_PEG, **anim), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre=f"pegatina {base} {titulo}", ver=1.0)


def pt(en, slug, titulo, dur=3.2, y=.24, x=.87, tam=280):
    """Pegatina PEQUEÑA sobre una toma 3D (arriba a la derecha, sin tapar la maqueta)."""
    return pv(en, slug, titulo, dur=dur, x=x, y=y, tam=tam)


def filav(en, items, y=.62, tam=280, dur=4.2, xs=(.12, .28, .44, .60, .76)):
    """Fila de pegatinas; items = [(slug o ruta, título, ancla o None = la misma)]."""
    return [pv(it[2] or en, it[0], it[1], dur=dur, x=xs[i], y=y, tam=tam) for i, it in enumerate(items)]


def pant(slug, de, a, zoom=(1.0, 1.10), pan=(0, 0, 0, 0), oscuro=0.0, ruta=None, nombre=None):
    r = ruta or os.path.join(_PAN, slug + ".jpg")
    return dict(tipo="pantalla", fn=M.pantalla(r, zoom, pan, oscuro=oscuro), de=de, a=a, entra=.5, sale=.5,
                nombre="pantalla " + (nombre or slug), ver=2.0)


def mapa(nom, puntos, de, a, marcas, titulo, sub=None, estilo=None, zmax=1.5):
    """Mapa del KIT (siempre el mapa ORIGINAL, ícono en cada punto). puntos = [(x %, y %, rótulo, sub, ícono)]."""
    return E.mapa_e(nom, [E.P(x, y, r, sb, Fc(f) if f and not str(f).startswith("ico:") else f) for x, y, r, sb, f in puntos],
                    de, a, marcas, titulo, sub, estilo=estilo, zmax=zmax)


def rotA(en, titulo, sub="", dur=3.0, x=.5, y=.84):
    """Rótulo SOBRE una toma Atlas (acabado mg_atlas: placa casi negra con filo dorado, Cinzel + FRIZQT)."""
    import cv2 as _cv2
    import numpy as _np
    import mg_atlas as _MA
    from PIL import ImageDraw as _ID
    f1, f2 = _MA.fuente("cinzel", 40, "Black"), _MA.fuente("friz", 27)
    titulo = titulo.upper()
    tw = int(max(_MA.texto_ancho(f1, titulo), _MA.texto_ancho(f2, sub) if sub else 0) + 64)
    th = 100 if sub else 66
    pl = _MA.placa(tw, th, op=232)
    d = _ID.Draw(pl)
    d.text(((tw - _MA.texto_ancho(f1, titulo)) / 2, 10), titulo, font=f1, fill=(252, 240, 214, 255))
    if sub:
        d.text(((tw - _MA.texto_ancho(f2, sub)) / 2, 60), sub, font=f2, fill=(222, 204, 170, 255))
    sm = _MA.sombra(pl, 7, .55)[0]
    arr = _cv2.cvtColor(_np.array(sm), _cv2.COLOR_RGBA2BGRA)
    return dict(tipo="mg", fn=lambda dt, du, m: arr, en=en, dur=dur, x=x, y=y, sale=.3, nombre="rótulo atlas " + titulo, ver=1.0)


def rot(en, texto, sello=None, dur=4.0):
    """Rótulo inferior del kit (rota estilos): borde izquierdo a 150 px y y=.85. NUNCA en los 4,6 s de un relevo."""
    return E.rotulo_e(en, texto, sello=sello, dur=dur, izq=150, y=.85)


def mg(fn, de, a, marcas, nombre, y=.50, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


# ---------------------------------------------------------------- TOMAS 3D (Kit Atlas)
_LUGARES = {
    "sil_1": "Kalimdor sur Silithus Un'Goro Feralas Fuerte Cenarion puesto de vuelo vendedor reparación campamentos del "
             "Crepúsculo cultistas tela rúnica túnica capucha ruta en círculo",
}
try:
    _TOMAS = _json.load(open(os.path.join(_D, "atlas", "tomas", "_lista.json"), encoding="utf-8"))
except (OSError, ValueError):
    _TOMAS = {}
_ORD = sorted(((n, t) for n, t in _TOMAS.items() if os.path.exists(os.path.join(_D, "atlas", "render", n + ".mp4"))),
              key=lambda kv: kv[1][0])
_B0 = [b["t0"] for b in _json.load(open(os.path.join(_D, "beats.json"), encoding="utf-8"))]


def _fin(i):
    """si la toma acaba a < .45 s de un cambio de beat, dura hasta que el empuje termina (t0 + .36) y sale en seco."""
    n, (t0, t1) = _ORD[i]
    if i + 1 < len(_ORD) and _ORD[i + 1][1][0] < t1 + .05:
        return t1
    cerca = [b for b in _B0 if abs(b - t1) < .45]
    return round(min(cerca, key=lambda b: abs(b - t1)) + .36, 3) if cerca else t1


def _fundido(i):
    n, (t0, t1) = _ORD[i]
    entra = sale = .4
    if i and _ORD[i - 1][1][1] > t0 + .05:
        entra = round(min(.5, _ORD[i - 1][1][1] - t0), 2)
    elif i and _ORD[i - 1][1][1] > t0 - .05:
        entra = 0
    if i + 1 < len(_ORD) and _ORD[i + 1][1][0] < t1 + .05:
        sale = 0
    elif _fin(i) != t1:
        sale = 0
    return entra, sale


# U13: VENTANAS de clip real dentro de las tomas: en [a, b] la toma se aparta (fundido .3 s) y se ve el clip del beat de abajo;
# después la toma sigue donde iba (desde = b − t0). Puestas a mano según el guion de la toma (huecos de 4-8 s).
VENTANAS = [(111.93, 117.53, "W1 cultistas (013 Fuerte → 014 Geólogo)"),
            (141.2, 145.0, "W2 campamento del Crepúsculo (017; la 018 es retail: no entra)")]
_FV = .3


def _piezas(i):
    n, (t0, t1) = _ORD[i]
    e0, s0 = _fundido(i)
    t1 = _fin(i)
    cortes = [(a, b) for a, b, _ in VENTANAS if a < t1 and b > t0]
    out, p0 = [], t0
    for a, b in cortes:
        if a > p0 + .05:
            out.append([p0, a])
        p0 = max(p0, b)
    if t1 > p0 + .05:
        out.append([p0, t1])
    return [(p0, p1, e0 if abs(p0 - t0) < 1e-6 else _FV, s0 if abs(p1 - t1) < 1e-6 else _FV) for p0, p1 in out]


TOMAS = [dict(tipo="video", ruta=os.path.join(_D, "atlas", "render", n + ".mp4"), de=p0, a=p1, desde=round(p0 - t0, 3),
              entra=ea, sale=sa, nombre=f"toma 3D {n}{'' if k == 0 else f' (sigue {k})'} {_LUGARES.get(n, '')}".strip())
         for i, (n, (t0, t1)) in enumerate(_ORD) for k, (p0, p1, ea, sa) in enumerate(_piezas(i))]

# ---------------------------------------------------------------- animaciones NUEVAS de este guion (nucleo/mg_wow.py)
FACTURA = M.factura("CORRER A VELOCIDAD ÉPICA", [("ability_mount_ridinghorse", "Equitación de oficial", 1000),
                                                ("ability_mount_blackpanther", "Montura épica", 200)], 1200, sello="MÁS O MENOS")
TRANSMUTA = M.transmuta("HIERRO EN ORO", "inv_ingot_iron", "Barra de hierro", "inv_ingot_02", "Barra de oro", "24 h", "1 h",
                        sello="CADA HORA")

CAMARA = {}
FUNDIDO = {}
FX = TOMAS + [
    # =========================================================== INTRO (0-85 s): MG desde el segundo 0
    pv(("en World of Warcraft Forever", -.2), "logo_wow_forever", "World of Warcraft Forever", dur=3.6, x=.82, y=.30, tam=380),
    mg(FACTURA, ("Mil doscientos de oro", 2.9), ("Y el miércoles nueve", -.3),
       [("mil por la equitación", -.1), ("unos doscientos por la", -.1), ("unos doscientos por la", 1.5),
        ("Y el miércoles nueve", -1.3)], "factura equitación + montura = 1 200", x=.40),
    # f1: bandas del 9-dic = consumibles y reparación
    filav(("frascos, pociones, comida", -.2),
          [("frasco_titanes", "Frascos", None), ("o_pocion", "Pociones", ("pociones, comida", -.1)),
           ("comida", "Comida", ("comida, y una factura", -.1)), ("o_reparar", "Reparación", ("una factura de reparación", -.1))],
          dur=5.6, xs=(.14, .32, .50, .68), y=.60),
    # f2: el mapa ORIGINAL del mundo tapa la scene-004 (retail) entera
    mapa("mundo_ruta", [(11.0, 89.5, "Silithus", "las arenas", F("fuerte_cenarion")),
                        (28.49, 11.91, "Cuna del Invierno", "las nieves", F("o_pano_runico")),
                        (93.2, 25.5, "Tierras de la Peste", "Reinos del Este", F("o_oro"))],
         ("Así que aquí van quince", -.6), ("Y una advertencia honesta", .5),
         [("de las arenas de Silithus", -.1), ("a las nieves de Cuna", -.1), ("y a las Tierras de la", -.1)],
         "15 FARMEOS POR EL MAPA", "del desierto a la Peste"),
    # f3: advertencia honesta
    pv(("casi todas las cifras de oro", -.2), "o_oro", "Oro por hora", dur=4.0, x=.80, y=.40),
    rot(("En Forever todavía nadie", -.1), "Cifras del juego original", sello="?", dur=4.2),
    # f4: hierro en oro cada hora
    rot(("Aunque hay una cosa que", -.1), "Suena a mentira… y no lo es", sello="!", dur=3.0),
    mg(TRANSMUTA, ("un alquimista puede convertir", -.4), ("Ya llegaremos a eso", .9),
       [("convertir hierro en oro", -.2), ("en oro cada hora", -.2), ("no cada día", -.2), ("no cada día", .5),
        ("Ya llegaremos a eso", -.2)], "transmutación hierro → oro cada hora"),
    # f5: paladín y brujo, gratis
    filav(("si eres paladín o brujo", -.2), [("montura_paladin", "Paladín", None), ("montura_brujo", "Brujo", ("o brujo, enhorabuena", -.1))],
          dur=5.4, xs=(.25, .75), y=.55, tam=440),
    rot(("Los demás, vayan sacando", -.1), "Los demás: a farmear", sello="!", dur=3.2),
    # f6: hacia Silithus
    pv(("donde el mapa de Kalimdor", -.2), "kalimdor", "Kalimdor", dur=4.2, x=.78, y=.45, tam=520),
    rot(("en un desierto lleno de", -.1), "Silithus", sello="1", dur=3.4),
    # =========================================================== sil_1 (85-167,5): TOMA ATLAS a cuadro entero; encima solo pt() y rotA
    pt(("tienes vendedor y reparación", -.2), "o_reparar", "Vendedor y reparación", dur=3.6),
    rotA(("Farmeo número uno", -.1), "Farmeo 1", "Cultistas del Crepúsculo", dur=3.4),
    rotA(("los seis de oro la", -.2), "≈ 6 de oro por hora", "juego original · estimación", dur=3.6),
    rotA(("pegan un veinte por ciento", -.2), "+20 % de daño", "mundo exterior · ajuste del 1-dic", dur=3.6),
    # =========================================================== sil_2 (167,5-240)
    rot(("Farmeo número dos, en el", -.1), "Campamentos de tela rúnica", sello="2", dur=3.8),
    pv(("vienes por la tela", -.2), "o_pano_runico", "Tela rúnica", dur=4.0, x=.80, y=.40),
]

FX = [d for x in FX for d in (x if isinstance(x, list) else [x])]

ROTULOS = [   # solo énfasis (nada de subtítulos); paleta amarillo/rojo/blanco; arriba (y .16)
    dict(texto="1 200 DE ORO", en="Mil doscientos de oro", dur=3.0, tam=150, color="amarillo", y=.16),
    dict(texto="9 DE DICIEMBRE", en=("el miércoles nueve de diciembre", .1), dur=3.0, tam=140, color="amarillo", y=.16),
    dict(texto="MORIR JUNTOS SALE CARO", en="decide morir junto", dur=2.6, tam=110, color="rojo", y=.16),
    dict(texto="BRÚJULA, NO PROMESA", en="como brújula, no como promesa", dur=2.8, tam=120, color="amarillo", y=.16),
    dict(texto="EQUITACIÓN GRATIS", en="te sale gratis", dur=2.8, tam=130, color="amarillo", y=.16),
]
SFX = {}
PISTAS = []
APOYOS = []
