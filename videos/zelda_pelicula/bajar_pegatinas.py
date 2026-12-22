# -*- coding: utf-8 -*-
"""Pegatinas de zelda_pelicula (19-dic-2026): fotos de las personas que nombra la voz (Wikipedia pageimages; §R44 = se ve la
CARA: se miran en previews/pegatinas_check.jpg) + arte de Zelda (zelda.fandom.com). Fuentes en pegatinas/_fuentes.txt.
    python bajar_pegatinas.py
"""
import json, os, sys, urllib.error, urllib.parse, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__))
PEG = os.path.join(AQUI, "pegatinas")
UA = {"User-Agent": "Mozilla/5.0 FabricaAnimaciones (pegatinas)"}
WIKI = {"bo_bragason": "Bo Bragason", "ainsworth": "Benjamin Evan Ainsworth", "wes_ball": "Wes Ball",
        "miyamoto": "Shigeru Miyamoto", "avi_arad": "Avi Arad", "iwata": "Satoru Iwata", "latukefu": "Uli Latukefu",
        "koji_kondo": "Koji Kondo", "imamura": "Takaya Imamura", "caricatura_1989": "The Legend of Zelda (TV series)",
        "renegade_nell": "Renegade Nell", "kingsglaive": "Kingsglaive: Final Fantasy XV", "pinocho_2022": "Pinocchio (2022 Disney film)",
        "lachman": "Dichen Lachman", "helberg": "Simon Helberg", "sam_neill": "Sam Neill"}  # 22-dic: reparto del Direct
ZELDA = {"trifuerza": ("Triforce Artwork", ""), "link_botw": ("BotW Link Artwork", "BotW"), "zelda_botw": ("BotW Zelda Artwork", "BotW"),
         "ganondorf_totk": ("TotK Ganondorf Artwork", "TotK"), "link_oot": ("OoT Link Artwork", "OoT"),
         # 22-dic: el lado «juego» del comparador tráiler vs juego
         "beedle_botw": ("BotW Beedle Artwork", "BotW"), "rhoam_botw": ("BotW King Rhoam Artwork", "BotW"),
         "impa_botw": ("BotW Impa Artwork", "BotW"), "goron_botw": ("BotW Yunobo Artwork", "BotW"),
         "rito_botw": ("BotW Revali Artwork", "BotW"), "zora_botw": ("BotW Mipha Artwork", "BotW")}


def _json(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))
def _bajar(u, r):
    import time
    for i in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(u.split("?utm")[0], headers=UA), timeout=60) as x:
                open(r, "wb").write(x.read())
            time.sleep(3)
            return
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(15 * (i + 1))
    raise RuntimeError("429 sin fin: " + u)


def wiki(t):
    p = _json("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", titles=t, prop="pageimages",
              piprop="original", redirects=1, format="json")))["query"]["pages"]
    for v in p.values():
        if "original" in v: return v["original"]["source"], t
    return None, None


def zelda(q, pre):
    s = _json("https://zelda.fandom.com/api.php?" + urllib.parse.urlencode(dict(action="query", list="search", srsearch=q,
              srnamespace=6, srlimit=10, format="json")))["query"]["search"]
    for h in s:
        t = h["title"]
        n = t.split(":", 1)[1]
        if not pre or n.startswith(pre + "_") or n.startswith(pre + " "):
            p = _json("https://zelda.fandom.com/api.php?" + urllib.parse.urlencode(dict(action="query", titles=t, prop="imageinfo",
                      iiprop="url", format="json")))["query"]["pages"]
            for v in p.values():
                if "imageinfo" in v: return v["imageinfo"][0]["url"], t
    return None, None


os.makedirs(PEG, exist_ok=True)
log = open(os.path.join(PEG, "_fuentes.txt"), "a", encoding="utf-8")
for nom, t in WIKI.items():
    if any(f.startswith(nom + ".") for f in os.listdir(PEG)): continue
    try:
        u, tt = wiki(t)
    except Exception as e:  # noqa: BLE001
        u, tt = None, str(e)
    if u:
        ext = os.path.splitext(u.split("?")[0])[1].lower() or ".jpg"
        _bajar(u, os.path.join(PEG, nom + ext)); log.write(f"{nom}{ext}\t{u}\n"); print("ok", nom, u)
    else:
        print("SIN", nom, tt)
for nom, (q, pre) in ZELDA.items():
    if any(f.startswith(nom + ".") for f in os.listdir(PEG)): continue
    try:
        u, tt = zelda(q, pre)
    except Exception as e:  # noqa: BLE001
        u, tt = None, str(e)
    if u:
        ext = os.path.splitext(u.split("/revision")[0])[1].lower() or ".png"
        _bajar(u, os.path.join(PEG, nom + ext)); log.write(f"{nom}{ext}\t{u}\t{tt}\n"); print("ok", nom, tt)
    else:
        print("SIN", nom, tt)
