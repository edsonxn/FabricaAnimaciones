# -*- coding: utf-8 -*-
"""Letreros 2D sobre las tomas Atlas (31-dic-2026; motor de wow_oro_1_30/capa2d.py). CAPA[toma] = (segundo en la toma, dur, ancla o (x, y), texto, sub, color, tam).
Con ancla del 3D el letrero sigue al objeto. Tiempos = atlas/tomas/_eventos2d.json. Ver con _hoja_tomas.py.
Prueba sin render:  python -X utf8 capa2d.py  → previews/capa2d_NN.jpg"""
import glob
import json
import os
import sys

_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, "..", "..", "nucleo"))
from PIL import Image  # noqa: E402

import mg_atlas as A  # noqa: E402
import mg_viaje as VJ  # noqa: E402

ORO, ROJO, AZUL, VERDE = A.ORO, (206, 52, 40), (70, 130, 230), (90, 190, 80)
ARR = (960, 140)
CAPA = {
    "G1": [(2.75, 2.0, (470, 150), "KALIMDOR"), (2.75, 2.0, (1450, 150), "REINOS DEL ESTE"), (6.0, 2.2, "valanaar", "ISLA ZEPHRAS"), (11.34, 2.0, "barco_este", "ALTERAC")],
    "G2": [(2.08, 2.9, ARR, "EL VIAJE LARGO, A PROPÓSITO"), (9.0, 2.1, "espera1", "LOS DE LA PUERTA", "siguen esperando")],
    "P12A": [(1.96, 2.2, ARR, "MITAD DE PRECIO", "", VERDE), (4.62, 1.9, "grifo", "+20 % DE VELOCIDAD", "", VERDE)],
    "P12B": [(2.77, 3.4, ARR, "UNA SEMANA, SIETE VIAJES")],
    "P11A": [(2.08, 2.3, ARR, "BRUJO, NIVEL 20 O MÁS"), (4.6, 1.3, "fragmento", "FRAGMENTO DE ALMA"), (7.78, 1.5, ARR, "Y DOS QUE AYUDEN")],
    "P10A": [(1.16, 2.1, ARR, "LOCH MODAN"), (5.8, 2.6, "llave", "LLAVE: SOLO ALIANZA", "", AZUL), (10.02, 1.7, "picaro", "O UN PÍCARO", "", VERDE)],
    "P10B": [(.81, 2.6, ARR, "TIERRAS INHÓSPITAS"), (4.79, 1.7, "kargath", "KARGATH", "", ROJO), (6.71, 2.0, ARR, "EL PASO"), (11.24, 1.5, ARR, "LA GARGANTA DE FUEGO"), (12.9, 1.15, ARR, "SIN LLAVE", "", VERDE), (14.1, 1.3, ARR, "SIN PÍCARO", "", VERDE)],
    "P10C": [(3.88, 2.0, ARR, "EL PASO, ABIERTO", "", VERDE)],
    "P9A": [(1.0, 1.5, "menethil", "1 · MENETHIL", "", ORO, 44), (2.3, 1.5, "costasur", "2 · COSTASUR", "", ORO, 44), (3.92, 1.6, "auberdine", "3 · AUBERDINE", "", ORO, 44), (7.86, 2.3, ARR, "1 · 2 · 3, Y OTRA VEZ AL 1")],
    "P9B": [(2.06, 2.5, ARR, "SIN REGRESO DIRECTO", "", ROJO), (5.47, 2.4, "auberdine", "AUBERDINE")],
    "P9C": [(2.08, 3.0, ARR, "MIRA HACIA DÓNDE GIRA EL BARCO")],
    "P8A": [(.28, 2.5, "claros", "CLAROS DEL RÍO"), (3.22, 1.7, "crestagrana", "CRESTAGRANA", "", ORO, 40), (5.18, 1.3, "inhospitas", "INHÓSPITAS", "", ORO, 40), (6.58, 3.5, "pantano", "PANTANO", "", ORO, 40), (8.48, 1.7, "estepas", "ESTEPAS", "", ORO, 40)],
    "P8B": [(1.01, 2.4, "tanaris", "TANARIS"), (4.29, 2.2, ARR, "CLAROS DEL RÍO"), (6.5, 1.6, ARR, "CUATRO ZONAS A UN PASO", "", VERDE), (8.15, 1.2, (1190, 985), "PANTANO DE LAS PENAS")],
    "P8C": [(2.88, 2.1, ARR, "ANTES: RODEAR MEDIA MONTAÑA", "", ROJO), (5.3, 2.1, ARR, "AHORA: TRES BRINCOS", "", VERDE)],
    "P7A": [(.46, 2.0, ARR, "LLAVE DE TALLER"), (3.48, 2.2, ARR, "ENTRAS A LA MITAD"), (6.32, 1.8, ARR, "LOS DEMÁS, DESDE EL PRINCIPIO"), (8.28, .85, ARR, "SE PIERDEN", "", ROJO), (9.18, 1.2, ARR, "SE CAEN", "", ROJO), (10.48, 1.9, ARR, "SE PELEAN", "", ROJO)],
    "P6A": [(3.58, 1.9, "espiritu", "EN ESPÍRITU"), (5.9, 1.7, "franclorn", "FRANCLORN FORJADOR")],
    "P5A": [(.88, 2.0, ARR, "CETRO DE CELEBRAS"), (3.74, 2.4, ARR, "CASCADAS DEL CANTO DE LA TIERRA"), (7.32, 1.8, ARR, "TE SALTASTE TODO ESTO", "", VERDE)],
}


def _q(v):
    return (v[0], v[1]) if v and -60 <= v[0] < 1980 and -260 <= v[1] < 1120 else None


def _dibuja(im, dt, ev, Q, fijo=None):
    _t, dur, an, texto, sub, color, tam, lin = (tuple(ev) + ("", ORO, 50, 70)[len(ev) - 4:])
    xy = fijo or (an if isinstance(an, tuple) else Q(an))
    VJ.etiqueta(im, dt, xy, texto, sub, None, dur, "fijo" if fijo or isinstance(an, tuple) else "arriba", color, 45 if tam < 40 else lin, tam)


def fx(toma, t0, t1, ruta):
    """efectos de secuencia_fx, uno por letrero; ruta = .anclas.json de la toma ya renderizada"""
    import cv2
    import numpy as np
    cache, sal = {}, []
    if not os.path.exists(ruta):
        return sal
    a = json.load(open(ruta, encoding="utf-8")); cache.update(a=a["anclas"], f=a["fps"])
    for ev in CAPA.get(toma, ()):
        en, dur = ev[0], round(min(ev[1], t1 - t0 - ev[0]), 2)
        if dur < .5:
            continue
        ev, fijo = (en, dur) + tuple(ev[2:]), None
        if not isinstance(ev[2], tuple):
            v = [_q(x.get(ev[2])) is not None for x in cache["a"][int(en * cache["f"]):int((en + dur) * cache["f"])]]
            if sum(v) < .6 * max(1, len(v)):
                print(f"capa2d: {toma} «{ev[3]}» sin ancla a la vista ({sum(v)}/{len(v)}): va fijo arriba"); fijo = ARR

        def fn(dt, du, m, ev=ev, fijo=fijo):
            k = min(max(int(round((ev[0] + dt) * cache["f"])), 0), len(cache["a"]) - 1)
            im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
            _dibuja(im, dt, ev, lambda n: _q(cache["a"][k].get(n)), fijo)
            return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
        sal.append(dict(tipo="mg", fn=fn, en=round(t0 + en, 2), dur=dur, x=.5, y=.5, sale=.01, nombre=f"capa {toma} {ev[3]}", ver=1.0, sobre_toma=True))
    return sal


if __name__ == "__main__":
    import re
    from PIL import ImageDraw
    celdas = []
    for toma, evs in CAPA.items():
        C = {}
        for d in sorted(glob.glob(os.path.join(_D, "atlas", "previews", f"[cs]_{toma}", "")), key=os.path.getmtime):
            an = json.load(open(glob.glob(d + "*anclas.json")[0], encoding="utf-8"))
            for f in glob.glob(d + "*.jpg"):
                m = re.search(r"([\d.]+)\.jpg$", f)
                if m:
                    C[float(m[1])] = (f, an.get(m[1].strip("."), {}) or next((v for k, v in an.items() if abs(float(k) - float(m[1])) < .01), {}))
        usa = {}
        for ev in evs:
            t = min(C, key=lambda x: abs(x - (ev[0] + ev[1] * .55))); usa.setdefault(t, []).append(ev)
        for t, L in sorted(usa.items()):
            im = Image.open(C[t][0]).convert("RGBA").resize((1920, 1080))
            for ev in evs:
                if ev in L or ev[0] + .3 <= t < ev[0] + ev[1] - .3:
                    _dibuja(im, ev[1] * .6, ev, lambda n: _q(C[t][1].get(n)))
            im = im.convert("RGB").resize((640, 360)); ImageDraw.Draw(im).text((6, 346), f"{toma} {t}", fill=(255, 255, 0)); celdas.append(im)
    for i in range(0, len(celdas), 15):
        h = Image.new("RGB", (1920, 1800))
        for j, c in enumerate(celdas[i:i + 15]):
            h.paste(c, (j % 3 * 640, j // 3 * 360))
        h.save(os.path.join(_D, "previews", f"capa2d_{i // 15 + 1:02d}.jpg"), quality=86)
    print(len(celdas), "cuadros ·", sum(len(v) for v in CAPA.values()), "letreros")
