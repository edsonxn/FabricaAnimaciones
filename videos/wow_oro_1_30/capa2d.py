# -*- coding: utf-8 -*-
"""Capa 2D sobre las tomas Atlas (22-dic-2026): letreros, íconos reales y contadores que siguen un ancla del 3D.
CAPA[toma] = [(segundo en la toma, dur, función(img, t, Q))]; Q(ancla) = (x, y) en pantalla o None si no se ve.
Lo que ya se lee en 3D no se repite aquí. El letrero del puesto ocupa la esquina los primeros 5,6 s de cada P*A.
Prueba sin render:  python capa2d.py [toma …]  → previews/capa2d_NN.jpg sobre los últimos cuadros de cada toma."""
import glob
import json
import os
import sys

_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, "..", "..", "nucleo"))
from PIL import Image  # noqa: E402

import mg_atlas as A  # noqa: E402
import mg_viaje as VJ  # noqa: E402
from fx_comun import pil  # noqa: E402

ICO = json.load(open(os.path.join(_D, "_iconos.json"), encoding="utf-8"))
ORO, ROJO, AZUL, VERDE = A.ORO, (206, 52, 40), (70, 130, 230), (90, 190, 80)


def I(k):
    return pil(ICO.get(k, k)) if k else None


def E(t, dur, ancla, texto, sub="", ico=None, lado="arriba", color=ORO, linea=70, tam=40):
    """etiqueta; ancla = nombre del 3D (sigue el objeto) o (x, y) fijo"""
    def f(im, dt, Q, fijo=None):
        an_ = fijo or ancla
        xy = an_ if isinstance(an_, tuple) else Q(an_)
        if texto == "20" and (fijo or xy is None or xy[1] < 40):      # las cuatro terrazas: la que no se ve no lleva número
            return
        VJ.etiqueta(im, dt, xy, texto, sub, I(ico), dur, "fijo" if isinstance(an_, tuple) else lado, color, linea, tam)
    f.ancla = None if isinstance(ancla, tuple) else ancla
    return t, dur, f, texto


def Z(t, texto, sub="", dur=3.0, y=150, x=960):
    return t, dur, lambda im, dt, Q: VJ.zona(im, dt, texto, sub, dur, y, x), texto


def C(t, dur, xy, sumas, texto, ico=None, total=None):
    return t, dur, lambda im, dt, Q: VJ.cuenta(im, dt, xy, [s - t for s in sumas], texto, I(ico), total, dur), "cuenta " + texto


CAPA = {}


def pinta(im, toma, t, Q):
    for ev in CAPA.get(toma, ()):
        if ev[0] <= t < ev[0] + ev[1]:
            ev[2](im, t - ev[0], Q)


def fx(toma, t0, t1, ruta):
    """efectos de secuencia_fx (uno por letrero) para la toma ya renderizada; ruta = .anclas.json del render"""
    import cv2
    import numpy as np
    cache, sal = {}, []
    for en, dur, dib, nom in CAPA.get(toma, ()):
        dur = round(min(dur, t1 - t0 - en), 2)
        if dur < .5:
            continue

        def fn(dt, du, m, en=en, dib=dib):
            if not cache:
                a = json.load(open(ruta, encoding="utf-8")); cache.update(a=a["anclas"], f=a["fps"])
            k = min(max(int(round((en + dt) * cache["f"])), 0), len(cache["a"]) - 1)
            im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
            dib(im, dt, lambda n: _q(cache["a"][k].get(n)))
            return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
        an_ = getattr(dib, "ancla", None)
        if an_:                                    # si el objeto casi no se ve mientras dura su letrero, va fijo arriba al centro
            a = json.load(open(ruta, encoding="utf-8")); n0, n1 = int(en * a["fps"]), int((en + dur) * a["fps"])
            v = [_q(x.get(an_)) is not None for x in a["anclas"][n0:n1]]
            if sum(v) < .6 * max(1, len(v)):
                print(f"capa2d: {toma} «{nom}» sin ancla a la vista ({sum(v)}/{len(v)}): va fijo arriba")
                fn.__defaults__ = (en, lambda im, t, Q, dib=dib: dib(im, t, Q, (960, 130)))
        sal.append(dict(tipo="mg", fn=fn, en=round(t0 + en, 2), dur=dur, x=.5, y=.5, sale=.01, nombre=f"capa {toma} {nom}", ver=1.0, sobre_toma=True))
    return sal


def _q(v):
    return (v[0], v[1]) if v and -60 <= v[0] < 1980 and -260 <= v[1] < 1120 else None      # margen: la etiqueta se queda pegada al borde


if __name__ == "__main__":
    from PIL import ImageDraw
    celdas, faltan = [], []
    for toma in sys.argv[1:] or list(CAPA):
        us = [u for u in glob.glob(os.path.join(_D, "atlas", "previews", "tomas", toma, "c*", "")) if glob.glob(u + "*.jpg")]
        if not us:
            continue
        u = max(us, key=os.path.getmtime); an = json.load(open(u + "cuadros.anclas.json", encoding="utf-8"))
        nombres = set().union(*[set(v) for v in an.values()]); vistos = set()
        fs = {float(os.path.basename(f)[-9:-4]): f for f in glob.glob(u + "*.jpg")}
        for ev in CAPA[toma]:                      # el cuadro que ya existe más cercano al centro del letrero
            t = min(fs, key=lambda x: abs(x - (ev[0] + ev[1] * .55))); vistos.add((t, abs(t - ev[0] - ev[1] * .55) > ev[1] * .5))
        for t, lejos in sorted(vistos):
            im = Image.open(fs[t]).convert("RGBA").resize((1920, 1080)); q = an.get(f"{t:05.2f}", {})
            for ev in CAPA[toma]:
                if ev[0] <= t < ev[0] + ev[1] or (lejos and min(fs, key=lambda x: abs(x - (ev[0] + ev[1] * .55))) == t):
                    an_ = getattr(ev[2], "ancla", None); dt = min(max(t - ev[0], ev[1] * .5), ev[1] - .35)
                    ev[2](im, dt, lambda n: _q(q.get(n)), (960, 130)) if an_ and _q(q.get(an_)) is None else ev[2](im, dt, lambda n: _q(q.get(n)))
            im = im.convert("RGB").resize((640, 360)); ImageDraw.Draw(im).text((6, 344), f"{toma} {t:.2f}{' (cuadro lejano)' if lejos else ''}", fill=(255, 255, 0)); celdas.append(im)
        src = open(os.path.abspath(__file__), encoding="utf-8").read()
        import re
        blq = src[src.index(f'"{toma}": ['):]; blq = blq[:blq.index("\n    \"") if "\n    \"" in blq else None]
        for a in re.findall(r'E\([\d.]+, [\d.]+, "(\w+)"', blq):
            if a not in nombres:
                faltan.append((toma, a, sorted(nombres)))
    for i in range(0, len(celdas), 15):
        h = Image.new("RGB", (1920, 1800))
        for j, c in enumerate(celdas[i:i + 15]):
            h.paste(c, (j % 3 * 640, j // 3 * 360))
        h.save(os.path.join(_D, "previews", f"capa2d_{i // 15 + 1:02d}.jpg"), quality=86)
    print(len(celdas), "cuadros ·", sum(len(v) for v in CAPA.values()), "letreros · anclas que no existen:", faltan or "ninguna")
