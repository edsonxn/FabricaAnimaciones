# -*- coding: utf-8 -*-
"""Revisa efectos SIN tiempos: cada ancla existe en el guion y cada pieza se dibuja casi al final con marcas repartidas → previews/_suelta*.jpg"""
import os, re, sys, unicodedata
V = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [V, os.path.join(V, "..", "..", "nucleo")]; os.chdir(V)
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
from PIL import Image, ImageDraw
import guion, efectos as E
def nt(s): return re.sub(r"[^a-z0-9ñ ]", "", "".join(c for c in unicodedata.normalize("NFD", s.lower().replace("ñ", "\1")) if not unicodedata.combining(c)).replace("\1", "ñ").replace("-", " ")).split()
T = " " + " ".join(" ".join(nt(re.sub(r"\[.*?\]", "", f))) for e in guion.ESCENAS for f in e["frases"]) + " "
def pos(a):
    a = a[0] if isinstance(a, tuple) else a
    if not isinstance(a, str): return 0
    k = 1; b = a.split("|")[0]
    if "#" in b: b, k = b.split("#"); k = int(k)
    q = " " + " ".join(nt(b)) + " "; i = -1
    for _ in range(k):
        i = T.find(q, i + 1)
        if i < 0: return None
    if "#" not in a and T.count(q) > 1: print("  repetida", T.count(q), a)
    return i
mal = 0
for f in E.FX + E.PISTAS:
    L = [f[k] for k in ("en", "de", "a") if k in f] + list(f.get("marcas", []))
    p = [pos(x) for x in L]
    if None in p: mal += 1; print("NO ESTÁ", f.get("nombre") or f.get("sfx"), [x for x, y in zip(L, p) if y is None])
    if "de" in f and None not in p and not p[0] <= p[1]: print("AL REVÉS", f["nombre"])
print("anclas malas", mal, "efectos", len(E.FX))
if len(sys.argv) > 1:
    a, b = map(int, sys.argv[1].split("-")); C = 5; H = Image.new("RGB", (C * 384, ((b - a + C - 1) // C) * 232), (70, 84, 78)); d = ImageDraw.Draw(H)
    for i, f in enumerate(E.FX[a:b]):
        dur = f.get("dur", 6.0); n = len(f.get("marcas", []))
        try:
            im = f["fn"](dur - .55, dur, [.4 + k * (dur - 2.2) / max(1, n) for k in range(n)])
            im = Image.fromarray(np.ascontiguousarray(im[..., [2, 1, 0, 3]]))
        except Exception as e: print("ERROR", a + i, f["nombre"], repr(e)[:160]); continue
        c = Image.new("RGB", (1920, 1080), (96, 112, 104)); c.paste(im, (int(f.get("x", .5) * 1920 - im.width / 2), int(f.get("y", .5) * 1080 - im.height / 2)), im)
        H.paste(c.resize((384, 216), Image.LANCZOS), (i % C * 384, i // C * 232 + 14)); d.text((i % C * 384 + 3, i // C * 232 + 1), f"{a+i} {f['nombre'][:50]}", fill="yellow")
    H.save(f"previews/_suelta{a}.jpg", quality=86)
