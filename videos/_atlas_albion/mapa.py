# -*- coding: utf-8 -*-
"""Mapa de Albion DIBUJADO POR NOSOTROS con los datos públicos del juego (ao-data/ao-bin-dumps, cluster/world.xml): cada zona está en su
`worldmapposition`, con su bioma (SW pantano, FR bosque, ST estepa, HL altiplano, MN montaña) y sus salidas. NO es el arte del juego.
    python mapa.py  → mapas/albion_mapa.jpg (+ mapas/zonas.json si se le pasa world.xml)"""
import json, os, sys, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); Z = json.load(open(A + "/mapas/zonas.json", encoding="utf-8"))
X0, X1, Y0, Y1 = -400, 400, -440, 440; W = 4000; H = int(W * (Y1 - Y0) / (X1 - X0)); K = W / (X1 - X0)
def px(p): return (p[0] - X0) * K, (Y1 - p[1]) * K
r = np.random.default_rng(7)
def ruido(esc, oct=4, s=0):
    q = np.random.default_rng(s); out = np.zeros((H // 2, W // 2), np.float32); a = 1; t = 0
    for o in range(oct):
        n = q.random((max(2, int(H / esc * 2 ** o)) + 2, max(2, int(W / esc * 2 ** o)) + 2)).astype(np.float32)
        out += a * cv2.resize(n, (W // 2, H // 2), interpolation=cv2.INTER_CUBIC); t += a; a *= .5
    return cv2.resize(out / t, (W, H), interpolation=cv2.INTER_LINEAR) - .5
N1, N2, N3 = ruido(260, 4, 1), ruido(260, 4, 2), ruido(70, 3, 3)
ids = [k for k in Z if "TUTORIAL" not in Z[k]["t"]]; P = np.array([px(Z[k]["p"]) for k in ids], np.float32); bio = [Z[k]["f"].split("_")[2] for k in ids]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); wx, wy = xx + N1 * 150, yy + N2 * 150
q = 4; gx, gy = wx[::q, ::q], wy[::q, ::q]; d1 = np.full(gx.shape, 1e9, np.float32); d2 = d1.copy(); idx = np.zeros(gx.shape, np.int32)
for i, (a, b) in enumerate(P):
    d = (gx - a) ** 2 + (gy - b) ** 2; m = d < d1; d2 = np.where(m, d1, np.minimum(d2, d)); idx[m] = i; d1 = np.where(m, d, d1)
d1, d2 = np.sqrt(d1), np.sqrt(d2)
tierra = cv2.GaussianBlur((d1 < 27 * K).astype(np.float32), (0, 0), 7); tierra = cv2.resize(tierra, (W, H), interpolation=cv2.INTER_CUBIC) + N3 * .18 > .5
C = dict(SW=(122, 128, 84), FR=(98, 132, 74), ST=(206, 170, 98), HL=(150, 144, 92), MN=(196, 198, 194)); C = {k: np.array(v, np.float32) for k, v in C.items()}
col = np.stack([C[b] for b in bio])[idx]; col = cv2.GaussianBlur(col, (0, 0), 4); col = cv2.resize(col, (W, H), interpolation=cv2.INTER_CUBIC)
borde = cv2.resize(np.clip(1 - (d2 - d1) / 5, 0, 1), (W, H)); im = col * (1 + N3[..., None] * .35 + N1[..., None] * .25)
im *= (1 - .32 * borde)[..., None]
dentro = cv2.distanceTransform(tierra.astype(np.uint8), cv2.DIST_L2, 3); fuera = cv2.distanceTransform((~tierra).astype(np.uint8), cv2.DIST_L2, 3)
mar = np.array((84, 122, 128), np.float32) * (1 + N1[..., None] * .3 + N3[..., None] * .10); ondas = (np.sin(fuera / 9.) > .72) * np.exp(-fuera / 70)
mar = mar * (1 - .10 * np.clip(fuera / 260, 0, 1))[..., None] + ondas[..., None] * np.array((70, 72, 62))
im *= (1 - .30 * np.exp(-dentro / 16))[..., None]; out = np.where(tierra[..., None], im, mar); lin = (dentro > 0) & (dentro < 7); out[lin] = (52, 38, 26)
out = out * .84 + np.array((226, 200, 150), np.float32) * .16
I = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(I)
tinta = (52, 38, 26)
# caminos entre zonas vecinas (salidas reales)
pos = {k: px(Z[k]["p"]) for k in ids}; ya = set()
for k in ids:
    for e in Z[k]["ex"]:
        o = e.split("@")[-1]
        if o in pos and (o, k) not in ya and "PASSAGE" not in o:
            ya.add((k, o)); a, b = np.array(pos[k]), np.array(pos[o]); L = np.linalg.norm(b - a)
            if L > 62 * K: continue
            n = int(L / 15); nor = np.array((-(b - a)[1], (b - a)[0])) / max(L, 1) * 14 * (1 if hash(k) % 2 else -1)
            for j in range(1, n, 2):
                f0, f1 = j / n, (j + 1) / n; g = lambda f: tuple(a + (b - a) * f + nor * math.sin(f * math.pi))
                d.line([g(f0), g(f1)], fill=(74, 54, 34, 190), width=4)
# dibujos por bioma
ocup = [pos[k] for k in ids if "CITY" in Z[k]["t"]] + [(px((h, 212))[0], px((0, 212))[1]) for h in range(-190, 190, 24)] + [(px((h, 0))[0], px((0, -250))[1]) for h in range(-80, 140, 24)]
for i in r.permutation(9000):
    x, y = r.random() * W, r.random() * H; xi, yi = int(x), int(y)
    if dentro[yi, xi] < 34 or any(abs(x - a) < 130 and -60 < y - b < 120 for a, b in ocup): continue
    b = bio[idx[min(yi // q, idx.shape[0] - 1), min(xi // q, idx.shape[1] - 1)]]; s = 11 + r.random() * 8
    if b == "FR":
        d.line((x, y, x, y + s * .7), fill=tinta, width=3); d.ellipse((x - s * .7, y - s * 1.1, x + s * .7, y + s * .3), fill=(66, 98, 50), outline=tinta, width=2)
    elif b == "MN" and r.random() < .45:
        s *= 2; d.polygon([(x - s, y + s * .5), (x, y - s), (x + s, y + s * .5)], fill=(176, 178, 178), outline=tinta); d.polygon([(x, y - s), (x + s, y + s * .5), (x + s * .15, y + s * .5)], fill=(128, 128, 132)); d.polygon([(x - s * .33, y - s * .5), (x, y - s), (x + s * .33, y - s * .5), (x, y - s * .3)], fill=(244, 244, 240)); d.line([(x - s, y + s * .5), (x, y - s), (x + s, y + s * .5)], fill=tinta, width=3)
    elif b == "HL" and r.random() < .4: d.chord((x - s * 1.6, y - s, x + s * 1.6, y + s), 180, 360, fill=(166, 156, 100), outline=tinta, width=2)
    elif b == "SW" and r.random() < .5:
        for h in (-6, 0, 6): d.line((x + h, y, x + h * 1.6, y - s), fill=(70, 74, 44), width=3)
    elif b == "ST" and r.random() < .35:
        for h in (-5, 0, 5): d.line((x + h, y, x + h * 2, y - s * .6), fill=(140, 104, 50), width=3)
F = "C:/Windows/Fonts/"; f1 = lambda s: ImageFont.truetype(F + "palab.ttf", s)
def texto(x, y, t, s, fill=(44, 30, 20), tr=0, halo=(240, 222, 180)):
    f = f1(s); an = [d.textlength(c, f) + tr for c in t]; x -= (sum(an) - tr) / 2
    for c, a in zip(t, an): d.text((x, y), c, font=f, fill=fill, anchor="lm", stroke_width=max(3, s // 11), stroke_fill=halo); x += a
for k in ids:
    if "CITY" not in Z[k]["t"]: continue
    x, y = pos[k]; s = 30; n = Z[k]["n"]
    d.rectangle((x - s, y - s * .4, x + s, y + s * .7), fill=(206, 190, 160), outline=tinta, width=5)
    for h in (-s, 0, s): d.rectangle((x + h - 11, y - s * 1.1, x + h + 11, y + s * .7), fill=(222, 206, 176), outline=tinta, width=4); d.polygon([(x + h - 16, y - s * 1.1), (x + h, y - s * 2), (x + h + 16, y - s * 1.1)], fill=(178, 74, 40), outline=tinta)
    texto(x, y + 62, n, 50)
texto(*px((-6, 212)), "THE OUTLANDS", 176, tr=36); texto(*px((26, -250)), "ROYAL CONTINENT", 86, tr=12)
# papel: orilla quemada
g = np.asarray(I.convert("RGB")).astype(np.float32); e = np.minimum(np.minimum(xx, W - xx), np.minimum(yy, H - yy)) + N3 * 90
g *= np.clip(.42 + e / 210, 0, 1)[..., None]; Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).save(A + "/mapas/albion_mapa.jpg", quality=93)
print(W, H)

cs, _ = cv2.findContours(tierra.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); c = max(cs, key=cv2.contourArea)[:, 0]; c = c[::max(1, len(c) // 260)]
json.dump([[round(float(a) / W, 4), round(float(b) / H, 4)] for a, b in c], open(A + "/mapas/costa_outlands.json", "w"))
