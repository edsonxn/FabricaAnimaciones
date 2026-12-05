# -*- coding: utf-8 -*-
"""Pegatinas y pantallas REALES de er_lugares_pisaste (4-dic-2026; nombres en _investigacion/dossier.md §5):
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

ARCHIVOS = {   # slug: archivo exacto de la EN-wiki (dossier §5)
    "dedo_marchito": "ER Icon Tool Tarnished's Wizened Finger.png",
    "traje_festivo": "ER Icon Armor Festive Garb.png", "grasa_festiva": "ER Icon Tool Festive Grease.png",
    "apostol_render": "ER Render Godskin Apostle.png",
    "hoja_dactilocida": "ER Icon Key Item Fingerslayer Blade.png", "capucha_nox": "ER Icon Armor Nox Monk Hood.png",
    "yelmo_iji": "ER Icon Armor Iji's Mirrorhelm.png", "lagrima_mimetica": "ER Icon Ash Mimic Tear Ashes.png",
    "recuerdo_innato": "ER Icon Remembrance of the Naturalborn.png",
    "protesis_veterano": "ER Icon weapon Veteran's Prosthesis.png", "shotel_eclipse": "ER Icon weapon Eclipse Shotel.png",
    "niall": "Commander Niall.jpg",
    "albus": "ER NPC Closeup Albus.png", "latenna": "ER NPC Closeup Latenna.png", "nepheli": "ER NPC Closeup Nepheli.png",
    "gideon_cara": "ER NPC Closeup Gideon.png", "asesino_augurios": "ER Enemy Omenkiller.png",
    "medallon_izq": "ER Icon Key Item Haligtree Secret Medallion (Left).png",
    "medallon_der": "ER_Icon_Key_Item_Haligtree_Secret_Medallion_(Right).png",
    "vasija_albinaurica": "ER Icon pot albinauric.png", "hoz_marfil": "ER Icon weapon Ivory Sickle.png",
}
PANTALLAS = {
    "capilla_espera": "Eldenringchapelofantic.jpg",
    "dominula": "ER Dominula, Windmill Village.png", "dominula_apostol": "ER Godskin Apostle Dominula.jpeg",
    "gracia_molinos": "ER Site of Grace Windmill Village.png",
    "nokron": "ER Nokron, Eternal City.png", "siofra": "ER Siofra River.png",
    "castillo_sol": "ER Castle Sol.png", "iglesia_eclipse": "Elden Ring Church of the Eclipse (Panorama).png",
    "gracia_eclipse": "ER Site of Grace Church of the Eclipse.png",
    "aldea_albinauricos": "ER Village of the Albinaurics 2.jpeg", "aldea_albinauricos_b": "ER Village of Albinaurics OK.jpg",
    "gracia_aldea": "ER Site of Grace Village of the Albinaurics.png",
}
PAGINAS_NUEVAS = {   # caras/objetos por pageimages (comprobar identidad en pegatinas_check.jpg, R32)
    "doncella_dedos": "Finger Maiden", "monje_nox": "Nox Monk", "iji": "Iji", "ensha": "Ensha of the Royal Remains",
    "boc": "Boc the Seamster", "sellen": "Sorceress Sellen", "ymir": "Count Ymir, High Priest",
    "alma_varada": "Stranded Souls",
}
PANT_NUEVAS = {"mesa_redonda": "Roundtable Hold", "arbol_hieratico": "Miquella's Haligtree", "meseta_altus": "Altus Plateau",
               "liurnia": "Liurnia of the Lakes", "picos_gigantes": "Mountaintops of the Giants", "cueva_latenna": "Slumbering Wolf's Shack"}
PAGINAS = {}
PAGINAS_PANT = {}
COPIAS = {   # slug: (video, slug allí)
    **{s: ("er_rykard_atrocidades", s) for s in ("marika", "miquella", "ranni", "gideon", "bayle", "zampaheces", "maliketh")},
    "midra": ("er_marika_atrocidades", "midra"),
}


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
