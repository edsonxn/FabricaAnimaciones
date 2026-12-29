# -*- coding: utf-8 -*-
"""Tiras de miniaturas (storyboard de YouTube) con el segundo rotulado: ubicar planos sin bajar el video.  python _tiras.py ID[:t0-t1] ..."""
import io, json, os, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_sb")
F = ImageFont.truetype("arialbd.ttf", 15)
def uno(a):
    vid, _, r = a.partition(":")
    out = os.path.join(D, a.replace(":", "_") + ".jpg")
    try:
        j = os.path.join(D, vid + ".json")
        if not os.path.exists(j):
            p = subprocess.run(["yt-dlp", "-J", "--no-warnings", "https://youtu.be/" + vid], capture_output=True, timeout=120)
            if p.returncode: return a, p.stderr.decode(errors="ignore")[-160:]
            open(j, "wb").write(p.stdout)
        d = json.load(open(j, encoding="utf8"))
        sb = [f for f in d["formats"] if f["format_id"].startswith("sb")]
        sb = max(sb, key=lambda f: f["width"] if f["width"] <= 330 else 0)
        dur = d["duration"]; t0, t1 = (float(x) for x in r.split("-")) if r else (0, dur)
        c, n, w, h = sb["columns"], sb["rows"], sb["width"], sb["height"]
        t = 0; cel = []
        for fr in sb["fragments"]:
            L = fr["duration"]
            if t + L >= t0 and t <= t1:
                im = Image.open(io.BytesIO(urllib.request.urlopen(fr["url"], timeout=40).read())).convert("RGB")
                k = max(1, (im.width // w) * (im.height // h)); paso = L / k if L / k else 1
                for i in range(k):
                    s = t + i * paso
                    if t0 <= s <= t1: cel.append((s, im.crop((i % c * w, i // c * h, i % c * w + w, i // c * h + h))))
            t += L
        cap = 48
        if len(cel) > cap: cel = [cel[int(i * len(cel) / cap)] for i in range(cap)]
        W = 8; H = -(-len(cel) // W); s = Image.new("RGB", (W * 240, H * 135 + 24)); g = ImageDraw.Draw(s)
        g.text((4, 3), f"{vid}  {d['title'][:90]}  · {d.get('uploader','')} · {dur}s · {d.get('height')}p", font=F, fill="yellow")
        for i, (q, im) in enumerate(cel):
            x, y = i % W * 240, i // W * 135 + 24; s.paste(im.resize((240, 135)), (x, y))
            g.rectangle((x, y, x + 52, y + 18), fill="black"); g.text((x + 3, y + 1), f"{q:.0f}", font=F, fill="white")
        s.save(out, quality=82); return a, "ok"
    except Exception as e:
        return a, repr(e)[:160]
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(uno, sys.argv[1:]): print(*r, flush=True)
