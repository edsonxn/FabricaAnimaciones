# -*- coding: utf-8 -*-
"""Pegatinas y pantallas REALES de er_gideon_atrocidades (31-dic-2026; molde er_fia_atrocidades): pageimages de Fandom por página a
pegatinas/<slug>.png (≤ 700 px) y pantallas/<slug>.jpg; fuentes en */_fuentes.txt. Las caras de jefes salen de `_caras.py`.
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
UA = {"User-Agent": "Mozilla/5.0 (compatible)"}
API = "https://eldenring.fandom.com/api.php?"

ARCHIVOS = {}
PANTALLAS = {}
PAGINAS_NUEVAS = {   # er_gideon_atrocidades (31-dic-2026): comprobadas en previews/pegatinas_check.jpg (R32)
    "gideon": "Sir Gideon Ofnir, the All-Knowing", "nepheli": "Nepheli Loux, Warrior", "seluvis": "Preceptor Seluvis",
    "marioneta_dolores": "Dolores the Sleeping Arrow Puppet", "ensha": "Ensha of the Royal Remains", "hewg": "Smithing Master Hewg",
    "roderika": "Roderika, Spirit Tuner", "kenneth": "Kenneth Haight", "lusat": "Primeval Sorcerer Lusat", "sellen": "Sorceress Sellen",
    "lectora": "Finger Reader Crone", "yelmo_gideon": "All-Knowing Helm", "armadura_gideon": "All-Knowing Armor",
    "cetro_gideon": "Scepter of the All-Knowing", "fortaleza_divina": "Lord's Divine Fortification", "ley_causalidad": "Law of Causality",
    "pocion_seluvis": "Seluvis's Potion", "medallon_izq": "Haligtree Secret Medallion (Left)", "medallon_der": "Haligtree Secret Medallion (Right)",
    "cenizas_halcon": "The Stormhawk King", "yelmo_ensha": "Royal Remains Helm", "asesino_augurios": "Omenkiller"}
PANT_NUEVAS = {"mesa_redonda": "Roundtable Hold", "forja_gigantes": "Forge of the Giants", "palacio_mohgwyn": "Mohgwyn Palace",
               "capullo": "Cocoon of the Empyrean", "leyndell_ceniza": "Leyndell, Ashen Capital", "arbol_hieratico": "Miquella's Haligtree",
               "velo": "Stormveil Castle", "aldea": "Village of the Albinaurics", "dos_dedos": "Two Fingers",
               "mohg_grande": "Mohg, Lord of Blood", "morgott_grande": "Morgott, the Omen King", "malenia_grande": "Malenia, Blade of Miquella",
               "godrick_grande": "Godrick the Grafted", "rykard_grande": "Rykard, Lord of Blasphemy", "miquella_perfil": "Miquella of the Haligtree"}
PAGINAS = {}
PAGINAS_PANT = {}
COPIAS = {"parches": ("er_fia_atrocidades", "parches"), "rellana": ("er_fia_atrocidades", "rellana"),
          "cronicas_tamriel": ("er_fia_atrocidades", "cronicas_tamriel"), "radahn": ("er_morgott_atrocidades", "radahn"),
          "ranni": ("er_fia_atrocidades", "ranni"), "rennala": ("er_rykard_atrocidades", "rennala"), "midra": ("er_marika_atrocidades", "midra"),
          "miquella": ("er_miquella_atrocidades", "miquella"), "marioneta_nepheli": ("er_sinluz_atrocidades", "marioneta_nepheli"),
          "enia": ("er_fia_atrocidades", "enia"), "marika": ("er_marika_atrocidades", "marika")}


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
