# -*- coding: utf-8 -*-
"""alturas de 16 bits (R = byte alto, G = byte bajo) de cada diorama: con 8 bits el sol raso dibuja «curvas de nivel» en la arena."""
import glob, json, os, sys
import numpy as np
from PIL import Image, ImageDraw
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, "../../../nucleo/atlas3d/bethesda"))
import terreno as T
for f in sorted(glob.glob(AQ + "/diorama/*_cfg.json")):
    c = json.load(open(f, encoding="utf-8")); assert c.get("agua_z") is None
    H, C, ox, oy = T.rejilla(c["land"]); cx, cy = c["centro"]; k, D, (uc, vc), m, px = c["k"], c["D"], c["uv"], c["caja_m"], c.get("px", 768)
    du, dv = m * k / 100., m * k / D; caja = [uc - du, vc - dv, uc + du, vc + dv]
    s = np.linspace(0, 1, px); S, Q = np.meshgrid(s, s)
    h = T.muestrea(np.nan_to_num(H, nan=float(np.nanmin(H))), cx + (S - .5) * 2 * m, cy - (Q - .5) * 2 * m, ox, oy)
    pol = [[uc + a * k / 100, vc - b * k / D] for a, b in T.poligono(c["radio"], c.get("semilla", 7), c.get("ruido", .18))]
    im = Image.new("L", (px, px), 0); ImageDraw.Draw(im).polygon([((u - caja[0]) / (caja[2] - caja[0]) * (px - 1), (v - caja[1]) / (caja[3] - caja[1]) * (px - 1)) for u, v in pol], fill=255)
    d = np.asarray(im) > 0; lo, hi = float(h[d].min()), float(h[d].max()); a = np.clip((h - lo) / (hi - lo), 0, 1)
    v8 = np.asarray(Image.open(f.replace("_cfg.json", "_alt.png"))).astype(int); dif = np.abs((a * 255).astype(int) - v8).max()
    e = np.round(a * 65535).astype(np.uint32); out = np.zeros((px, px, 3), np.uint8); out[..., 0] = e >> 8; out[..., 1] = e & 255
    Image.fromarray(out).save(f.replace("_cfg.json", "_alt16.png")); print(os.path.basename(f), "dif con el de 8 bits:", dif, "escalón", round(json.load(open(f.replace("_cfg", "")))["alto"] / 255, 4) if os.path.exists(f.replace("_cfg", "")) else "")
