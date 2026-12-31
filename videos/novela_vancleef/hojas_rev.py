# -*- coding: utf-8 -*-
"""python hojas_rev.py lista encargo obra carta:1,3,10 → imprime los argumentos de detalle.py (un cuadro al 25 % y otro al 80 % de cada plano) · python hojas_rev.py arma encargo … → previews/rev_<escena>_N.jpg de 12 cuadros"""
import glob, json, os, re, sys
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); o = []
for x in sys.argv[2:]:
    n, _, I = x.partition(":"); j = json.load(open(f"{A}/toma/{n}.json", encoding="utf8")); a = j["de"]; P = [c for c in j["capas"] if c["tipo"] == "planos"][0]["lista"]; I = [int(i) for i in I.split(",")] if I else range(len(P))
    if sys.argv[1] == "lista":
        T = []
        for i in I: s, e = max(P[i]["de"], a) - a, (P[i + 1]["de"] if i + 1 < len(P) else j["a"]) - a; T += [s + (e - s) * .25, s + (e - s) * .8]
        o.append(n + ":" + ",".join("%.2f" % t for t in T))
    else:
        f_ = lambda f: float(re.search(r"_(\d+\.\d+)\.jpg$", f)[1]); F = sorted(glob.glob(f"{A}/previews/d_{n}/*.jpg"), key=f_); [os.remove(f) for f in glob.glob(f"{A}/previews/rev_{n}_*.jpg")]
        for k in range(0, len(F), 12):
            S = Image.new("RGB", (1920, 1440)); d = ImageDraw.Draw(S)
            for i, f in enumerate(F[k:k + 12]): t = f_(f) - a; q = max(z for z, p in enumerate(P) if p["de"] <= t + a + .01); x_, y = i % 3 * 640, i // 3 * 360; S.paste(Image.open(f).convert("RGB").resize((640, 360), Image.LANCZOS), (x_, y)); d.text((x_ + 6, y + 4), f"+{t:.1f}  plano {q}", (255, 226, 150), font_size=20)
            S.save(f"{A}/previews/rev_{n}_{k // 12 + 1}.jpg", quality=88); o.append(f"rev_{n}_{k // 12 + 1}")
print(" ".join(o))
