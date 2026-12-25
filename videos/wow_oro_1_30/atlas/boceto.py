# -*- coding: utf-8 -*-
"""Boceto SIN GPU de una toma (Gavilán, 24-dic): el mapa en perspectiva con la cámara real y cada cosa como caja con su nombre. Sirve para corregir encuadre antes de gastar turno.
  python -X utf8 boceto.py P14A [t t t …]   →  previews/bocetos/P14A.jpg"""
import json, math, os, sys
import cv2, numpy as np
from tapa import A, D, R, clave, lugar, medidas, proyector
AN, AL = 640, 360; COL = [(80, 200, 255), (120, 255, 140), (255, 170, 90), (200, 130, 255), (90, 120, 255), (255, 240, 120)]; _T = {}


def tex(u):
    if u not in _T: _T[u] = cv2.resize(cv2.imread(R + u), (2048, 1366), interpolation=cv2.INTER_AREA)
    return _T[u]


def cuadro(E, t):
    pr, F = proyector(E, t); px = lambda q: (AN / 2 + q[1] * AL / 2, AL / 2 - q[2] * AL / 2)
    k = [c for c in E["capas"] if c["tipo"] == "mapa"][0]; M = tex(k["textura"]); im = np.full((AL, AN, 3), 40, "uint8")
    # homografía con 4 puntos del suelo que quedan delante de la cámara
    pr0, _ = proyector({**E, "camara": E["camara"]}, t); c = None
    from chequeo import camara_en
    K = camara_en(E["camara"], t); r = min(.06, K["dist"] * .004); src = [(K["u"] + a * r, K["v"] + b * r) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    H = cv2.getPerspectiveTransform(np.float32([(u * 2048, v * 1366) for u, v in src]), np.float32([px(pr(u, v, 0)) for u, v in src])); im = cv2.warpPerspective(M, H, (AN, AL), borderValue=(60, 50, 40))
    im = (im * .75).astype("uint8"); B = []
    def pon(u, v, y, h, ra, n, col, w=1): z, x, y0 = pr(u, v, y); y1 = pr(u, v, y + h)[2]; B.append((z, x, y0, y1, ra * h / max(z, .01) * F, n, col, w))
    for i, c in enumerate(E["capas"]):
        ti, co = c["tipo"], COL[i % 6]
        if ti == "modelo" and c.get("t0", -9) <= t <= c.get("t1", 1e9):
            ra, _ = medidas(c["gltf"]); h = (c.get("alto") or c["ancho"] / 2 / ra) * clave(c.get("zoom"), t, 1.); u, v = lugar(c, t); q = [a[1] for a in c.get("anims", []) if a[0] <= t]
            if h > .02: pon(u, v, clave(c.get("dy"), t), h, ra, (c["ancla"] + (":" + q[-1] if q else "")) if c.get("ancla") else "", co, 2 if c.get("ancla") else 1)
        elif ti == "arboles" and c.get("puntos") and c.get("crecer", [-9])[0] <= t:
            m = [medidas(g) for g in c["modelos"]] if c.get("modelos") else [(.3, 1)]
            for n, q in enumerate(c["puntos"]):
                h = q[2] if len(q) > 2 else c.get("alto", 2); ra = m[0][0]
                if c.get("medida") == "mayor": h /= m[0][1]
                pon(q[0], q[1], 0, h, ra, "", (70, 110, 70))
        elif ti == "ruta" and c["t0"] <= t:
            q = c["ruta"][:max(2, int(len(c["ruta"]) * min(1, (t - c["t0"]) / c["dur"])))]; P = [pr(u, v, 0) for u, v in q]
            if min(p[0] for p in P) > .1: cv2.polylines(im, [np.int32([px(p) for p in P])], False, (240, 240, 240), 2)
        elif ti == "tolvanera" and c["t0"] <= t <= c["t1"]: pon(*lugar({**c, "camina": c["ruta"]}, t), 0, c["alto"], .35, c.get("ancla") or ti, co, 2)
        elif "u" in c and ti not in ("polvo", "mapa", "tolvanera") and c.get("t0", -9) <= t <= c.get("t1", 1e9) + (9 if ti == "monton" else 0): pon(c["u"], c["v"], 0, 2 * c.get("radio", .5) if ti != "monton" else c["cerro"], .5, ti, co, 2)
        elif ti == "dardo" and c["t0"] <= t <= c["t0"] + c["dur"] + .4: P = [px(pr(*q)) for q in (c["de"], c["a"])]; cv2.line(im, *[tuple(map(int, p)) for p in P], (255, 230, 150), 2)
    for z, x, y0, y1, w, n, col, g in sorted(B, key=lambda b: -b[0]):
        if z < .1 or abs(x) > 4: continue
        a, b = px((0, x - w, y1)), px((0, x + w, y0)); a, b = [tuple(int(max(-3000, min(3000, q))) for q in p) for p in (a, b)]
        if g > 1: sub = im[max(a[1], 0):max(b[1], 0), max(a[0], 0):max(b[0], 0)]; sub[:] = (sub * .6 + np.array(col) * .4).astype("uint8")
        cv2.rectangle(im, a, b, col, g)
        if n: cv2.putText(im, n, (a[0], a[1] - 3), 0, .36, (0, 0, 0), 3); cv2.putText(im, n, (a[0], a[1] - 3), 0, .36, (255, 255, 255), 1)
    cv2.putText(im, f"{t:.1f} s", (6, 18), 0, .55, (0, 0, 0), 4); cv2.putText(im, f"{t:.1f} s", (6, 18), 0, .55, (0, 255, 255), 1); return im


if __name__ == "__main__":
    os.makedirs(os.path.join(A, "previews/bocetos"), exist_ok=True); n = sys.argv[1]; E = json.load(open(os.path.join(A, "tomas", n + ".json"), encoding="utf-8")); T = [float(x) for x in sys.argv[2:]] or list(np.linspace(.2, E["a"] - .1, 12))
    C = [cuadro(E, t) for t in T]; C += [np.zeros_like(C[0])] * (-len(C) % 3); f = np.vstack([np.hstack(C[i:i + 3]) for i in range(0, len(C), 3)]); cv2.imwrite(os.path.join(A, f"previews/bocetos/{n}.jpg"), f, [1, 82]); print("previews/bocetos/" + n + ".jpg")
