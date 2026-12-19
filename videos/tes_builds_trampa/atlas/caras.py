# -*- coding: utf-8 -*-
"""Caras de los NPC desde UESP (File:SR-npc-<Nombre>.jpg) → img/caras_src/<slug>.jpg + _fuentes.json.
    python atlas/caras.py"""
import json, os, sys, time, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, "img", "caras_src"); os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (FabricaAnimaciones; caras)"}
NPC = {"maramal": "Maramal", "dinya": "Dinya Balu", "onmund": "Onmund", "brelyna": "Brelyna Maryon", "sondas": "Sondas Drenim",
       "angrenor": "Angrenor Once-Honored", "ysolda": "Ysolda", "mjoll": "Mjoll the Lioness", "camila": "Camilla Valerius",
       "anwen": "Anwen", "benor": "Benor", "jordis": "Jordis the Sword-Maiden", "uthgerd": "Uthgerd the Unbroken",
       "revyn": "Revyn Sadri", "vilkas": "Vilkas", "taarie": "Taarie", "muiri": "Muiri", "farkas": "Farkas", "aerin": "Aerin", "hrefna": "Hrefna", "moira": "Moira"}   # investigacion.md (17-dic)
fu = {}
for slug, nom in NPC.items():
    if any(os.path.exists(os.path.join(OUT, slug + e)) for e in (".jpg", ".png")): continue
    cands = [f"File:SR-npc-{nom}.jpg", f"File:SR-npc-{nom}.png", f"File:SR-npc-{nom.split()[0]}.jpg"]
    url = None
    for c in cands:
        q = "https://en.uesp.net/w/api.php?" + urllib.parse.urlencode(dict(action="query", titles=c, prop="imageinfo", iiprop="url", format="json"))
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(q, headers=UA), timeout=40))
        except Exception as e:
            print(slug, "error", e); continue
        pg = next(iter(r["query"]["pages"].values()))
        if "imageinfo" in pg:
            url = pg["imageinfo"][0]["url"]; break
    if not url:
        print(f"  {slug:10} NO ENCONTRADA"); continue
    dst = os.path.join(OUT, slug + os.path.splitext(url)[1])
    for _ in range(4):
        if os.path.exists(dst):
            break
        try:
            b = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
            open(dst, "wb").write(b)
        except Exception as e:
            print("   reintento", slug, e); time.sleep(3)
    fu[slug] = url; print(f"  {slug:10} {url}")
    time.sleep(.5)
fu = {**json.load(open(os.path.join(OUT, "_fuentes.json"), encoding="utf-8")), **fu} if os.path.exists(os.path.join(OUT, "_fuentes.json")) else fu
json.dump(fu, open(os.path.join(OUT, "_fuentes.json"), "w", encoding="utf-8"), indent=1)
