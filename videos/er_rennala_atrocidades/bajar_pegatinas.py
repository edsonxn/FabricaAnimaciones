# -*- coding: utf-8 -*-
"""Pegatinas y pantallas REALES de er_rennala_atrocidades (19-dic-2026; molde er_zampaheces 18-dic; er_bayle 16-dic; er_midra 10-dic; molde er_lugares_pisaste 4-dic; nombres en _investigacion/dossier.md §5):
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

ARCHIVOS = {"luna_llena": "ER Icon Spell Rennala's Full Moon.png"}   # er_rennala_atrocidades (19-dic-2026): pageimages de la EN-wiki (nombres del dossier.md)
PANTALLAS = {}
PAGINAS_NUEVAS = {   # objetos y caras por pageimages (comprobar identidad en pegatinas_check.jpg, R32)
    "luna_llena": "Rennala's Full Moon", "casco_cariano": "Carian Knight Helm", "armadura_cariana": "Carian Knight Armor",
    "represalia": "Carian Retaliation", "espada_caballero_trol": "Troll Knight's Sword", "vaina_lagrima": "Silver Tear Husk",
    "tunica_erudito": "Juvenile Scholar Robe", "gorra_erudito": "Juvenile Scholar Cap", "cuadro_resurreccion": "\"Resurrection\" Painting", "pintor_espiritu": "Painter Spirit",
    "reliquia_astronoma": "Stargazer Heirloom", "lunas_gemelas": "Rellana's Twin Moons", "loretta": "Royal Knight Loretta",
    "miriel": "Miriel, Pastor of Vows", "lobo_rojo": "Red Wolf of Radagon", "oso_runico": "Runebear", "mimic_jefe": "Mimic Tear",
    "dragon_brillante": "Glintstone Dragon", "erudito_juvenil": "Juvenile Scholar",
}
PANT_NUEVAS = {"academia": "Raya Lucaria Academy", "gran_biblioteca": "Raya Lucaria Grand Library", "mansion_caria": "Caria Manor",
               "liurnia": "Liurnia of the Lakes", "nokron": "Nokron, Eternal City", "cabana_artista": "Artist's Shack (Liurnia)",
               "iglesia_cuco": "Church of the Cuckoo", "cuatro_campanarios": "The Four Belfries", "torre_sagrada": "Divine Tower of Liurnia",
               "tres_hermanas": "Three Sisters", "rennala_jefa": "Rennala, Queen of the Full Moon", "charca_agheel": "Agheel Lake"}
PAGINAS = {}
PAGINAS_PANT = {}
COPIAS = {"rennala": ("er_bayle_atrocidades", "rennala"), "ranni": ("er_bayle_atrocidades", "ranni"),
          "ranni_retrato": ("er_ranni_atrocidades", "ranni_retrato"), "seluvis": ("er_ranni_atrocidades", "seluvis"),
          "blaidd": ("er_morgott_atrocidades", "blaidd"), "blaidd_cara": ("er_radahn_atrocidades", "blaidd_cara"),
          "iji_cara": ("er_radahn_atrocidades", "iji_cara"), "sellen": ("er_lugares_pisaste", "sellen"),
          "rellana": ("er_messmer_atrocidades", "rellana"), "lagrima_larval": ("er_sinluz_atrocidades", "lagrima_larval"),
          "lagrima_mimetica": ("er_lugares_pisaste", "lagrima_mimetica"), "recuerdo_luna": ("er_sinluz_atrocidades", "recuerdo_luna"),
          "recuerdo_rennala_jefa": ("er_sinluz_atrocidades", "recuerdo_rennala_jefa"), "troll": ("er_godfrey_atrocidades", "troll"),
          "torre_ranni": ("er_radahn_atrocidades", "torre_ranni"), "radagon_cara": ("er_bayle_atrocidades", "radagon_cara"),
          "bayle": ("er_bayle_atrocidades", "bayle"), "zampaheces": ("er_godfrey_atrocidades", "zampaheces"),
          "parches": ("er_maliketh_atrocidades", "parches")}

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
