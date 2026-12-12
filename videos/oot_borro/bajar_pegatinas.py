# -*- coding: utf-8 -*-
"""Pegatinas NUEVAS de oot_borro (11-dic-2026; script de oot_mitos_reales). Las ya verificadas se copiaron de zelda_oot/ y oot_remake_cambios/.
zelda.fandom.com: búsqueda de archivos (namespace 6) con prefijo OoT; Wikipedia: pageimages. Fuentes en pegatinas/_fuentes.txt.
    python bajar_pegatinas.py
"""
import json, os, urllib.parse, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__))
PEG = os.path.join(AQUI, "pegatinas")
UA = {"User-Agent": "Mozilla/5.0 FabricaAnimaciones (pegatinas)"}
ZELDA = {  # slug -> búsqueda (primer archivo que empiece por el prefijo) — 11-dic, oot_borro
    "med_luz": ("OoT Light Medallion Icon", "OoT"), "med_bosque": ("OoT Forest Medallion Icon", "OoT"),
    "med_fuego": ("OoT Fire Medallion Icon", "OoT"), "med_agua": ("OoT Water Medallion Icon", "OoT"),
    "med_sombra": ("OoT Shadow Medallion Icon", "OoT"), "med_espiritu": ("OoT Spirit Medallion Icon", "OoT"),
    "esmeralda": ("OoT Kokiri's Emerald Icon", "OoT"), "rubi": ("OoT Spiritual Stone of Fire Icon", "OoT"),
    "zafiro": ("OoT Zora's Sapphire Icon", "OoT"), "leche": ("OoT Lon Lon Milk Icon", "OoT"),
    "huevo": ("OoT Pocket Egg Icon", "OoT"), "ingo": ("OoT Ingo Artwork", "OoT"), "saria": ("OoT Saria Artwork", "OoT"),
    "impa": ("OoT Impa Artwork", "OoT"), "sheik": ("OoT Sheik Artwork", "OoT"), "navi": ("OoT Navi Artwork", "OoT"),
    "volvagia": ("OoT Volvagia Artwork", "OoT"), "leever": ("OoT Leever Artwork", "OoT"),
    "bombchu": ("OoT Bombchu Icon", "OoT"), "flecha_luz": ("OoT Light Arrow Icon", "OoT"),
    "flecha_fuego": ("OoT Fire Arrow Icon", "OoT"), "flecha_hielo": ("OoT Ice Arrow Icon", "OoT"),
    "pieza_corazon": ("OoT Piece of Heart Icon", "OoT"), "contenedor": ("OoT Heart Container Icon", "OoT"),
    "fuego_din": ("OoT Din's Fire Icon", "OoT"), "viento_farore": ("OoT Farore's Wind Icon", "OoT"),
    "cartera_gigante": ("OoT Giant's Wallet Icon", "OoT"), "ocarina_hada": ("OoT Fairy Ocarina Icon", "OoT"),
    "epona": ("OoT Epona Artwork", "OoT"), "resortera": ("OoT Fairy Slingshot Icon", "OoT"),
    "bumeran": ("OoT Boomerang Icon", "OoT"), "hierba_tp": ("TP Horse Call", "TP"),
}
WIKI = {"fzerox": "F-Zero X", "arwing": "Arwing", "starfox64": "Star Fox 64", "miyamoto": "Shigeru Miyamoto",
        "twilight": "The Legend of Zelda: Twilight Princess"}


def _json(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))
def _bajar(u, r):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as x, open(r, "wb") as f: f.write(x.read())

def zelda(q, pre):
    s = _json("https://zelda.fandom.com/api.php?" + urllib.parse.urlencode(dict(action="query", list="search", srsearch=q,
              srnamespace=6, srlimit=10, format="json")))["query"]["search"]
    for h in s:
        t = h["title"]
        if t.split(":", 1)[1].startswith(pre + "_") or t.split(":", 1)[1].startswith(pre + " "):
            p = _json("https://zelda.fandom.com/api.php?" + urllib.parse.urlencode(dict(action="query", titles=t, prop="imageinfo",
                      iiprop="url", format="json")))["query"]["pages"]
            for v in p.values():
                if "imageinfo" in v: return v["imageinfo"][0]["url"], t
    return None, None

def wiki(t):
    p = _json("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", titles=t, prop="pageimages",
              piprop="original", redirects=1, format="json")))["query"]["pages"]
    for v in p.values():
        if "original" in v: return v["original"]["source"], t
    return None, None

fuentes = []
for slug, f in [(s, lambda q=q, p=p: zelda(q, p)) for s, (q, p) in ZELDA.items()] + [(s, lambda t=t: wiki(t)) for s, t in WIKI.items()]:
    if any(os.path.exists(os.path.join(PEG, slug + e)) for e in (".png", ".jpg", ".svg")): continue
    try:
        u, t = f()
        if not u: print("SIN IMAGEN", slug); continue
        e = ".png" if ".png" in u.lower() else (".svg" if ".svg" in u.lower() else ".jpg")
        _bajar(u, os.path.join(PEG, slug + e)); fuentes.append(f"{slug}\t{t}\t{u}"); print("ok", slug, t)
    except Exception as ex: print("ERROR", slug, ex)
open(os.path.join(PEG, "_fuentes.txt"), "a", encoding="utf-8").write("\n".join(fuentes) + "\n")
