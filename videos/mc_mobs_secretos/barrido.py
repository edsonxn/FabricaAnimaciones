# -*- coding: utf-8 -*-
"""Barrido de candidatos por MOB con los storyboards de YouTube (sin bajar el video): hoja por mob con segundo exacto.
python -X utf8 barrido.py <clave> …  → previews/barrido_<clave>.jpg"""
import io, json, math, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
import yt_dlp
from PIL import Image, ImageDraw
Q = {
 "phantom": ["minecraft phantom attack gameplay", "minecraft phantoms chasing me survival night", "minecraft phantom mob showcase", "minecraft java phantom fight"],
 "creeper": ["minecraft creeper explosion gameplay", "minecraft creeper blows up house survival", "minecraft creeper mob showcase no commentary", "minecraft creepers chasing player"],
 "strider": ["minecraft strider riding lava gameplay", "minecraft strider mob showcase", "minecraft strider cold shivering", "how to ride strider minecraft no commentary", "minecraft strider lava pool overworld"],
 "zombie": ["minecraft zombie attack night survival gameplay", "minecraft zombie mob showcase", "minecraft zombie horde night", "minecraft cave zombie spawner no commentary"],
 "zvillager": ["minecraft zombie breaking door villager", "minecraft zombies attack villagers village", "minecraft zombie siege village gameplay"],
 "parrot": ["minecraft parrot dancing", "minecraft parrots jungle gameplay", "minecraft parrot on shoulder", "minecraft taming parrot with seeds", "minecraft parrot mob showcase"],
 "dragon": ["minecraft ender dragon flying gameplay no commentary", "minecraft ender dragon fight cinematic java"],
 "golem": ["minecraft iron golem giving flower to villager", "minecraft iron golem poppy baby villager", "minecraft iron golem village no commentary"],
 "ghast": ["minecraft ghast gameplay nether", "minecraft ghast mob showcase", "minecraft ghast attack fireball deflect", "minecraft ghast crying"],
 "cat": ["minecraft cat sleeping on bed", "minecraft cats village tamed", "minecraft cat mob showcase"],
 "creaking": ["minecraft creaking pale garden gameplay", "minecraft creaking mob showcase", "minecraft the creaking night survival", "minecraft creaking heart"],
 "rabbit": ["minecraft toast rabbit", "minecraft killer bunny", "minecraft rabbits hopping"],
 "ravager": ["minecraft ravager gameplay raid", "minecraft ravager mob showcase", "minecraft ravager destroying village crops", "minecraft pillager riding ravager"],
 "axolotl": ["minecraft blue axolotl", "minecraft axolotl tank", "minecraft axolotls swimming underwater", "minecraft axolotl breeding"],
 "enchant": ["minecraft enchanting table glyphs particles", "minecraft enchanting room no commentary"],
 "enderman": ["minecraft enderman carrying grass block", "minecraft enderman picking up blocks", "minecraft enderman placing block", "minecraft endermen night desert gameplay"],
 "mundo": ["minecraft sunset village cinematic no commentary", "minecraft plains timelapse shaders off", "minecraft relaxing walking no commentary plains"],
}
OP = dict(quiet=True, no_warnings=True, skip_download=True, ignoreerrors=True, noprogress=True)
def buscar(q, n=7):
    with yt_dlp.YoutubeDL(dict(OP, extract_flat=True)) as y:
        return [e for e in (y.extract_info(f"ytsearch{n}:{q}", download=False) or {}).get("entries", []) if e]
def cuadros(vid, n=18):
    with yt_dlp.YoutubeDL(dict(OP, format="sb0")) as y:
        i = y.extract_info(f"https://www.youtube.com/watch?v={vid}", download=False)
    if not i: return None
    f = [x for x in i.get("formats", []) if str(x.get("format_id", "")).startswith("sb") and x.get("width", 0) >= 150]
    if not f: return None
    f = max(f, key=lambda x: x["width"]); R, C, w, h = f["rows"], f["columns"], f["width"], f["height"]
    fr = f["fragments"]; t = 0.0; todos = []
    for g in fr:
        dt = g["duration"]; todos.append((t, dt, g["url"])); t += dt
    paso = 1.0 / f["fps"]; total = int(i["duration"] / paso); cache = {}; out = []
    for k in sorted({int((j + .5) * total / n) for j in range(n)}):
        g, r = divmod(k, R * C)
        if g >= len(todos): continue
        if g not in cache:
            cache[g] = Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(todos[g][2], headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read())).convert("RGB")
        x, y0 = (r % C) * int(w), (r // C) * int(h)
        im = cache[g].crop((x, y0, x + int(w), y0 + int(h)))
        if im.getbbox(): out.append((k * paso, im.resize((210, 118))))
    alt = max([x.get("height") or 0 for x in i["formats"] if x.get("vcodec") not in (None, "none")] or [0])
    return dict(id=vid, titulo=i["title"], canal=i.get("channel"), dur=i["duration"], alto=alt, cu=out)
def hoja(k, nv=7):
    vist, ids = set(), []
    for q in Q[k]:
        for e in buscar(q):
            d = e.get("duration") or 0
            if e["id"] in vist or not 25 <= d <= 1500 or "#short" in (e.get("title") or "").lower(): continue
            vist.add(e["id"]); ids.append((Q[k].index(q), e["id"]))
    por = [[v for a, v in ids if a == j] for j in range(len(Q[k]))]; orden = []
    while any(por) and len(orden) < nv + 5:
        for l in por:
            if l: orden.append(l.pop(0))
    with ThreadPoolExecutor(4) as ex: R = [r for r in ex.map(lambda v: seguro(v), orden) if r and r["cu"] and r["alto"] >= 720][:nv]
    H = Image.new("RGB", (9 * 210, len(R) * 254)); d = ImageDraw.Draw(H)
    for a, r in enumerate(R):
        d.text((4, a * 254 + 2), f"{r['id']} {r['alto']}p {r['dur']}s {r['canal']} · {r['titulo'][:110]}", fill="yellow")
        for j, (t, im) in enumerate(r["cu"][:18]):
            x, y = (j % 9) * 210, a * 254 + 16 + (j // 9) * 119; H.paste(im, (x, y)); d.rectangle((x, y, x + 34, y + 11), fill=0); d.text((x + 2, y), f"{t:.0f}s", fill="white")
    H.save(f"previews/barrido_{k}.jpg", quality=85); print(k, len(R), flush=True)
def seguro(v):
    try: return cuadros(v)
    except Exception as e: return None
if __name__ == "__main__":
    for k in sys.argv[1:]: 
        try: hoja(k)
        except Exception as e: print(k, "ERROR", repr(e)[:200], flush=True)
