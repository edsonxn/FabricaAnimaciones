# -*- coding: utf-8 -*-
"""Tiras de cuadros (storyboard de YouTube) por tema para escoger a mano el video y el segundo exacto de cada clip.
python -X utf8 _tiras.py <tema> [<tema>…]  → previews/_sb/<tema>.jpg"""
import sys, os, json, io, glob, re, concurrent.futures as cf, urllib.request
import yt_dlp
from PIL import Image, ImageDraw
sys.path.insert(0, "."); import guion
EV = {c.lower() for c in guion.SECUENCIA["yt"].get("evitar_canales", [])}
USADOS = set()
for f in glob.glob("../tes_*/fuentes_yt.json") + glob.glob("../tes_*/medios/fuentes*.json"):
    if "tes_enemigos_mal" not in f:
        USADOS |= set(re.findall(r'"video": "([\w-]{11})"', open(f, encoding="utf-8").read()))
T = dict(
 draugr=["Skyrim draugr coffin opens combat gameplay", "Skyrim draugr deathlord fight", "Skyrim draugr wight fight no commentary"],
 atronach=["Skyrim flame atronach fight", "Skyrim flame atronach enemy explode", "Skyrim how to kill flame atronach"],
 fatua=["Skyrim wispmother fight", "Skyrim wispmother", "Skyrim Pale Lady fight Frostmere Crypt"],
 cascarudo=["Skyrim chaurus fight", "Skyrim chaurus reaper", "Skyrim chaurus hunter fight"],
 esfera=["Skyrim dwarven sphere fight", "Skyrim dwarven sphere master", "Skyrim dwarven spider"],
 vampiro=["Skyrim master vampire fight", "Skyrim vampire attack fight dawnguard", "Skyrim killing vampires silver sword"],
 serana=["Skyrim Serana combat follower fight", "Skyrim Serana gameplay", "Skyrim Serana first meeting"],
 gato=["Skyrim sabre cat fight", "Skyrim sabre cat attack", "Skyrim snowy sabre cat"],
 spriggan=["Skyrim spriggan fight", "Skyrim spriggan matron", "Skyrim spriggan healing"],
 falmer=["Skyrim falmer fight", "Skyrim falmer warmonger", "Skyrim falmer stealth archer"],
 falmer2=["Skyrim Falmer attack gameplay cave", "Skyrim Falmer blind sneak past", "Skyrim Special Edition Falmer 4K", "Skyrim Falmer Shadowmaster fight", "Skyrim Falmer vs", "Skyrim Forgotten Vale Falmer fight"],
 antorcha=["Skyrim torch cave exploring gameplay", "Skyrim torch dungeon walkthrough no commentary"],
 sacerdote=["Skyrim dragon priest fight", "Skyrim Krosis fight", "Skyrim Vokun fight", "Skyrim Otar the Mad fight"],
 centurion=["Skyrim dwarven centurion fight", "Skyrim dwarven centurion master", "Skyrim dwarven centurion Alftand"],
 trol=["Skyrim troll fight", "Skyrim frost troll fight", "Skyrim cave troll fight sword"],
 gargola=["Skyrim gargoyle fight dawnguard", "Skyrim gargoyle statue comes alive", "Skyrim gargoyle brute", "Skyrim castle volkihar gargoyle"],
 ebano=["Skyrim Ebony Warrior fight", "Skyrim Ebony Warrior legendary difficulty", "Skyrim defeat Ebony Warrior"],
 cuchilla=["Skyrim Mehrunes Razor instant kill", "Skyrim Mehrunes Razor gameplay"],
 dragon=["Skyrim dragon fight close combat sword", "Skyrim dragon eats player death", "Skyrim elder dragon fight melee", "Skyrim frost dragon fight"],
 paisaje=["Skyrim riverwood walk no commentary", "Skyrim whiterun tundra scenery 4k", "Skyrim scenery relaxing"],
)
O = dict(quiet=True, no_warnings=True, skip_download=True)
def busca(q, n=14):
    with yt_dlp.YoutubeDL({**O, "extract_flat": True}) as y:
        return y.extract_info(f"ytsearch{n}:{q}", download=False)["entries"]
def tira(v, W=200, tope=45):
    with yt_dlp.YoutubeDL(O) as y: i = y.extract_info("https://youtu.be/" + v, download=False)
    alto = max([f.get("height") or 0 for f in i["formats"] if f.get("vcodec") not in (None, "none")] or [0])
    sb = max([f for f in i["formats"] if f["format_id"].startswith("sb")], key=lambda f: f["width"])
    fr = []; t = 0
    for g in sb["fragments"]:
        im = Image.open(io.BytesIO(urllib.request.urlopen(g["url"], timeout=30).read())).convert("RGB")
        n = 0; k = max(1, round(g["duration"] * sb["fps"]))
        for r in range(sb["rows"]):
            for c in range(sb["columns"]):
                if n < k:
                    w, h = sb["width"], sb["height"]
                    fr.append((t + n / sb["fps"], im.crop((c * w, r * h, (c + 1) * w, (r + 1) * h)))); n += 1
        t += g["duration"]
    if len(fr) > tope: fr = [fr[int(j * len(fr) / tope)] for j in range(tope)]
    H = 112; R = -(-len(fr) // 9); A = Image.new("RGB", (9 * W, 16 + R * H)); d = ImageDraw.Draw(A)
    d.text((3, 2), f"{v}  {i['duration']}s  {alto}p  {(i.get('channel') or '')[:28]} · {i['title'][:80]}", fill="yellow")
    for j, (s, f) in enumerate(fr):
        x, y = (j % 9) * W, 16 + (j // 9) * H; A.paste(f.resize((W, H)), (x, y)); d.rectangle((x, y, x + 34, y + 12), fill="black"); d.text((x + 2, y), f"{s:.0f}", fill="white")
    return A
os.makedirs("previews/_sb", exist_ok=True)
for tema in sys.argv[1:]:
    vistos, cand = set(), []
    for q in T[tema]:
        k = 0
        for e in busca(q):
            du = e.get("duration") or 0
            if e["id"] in vistos or e["id"] in USADOS or (e.get("channel") or "").lower() in EV or not 25 <= du <= 720: continue
            vistos.add(e["id"]); cand.append(e["id"]); k += 1
            if k == 2: break
    def s(v):
        try: return tira(v)
        except Exception as x: print(tema, v, str(x)[:80]); return None
    with cf.ThreadPoolExecutor(3) as ex: A = [a for a in ex.map(s, cand) if a]
    if not A: continue
    W = Image.new("RGB", (1800, sum(a.height + 4 for a in A))); y = 0
    for a in A: W.paste(a, (0, y)); y += a.height + 4
    n = 0; y = 0
    while y < W.height: n += 1; W.crop((0, y, 1800, min(W.height, y + 2000))).save(f"previews/_sb/{tema}_{n}.jpg", quality=82); y += 2000
    print(tema, len(A), n, flush=True)
