# -*- coding: utf-8 -*-
"""Busca en Wowpedia (fandom) las imágenes de la ficha de cada personaje y las baja a pegatinas/_orig/<slug>__<n>.png; hoja con --hoja."""
import io, json, os, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, "pegatinas", "_orig"); U = "https://wowpedia.fandom.com/api.php?"
H = {"User-Agent": "Mozilla/5.0 image-lookup/1.0"}
P = {"constructo": "Warbringer Construct", "golem": "Golem", "mutanus": "Mutanus the Devourer", "gelihast": "Gelihast", "aquanis": "Baron Aquanis", "ribalimpia": "High Inquisitor Fairbanks", "mograine": "Scarlet Commander Mograine",
     "urok": "Urok Doomhowl", "omokk": "Highlord Omokk", "atalalarion": "Atal'alarion", "bly": "Sergeant Bly", "weegli": "Weegli Blastfuse", "ukorz": "Chief Ukorz Sandscalp",
     "jandice": "Jandice Barov", "kirtonos": "Kirtonos the Herald", "vael": "Vaelastrasz the Corrupt", "rend": "Warchief Rend Blackhand", "baelog": "Baelog", "eric": "Eric \"The Swift\"",
     "olaf": "Olaf", "hierraya": "Ironaya", "revelosh": "Revelosh", "magni": "Magni Bronzebeard", "baron": "Lord Aurius Rivendare", "garithos": "Othmar Garithos", "arugal": "Archmage Arugal",
     "doomgrip": "Watchman Doomgrip", "falla": "Falla Sagewind", "faranell": "Master Apothecary Faranell", "kelthuzad": "Kel'Thuzad", "naralex": "Naralex", "warosh": "Warosh",
     "naxx": "Naxxramas", "boveda": "Hall of Thanes", "camaranegra": "Black Vault", "gillijim": "Gillijim's Isle", "scholo": "Scholomance", "strat": "Stratholme", "brd": "Blackrock Depths",
     "lordaeron": "Ruins of Lordaeron", "dalaran": "Dalaran crater", "ambar": "Ambermill", "colmillo": "Shadowfang Keep", "catedral": "Scarlet Cathedral", "ungoro": "Un'Goro Crater", "vikingos": "The Lost Vikings"}


def api(**k):
    k["format"] = "json"; return json.load(urllib.request.urlopen(urllib.request.Request(U + urllib.parse.urlencode(k), headers=H), timeout=20))


def una(sp):
    s, p = sp
    try:
        w = api(action="parse", page=p, prop="wikitext", redirects=1)["parse"]["wikitext"]["*"]
        L = re.findall(r"(?:File:|image\d*\s*=\s*(?:\[\[)?(?:File:)?)([^|\]\n<]+\.(?:jpe?g|png))", w, re.I)
        L = [f.strip() for i, f in enumerate(L) if f not in L[:i] and not re.search(r"icon|logo|Inv_|TCG|Hearth", f, re.I)][:5]; n = 0; r = []
        for f in L:
            q = next(iter(api(action="query", titles="File:" + f, prop="imageinfo", iiprop="url|size")["query"]["pages"].values())).get("imageinfo")
            if not q or q[0]["width"] < 200: continue
            b = urllib.request.urlopen(urllib.request.Request(q[0]["url"] + ("&" if "?" in q[0]["url"] else "?") + "format=original", headers=H), timeout=30).read()
            im = Image.open(io.BytesIO(b)).convert("RGB"); im.thumbnail((1600, 1600)); im.save(os.path.join(O, f"{s}__{n}.png")); r.append((f"{s}__{n}", f, q[0]["width"])); n += 1
        return s, r
    except Exception as e: return s, str(e)[:90]


if __name__ == "__main__":
    T = {k: v for k, v in P.items() if not sys.argv[1:] or k in sys.argv[1:]}
    with ThreadPoolExecutor(5) as ex: R = list(ex.map(una, T.items()))
    F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 14); J = []
    for s, r in R:
        if isinstance(r, str) or not r: print("SIN", s, r)
        else: J += r
    for h in range(0, len(J), 48):
        S = Image.new("RGB", (8 * 236, 6 * 210), (30, 30, 30)); d = ImageDraw.Draw(S)
        for i, (k, f, w) in enumerate(J[h:h + 48]):
            im = Image.open(os.path.join(O, k + ".png")); im.thumbnail((230, 172)); x, y = i % 8 * 236, i // 8 * 210; S.paste(im, (x, y)); d.text((x + 2, y + 174), k + f" {w}", font=F, fill="yellow"); d.text((x + 2, y + 190), f[:32], font=F, fill="white")
        S.save(os.path.join(D, "previews", f"retratos_{h // 48 + 1}.jpg"), quality=84)
    print(len(J), "imagenes")
