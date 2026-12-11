# -*- coding: utf-8 -*-
"""Pegatinas y pantallas REALES de er_midra_atrocidades (10-dic-2026; molde er_lugares_pisaste 4-dic; nombres en _investigacion/dossier.md §5):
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

ARCHIVOS = {"mano_enloquecida": "ER Icon Weapon Madding Hand.png", "exaltacion_anciano": "ER Icon Talisman Aged One's Exultation.png"}   # er_midra_atrocidades (10-dic-2026): todo por pageimages de la EN-wiki (nombres del dossier)
PANTALLAS = {"catacumbas_luz_oscura": "SE Location Darklight Catacombs.png", "catacumbas_entrada": "SE Location Darklight Catacombs Ext.png"}
PAGINAS_NUEVAS = {   # objetos y caras por pageimages (comprobar identidad en pegatinas_check.jpg, R32)
    "uva_hinchada": "Swollen Grape", "pagina_diario": "Torn Diary Page",
    "manual_artesano": "Mad Craftsman's Cookbook 1", "llama_emergente": "Surging Frenzied Flame",
    "lanza_jori": "Barbed Staff-Spear", "arcos_dorados": "Golden Arcs", "cuerno_dorado": "Golden Horn Tender",
    "espadon_maldicion": "Greatsword of Damnation", "antorcha_nanaya": "Nanaya's Torch",
    "recuerdo_midra": "Remembrance of the Lord of Frenzied Flame", "llama_midra": "Midra's Flame of Frenzy",
    "jori": "Jori, Elder Inquisitor", "anciano_intocable": "Aging Untouchable", "nanaya": "Nanaya", "enia": "Enia",
    "alma_varada": "Stranded Souls", "rennala": "Rennala, Queen of the Full Moon", "vyke": "Roundtable Knight Vyke",
}
PANT_NUEVAS = {"casa_midra": "Midra's Manse", "bosque_abismo": "Abyssal Woods", "catacumbas_luz_oscura": "Darklight Catacombs",
               "midra_jefe": "Midra, Lord of Frenzied Flame", "altiplano_sombrio": "Scadu Altus"}
PAGINAS = {}
PAGINAS_PANT = {}
COPIAS = {"midra": ("er_marika_atrocidades", "midra"), "bayle": ("er_rykard_atrocidades", "bayle")}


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
