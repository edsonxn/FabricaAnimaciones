# -*- coding: utf-8 -*-
"""Pegatinas y pantallas REALES de er_sellen_atrocidades (24-dic-2026; molde er_rennala 19-dic; molde er_zampaheces 18-dic; er_bayle 16-dic; er_midra 10-dic; molde er_lugares_pisaste 4-dic; nombres en _investigacion/dossier.md §5):
pageimages por página) a pegatinas/<slug>.png (≤ 700 px) y pantallas/<slug>.jpg (≥ 1000 px); fuentes en */_fuentes.txt.
Las que ya bajaron Malenia/Ranni/Miquella se copian de sus carpetas (misma imagen real, no es una escena).
    python bajar_pegatinas.py
"""
import io
import json
import os
import shutil
import urllib.parse
import urllib.request

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
PEG = os.path.join(AQUI, "pegatinas")
PAN = os.path.join(AQUI, "pantallas")
VID = os.path.dirname(AQUI)
UA = {"User-Agent": "Mozilla/5.0 FabricaAnimaciones (pegatinas)"}
API = "https://eldenring.fandom.com/api.php?"

ARCHIVOS = {}
PANTALLAS = {}
PAGINAS_NUEVAS = {"epitafio": "Golden Epitaph",   # er_fia_atrocidades (28-dic-2026): comprobar identidad en pegatinas_check.jpg (R32)
    "fia": "Fia, Deathbed Companion", "d_cazador": "D, Hunter of the Dead", "d_hermano": "D, Beholder of Death", "rogier": "Sorcerer Rogier",
    "daga": "Weathered Dagger", "bendicion": "Baldachin's Blessing", "bendicion_radiante": "Radiant Baldachin's Blessing",
    "marca": "Cursemark of Death", "runa_reparadora": "Mending Rune of the Death-Prince", "fortissax": "Lichdragon Fortissax",
    "godwyn": "Godwyn the Golden", "principe": "Prince of Death", "campeones": "Fia's Champions", "armadura_gemela": "Twinned Set",
    "casco_gemelo": "Twinned Helm", "espada_d": "Inseparable Sword", "tunica_fia": "Deathbed Dress", "ranni_cuerpo": "Lunar Princess Ranni",
    "campana_fia": "D's Bell Bearing", "rayo_fortissax": "Fortissax's Lightning Spear", "gideon": "Sir Gideon Ofnir, the All-Knowing",
    "roderika": "Roderika", "hewg": "Smithing Master Hewg", "enia": "Enia", "estoque_rogier": "Rogier's Rapier", "lionel": "Lionel the Lionhearted",
    "capullo_muerte": "Prince of Death's Pustule", "raiz_muerte": "Deathroot", "gurranq": "Gurranq, Beast Clergyman", "nota_cuchillos": "Black Knifeprint",
    "esqueleto": "Those Who Live in Death", "tibia_mariner": "Tibia Mariner", "nudo": "Carian Inverted Statue"}
PANT_NUEVAS = {"mesa_redonda": "Roundtable Hold", "raigambre": "Deeproot Depths", "trono_principe": "Prince of Death's Throne",
               "velo": "Stormveil Castle", "torre_liurnia": "Divine Tower of Liurnia", "siofra_acueducto": "Siofra Aqueduct",
               "nokron": "Nokron, Eternal City", "torre_godwyn": "Lichdragon Fortissax", "pueblo_verano": "Summonwater Village",
               "leyndell": "Leyndell, Royal Capital"}
PAGINAS = {}
PAGINAS_PANT = {}
COPIAS = {"ranni": ("er_sellen_atrocidades", "ranni"), "parches": ("er_sellen_atrocidades", "parches"),
          "rellana": ("er_sellen_atrocidades", "rellana"), "cronicas_tamriel": ("er_sellen_atrocidades", "cronicas_tamriel")}

def _json(q):
    return json.load(urllib.request.urlopen(urllib.request.Request(API + urllib.parse.urlencode(q), headers=UA), timeout=40))


def url_archivo(n):
    for p in _json(dict(action="query", titles="File:" + n, prop="imageinfo", iiprop="url", format="json"))["query"]["pages"].values():
        if "imageinfo" in p:
            return p["imageinfo"][0]["url"]


def url_pagina(t):
    for p in _json(dict(action="query", titles=t, prop="pageimages", piprop="original", redirects=1, format="json"))["query"]["pages"].values():
        if "original" in p:
            return p["original"]["source"]


def guardar(url, ruta, peg):
    data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
    im = Image.open(io.BytesIO(data))   # vienen en WebP aunque digan .png: reabrir y guardar con PIL
    if peg:
        im = im.convert("RGBA")
        im.thumbnail((700, 700), Image.LANCZOS)
        im.save(ruta)
    else:
        im = im.convert("RGB")
        if im.width > 2400:
            im = im.resize((2400, round(im.height * 2400 / im.width)), Image.LANCZOS)
        im.save(ruta, quality=92)
    return im.size


def main():
    os.makedirs(PEG, exist_ok=True)
    os.makedirs(PAN, exist_ok=True)
    fuentes = {PEG: [], PAN: []}
    for s, (v, o) in COPIAS.items():
        src = os.path.join(VID, v, "pegatinas", o + ".png")
        dst = os.path.join(PEG, s + ".png")
        if os.path.exists(src) and not os.path.exists(dst):
            shutil.copy2(src, dst)
            fuentes[PEG].append(f"{s}\tcopia de videos/{v}/pegatinas/{o}.png")
    trabajos = [(s, os.path.join(PEG, s + ".png"), lambda n=n: url_archivo(n), True) for s, n in ARCHIVOS.items()]
    trabajos += [(s, os.path.join(PAN, s + ".jpg"), lambda n=n: url_archivo(n), False) for s, n in PANTALLAS.items()]
    trabajos += [(s, os.path.join(PEG, s + ".png"), lambda t=t: url_pagina(t), True) for s, t in PAGINAS.items()]
    trabajos += [(s, os.path.join(PAN, s + ".jpg"), lambda t=t: url_pagina(t), False) for s, t in PAGINAS_PANT.items()]
    trabajos += [(s, os.path.join(PEG, s + ".png"), lambda t=t: url_pagina(t), True) for s, t in PAGINAS_NUEVAS.items()]
    trabajos += [(s, os.path.join(PAN, s + ".jpg"), lambda t=t: url_pagina(t), False) for s, t in PANT_NUEVAS.items()]
    for slug, ruta, buscar, peg in trabajos:
        if os.path.exists(ruta):
            continue
        try:
            url = buscar()
            if not url:
                print("SIN IMAGEN", slug)
                continue
            tam = guardar(url, ruta, peg)
            fuentes[PEG if peg else PAN].append(f"{slug}\t{url}")
            print("ok", slug, tam)
        except Exception as e:                       # noqa: BLE001
            print("ERROR", slug, e)
    for d, fs in fuentes.items():
        with open(os.path.join(d, "_fuentes.txt"), "a", encoding="utf-8") as f:
            f.write("\n".join(fs) + ("\n" if fs else ""))


if __name__ == "__main__":
    main()
