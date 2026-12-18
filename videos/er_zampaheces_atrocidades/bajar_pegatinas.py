# -*- coding: utf-8 -*-
"""Pegatinas y pantallas REALES de er_zampaheces_atrocidades (18-dic-2026; molde er_bayle 16-dic; er_midra 10-dic; molde er_lugares_pisaste 4-dic; nombres en _investigacion/dossier.md §5):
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

ARCHIVOS = {}   # er_zampaheces_atrocidades (18-dic-2026): pageimages de la EN-wiki (nombres del dossier)
PANTALLAS = {}
PAGINAS_NUEVAS = {   # objetos y caras por pageimages (comprobar identidad en pegatinas_check.jpg, R32)
    "trasno": "Blackguard Big Boggart", "casco_augurio": "Omen Helm", "armadura_augurio": "Omen Armor", "llave_alcantarillas": "Sewer-Gaol Key",
    "gambones": "Boiled Prawn", "espada_milos": "Sword of Milos", "mascara_trasno": "Blackguard's Iron Mask", "cangrejos": "Boiled Crab",
}
PANT_NUEVAS = {"subsuelo": "Subterranean Shunning-Grounds", "mansion_fortificada": "Fortified Manor",
               "mansion_volcan": "Volcano Manor", "elphael": "Elphael, Brace of the Haligtree",
               "catedral_desamparados": "Cathedral of the Forsaken", "alcoba_reina": "Queen's Bedchamber",
               "cabana_marisquero": "Boilprawn Shack", "leyndell": "Leyndell, Royal Capital",
               "afueras_capital": "Leyndell Outskirts", "zampaheces_jefe": "Dung Eater (Boss)", "muralla": "Capital Rampart"}
PAGINAS = {}
PAGINAS_PANT = {}
COPIAS = {"zampaheces": ("er_sinluz_atrocidades", "zampaheces"), "maldicion_semillero": ("er_sinluz_atrocidades", "maldicion_semillero"),
          "runa_reparadora": ("er_sinluz_atrocidades", "runa_reparadora"), "marioneta_zampaheces": ("er_sinluz_atrocidades", "marioneta_zampaheces"),
          "mesa_redonda": ("er_sinluz_atrocidades", "mesa_redonda"), "roderika": ("er_godrick_atrocidades", "roderika"),
          "gideon": ("er_sinluz_atrocidades", "gideon"), "nepheli": ("er_sinluz_atrocidades", "nepheli"),
          "morgott": ("er_morgott_atrocidades", "morgott"), "morgott_icono": ("er_morgott_atrocidades", "morgott_icono"),
          "mohg": ("er_mohg_atrocidades", "mohg"), "mohg_cara": ("er_bayle_atrocidades", "mohg_cara"),
          "parches": ("er_morgott_atrocidades", "parches"), "sellen": ("er_sinluz_atrocidades", "sellen"),
          "rennala": ("er_bayle_atrocidades", "rennala"), "godrick": ("er_bayle_atrocidades", "godrick"),
          "hewg": ("er_marika_atrocidades", "hewg"), "enia": ("er_sinluz_atrocidades", "enia"), "millicent": ("er_sinluz_atrocidades", "millicent"),
          "marika_cara": ("er_bayle_atrocidades", "marika_cara"), "radagon_cara": ("er_bayle_atrocidades", "radagon_cara"),
          "miquella": ("er_bayle_atrocidades", "miquella"), "malenia": ("er_bayle_atrocidades", "malenia"),
          "ranni": ("er_bayle_atrocidades", "ranni"), "melina": ("er_bayle_atrocidades", "melina"),
          "radahn": ("er_bayle_atrocidades", "radahn"), "godfrey": ("er_bayle_atrocidades", "godfrey"),
          "rykard": ("er_bayle_atrocidades", "rykard"), "messmer": ("er_bayle_atrocidades", "messmer"),
          "maliketh_cara": ("er_bayle_atrocidades", "maliketh_cara"), "midra": ("er_bayle_atrocidades", "midra"),
          "bayle": ("er_bayle_atrocidades", "bayle"), "lugares_capilla": ("er_bayle_atrocidades", "lugares_capilla")}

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
