# -*- coding: utf-8 -*-
"""Fotos que faltaban: wiki de CoD (por página y patrón) y Wikimedia Commons (dominio público o CC). Todo a pegatinas/_orig/, licencia a _orig/_licencias.json"""
import json, os, re, sys, time, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
H = {"User-Agent": "Mozilla/5.0"}; O = "pegatinas/_orig/"
def g(base, **k): return json.load(urllib.request.urlopen(urllib.request.Request(base + "?" + urllib.parse.urlencode(dict(k, format="json")), headers=H), timeout=25))
def baja(u, f):
    if os.path.exists(O + f): return
    open(O + f, "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=40).read())
F = "https://callofduty.fandom.com/api.php"
P = {"Gersh Device": r".", "Scavenger": r"(?i)hyena|bo|cotd|infra", "HS10": r"(?i)typh|mary|hs", "Staff of Lightning": r".", "Kimat's Bite": r".", "Winter's Howl": r"(?i)bo\b|howl|bo\.", "Monkey Bomb": r".",
     "M1911": r"(?i)waw|c-?3000|b1|bo\.", "Pack-a-Punch Machine": r".", "Tag der Toten": r".", "Maxwell Porter": r".", "Jimmy Zielinski": r".", "Death Machine": r"(?i)five|zomb|bo", "Black Hole Bomb": r".", "Teddy Bear": r".", "Jet Gun": r"."}
L = json.load(open(O + "_licencias.json", encoding="utf-8")) if os.path.exists(O + "_licencias.json") else {}
def fandom():
    for p, rx in P.items():
        try:
            v = list(g(F, action="query", titles=p, redirects=1, prop="images", imlimit=300)["query"]["pages"].values())[0]
            T = [i["title"] for i in v.get("images", []) if re.search(rx, i["title"][5:]) and i["title"].lower().endswith(("png", "jpg", "jpeg"))][:22]
            if not T: print("sin", p, len(v.get("images", []))); continue
            n = 0
            for x in g(F, action="query", titles="|".join(T), prop="imageinfo", iiprop="url|size")["query"]["pages"].values():
                i = x.get("imageinfo", [{}])[0]
                if i.get("width", 0) < 280: continue
                f = re.sub(r"[^\w]", "_", p) + "__" + re.sub(r"[^\w.-]", "_", x["title"][5:])
                try: baja(i["url"] + ("&" if "?" in i["url"] else "?") + "format=original", f); n += 1
                except Exception as e: print("  mal", f, str(e)[:60])
            print(p, n)
        except Exception as e: print("ERR", p, str(e)[:80])
C = "https://commons.wikimedia.org/w/api.php"
B = {"mary_mallon": "Mary Mallon", "toguri": "Iva Toguri", "unidad731": "Unit 731", "orion": "Orion Hevelius",
     "escorpio": "Scorpio Urania's Mirror", "himalaya": "Kamet mountain", "tinguian": "Tinguian people", "rayo": "lightning tree", "lobo": "Three little pigs Brooke"}
def commons():
    for s, q in B.items():
        time.sleep(15)
        try:
            r = g(C, action="query", generator="search", gsrsearch=q + "", gsrnamespace=6, gsrlimit=4, prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=1400)
            for k, x in enumerate(sorted(r["query"]["pages"].values(), key=lambda z: z["index"])):
                i = x["imageinfo"][0]; m = i["extmetadata"]
                if not i.get("thumburl", i["url"]).lower().endswith(("jpg", "jpeg", "png")): continue
                f = f"cm_{s}{k}.jpg"; time.sleep(20); baja(i.get("thumburl") or i["url"], f)
                L[f] = [x["title"], m.get("LicenseShortName", {}).get("value"), re.sub("<.*?>", "", m.get("Artist", {}).get("value", ""))[:80]]
            print(s, "ok"); time.sleep(20)
        except Exception as e: print("ERR", s, str(e)[:100])
    json.dump(L, open(O + "_licencias.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
{"f": fandom, "c": commons}[sys.argv[1]]()
