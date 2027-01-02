# -*- coding: utf-8 -*-
"""Consulta fichas: tooltip de Wowhead Forever (objetos y PNJ) e imágenes de cada página de warcraft.wiki.gg → fuente/fichas.json.  python _imgs.py"""
import json, os, re, sys, urllib.parse, urllib.request
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
sys.stdout.reconfigure(encoding="utf-8")
UA = {"User-Agent": "ImageFetchBot/1.0"}   # nombre genérico de cliente: con «Mozilla/5.0» la wiki responde 403
ITEMS = {"silbato": 284666, "huevo": 282637, "prole": 284176, "hoja_talaclaros": 281059, "anillo_pantano": 285089, "collar_hyjal": 281598, "pichel": 286541,
         "helice": 275729, "lazo": 219345, "shawarmagedon": 213105, "localizador": 274761, "robot": 274760, "simbolos": 221315,
         "receta": 213422, "camisa": 221316, "barra_bronce": 2841}
PNJ = {"aullanieblas": 10644, "condar": 14268, "madrezarpa": 2172, "drogoth": 14231, "oxidaullido": 263935, "malgin": 5848, "zippie": 265577}
WIKI = ["Mist Howler", "Lord Condar", "Strider Clutchmother", "Supervisor Fizsprocket", "Morin Cloudstalker", "Drogoth the Roamer", "Old Rusthowl", "Malgin Barleybrew",
        "Fenwick Togglespring", "Lynnore", "Calefactus the Unleashed", "Skonk", "Zippie Fizzbolt", "Rugged Traveler", "Venture Co. Clearclutter", "Wolf Whistle", "Shaking Egg",
        "Tallstrider Hatchling", "Loose Clearcutter Blade", "Swamp Roamer's Band", "Rusthowl's Worn Collar", "Bael'dun Tankard", "Rusty Propeller Blade", "Infernal Lasso",
        "Shawarmageddon", "Parachute-Priest Pager", "Everlook Delivery Bot", "Traveler's Symbols", "Condor Hatchling"]


def j(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30))
def w(**k): return j("https://warcraft.wiki.gg/api.php?" + urllib.parse.urlencode(dict(format="json", **k)))


if __name__ == "__main__":
    F = {"item": {}, "npc": {}, "wiki": {}}
    for tipo, T in (("item", ITEMS), ("npc", PNJ)):
        for s, i in T.items():
            try:
                d = j(f"https://nether.wowhead.com/forever/mx/tooltip/{tipo}/{i}")
                F[tipo][s] = dict(id=i, nombre=d.get("name"), icono=d.get("icon"), texto=re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", d.get("tooltip", ""))).strip(), extra={k: v for k, v in d.items() if k not in ("name", "icon", "tooltip")})
            except Exception as e: F[tipo][s] = dict(id=i, error=str(e))
            print(tipo, s, json.dumps(F[tipo][s], ensure_ascii=False)[:330])
    for t in WIKI:
        try:
            p = next(iter(w(action="query", titles=t, prop="images|revisions", imlimit=100, rvprop="content", rvslots="main", redirects=1)["query"]["pages"].values()))
            tx = p.get("revisions", [{}])[0].get("slots", {}).get("main", {}).get("*", "")
            F["wiki"][t] = dict(titulo=p["title"], existe="missing" not in p, imgs=[i["title"][5:] for i in p.get("images", [])], texto=tx[:2500])
        except Exception as e: F["wiki"][t] = dict(error=str(e))
        x = F["wiki"][t]; print("##", t, x.get("titulo"), x.get("existe"), x.get("imgs"), x.get("error", ""))
    json.dump(F, open("fuente/fichas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
