import json, re, sys, urllib.request, concurrent.futures as cf
src = open("_iconos.py", encoding="utf-8").read(); url = re.search(r'https://[^"\']*tooltip/item/[^"\']*', src).group(0); print(url)
IDS = dict(liquen=249399, jabali=769, coyote=2673, conejo=8497, pez=6522, polvo=2091, glandula=4402, condor=1080, libranza=262888, mena_cobre=2770, mena_estano=2771)
def u(i, loc):
    h = "https://nether.wowhead.com/forever/" + loc + "tooltip/item/" + str(i)
    try:
        r = urllib.request.urlopen(urllib.request.Request(h, headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read(); return json.loads(r)["name"]
    except Exception as e: return "ERR " + str(e)[:60]
J = [(k, l) for k in IDS for l in ("", "es/", "mx/", "pt/", "ru/")]
with cf.ThreadPoolExecutor(4) as ex: R = dict(zip(J, ex.map(lambda x: u(IDS[x[0]], x[1]), J)))
for k in IDS: print(k, [R[(k, l)] for l in ("", "es/", "mx/", "pt/", "ru/")])
json.dump({k: {l.strip("/") or "en": R[(k, l)] for l in ("", "es/", "mx/", "pt/", "ru/")} for k in IDS}, open("_nombres.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
