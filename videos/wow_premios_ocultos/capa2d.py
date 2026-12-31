# -*- coding: utf-8 -*-
"""Letreros 2D sobre las tomas Atlas (31-dic-2026; motor de wow_oro_1_30/capa2d.py). CAPA[toma] = (segundo en la toma, dur, ancla o (x, y), texto, sub, color, tam).
Con ancla del 3D el letrero sigue al objeto. Tiempos = atlas/tomas/_eventos2d.json. El título del puesto tapa abajo-izquierda los primeros 5,5 s de P6A y P4A.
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
_NIV = [(8.97, 5), (9.13, 16), (9.30, 19), (9.46, 22), (9.62, 32), (9.79, 34), (9.95, 45), (10.11, 48), (10.28, 50), (10.44, 54)]
CAPA = {
    "G1": [(t, round(15.0 - t, 2), f"premio{i + 1}", f"NIVEL {n}", "", ORO, 36) for i, (t, n) in enumerate(_NIV)],
    "P10A": [(5.0, 1.8, ARR, "10 MINUTOS CONTIGO"), (6.85, 2.5, ARR, "SIN SER CAZADOR", "", VERDE)],
    "P10B": [(2.0, 3.4, "aullanieblas", "AULLANIEBLAS", "25.8, 26.0"), (6.12, 2.2, ARR, "¿CUÁL ES?", "", ROJO, 60)],
    "P10C": [(2.21, 1.9, "mision", "TE QUEDA GRANDE", "", ROJO), (7.3, 2.2, "cazador", "CAZADOR"), (9.5, 1.2, "gorila", "PERRO", "", VERDE, 56)],
    "P9A": [(1.95, 3.2, "condar", "LORD CONDAR", "nivel 16 · raro", ORO, 50, 300), (6.01, 2.2, "huevo", "1 DE CADA 5"),
            (8.46, 3.6, "nido1", "74.7, 66.9", "", ORO, 38), (8.78, 3.2, "nido2", "74.6, 70.8", "", ORO, 38), (9.10, 2.9, "nido3", "77.7, 74.9", "", ORO, 38), (9.42, 1.3, "nido4", "62.6, 78.5", "", ORO, 38),
            (10.8, 6.1, (960, 975), "74.7, 66.9 · 74.6, 70.8 · 77.7, 74.9 · 62.6, 78.5", "Loch Modan: los cuatro sitios", ORO, 42), (12.32, 2.2, "normal2", "BUITRES NORMALES", "", ROJO, 44, 190)],
    "P9B": [(.91, 4.2, "madrezarpa", "ZANCADOR MADREZARPA", "34.8, 87.3 · punta sur de Costa Oscura"), (6.01, 2.0, "cria", "1 DE CADA 3"), (9.95, 1.9, "mira1", "SOLO MIRAN"), (12.1, 2.6, "picaro", "PÍCARO", "", ROJO)],
    "P9C": [(.4, 2.4, "robot", "ROBOT DE LA PLAYA", "59.2, 91.5"), (3.24, 2.4, ARR, "NADA AL SUROESTE"), (7.9, 4.6, "plataforma", "PLATAFORMA", "55.3, 95.5")],
    "P8A": [(.15, 2.3, ARR, "UNA VEZ POR MINUTO"), (2.65, 1.7, "jabali", "40 DE DAÑO"), (4.41, 2.6, "jabali", "+72 DE SANGRADO", "", ROJO), (9.8, 1.35, "aserradero", "ASERRADERO", "", ORO, 56)],
    "P8B": [(.96, 2.3, "sierra", "LA SIERRA"), (1.88, 1.8, "llave", "LA LLAVE"), (3.76, 2.0, "llave", "NO ABRE NADA", "", ROJO), (6.84, 1.85, "barras", "3 BARRAS DE BRONCE")],
    "P7A": [(.82, 2.6, "anillo", "NIVEL 34"), (4.19, 1.9, "anillo", "+3 % DE VELOCIDAD", "", VERDE), (6.34, 1.8, ARR, "MARJAL REVOLCAFANGO"), (8.23, 2.1, ARR, "PANTANO DE LAS PENAS"),
            (10.58, 1.25, "botas", "BOTAS"), (11.87, 1.6, "anillo", "…PERO EN UN DEDO", "", ORO, 50, 260)],
    "P7B": [(1.6, 3.2, "oxidaullido", "OXIDAULLIDO ANCIANO", "élite · 54.6, 67.8"), (5.5, 1.8, ARR, "AL SUR DEL SANTUARIO DE AVIANA"), (7.38, 1.9, ARR, "NO HAY CAMINO", "", ROJO), (10.26, 2.4, "druida", "TE DEJAS CAER", "", VERDE)],
    "P6A": [(5.82, 1.6, ARR, "NUNCA SE ACABA"), (10.3, 2.3, "mago", "+1679 DE MANÁ", "", AZUL), (12.68, 1.5, ARR, "CADA 10 MINUTOS"), (14.24, 1.85, "gorron", "GRATIS", "", VERDE, 56)],
    "P5A": [(3.4, 2.6, "paladin", "CAES DESPACIO", "15 segundos"), (7.26, 1.9, ARR, "GOLPEAS A TODOS", "", ROJO), (15.0, 1.75, (1440, 140), "ESTRATEGIA", "", ORO, 60)],
    "P4A": [(5.65, 1.7, "doce", "12 SEGUNDOS"), (7.4, 2.5, "demonio", "504 DE FUEGO", "", ROJO), (10.18, 2.8, "demonio", "DEMONIO"), (11.18, 1.8, "bestia", "BESTIA"), (13.14, 3.1, ARR, "CLAVADOS 6 SEGUNDOS", "", ORO, 54)],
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
