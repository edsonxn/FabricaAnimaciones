# -*- coding: utf-8 -*-
"""Papel y losas del SUR DE KALIMDOR (Silithus) para el Atlas 3D de wow_oro_60 (5-dic-2026).

  python atlas/papel/armar_sur.py      → papel/sur_kalimdor_{papel,base,base_orla,losas}.jpg, zonas.json, rects_zona_m.json

Reutiliza SIN tocarlos papel.py y losas.py de videos/wow_bandas_9dic/atlas/papel (se importan y se les cambian las rutas
de salida a esta carpeta):
- papel: la misma pintura Forever en español del continente (kalimdor_original.jpg / kalimdor_4k.jpg, copiadas) y el mismo
  _ajuste.json (pintura → lienzo de Wowhead).
- contorno de Silithus: relleno hasta la frontera pintada, semilla en el centro del desierto (pintura px ≈ 447, 568).
- registro del mapa M de Silithus (mapas/silithus.jpg = zamimg classicplus eses, el mismo de wow_primera_semana): no hay
  rect de Wowhead guardado para Silithus → se ajusta x0, y0, ancho (proporción 3:2 de todos los mapas M) para que el
  desierto del mapa M (llano claro, dilatado lo que miden las crestas) caiga en el contorno pintado de la zona.
"""
import importlib.util
import json
import os
import shutil
import sys

import cv2
import numpy as np

AQ = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(os.path.dirname(AQ))
B = os.path.join(os.path.dirname(V), "wow_bandas_9dic", "atlas", "papel")
R = "sur_kalimdor"
RECTS = json.load(open(os.path.join(V, "mapas", "_rects.json"), encoding="utf-8"))
SEM = [15440, 23700]          # lienzo: centro del desierto de Silithus en la pintura


def modulo(nombre, ruta):
    sp = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def hacer_papel():
    P = modulo("papel_bandas", os.path.join(B, "papel.py"))
    P.AQ, P.RECTS = AQ, RECTS
    P.PINT = {"kalimdor": P.PINT["kalimdor"]}
    aj = json.load(open(os.path.join(AQ, "_ajuste.json")))
    pin = P.limpias(aj)
    P.papel(R, 4096, aj, pin)
    P.base(R)
    P.papel(R, 4096, aj, pin, orla=P.ORLA)
    P.PINS = {"sil": SEM}
    P.ZONAS = {"kalimdor": {"silithus": "sil"}}
    return P.zonas(aj)


def registrar(pol):
    """rect del mapa M de Silithus en el lienzo (x0, y0, x1, y1)."""
    E = 8.0                                                    # unidades del lienzo por px de trabajo
    pol = np.array(pol)
    X0, Y0 = pol.min(0) - 2500; X1, Y1 = pol.max(0) + 2500
    W, H = int((X1 - X0) / E), int((Y1 - Y0) / E)
    M = np.zeros((H, W), np.uint8)
    cv2.fillPoly(M, [np.round((pol - [X0, Y0]) / E).astype(np.int32)], 1)
    Mi = M.astype(np.float32) * 2 - 1
    src = cv2.imread(os.path.join(V, "mapas", "silithus.jpg"))
    hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV).astype(np.float32)
    llano = ((hsv[..., 1] < 150) & (hsv[..., 2] > 130)).astype(np.uint8)
    llano = cv2.morphologyEx(llano, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    llano = cv2.morphologyEx(llano, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(llano)
    llano = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)       # el desierto (componente mayor)
    cs, _ = cv2.findContours(llano, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)            # sin huecos (colmenas)
    llano = cv2.drawContours(np.zeros_like(llano), cs, -1, 1, -1)
    llano = cv2.dilate(llano, np.ones((3, 3), np.uint8), iterations=12)           # media cresta
    T0 = llano.astype(np.float32) * 2 - 1
    best = None
    for w in np.arange(2600, 4600, 25):
        tw, th = int(round(w / E)), int(round(w / 1.5 / E))
        t = cv2.resize(T0, (tw, th), interpolation=cv2.INTER_AREA)
        if th >= H or tw >= W:
            continue
        r = cv2.matchTemplate(Mi, t, cv2.TM_CCOEFF_NORMED)
        _, v, _, loc = cv2.minMaxLoc(r)
        if best is None or v > best[0]:
            best = (v, w, loc)
    v, w, (lx, ly) = best
    x0, y0 = X0 + lx * E, Y0 + ly * E
    rect = [[round(x0), round(y0)], [round(x0 + w), round(y0 + w / 1.5)]]
    print(f"registro Silithus: score {v:.3f} rect {rect}")
    cv2.imwrite(os.path.join(AQ, "_registro_llano.png"), llano * 255)
    return rect, float(v)


def hacer_losas(pol, rect):
    shutil.copy2(os.path.join(AQ, f"{R}_papel.jpg"), os.path.join(V, "mapas", f"{R}.jpg"))   # tamaño de la salida
    L = modulo("losas_bandas", os.path.join(B, "losas.py"))
    L.AQ, L.OUT, L.MAP, L.RECTS = AQ, AQ, os.path.join(V, "mapas"), RECTS
    L.MM = {"silithus": (1377, "silithus.jpg", rect)}
    L.VECINAS, L.PROPIO = {}, {}
    usado, zs, tam = L.armar(R, {"silithus": np.array(pol, np.float64)})
    return usado, tam


def recortar_a_m(pol, rect, rec=.025):
    """zonas_m.json (como losas.py de Bandas, U14): el contorno pintado recortado a lo que cubre el mapa M de Silithus (sin
    marco quemado ni esquinas doradas). Al norte el contorno de la pintura sigue más que el mapa M: ahí queda el papel plano."""
    from shapely.geometry import Point, Polygon, box
    (x0, y0), (x1, y1) = rect
    w = x1 - x0
    b = box(x0 + rec * w, y0 + rec * w, x1 - rec * w, y1 - rec * w)
    r = .095 * w
    for cx, cy in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        b = b.difference(Point(cx, cy).buffer(r, 24))
    g = Polygon(pol).buffer(0).intersection(b)
    if g.geom_type != "Polygon":
        g = max(g.geoms, key=lambda q: q.area)
    g = g.simplify(15)
    print(f"zonas_m silithus: {g.area / Polygon(pol).area * 100:.0f} % del contorno pintado")
    return [[round(x, 1), round(y, 1)] for x, y in list(g.exterior.coords)[:-1]]


if __name__ == "__main__":
    if "--sin-papel" in sys.argv:
        zs = json.load(open(os.path.join(AQ, "zonas.json"), encoding="utf-8"))
    else:
        zs = hacer_papel()
    pol = zs["silithus"]["lienzo"]
    rect, sc = registrar(pol)
    polm = recortar_a_m(pol, rect)
    json.dump({"_nota": "contornos recortados a su mapa M (armar_sur.py)",
               "silithus": dict(pintura="kalimdor", lienzo=polm)},
              open(os.path.join(AQ, "zonas_m.json"), "w", encoding="utf-8"), indent=0)
    usado, tam = hacer_losas(polm, rect)
    json.dump({"_nota": "rect del mapa M de Silithus en el lienzo (ajustado por armar_sur.py: desierto del mapa M contra el "
                        "contorno pintado; score = correlación)",
               "zonas": {"silithus": dict(rect=rect, score=round(sc, 3), mapa="mapas/silithus_4k.jpg")},
               "losas": {R: dict(archivo=f"atlas/papel/{R}_losas.jpg", tam=list(tam), zonas=usado)}},
              open(os.path.join(AQ, "rects_zona_m.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("listo")
