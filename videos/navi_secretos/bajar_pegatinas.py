# -*- coding: utf-8 -*-
"""Pegatinas NUEVAS de navi_secretos (18-dic-2026; antes oot_borro 11-dic; script de oot_mitos_reales). Las ya verificadas se copiaron de zelda_oot/ y oot_remake_cambios/.
zelda.fandom.com: búsqueda de archivos (namespace 6) con prefijo OoT; Wikipedia: pageimages. Fuentes en pegatinas/_fuentes.txt.
    python bajar_pegatinas.py
"""
import json, os, urllib.parse, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__))
PEG = os.path.join(AQUI, "pegatinas")
UA = {"User-Agent": "Mozilla/5.0 FabricaAnimaciones (pegatinas)"}
ZELDA = {  # navi_secretos (18-dic-2026)
    "keese": ("OoT Keese Artwork", "OoT"), "rey_dodongo": ("OoT King Dodongo Artwork", "OoT"), "cofre_oot": ("OoT Treasure Chest", "OoT"),
    "tael": ("MM Tael", "MM"), "tetra": ("WW Tetra Artwork", "WW"), "ganon": ("OoT Ganon Artwork", "OoT"),
    "arbol_deku": ("OoT Great Deku Tree Artwork", "OoT"), "retono": ("OoT Deku Tree Sprout", "OoT"), "fsa": ("FSA Artwork", "FSA"),
    "link_adulto": ("OoT Link Artwork", "OoT"), "bombers": ("MM Bombers", "MM"), "taya_mm": ("MM Tatl Artwork", "MM"),
}
WIKI = {"fsa_wiki": "The Legend of Zelda: Four Swords Adventures", "majora_wiki": "The Legend of Zelda: Majora's Mask"}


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
