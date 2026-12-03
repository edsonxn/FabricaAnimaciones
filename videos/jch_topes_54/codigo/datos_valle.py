# -*- coding: utf-8 -*-
"""Valle REAL del tramo de la carretera 54 El Remolino → Juchipila → Apozol → San Isidro / El Tule, para three.js.

Fuentes: relieve Copernicus GLO-30 (tile N21 W104, AWS Open Data; copia en campana_dc_agua/fuente) y OpenStreetMap
(Overpass, ODbL, 3-dic-2026): calles, ríos, localidades y la MEX 54 (fuente/osm_valle.json, fuente/osm_54.json,
ruta encadenada en fuente/ruta54.json por prep_ruta.py).
Coordenadas locales en METROS (x = este, y = norte), origen = nodo place=town de Juchipila (como campana_dc_agua).
Salida: codigo/valle.json  {x0, y0, paso, nx, ny, zc, z, calles, rios, casas, ruta, lugares, topes}

TOPES: OSM no tiene NINGUNO en el tramo (consulta del 3-dic-2026) y no hay censo publicado. El usuario los contó una vez:
«más de 50». Sus UBICACIONES aquí son ILUSTRATIVAS (repartidas en los tramos con casas; más en Apozol, como dice él) y el
video lo dice en pantalla.
"""
import json
import math
import os
import random

import numpy as np
import tifffile
from scipy.ndimage import gaussian_filter, map_coordinates

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
F = os.path.join(V, "fuente")
DEM = os.path.join(V, "..", "campana_dc_agua", "fuente", "dem_N21W104.tif")

LAT0, LON0 = 21.4088359, -103.1163234
KX = 111320.0 * math.cos(math.radians(LAT0))
KY = 110574.0
X0, X1, Y0, Y1, PASO = -6000.0, 7000.0, -8000.0, 14000.0, 40.0
NX, NY = int((X1 - X0) / PASO) + 1, int((Y1 - Y0) / PASO) + 1


def local(lat, lon):
    return (lon - LON0) * KX, (lat - LAT0) * KY


def relieve():
    a = tifffile.imread(DEM).astype(np.float32)
    H, W = a.shape
    xs = np.linspace(X0, X1, NX)
    ys = np.linspace(Y0, Y1, NY)
    X, Y = np.meshgrid(xs, ys)
    lat, lon = LAT0 + Y / KY, LON0 + X / KX
    z = map_coordinates(a, [(22.0 - lat) * H - 0.5, (lon + 104.0) * W - 0.5], order=1)
    return gaussian_filter(z, 0.6)


def alt(z, x, y):
    return float(map_coordinates(z, [[(y - Y0) / PASO], [(x - X0) / PASO]], order=1)[0])


def densificar(pts, paso=20.0):
    out = [pts[0]]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) // paso))
        out += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(1, n + 1)]
    return out


# localidades: radio de casas (m) alrededor del nodo place de OSM, km sobre la 54 (calculado con la ruta)
LUGARES = {
    "El Remolino": 650, "Juchipila": 1800, "Colonia Popular del Sol": 450, "Mezquitera Sur": 450, "Mezquitera Norte": 400,
    "La Tiricia": 380, "Apozol": 1150, "Benito Juárez (El Rescoldo)": 380, "Los Llamas (San Isidro)": 500, "El Tule": 500,
    "San Miguel (Atotonilco)": 450, "Contitlán": 400, "La Rinconada": 350, "San José (San José de los Meléndez)": 350,
    "Barrio de Guadalupe Victoria": 350, "La Cantera (La Cantera de Arriba)": 350, "Bonifacio Falcón (San Sebastián)": 350,
    "Fraccionamiento Juchipila": 350, "La Purísima": 250, "La Labor": 300, "Media Luna": 300, "La Mesa": 250,
}
# topes ILUSTRATIVOS: (km inicial, km final, cuántos) por tramo con casas
TOPES_TRAMOS = [(1.30, 2.20, 5), (4.10, 7.90, 18), (9.15, 9.95, 4), (10.62, 10.98, 2), (12.28, 12.28, 1),
                (13.45, 16.30, 18), (17.0, 17.3, 2), (19.2, 19.7, 3), (19.9, 20.2, 3)]


def main():
    z = relieve()
    d = json.load(open(os.path.join(F, "osm_valle.json"), encoding="utf-8"))["elements"]
    d54 = json.load(open(os.path.join(F, "osm_54.json"), encoding="utf-8"))["elements"]
    lugares = {}
    for e in d54:
        t = e.get("tags", {})
        if e["type"] == "node" and t.get("name") in LUGARES:
            lugares[t["name"]] = local(e["lat"], e["lon"])
    ANCHO = {"primary": 14, "primary_link": 10, "secondary": 12, "tertiary": 11, "unclassified": 9, "residential": 8,
             "living_street": 7, "pedestrian": 7, "service": 5, "track": 4}
    dentro = lambda x, y: X0 + 60 < x < X1 - 60 and Y0 + 60 < y < Y1 - 60
    calles, rios = [], []
    for v in d:
        if v["type"] != "way" or "geometry" not in v:
            continue
        t = v["tags"]
        pts = [local(g["lat"], g["lon"]) for g in v["geometry"]]
        pts = [p for p in pts if dentro(*p)]
        if len(pts) < 2:
            continue
        if t.get("highway") in ANCHO:
            calles.append(dict(tipo=t["highway"], ancho=ANCHO[t["highway"]], ref=t.get("ref", ""), pts=densificar(pts)))
        elif t.get("waterway") in ("river", "stream", "canal"):
            rios.append(dict(tipo=t["waterway"], nombre=t.get("name", ""), pts=densificar(pts, 25)))

    # casas a ambos lados de las calles, solo dentro del radio de una localidad
    seg = [(a, b, c["ancho"]) for c in calles for a, b in zip(c["pts"], c["pts"][1:])]
    rej = {}
    for k, (a, b, w) in enumerate(seg):
        for p in (a, b):
            rej.setdefault((int(p[0] // 60), int(p[1] // 60)), []).append(k)

    def dseg(px, py, a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        u = max(0, min(1, ((px - a[0]) * dx + (py - a[1]) * dy) / (dx * dx + dy * dy or 1e-9)))
        return math.hypot(px - a[0] - u * dx, py - a[1] - u * dy)

    def libre(px, py, m):
        gx, gy = int(px // 60), int(py // 60)
        return all(dseg(px, py, seg[k][0], seg[k][1]) >= m + seg[k][2] / 2
                   for i in range(gx - 1, gx + 2) for j in range(gy - 1, gy + 2) for k in rej.get((i, j), []))

    def radio(px, py):           # 0 = fuera; >0 = qué tan adentro (1 en el centro)
        best = 0.0
        for n, (lx, ly) in lugares.items():
            R = LUGARES[n]; r = math.hypot(px - lx, py - ly)
            if r < R:
                best = max(best, 1 - r / R)
        return best

    rio_pts = [p for r in rios if r["tipo"] == "river" for p in r["pts"][::3]]
    rnd = random.Random(7)
    casas, ocup = [], set()
    for c in calles:
        if c["tipo"] in ("service", "track"):
            continue
        for (x0, y0), (x1, y1) in zip(c["pts"], c["pts"][1:]):
            L = math.hypot(x1 - x0, y1 - y0)
            if L < 1:
                continue
            ux, uy = (x1 - x0) / L, (y1 - y0) / L
            nx, ny = -uy, ux
            for k in range(int(L // 13)):
                cx, cy = x0 + ux * (k * 13 + 6), y0 + uy * (k * 13 + 6)
                q = radio(cx, cy)
                if q <= 0 or rnd.random() > 0.35 + q * 1.3:
                    continue
                for lado in (1, -1):
                    prof = rnd.uniform(9, 14)
                    off = c["ancho"] / 2 + 1.5 + prof / 2
                    px, py = cx + nx * off * lado, cy + ny * off * lado
                    clave = (int(px // 9), int(py // 9))
                    if clave in ocup or not libre(px, py, 2.5):
                        continue
                    if rio_pts and min(math.hypot(px - a, py - b) for a, b in rio_pts) < 45:
                        continue
                    ocup.add(clave)
                    casas.append([round(px, 1), round(py, 1), round(math.atan2(uy, ux), 3), round(rnd.uniform(8, 12.5), 1),
                                  round(prof, 1), rnd.choice([3.2, 3.2, 3.5, 6.2])])

    # la ruta de la 54 cada 10 m, con su km
    r = json.load(open(os.path.join(F, "ruta54.json")))
    ruta = [[round(x, 1), round(y, 1), round(a / 1000, 3)] for k, ((la, lo), a) in enumerate(zip(r["pts"], r["acc"]))
            if k % 10 == 0 for x, y in [local(la, lo)]]
    km_de = lambda x, y: min(ruta, key=lambda p: (p[0] - x) ** 2 + (p[1] - y) ** 2)[2]
    lug = {n: [round(x), round(y), round(alt(z, x, y), 1), km_de(x, y)] for n, (x, y) in lugares.items()}

    def en_km(km):
        i = min(range(len(ruta)), key=lambda k: abs(ruta[k][2] - km))
        a, b = ruta[max(0, i - 1)], ruta[min(len(ruta) - 1, i + 1)]
        return ruta[i][0], ruta[i][1], math.atan2(b[1] - a[1], b[0] - a[0])

    rt = random.Random(54)
    topes = []
    for a, b, n in TOPES_TRAMOS:
        kms = [a] if n == 1 else [a + (b - a) * (k + rt.uniform(-0.3, 0.3)) / (n - 1) for k in range(n)]
        for km in sorted(min(b, max(a, v)) for v in kms):
            x, y, h = en_km(km)
            topes.append([round(km, 3), round(x, 1), round(y, 1), round(h, 3)])
    zc = alt(z, 0, 0)
    out = dict(x0=X0, y0=Y0, paso=PASO, nx=NX, ny=NY, zc=round(zc, 1), z=[round(float(v), 1) for v in z.ravel()],
               calles=[{"a": c["ancho"], "t": c["tipo"], "r": c["ref"], "p": [[round(x), round(y)] for x, y in c["pts"]]} for c in calles],
               rios=[{"t": r["tipo"], "p": [[round(x), round(y)] for x, y in r["pts"]]} for r in rios],
               casas=casas, ruta=ruta, lugares=lug, topes=topes)
    json.dump(out, open(os.path.join(AQUI, "valle.json"), "w", encoding="utf-8"), separators=(",", ":"), ensure_ascii=False)
    print(f"rejilla {NX}x{NY} · relieve {z.min():.0f}-{z.max():.0f} m · calles {len(calles)} · ríos {len(rios)} · casas {len(casas)}"
          f" · ruta {len(ruta)} pts ({ruta[-1][2]:.2f} km) · topes {len(topes)} · {os.path.getsize(os.path.join(AQUI, 'valle.json')) / 1e6:.1f} MB")
    for n, v in lug.items():
        print(f"  {n:38s} km {v[3]:6.2f}  z {v[2]:.0f}")


if __name__ == "__main__":
    main()
