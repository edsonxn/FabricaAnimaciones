# -*- coding: utf-8 -*-
"""Mapas ORIGINALES de la demo «Páramos de Poniente» del Kit Atlas 3D (3-dic-2026).
- Mapas M de zona de Forever en Wowhead (eses, con sus letras): Páramos de Poniente (40), Bosque de Elwynn (12),
  Bosque del Ocaso (10). Cada uno cubre EXACTAMENTE el rect de su zona en el lienzo de Wowhead (places kind=zone de
  nether.wowhead.com/forever/data/world-map), así que u, v de la zona = coordenadas del juego / 100.
- Guía de mazmorras: Minas de la Muerte, pisos 1 y 2 (zamimg maps/eses/original/1581-1 y -2).
- Pintura del continente (Reinos del Este, Forever eses, classicplus -3) = el papel del fondo (U15).
python videos/_demo_atlas_poniente/_mapas.py → mapas/*.jpg + mapas/_fuentes.txt + mapas/_zonas_lienzo.json
"""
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
Z = "https://wow.zamimg.com/images/wow"
BAJAR = {
    "poniente.jpg": (f"{Z}/classicplus/maps/eses/original/40.jpg", "mapa M de Páramos de Poniente (Forever, eses)"),
    "elwynn.jpg": (f"{Z}/classicplus/maps/eses/original/12.jpg", "mapa M del Bosque de Elwynn (Forever, eses)"),
    "ocaso.jpg": (f"{Z}/classicplus/maps/eses/original/10.jpg", "mapa M del Bosque del Ocaso (Forever, eses)"),
    "minas_1.jpg": (f"{Z}/maps/eses/original/1581-1.jpg", "Guía de mazmorras: Minas de la Muerte, piso 1 (eses)"),
    "minas_2.jpg": (f"{Z}/maps/eses/original/1581-2.jpg", "Guía de mazmorras: Minas de la Muerte, piso 2 (eses)"),
    "reinos_este_original.jpg": (f"{Z}/classicplus/maps/eses/original/-3.jpg", "pintura de los Reinos del Este (Forever, eses)"),
}
AREAS = {40: "poniente", 12: "elwynn", 10: "ocaso", 1519: "ventormenta", 33: "tuercespina"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def main():
    fuentes = []
    for f, (url, nota) in BAJAR.items():
        im = Image.open(io.BytesIO(get(url))).convert("RGB")
        im.save(os.path.join(MAP, f), quality=95)
        fuentes.append(f"{f}  {url.replace(Z + '/', 'zamimg ')} · {nota} · {im.size[0]}x{im.size[1]}")
        print(f, im.size)
    t = get("https://nether.wowhead.com/forever/data/world-map").decode("utf-8")
    i = t.find('"wow.worldMap.classicplus.places",') + len('"wow.worldMap.classicplus.places",')
    lugares = json.JSONDecoder().raw_decode(t[i:])[0]
    zonas = {AREAS[p["area"]]: dict(nombre=p["name"], area=p["area"], rect=p["rect"], uiMap=p.get("uiMap"))
             for p in lugares if p.get("area") in AREAS and p["kind"] in ("zone", "capital")}
    pueblos = {p["name"]: [p["x"], p["y"]] for p in lugares
               if p["kind"] in ("town", "subzone", "landmark") and 34480 <= p["x"] <= 37840 and 23360 <= p["y"] <= 25600}
    json.dump(dict(_nota="rect de cada zona y pines (town/subzone/landmark) dentro de Poniente en el LIENZO de Wowhead "
                         "Forever (nether.wowhead.com/forever/data/world-map, leído el 3-dic-2026)",
                   zonas=zonas, pines=pueblos), open(os.path.join(MAP, "_zonas_lienzo.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    fuentes.append("_zonas_lienzo.json  nether.wowhead.com/forever/data/world-map (places): rect de cada zona y pines de Poniente")
    open(os.path.join(MAP, "_fuentes.txt"), "w", encoding="utf-8").write("\n".join(fuentes) + "\n")
    print(json.dumps(pueblos, ensure_ascii=False))


if __name__ == "__main__":
    main()
