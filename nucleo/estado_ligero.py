# -*- coding: utf-8 -*-
"""El panel relee solo los videos que se mueven (30-dic-2026).
Medido: `panel.estado()` analizaba los ~150 videos completos cada 2 s y el panel gastaba ~19 % del procesador, quitándoselo a los renders.
Aquí `P.analizar` guarda el resultado de cada video y lo reutiliza mientras no trabaje ninguna etapa suya ni cambien sus archivos principales;
de todos modos se relee entero cada 60-90 s (un video quieto) o cada 6 s (con movimiento en la última media hora).
`envolver(P)` es repetible: lo llama `panel.main()` al arrancar y `maquina._paso()` en un panel ya abierto (así no hay que reiniciarlo)."""
import os
import time

VERSION = 1
MIRA = ("", "guion.py", "timeline.json", "ESTADO.md", "panel.json", "beats.json", "salida", "segmentos", "voz", "previews", "audio", "medios")


def _huella(car, extra):
    h = [extra]
    for x in MIRA:
        try:
            h.append(os.stat(os.path.join(car, x) if x else car).st_mtime_ns)
        except OSError:
            h.append(0)
    return h


def envolver(P):
    if getattr(P.analizar, "_ligero", 0) == VERSION:
        return
    real = getattr(P.analizar, "_real", P.analizar)
    guardado = {}

    def analizar(nombre, activo, pub, inicios=None, procs=None, susp=()):
        ahora = time.time()
        if nombre in activo:                             # trabajando ahora mismo: siempre fresco
            guardado.pop(nombre, None)
            return real(nombre, activo, pub, inicios, procs, susp)
        a = guardado.get(nombre)
        extra = (repr(pub.get(nombre)), repr(sorted(susp)))
        if a and ahora < a[1]:
            if _huella(os.path.join(P.VIDEOS, nombre), extra) == a[0]:
                return dict(a[2])
        h = _huella(os.path.join(P.VIDEOS, nombre), extra)
        r = real(nombre, activo, pub, inicios, procs, susp)
        vivo = ahora - (r.get("actividad") or 0) < 1800
        guardado[nombre] = (h, ahora + (6 if vivo else 60 + sum(map(ord, nombre)) % 30), r)
        return dict(r)

    analizar._ligero, analizar._real = VERSION, real
    P.analizar = analizar
