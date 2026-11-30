# -*- coding: utf-8 -*-
"""Baja los datos REALES del mapa de papel (29-nov-2026): OpenStreetMap por Overpass (© colaboradores de OSM, ODbL) y relieve
de los mosaicos Terrarium de AWS (Mapzen/Tilezen, datos SRTM y otros, dominio público / atribución en la tarjeta).
Escribe papel3d/datos/: osm_estado.json, osm_canon.json, dem_estado.png(+meta), dem_canon.png(+meta).
uso: python papel3d/datos_mapa.py
"""
import json
import math
import os
import time

import numpy as np
import requests
from PIL import Image

AQ = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(AQ, "datos")
os.makedirs(D, exist_ok=True)
UA = {"User-Agent": "FabricaMapas/1.0 (mapa para un video local)"}
OVERPASS = "https://overpass-api.de/api/interpreter"

ESTADO_BBOX = (20.95, -104.50, 25.20, -100.65)      # s, o, n, e
CANON_BBOX = (21.20, -103.36, 21.75, -102.88)
PUEBLO_BBOX = (21.385, -103.135, 21.430, -103.095)


def overpass(q, nombre):
    ruta = os.path.join(D, nombre)
    if os.path.exists(ruta):
        return json.load(open(ruta, encoding="utf-8"))
    for intento in range(4):
        r = requests.post(OVERPASS, data={"data": q}, headers=UA, timeout=300)
        if r.ok:
            js = r.json()
            json.dump(js, open(ruta, "w", encoding="utf-8"))
            print(nombre, len(js.get("elements", [])), "elementos")
            return js
        print("overpass", r.status_code, "reintento", intento)
        time.sleep(20)
    raise SystemExit("Overpass no respondió")


s, o, n, e = ESTADO_BBOX
overpass(f"""[out:json][timeout:280];
area["ISO3166-2"="MX-ZAC"]->.z;
(relation["boundary"="administrative"]["admin_level"="4"]["ISO3166-2"="MX-ZAC"];
 relation["boundary"="administrative"]["admin_level"="6"](area.z);
 way["waterway"="river"]({s},{o},{n},{e});
 way["highway"~"^(motorway|trunk|primary)$"]({s},{o},{n},{e}););
out geom qt;""", "osm_estado.json")

s, o, n, e = CANON_BBOX
ps, po, pn, pe = PUEBLO_BBOX
overpass(f"""[out:json][timeout:200];
(way["waterway"~"^(river|stream)$"]({s},{o},{n},{e});
 way["highway"~"^(motorway|trunk|primary|secondary|tertiary)$"]({s},{o},{n},{e});
 way["highway"]({ps},{po},{pn},{pe});
 way["building"]({ps},{po},{pn},{pe});
 node["place"~"^(city|town|village)$"]({s},{o},{n},{e}););
out geom qt;""", "osm_canon.json")


def tile_xy(lat, lon, z):
    k = 2 ** z
    return (lon + 180) / 360 * k, (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * k


def dem(bbox, z, nombre):
    s, o, n, e = bbox
    x0, y0 = tile_xy(n, o, z)
    x1, y1 = tile_xy(s, e, z)
    tx0, ty0, tx1, ty1 = int(x0), int(y0), int(x1), int(y1)
    im = np.zeros(((ty1 - ty0 + 1) * 256, (tx1 - tx0 + 1) * 256), np.float32)
    for tx in range(tx0, tx1 + 1):
        for ty in range(ty0, ty1 + 1):
            p = os.path.join(D, "_dem", f"{z}_{tx}_{ty}.png")
            os.makedirs(os.path.dirname(p), exist_ok=True)
            if not os.path.exists(p):
                r = requests.get(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{tx}/{ty}.png", headers=UA, timeout=60)
                r.raise_for_status()
                open(p, "wb").write(r.content)
            a = np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
            h = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
            im[(ty - ty0) * 256:(ty - ty0 + 1) * 256, (tx - tx0) * 256:(tx - tx0 + 1) * 256] = h
    np.save(os.path.join(D, nombre + ".npy"), im)
    json.dump(dict(z=z, tx0=tx0, ty0=ty0, ancho=im.shape[1], alto=im.shape[0]), open(os.path.join(D, nombre + "_meta.json"), "w"))
    print(nombre, im.shape, "m:", int(im.min()), int(im.max()))


dem(ESTADO_BBOX, 8, "dem_estado")
dem(CANON_BBOX, 12, "dem_canon")
