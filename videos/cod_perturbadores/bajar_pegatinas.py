# -*- coding: utf-8 -*-
"""Pegatinas REALES de cod_perturbadores (25-dic-2026; base cod_easter_eggs): personajes de la wiki de Call of Duty (Fandom), carátulas, estudios y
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

# slug: título de en.wikipedia (pageimages = imagen del infobox)
WIKI = {}
# slug: página de callofduty.fandom.com (IDENTIDAD comprobada en previews/pegatinas_check.jpg) — 12-dic, las que faltaban
FANDOM = {
    "sophia": "S.O.P.H.I.A.", "shino_mapa": "Shi No Numa", "verruckt_mapa": "Verrückt", "speedcola": "Speed Cola",
    "kino_mapa": "Kino der Toten", "richtofen": "Edward Richtofen", "mob_mapa": "Mob of the Dead", "brutus": "Brutus (Zombies)",
    "origins_mapa": "Origins", "sod_mapa": "Shadows of Evil", "classified_mapa": "Classified", "tranzit_mapa": "TranZit",
    "denizen": "Denizen", "zetsubou_mapa": "Zetsubou No Shima", "terminus_mapa": "Terminus (Zombies)", "firebase_mapa": "Firebase Z",
    "amalgam": "Amalgam", "maxis": "Ludvig Maxis", "dron": "Maxis Drone", "revelations_mapa": "Revelations",
    "die_rise_mapa": "Die Rise", "stuhlinger": "Samuel J. Stuhlinger", "riese_mapa": "Der Riese", "shangri_mapa": "Shangri-La",
    "brock": "Brock", "gary": "Gary", "arthur": "Arthur", "hellhound": "Hellhound", "moon_mapa": "Moon", "gorod_mapa": "Gorod Krovi",
    "tag_mapa": "Tag der Toten", "cotd_mapa": "Call of the Dead", "elemento115": "Element 115", "gersch": "Gersch Device",
    "teleporter": "Teleporter", "monty": "Doctor Monty", "banana": "John \"Banana\"", "marlton": "Marlton Johnson",
}
ARCHIVO = {
    "mccain": "Peter McCain corpse WaW.png", "mccain_gorod": "PeterMcCain GorodKrovi Intro BO3.png",
    "susto_origins": "Jump Scare Zombies texture BOII.png", "susto_soe": "Zombified Richtofen Jumpscare BO3.png",
    "sophia_gorod": "SOPHIA Gorod BO3.png", "dron_modelo": "Maxis Drone model BOII.png",
    "cerebro": "HUDIcon Brain Origins BO2.png",
}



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
