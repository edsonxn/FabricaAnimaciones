# -*- coding: utf-8 -*-
"""Pegatinas de cod_villanos_zombies desde la wiki de CoD (imagen de la INFOBOX de cada página = identidad, R32). 3-dic-2026.
    python _bajar_pegatinas.py  -> pegatinas/<slug>.jpg (640 px) + pegatinas/_fuentes.txt"""
import io
import json
import os
import subprocess
import sys
import urllib.parse

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
API = "https://callofduty.fandom.com/api.php?"
Q = {  # slug: título o búsqueda en la wiki
    "c_mw3": "Call of Duty: Modern Warfare III (2023)", "c_bo6": "Call of Duty: Black Ops 6", "c_aw": "Call of Duty: Advanced Warfare",
    "c_iw": "Call of Duty: Infinite Warfare", "c_ww2": "Call of Duty: WWII", "c_vg": "Call of Duty: Vanguard",
    "tag_der_toten": "Tag der Toten", "spaceland": "Zombies in Spaceland", "beast": "The Beast from Beyond", "kowakujo": "Kowakujō",
    "mauer": "Mauer der Toten", "eisendrache": "Der Eisendrache", "terminus": "Terminus (Black Ops 6)", "reckoning": "Reckoning (Black Ops 6)",
    "rex_infernus": "Rex Infernus", "alpha_omega": "Alpha Omega", "infection": "Infection (map)", "final_reich": "The Final Reich",
    "der_anfang": "Der Anfang", "shadows_evil": "Shadows of Evil", "die_maschine": "Die Maschine", "thundergun": "Thundergun",
    "gobblegum": "GobbleGum", "gorgofex": "Gorgofex", "uber_klaus": "Klaus", "krafft": "Gabriel Krafft",
    "lennox": "Lennox Exo Zombies", "lilith": "Lilith Exo Zombies", "carver": "Carver Black Ops 7 zombies", "strauss": "Edward Strauss",
    "weaver": "Grigori Weaver", "jansen": "Ava Jansen", "pernell": "Cornelius Pernell", "paciente13": "Patient 13",
    "atlas": "Atlas Corporation", "richtofen_p": "Edward Richtofen (Dark Aether)", "mitsuhime_flag": "Masaki Clan", "outbreak_mw3": "Operation Deadbolt",
}


def api(**p):
    p["format"] = "json"
    r = subprocess.run(["curl", "-s", "-A", "Mozilla/5.0", API + urllib.parse.urlencode(p)], capture_output=True)
    return json.loads(r.stdout.decode("utf-8"))


fuentes = []
for slug, q in Q.items():
    if len(sys.argv) > 1 and slug not in sys.argv[1:]:
        continue
    d = api(action="query", titles=q, prop="pageimages", piprop="original", redirects=1)
    pag = list(d["query"]["pages"].values())[0]
    if "missing" in pag or "original" not in pag:
        s = api(action="query", list="search", srsearch=q, srlimit=1)["query"]["search"]
        if not s:
            print(slug, "NO ENCONTRADO"); continue
        d = api(action="query", titles=s[0]["title"], prop="pageimages", piprop="original")
        pag = list(d["query"]["pages"].values())[0]
    if "original" not in pag:
        print(slug, "SIN IMAGEN en", pag.get("title")); continue
    u = pag["original"]["source"].replace("/revision/latest", "/revision/latest/scale-to-width-down/640")
    r = subprocess.run(["curl", "-s", "-A", "Mozilla/5.0", u], capture_output=True)
    try:
        im = Image.open(io.BytesIO(r.stdout)).convert("RGB")
    except Exception:
        print(slug, "FALLÓ la descarga"); continue
    im.save(os.path.join(AQUI, "pegatinas", slug + ".jpg"), quality=92)
    fuentes.append(f"{slug}\t{pag['title']}\t{pag['original']['source']}")
    print(slug, "←", pag["title"], im.size)
open(os.path.join(AQUI, "pegatinas", "_fuentes.txt"), "a", encoding="utf-8").write("\n".join(fuentes) + "\n")
