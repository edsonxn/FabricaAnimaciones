# -*- coding: utf-8 -*-
"""Pegatinas REALES de mario64_secretos (29-oct-2026): artes y modelos oficiales de Super Mario Wiki (mariowiki.com, API
imageinfo por nombre de archivo; la lista completa de archivos de Mario 64 está en pegatinas/_mariowiki_lista.txt) y fotos de
personas/hardware de Wikipedia. Fuentes en pegatinas/_fuentes.txt. Receta de majora_mask/bajar_pegatinas.py.
    python bajar_pegatinas.py
"""
import json
import os
import time
import urllib.parse
import urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
PEG = os.path.join(AQUI, "pegatinas")
UA = {"User-Agent": "Mozilla/5.0 FabricaAnimaciones (pegatinas)"}

MARIOWIKI = {        # 9-dic (mario64_eliminado): solo las NUEVAS; las de mario64_secretos se copiaron de su carpeta
    "llave_boo": "SM64 Boo Key.png", "big_boo": "SM64 Big Boo Artwork.png", "koopa_rapido": "SM64 Asset Model Koopa the Quick.png",
    "ukiki": "Ukiki 64.png", "yoshi_tejado": "Yoshi on the Roof.png", "carta_peach": "Peach's Letter SM64.png",
    "carta_peach_jp": "SM64PeachsLetter(JP).png", "cuadro_jrb_jp": "SM64 JollyRogerBay Painting NTSC-J.png",
    "cuadro_jrb_us": "SM64 JollyRogerBay Painting Other.png", "rainbow_ride": "SM64 Screenshot Rainbow Ride.png",
    "lll": "SM64 Artwork Lethal Lava Land.jpg", "hmc": "Hazy Maze Cave Starting Area.png", "ddd": "DDDArtworksm64.jpg",
    "ost_disco": "Mario64album.jpg", 
    "ds_hmc_mapa": "SM64DS Hazy Maze Cave Map.png", "caja_ds_jp": "SM64DS Box JP.jpg", "final_mario": "Mario's Victory Pose Ending SM64.png",
}
WIKI = {}
COMMONS = {}         # slug: nombre de archivo en Wikimedia Commons


def _json(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40))


def _bajar(url, ruta):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r, open(ruta, "wb") as f:
        f.write(r.read())


def mw_url(nombre):
    q = urllib.parse.urlencode(dict(action="query", titles="File:" + nombre, prop="imageinfo", iiprop="url", format="json"))
    for p in _json("https://www.mariowiki.com/api.php?" + q)["query"]["pages"].values():
        if "imageinfo" in p:
            return p["imageinfo"][0]["url"]
    return None


def wiki_url(titulo):
    q = urllib.parse.urlencode(dict(action="query", titles=titulo, prop="pageimages", piprop="thumbnail", pithumbsize=960,
                                    redirects=1, format="json"))
    for p in _json("https://en.wikipedia.org/w/api.php?" + q)["query"]["pages"].values():
        if "thumbnail" in p:
            return p["thumbnail"]["source"]
    return None


def commons_url(nombre):
    q = urllib.parse.urlencode(dict(action="query", titles="File:" + nombre, prop="imageinfo", iiprop="url", iiurlwidth=960,
                                    format="json"))
    for p in _json("https://commons.wikimedia.org/w/api.php?" + q)["query"]["pages"].values():
        if "imageinfo" in p:
            return p["imageinfo"][0].get("thumburl") or p["imageinfo"][0]["url"]
    return None


def main():
    os.makedirs(PEG, exist_ok=True)
    fuentes = []
    trabajos = [(s, os.path.splitext(n)[1].lower(), lambda n=n: mw_url(n)) for s, n in MARIOWIKI.items()]
    trabajos += [(s, ".jpg", lambda t=t: wiki_url(t)) for s, t in WIKI.items()]
    trabajos += [(s, os.path.splitext(n)[1].lower(), lambda n=n: commons_url(n)) for s, n in COMMONS.items()]
    for slug, ext, buscar in trabajos:
        if any(os.path.exists(os.path.join(PEG, slug + e)) for e in (".png", ".jpg", ".jpeg", ".gif")):
            continue
        try:
            url = buscar()
            if not url:
                print("SIN IMAGEN", slug)
                continue
            e = os.path.splitext(url.split("?")[0])[1].lower() or ext
            _bajar(url, os.path.join(PEG, slug + (".jpg" if e == ".jpeg" else e)))
            fuentes.append(f"{slug}\t{url}")
            print("ok", slug, flush=True)
            time.sleep(2.5)
        except Exception as e:                       # noqa: BLE001
            print("ERROR", slug, e)
    with open(os.path.join(PEG, "_fuentes.txt"), "a", encoding="utf-8") as f:
        f.write("\n".join(fuentes) + ("\n" if fuentes else ""))


if __name__ == "__main__":
    main()
