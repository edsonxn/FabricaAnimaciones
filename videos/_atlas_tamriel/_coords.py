# -*- coding: utf-8 -*-
"""Coordenadas REALES (base de datos del mapa de UESP, gamemap.uesp.net, worldId 1 = Skyrim) pasadas a u,v del mapa de
papel mapas/skyrim.jpg (UESP File:SR-map-Skyrim.jpg). Calibración afín por mínimos cuadrados con las 9 capitales de comarca
(centro de su escudo leído en la rejilla, igual que videos/tes_haces_mal/_coords_uesp.py). Nada de memoria.
    python _coords.py            → mapas/_coords.json + mapas/_coords_check.jpg (cada punto dibujado sobre el mapa)
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "Mozilla/5.0 (FabricaAnimaciones; coords)"}
sys.stdout.reconfigure(encoding="utf-8")
CIUDADES = {"Solitude": (.33, .20), "Markarth": (.105, .49), "Whiterun": (.545, .49), "Windhelm": (.78, .42),
            "Riften": (.89, .78), "Falkreath": (.43, .77), "Winterhold": (.73, .20), "Dawnstar": (.56, .21), "Morthal": (.42, .31)}
LUGARES = ["Throat of the World", "High Hrothgar", "Ivarstead", "Whiterun", "Riverwood", "Helgen", "Solitude", "Windhelm",
           "Lake Ilinalta", "Lake Geir", "Shroud Hearth Barrow", "Dawnstar", "Winterhold", "Falkreath", "Riften", "Markarth"]
EXTRA = ["Etched Tablet", "Seven Thousand Steps", "7,000 Steps", "Pilgrim", "Steps"]


def buscar(nombre, todos=False):
    u = "https://gamemap.uesp.net/sr/db/gamemap.php?" + urllib.parse.urlencode(dict(action="search", db="sr", search=nombre))
    for _ in range(3):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))
            break
        except Exception:
            time.sleep(3)
    else:
        return None
    locs = [l for l in r.get("locations", []) if l.get("worldId") == 1]
    if todos:
        return locs
    ex = [l for l in locs if l["name"].lower() == nombre.lower()] or locs
    if not ex:
        return None
    l = min(ex, key=lambda l: l.get("displayLevel", 99))
    return (l["x"], l["y"], l["name"])


def main():
    A, B = [], []
    for c, (fx, fy) in CIUDADES.items():
        g = buscar(c)
        A.append([g[0], g[1], 1]); B.append([fx, fy])
    A, B = np.array(A, float), np.array(B, float)
    M, *_ = np.linalg.lstsq(A, B, rcond=None)
    res = np.abs(A @ M - B)
    print(f"calibración con {len(A)} capitales · error máx {res.max():.3f} · medio {res.mean():.3f}")
    out = {"_fuente": "gamemap.uesp.net (worldId 1) calibrado afín con 9 capitales sobre mapas/skyrim.jpg", "_M": M.tolist()}
    for n in LUGARES:
        g = buscar(n)
        if not g:
            print(f"  {n:24} —"); continue
        x, y = np.array([g[0], g[1], 1.0]) @ M
        out[n] = [round(float(x), 4), round(float(y), 4), g[2], g[0], g[1]]
        print(f"  {n:24} ({x:.3f}, {y:.3f})   [{g[2]}  {g[0]}, {g[1]}]")
    for q in EXTRA:
        ls = buscar(q, todos=True) or []
        for l in ls[:30]:
            x, y = np.array([l["x"], l["y"], 1.0]) @ M
            print(f"  ?{q:12} {l['name'][:40]:40} ({x:.3f}, {y:.3f})  nivel {l.get('displayLevel')}")
            out.setdefault("_extra", []).append([l["name"], round(float(x), 4), round(float(y), 4), l["x"], l["y"]])
    json.dump(out, open(os.path.join(AQUI, "mapas", "_coords.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    import cv2
    im = cv2.imread(os.path.join(AQUI, "mapas", "skyrim.jpg")); h, w = im.shape[:2]
    for k, v in out.items():
        if k.startswith("_"):
            continue
        p = (int(v[0] * w), int(v[1] * h))
        cv2.circle(im, p, 9, (0, 0, 255), 3)
        cv2.putText(im, k, (p[0] + 12, p[1] - 8), cv2.FONT_HERSHEY_SIMPLEX, .8, (0, 0, 200), 2)
    for c, (fx, fy) in CIUDADES.items():
        cv2.drawMarker(im, (int(fx * w), int(fy * h)), (255, 0, 0), cv2.MARKER_CROSS, 26, 3)
    cv2.imwrite(os.path.join(AQUI, "mapas", "_coords_check.jpg"), im)


if __name__ == "__main__":
    main()
