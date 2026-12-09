# -*- coding: utf-8 -*-
"""Coordenadas REALES (gamemap.uesp.net) de cada lugar de las tomas Atlas → (u, v) del mapa de papel de Skyrim
(UESP File:SR-map-Skyrim.jpg = ../mapas/skyrim.jpg = _atlas_tamriel/mapas/skyrim_8k.jpg ×4).
Calibración: afín por mínimos cuadrados con los escudos de las 9 capitales dibujados en el papel (los mismos de
../_coords_uesp.py, leídos en mapas/skyrim_rejilla.jpg) + afín LOCAL (las 3-4 capitales más cercanas, ponderadas) para
cada punto, porque el mapa de papel es artístico (en la demo la afín global erraba 1-2 % en el macizo).
    python atlas/coords.py      → atlas/coords.json  {nombre: [u, v, x_juego, y_juego, fuente]}
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "Mozilla/5.0 (FabricaAnimaciones; coords)"}
CACHE = os.path.join(AQUI, "_coords_cache.json")
_c = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}

CIUDADES = {"Solitude": (.33, .20), "Markarth": (.105, .49), "Whiterun": (.545, .49), "Windhelm": (.78, .42),
            "Riften": (.89, .78), "Falkreath": (.43, .77), "Winterhold": (.73, .20), "Dawnstar": (.56, .21), "Morthal": (.42, .31)}

# nombre interno: búsqueda en UESP (str) o coordenadas del juego (x, y) de la plantilla Map Link de investigacion.md
LUGARES = {
    "pinewatch": "Pinewatch", "helgen": "Helgen", "gruta": "Bloated Man's Grotto",
    "cradle": "Cradle Stone Tower", "trolls": (-105567 - 9000, -31508 + 1500),     # «el claro hacia el oeste» (UESP: Need map)
    "valthume": "Valthume",
    "brinehammer": "Wreck of the Brinehammer", "cofre13": (-5500, 129370),
    "islote": (188237, 83874), "winterwar": "Wreck of the Winter War",
    "lorenzo": "Lucky Lorenz", "prision": "Abandoned Prison", "cofre9": "Treasure Chest IX",
    "timon": "Broken Helm Hollow",
    "hags": "Hag's End", "puente": "Dragon Bridge",
    "laberinto": "Shalidor's Maze", "labyrinthian": "Labyrinthian",
    "mina": "Lost Prospect Mine",
    "ironbind": "Ironbind Barrow",
    "pilares": (-31790, -24350), "sleeping": "Sleeping Tree Camp",
    "bleakcoast": "Bleakcoast Cave", "mapa8": (153133, 86738), "llave8": (-98802, 75869), "cofre8": (-98758, 80977),
    "kjenstag": "Kjenstag Ruins", "tumulo2": (-5831, 78534), "campcapas": "Hjaalmarch Stormcloak Camp",
    "riverwood": "Riverwood", "rorikstead": "Rorikstead", "ivarstead": "Ivarstead", "karthwasten": "Karthwasten",
}
for c in CIUDADES:
    LUGARES[c.lower()] = c


def buscar(nombre):
    if nombre in _c:
        return _c[nombre]
    u = "https://gamemap.uesp.net/sr/db/gamemap.php?" + urllib.parse.urlencode(dict(action="search", db="sr", search=nombre))
    r = None
    for _ in range(3):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))
            break
        except Exception:
            time.sleep(3)
    if not r:
        return None
    locs = [l for l in r.get("locations", []) if l.get("worldId") == 1 and l["name"].lower() == nombre.lower()]
    locs = locs or [l for l in r.get("locations", []) if l.get("worldId") == 1 and nombre.lower() in l["name"].lower()]
    if not locs:
        return None
    l = min(locs, key=lambda l: l.get("displayLevel", 99))
    _c[nombre] = [l["x"], l["y"], l["name"]]
    json.dump(_c, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    return _c[nombre]


def main():
    A, B, N = [], [], []
    for c, (fx, fy) in CIUDADES.items():
        g = buscar(c)
        A.append([g[0], g[1], 1])
        B.append([fx, fy])
        N.append(c)
    A, B = np.array(A, float), np.array(B, float)
    M, *_ = np.linalg.lstsq(A, B, rcond=None)
    res = np.abs(A @ M - B)
    print(f"afín global con {len(A)} capitales · error máx {res.max():.3f}")
    out = {"_fuente": "gamemap.uesp.net (worldId 1) → papel SR-map-Skyrim, afín local ponderada por las capitales"}
    for k, q in LUGARES.items():
        if isinstance(q, str):
            g = buscar(q)
            if not g:
                print(f"  {k:12} {q:30} —  NO ENCONTRADO")
                continue
            x, y, fuente = g
        else:
            (x, y), fuente = q, f"Map Link {q}"
        # afín local: mínimos cuadrados ponderados por cercanía en coordenadas del juego (las capitales cercanas mandan)
        d = np.hypot(A[:, 0] - x, A[:, 1] - y)
        w = 1.0 / (d / 40000.0 + .35) ** 2
        Wm = np.sqrt(w)[:, None]
        Ml, *_ = np.linalg.lstsq(A * Wm, B * Wm, rcond=None)
        u, v = np.array([x, y, 1.0]) @ Ml
        ug, vg = np.array([x, y, 1.0]) @ M
        out[k] = [round(float(u), 4), round(float(v), 4), x, y, fuente]
        print(f"  {k:12} ({u:.4f}, {v:.4f})  global ({ug:.4f}, {vg:.4f})  [{fuente}]")
    json.dump(out, open(os.path.join(AQUI, "coords.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
