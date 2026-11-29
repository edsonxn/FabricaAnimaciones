# -*- coding: utf-8 -*-
"""Pegatinas REALES de cod_zombies_eliminado (29-nov-2026; base cod_protagonistas): personajes de la wiki de Call of Duty (Fandom), carátulas, estudios y
personas de Wikipedia. Receta de videos/n64_secretos/bajar_pegatinas.py. Fuentes en pegatinas/_fuentes.txt.
    python bajar_pegatinas.py            baja lo que falte (no repite lo que ya existe)
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
PEG = os.path.join(AQUI, "pegatinas")
UA = {"User-Agent": "Mozilla/5.0 FabricaAnimaciones/1.0 (pegatinas)"}

# slug: título de en.wikipedia (pageimages = imagen del infobox) — cod_zombies_eliminado 29-nov-2026
WIKI = {
    "c_bo3": "Call of Duty: Black Ops III", "c_bo4": "Call of Duty: Black Ops 4", "c_bo7": "Call of Duty: Black Ops 7",
    "c_mw19": "Call of Duty: Modern Warfare (2019 video game)", "c_bo1_ps4": "Call of Duty: Black Ops",
    "romero": "George A. Romero", "alcatraz": "Alcatraz Island", "eiffel": "Eiffel Tower", "catacumbas": "Catacombs of Paris",
    "urales": "Ural Mountains", "pentagono": "The Pentagon", "checkers": "Checkers speech",
}
# slug: página de callofduty.fandom.com (IDENTIDAD comprobada en previews/pegatinas_check.jpg)
FANDOM = {
    "ammomatic": "Amm-O-Matic", "sabertooth": "Sabertooth", "firesale": "Fire Sale", "samantha": "Samantha Maxis",
    "avogadro": "Avogadro", "brutus": "Brutus (Zombies)", "blackout": "Blackout (Black Ops 4)", "revelations": "Revelations",
    "summoning_key": "Summoning Key", "monty": "Dr. Monty", "shadowman": "Shadowman", "hellhound": "Hellhound",
    "wunderwaffe": "Wunderwaffe DG-2", "engineer": "Engineer Zombie", "cotd": "Call of the Dead", "ashes": "Ashes of the Damned",
    "tessie": "Tessie", "zombie_defense": "Zombie Defense", "voyage": "Voyage of Despair", "ancient_evil": "Ancient Evil",
    "outbreak": "Outbreak", "panzer": "Panzer Soldat", "jetgun": "Jet Gun", "ballista": "Ballista", "kar98": "Kar98k",
    "shangri": "Shangri-La", "ascension": "Ascension", "blood_dead": "Blood of the Dead", "chaos": "Zombies (Treyarch)/Story/Chaos Story",
    "kevin_drew": "Kevin Drew", "nikolai": "Nikolai Belinski (Ultimis)",
    "dempsey": "\"Tank\" Dempsey (Ultimis)", "takeo": "Takeo Masaki (Ultimis)", "z_chronicles": "Zombies Chronicles",
}
ARCHIVO = {}


def _abrir(url, timeout):
    for i in range(5):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout)
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == 4:
                raise
            time.sleep(20 * (i + 1))


def _json(url):
    return json.load(_abrir(url, 40))


def _bajar(url, ruta):
    with _abrir(url, 60) as r, open(ruta, "wb") as f:
        f.write(r.read())


def imagen(base, titulo):
    q = urllib.parse.urlencode(dict(action="query", titles=titulo, prop="pageprops|pageimages", piprop="name|original", format="json",
                                    redirects=1))
    for p in _json(base + "?" + q)["query"]["pages"].values():
        if "missing" in p:
            return None
        pp = p.get("pageprops") or {}
        nombre = pp.get("page_image") or pp.get("page_image_free") or p.get("pageimage")
        if nombre:
            return archivo(base, nombre)
        return (p.get("original") or {}).get("source")


def archivo(base, nombre):
    q = urllib.parse.urlencode(dict(action="query", titles="File:" + nombre, prop="imageinfo", iiprop="url", iiurlwidth=1200, format="json"))
    for p in _json(base + "?" + q)["query"]["pages"].values():
        ii = (p.get("imageinfo") or [{}])[0]
        u = ii.get("url")
        return ii.get("thumburl") or u   # miniatura de 1200 px: Wikimedia da 429 con los originales (22-nov)


def _existe(slug):
    return next((f for f in os.listdir(PEG) if os.path.splitext(f)[0] == slug), None)


def main():
    os.makedirs(PEG, exist_ok=True)
    solo = set(sys.argv[1:])
    reg_ruta = os.path.join(PEG, "_fuentes.txt")
    reg = open(reg_ruta, encoding="utf-8").read().splitlines() if os.path.exists(reg_ruta) else []
    tareas = [(s, "https://en.wikipedia.org/w/api.php", "Wikipedia", t, 3) for s, t in WIKI.items()]
    tareas += [(s, "https://callofduty.fandom.com/api.php", "callofduty.fandom.com", t, .5) for s, t in FANDOM.items()]
    tareas += [(s, "https://callofduty.fandom.com/api.php", "callofduty.fandom.com", "File:" + t, .5) for s, t in ARCHIVO.items()]
    sin = []
    for slug, base, org, tit, pausa in tareas:
        if (solo and slug not in solo) or _existe(slug):
            continue
        try:
            u = archivo(base, tit[5:]) if tit.startswith("File:") else imagen(base, tit)
            if not u:
                print("SIN", slug, tit)
                sin.append(slug)
                continue
            ext = os.path.splitext(urllib.parse.urlparse(u).path)[1].lower()
            if ".png" in u.lower() and ext not in (".png", ".jpg", ".jpeg", ".webp"):
                ext = ".png"
            ext = {".jpeg": ".jpg"}.get(ext, ext if ext in (".png", ".jpg", ".webp") else ".jpg")
            r = os.path.join(PEG, slug + ext)
            _bajar(u, r)
            reg = [x for x in reg if not x.startswith(slug + ":")] + [f"{slug}: {org} «{tit}» {u}"]
            print("ok", slug, ext, os.path.getsize(r) // 1024, "KB")
        except Exception as e:
            print("ERR", slug, e)
            sin.append(slug)
        time.sleep(pausa)
    with open(reg_ruta, "w", encoding="utf-8") as f:
        f.write("\n".join(reg))
    print(f"\nsin imagen: {', '.join(sin) or '-'}")


if __name__ == "__main__":
    main()
