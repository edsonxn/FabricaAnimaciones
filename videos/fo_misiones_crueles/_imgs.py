# Lista las imágenes de cada ficha de la wiki: python _imgs.py "Titulo" ...
import json, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
def q(t):
    u = "https://fallout.wiki/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", titles=t, prop="images", imlimit=200, redirects=1))
    try: d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30))
    except Exception as e: return t, [str(e)]
    p = next(iter(d["query"]["pages"].values())); return t, [i["title"][5:] for i in p.get("images", [])]
IG = ("icon", "gametitle", "game ", "fo3 logo", ".svg", "fallout wiki", "mdi", "check", "symbol", "vault boy", "steam", "trophy", "logo", "pdf", ".ogg", ".mp3")
with ThreadPoolExecutor(4) as ex:
    for t, L in ex.map(q, sys.argv[1:]): print("##", t, "|", " · ".join(i for i in L if not any(g in i.lower() for g in IG))[:1500])
