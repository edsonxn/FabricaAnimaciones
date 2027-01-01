import sys; _a = sys.argv; sys.argv = ["x"]
from toma12 import *; from toma12 import S; sys.argv = _a
from letras import letra, orilla, tinta, pon as pon_, boton, U, fuente, W, H, BL, ORO, AM; from PIL import Image, ImageDraw, ImageFilter; import numpy as np, random
import importlib; _p = importlib.import_module("pinta11"); pone, placa = _p.pone, _p.placa
SAC = [(ABRE, 5, .16), (BR, 12, .22), (POC, 34, .34), (PLOP, 4, .1)]
EF = [("golpe", POC, .12, 960, 470, .9), ("barrido", C[22], .16, 900, 0)]; L = []; _c = {}; NEGRO = Image.new("RGBA", (W, H), (0, 0, 0, 255))
def hay(n, f):
    if n not in _c: _c[n] = f()
    return _c[n]
KV = 4.4
def ventana():
    "la entrega de la misión en Classic: marco, renglón de recompensa y el objeto"
    k = KV; o = Image.new("RGBA", (round(384 * k), round(512 * k))); [pon_(o, U(f"ui-questgreeting-{n}"), x, y, w, 256, k) for n, x, y, w in (("topleft", 0, 0, 256), ("topright", 256, 0, 128), ("botleft", 0, 256, 256), ("botright", 256, 256, 128))]
    d = ImageDraw.Draw(o); f = lambda t: fuente("friz", round(t * k)); CA = (48, 12, 2, 255); TI = (24, 10, 2, 255)
    d.text((28 * k, 84 * k), "Medallón del Filo Ardiente", font=f(18), fill=CA)
    d.text((28 * k, 122 * k), "Recompensas", font=f(18), fill=CA); [d.text((28 * k, y * k), x, font=f(12.5), fill=TI) for y, x in ((148, "Podrás elegir una de estas"), (164, "recompensas:"))]
    pon_(o, U("ui-questitemnameframe"), 26 + 39 - 10, 188 - 13, 128 * 1.5, 64, k); pon_(o, U("inv_pants_02"), 26, 188, 39, 39, k)
    for i, x in enumerate(("Pantalones", "rasgados")): d.text((78 * k, (190 + 15.5 * i) * k), x, font=f(14), fill=(255, 255, 255, 255), stroke_width=round(1.1 * k), stroke_fill=(0, 0, 0, 255))
    ic = U("inv_jewelry_talisman_04").resize((round(58 * k),) * 2, Image.LANCZOS); m = Image.new("L", ic.size, 0); ImageDraw.Draw(m).ellipse([0, 0, *ic.size], fill=255); ic.putalpha(m); b = Image.new("RGBA", o.size); b.alpha_composite(ic, (round(8 * k), round(6 * k))); b.alpha_composite(o); o = b; d = ImageDraw.Draw(o)
    boton(o, "Completar misión", 21, 418, 118, 22, 12, 0, k); return o
def grieta():
    R = random.Random(9); o = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(o); cx, cy = 980, 450; A = [i / 15 * 6.283 + R.uniform(-.13, .13) for i in range(15)]; rayos = []
    for a in A:
        p = [(cx, cy)]; r = 0; b = a
        while r < 1300: r += R.uniform(50, 150); b = a + R.uniform(-.09, .09); p.append((cx + r * math.cos(b), cy + r * math.sin(b)))
        rayos.append(p)
    for i in range(15):
        for j in (1, 2, 3, 5, 7):
            if R.random() < .82 and j < min(len(rayos[i]), len(rayos[(i + 1) % 15])): d.line([rayos[i][j], rayos[(i + 1) % 15][j]], fill=(235, 245, 255, 205), width=max(2, 6 - j // 2))
    for p in rayos:
        for i, (a, b) in enumerate(zip(p, p[1:])): d.line([a, b], fill=(245, 250, 255, 235), width=max(2, 9 - i))
    s = Image.new("RGBA", (W, H)); s.paste((0, 0, 0, 200), (4, 5), o.getchannel("A").crop((0, 0, W - 4, H - 5))); s = s.filter(ImageFilter.GaussianBlur(2)); s.alpha_composite(o); d = ImageDraw.Draw(s); d.polygon([(cx + (26 + 22 * (i % 2)) * math.cos(i / 9 * 3.1416), cy + (26 + 22 * (i % 2)) * math.sin(i / 9 * 3.1416)) for i in range(18)], fill=(250, 252, 255, 255)); return s
def rotulo():
    o = Image.new("RGBA", (W, H)); L_ = ((455, "NADIE LEE LA MISIÓN", 150, (255, 214, 120)), (620, "Una más y me duermo", 78, (255, 255, 255))); s = Image.new("RGBA", (W, H))
    for im, neg in ((s, 1), (o, 0)):
        d = ImageDraw.Draw(im)
        for y, x, t, c in L_: d.text((W / 2, y), x, font=fuente("morpheus", t) if _mo else fuente("friz", t), fill=(0, 0, 0, 255) if neg else c + (255,), anchor="mm", stroke_width=14 if neg else 3, stroke_fill=(0, 0, 0, 255))
    s = s.filter(ImageFilter.GaussianBlur(9)); s.alpha_composite(s.copy()); s.alpha_composite(o); return s
try: fuente("morpheus", 20); _mo = True
except Exception: _mo = False
def tono(f, t):
    "la luz de la ventana les pega en la cara; se apaga al leer el premio"
    a = 0
    if ABRE <= t < C[3]: a = min(1, (t - ABRE) / .18)
    elif C[3] <= t < C[4]: a = max(0, 1 - (t - C[3]) / 1.3)
    if a > .01:
        y, x = np.mgrid[0:f.shape[0], 0:f.shape[1]].astype(np.float32); g = np.exp(-(((x / f.shape[1] - .5) / .42) ** 2 + ((y / f.shape[0] - .5) / .5) ** 2))[..., None] * a; q = f.astype(np.float32); f = np.clip(q * (1 + .42 * g) + np.float32([46, 34, 8]) * g, 0, 255).astype(np.uint8)
    return f
def extra(im, t):
    de = lambda n: C[n] - 1e-3 <= t < C[n + 1] - 1e-3
    if de(0): im = pone(im, hay("hora", lambda: placa("7:00 a. m.", 120, 950)), W / 2, H / 2)
    if de(3):
        v = hay("v", ventana); u = t - C[3]; e = min(1, u / .1); z = min(1, max(0, (u - .45) / .4)); z = z * z * (3 - 2 * z); k0 = 1040 / v.height; k = (k0 * (.85 + .15 * e)) * (1 - z) + 1.42 * z
        # el foco viaja del centro de la ventana al renglón del objeto
        fx, fy = (192 * (1 - z) + 122 * z) * KV, (256 * (1 - z) + 181 * z) * KV; X, Y_ = 1340 * (1 - z) + 960 * z, 545 * (1 - z) + 540 * z; w, h = W / k, H / k; c = (fx - X / k, fy - Y_ / k); im = v.transform((W, H), Image.AFFINE, (1 / k, 0, c[0], 0, 1 / k, c[1]), Image.BICUBIC)
    if de(7) and t >= V[7] + .10:
        u = t - V[7] - .10; k = 1 + .5 * max(0, 1 - u / .1); im = pone(im, hay("dado", lambda: U("ui-grouploot-dice-up").resize((230, 230), Image.LANCZOS)), 1390, 400, k); im = pone(im, hay("nec", lambda: letra("Necesidad", 96, AM)), 1390, 575, k)
    if POC - 1e-3 <= t < C[20] - 1e-3: im = pone(im, hay("g", grieta), W / 2, H / 2)
    if de(20): return NEGRO
    if de(21):
        u = t - C[21]; r = hay("r", rotulo); im = pone(im, r, W / 2, H / 2, 1, max(0, min(1, (u - .15) / .35, (C[22] - .1 - t) / .3)))
        if u < .25: b = Image.new("RGBA", (W, H), (0, 0, 0, int(255 * (1 - u / .25)))); b.alpha_composite(im); im = b
    return im
