# -*- coding: utf-8 -*-
"""Línea de tiempo de la demo _atlas_minecraft, amarrada a las PALABRAS de la narración (voz/narracion_<VOZ>.json,
tiempos de ElevenLabs with-timestamps). Todo en segundos del VIDEO; la toma B empieza en B0.
Lo usan mundo.py (tiempos horneados en la malla, en tiempo LOCAL de B), tomas.py y montaje2d.py."""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
VOZ = "david_mx"
VOZ0 = 0.45                                           # la voz empieza aquí
PAL = json.load(open(os.path.join(AQUI, "..", "voz", f"narracion_{VOZ}.json"), encoding="utf-8"))["palabras"]
FIN = 30.0
A0, A1, B0, B1 = 0.0, 2.8, 2.6, FIN


def w(palabra, n=1, fin=False):
    """tiempo (video) de la n-ésima aparición de una palabra (sin puntuación, minúsculas)."""
    k = 0
    for p, a, b in PAL:
        if p.strip(".,…!?¿¡").lower() == palabra:
            k += 1
            if k == n:
                return round(VOZ0 + (b if fin else a), 3)
    raise KeyError(palabra)


T = dict(
    cerdo=w("cerdo"),                 # «…programar un cerdo»: el cerdo aparece (la zona ya subió a su alrededor)
    equivoco=w("equivocó"),
    alto=w("alto"), ancho=w("ancho"),  # el cuerpo gira de tumbado a DE PIE (el error: alto ⇄ ancho)
    pie=w("pie"),
    inquietante=w("inquietante"),
    monstruo=w("monstruo"),           # se vuelve verde: el creeper
    nacio=w("nació"), creeper=w("creeper"),
    casi=w("casi"), acercarse=w("acercarse", fin=True),
    sisear=w("sisear"),               # SE OYE el siseo: empieza la mecha (1,5 s de juego en cámara lenta hasta «explote»)
    hinche=w("hinche"),
    explote=w("explote"),             # ¡BUM!
    hoy=w("hoy"), minecraft=w("minecraft"),
    primero=w("primero"), fin_voz=round(VOZ0 + PAL[-1][2], 3),
)
T["boom"] = T["explote"] + .12
T["zona0"] = B0 + .45                 # la zona empieza a brotar (desde el lugar del cerdo)
T["vuelta"] = T["minecraft"] + .2     # la zona se hunde de vuelta en el mapa
T["mapa"] = T["vuelta"] + 1.6


def loc(t):
    """tiempo del video → tiempo local de la toma B."""
    return round(t - B0, 3)
