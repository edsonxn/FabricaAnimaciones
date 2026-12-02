# -*- coding: utf-8 -*-
"""Mapas de «Las 3 BANDAS de WoW Forever que abren el 9 de DIC» (2-dic-2026; copiado de wow_errores_60/_mapas.py).
- Mapas de zona de FOREVER en Wowhead (eses, con rótulos) para el 2D; Monte Hyjal = warcraft.wiki.gg (el de zamimg es un borrador).
- Recortes de las TESELAS del mapa mundial de Wowhead Forever (sin rótulos) para el KIT ATLAS 3D: relieve desde el color
  (nucleo/atlas3d/preparar.py alturas) y rutas con las coordenadas del lienzo (mapas/_rects.json + _pins.json).
python _mapas.py [nombres] → mapas/*.jpg + mapas/_fuentes.txt + mapas/_rects.json"""
import io
import json
import os
import re
import urllib.request

from PIL import Image

D = os.path.dirname(os.path.abspath(__file__))
MAP = os.path.join(D, "mapas")
os.makedirs(MAP, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (FabricaAnimaciones)"}
BASE = "https://wow.zamimg.com/images/wow/classicplus/world-map/v3"
ZONAS = {"estepas": 46, "marjal": 15, "cuna_invierno": 618, "azshara": 16, "crestagrana": 44, "inhospitas": 3,
         "desolace": 405, "peste_oeste": 28, "garganta_fuego": 51}
HYJAL = "https://warcraft.wiki.gg/images/WorldMap-Hyjal-forever.jpg"
# recortes: nombre: (rect [[x0,y0],[x1,y1]] del lienzo del mapa mundial, zoom de teselas, ancho final, nota)
RECORTES = {
    "norte_kalimdor": ([[16900, 9000], [24400, 13219]], 6, 3750, "Hyjal + Cuna del Invierno + norte de Azshara en 16:9 (3 puertas del Túmulo; 3D)"),
    "hyjal_3d": ([[17270, 10332], [20604, 12554]], 7, 3334, "rect de zona de Monte Hyjal (3D)"),
    "marjal_3d": ([[17320, 18336], [22360, 21696]], 6, 2520, "rect de zona del Marjal Revolcafango (3D)"),
    "reinos_sur": ([[35600, 19950], [42000, 23550]], 6, 3200, "Elwynn, Crestagrana, Estepas, Garganta, Inhóspitas en 16:9 (ruta de la Alianza; 3D)"),
    "mundo_ruta": ([[12000, 8500], [42500, 25656]], 4, 3812, "Kalimdor este + Reinos del Este en 16:9 (rutas entre continentes; 3D)"),
}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def config():
    t = get("https://nether.wowhead.com/forever/data/world-map").decode("utf-8")
    cfg = json.loads(re.search(r'classicplus\.config",(\{.*?\})\);', t).group(1))
    i = t.find('classicplus.manifest",') + len('classicplus.manifest",')
    return cfg, json.JSONDecoder().raw_decode(t[i:])[0]


def recorte(cfg, man, rect, z, ancho):
    """Pega las teselas de TODOS los continentes que tocan el rect (zoom z) y recorta."""
    esc = 2 ** (7 - z)
    (x0, y0), (x1, y1) = rect
    W, H = int((x1 - x0) / esc), int((y1 - y0) / esc)
    im = Image.new("RGB", (W, H), (22, 52, 78))
    for c in cfg["continents"]:
        k = c["key"]
        filas = man["continents"][k]["zooms"][str(z)]["rows"]
        filas = filas if isinstance(filas, dict) else {str(n): r for n, r in enumerate(filas)}
        for fila, rangos in filas.items():
            for a, b in rangos:
                for col in range(a, b + 1):
                    tx, ty = c["canvasX"] + col * 256 * esc, c["canvasY"] + int(fila) * 256 * esc
                    if tx + 256 * esc < x0 or tx > x1 or ty + 256 * esc < y0 or ty > y1:
                        continue
                    try:
                        t_ = Image.open(io.BytesIO(get(f"{BASE}/{k}/{z}/{fila}/{col}.webp"))).convert("RGBA")
                    except Exception as e:
                        print("falta", k, z, fila, col, e)
                        continue
                    im.paste(t_, (int((tx - x0) / esc), int((ty - y0) / esc)), t_)
    return im.resize((ancho, round(ancho * H / W)), Image.LANCZOS)


def main(solo=None):
    fuentes = [l for l in open(os.path.join(MAP, "_fuentes.txt"), encoding="utf-8").read().splitlines()
               if solo and l.split()[0][:-4] not in solo] if solo else []
    for n, z in ZONAS.items():
        if solo:
            break
        url = f"https://wow.zamimg.com/images/wow/classicplus/maps/eses/original/{z}.jpg"
        im = Image.open(io.BytesIO(get(url))).convert("RGB")
        im.save(os.path.join(MAP, n + ".jpg"), quality=92)
        fuentes.append(f"{n}.jpg  zamimg classicplus/maps/eses/original/{z}.jpg (Forever) {im.size[0]}x{im.size[1]}")
        print(n, im.size)
    if not solo:
        im = Image.open(io.BytesIO(get(HYJAL))).convert("RGB")
        im.save(os.path.join(MAP, "hyjal.jpg"), quality=92)
        fuentes.append(f"hyjal.jpg  warcraft.wiki.gg File:WorldMap-Hyjal-forever.jpg (mapa del juego de Forever, rótulos en inglés; "
                       f"el de zamimg 616 es un borrador) {im.size[0]}x{im.size[1]}")
    cfg, man = config()
    rf = os.path.join(MAP, "_rects.json")
    rects = json.load(open(rf)) if solo and os.path.isfile(rf) else {}
    for n, (rect, z, ancho, nota) in RECORTES.items():
        if solo and n not in solo:
            continue
        im = recorte(cfg, man, rect, z, ancho)
        im.save(os.path.join(MAP, n + ".jpg"), quality=92)
        rects[n] = dict(rect=rect, zoom=z, tam=list(im.size), nota=nota)
        fuentes.append(f"{n}.jpg  teselas del mapa mundial de Wowhead Forever (classicplus/world-map/v3, zoom {z}), rect {rect} "
                       f"del lienzo ({nota}); sin rótulos {im.size[0]}x{im.size[1]}")
        print(n, im.size)
    json.dump(rects, open(os.path.join(MAP, "_rects.json"), "w"), indent=1)
    open(os.path.join(MAP, "_fuentes.txt"), "w", encoding="utf-8").write("\n".join(fuentes) + "\n")


if __name__ == "__main__":
    import sys
    main(set(sys.argv[1:]) or None)
