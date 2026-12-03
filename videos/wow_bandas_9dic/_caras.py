# -*- coding: utf-8 -*-
"""Caras de «Las 3 BANDAS de WoW Forever que abren el 9 de DIC» (2-dic-2026, copiado de wow_oro_30_50) (regla del 25-nov-2026: toda tarjeta de personaje enseña la CARA; RGC §R44).
caras/<slug>.png = recorte de pegatinas/<slug>.png (modelo 3D de Wowhead o foto del juego de la wiki) a cara + hombros, DESDE ARRIBA.
- Humanoides de pie (centauros, ogros, gnomos, goblins, PNJ, múrlocs): franja superior, alto = máx(0,75 x ancho, 36 % del alto).
- Bestias de lado o de frente: caja a mano (fracciones x0, y0, x1, y1 de la pegatina) medida en una rejilla del 10 % (25-nov).
python _caras.py [slug…] → caras/*.png + previews/caras_check.jpg (pegatina | cara, para mirarla)."""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
PEG, CAR = os.path.join(D, "pegatinas"), os.path.join(D, "caras")
os.makedirs(CAR, exist_ok=True)
CAJA = {   # fracciones (x0, y0, x1, y1) de la pegatina, medidas a ojo en una rejilla del 10 % (2-dic)
    "onyxia": (0.0, 0.15, 0.5, 0.75), "nefarian": (0.0, 0.08, 0.45, 0.55), "brasaliza": (0.5, 0.38, 1.0, 0.8),
    "aruspice": (0.42, 0.2, 0.85, 0.78), "somnus": (0.28, 0.22, 0.78, 0.7), "chronalis": (0.22, 0.3, 0.72, 0.88),
    "axtroz": (0.0, 0.08, 0.48, 0.56), "nozdormu": (0.28, 0.0, 0.78, 0.48), "alamuerte": (0.0, 0.0, 1.0, 0.45),
    "alamuerte_arte": (0.18, 0.0, 0.82, 1.0), "illidan": (0.3, 0.03, 0.7, 0.45),
    # "drakkisath": 3-dic (revisión): caras/drakkisath.png = retrato de frente del visor 3D de Wowhead (displayId 10115),
    #   pegatinas/_nuevas_3dic/drakkisath_cara.png 900x609; ya no se recorta de la pegatina (la cabeza agachada no se leía)   # 3-dic: la de antes enseñaba el paño de la espalda (K9)
}


def cara(slug):
    im = Image.open(os.path.join(PEG, slug + ".png")).convert("RGBA")
    W, H = im.size
    if slug in CAJA:
        x0, y0, x1, y1 = CAJA[slug]
        c = im.crop((round(x0 * W), round(y0 * H), round(x1 * W), round(y1 * H)))
    else:
        c = im.crop((0, 0, W, min(H, round(max(0.75 * W, 0.36 * H)))))
    b = c.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
    if b:
        c = c.crop(b)
    c.save(os.path.join(CAR, slug + ".png"))
    return c


def main(solo=None):
    cred = json.load(open(os.path.join(PEG, "_creditos.json"), encoding="utf-8"))
    slugs = [k for k, v in cred.items() if v.get("tipo") == "personaje" and (not solo or k in solo)]
    pares = [(s, Image.open(os.path.join(PEG, s + ".png")).convert("RGBA"), cara(s)) for s in slugs]
    cols, cw, ch = 4, 420, 230
    h = Image.new("RGB", (cols * cw, ((len(pares) + cols - 1) // cols) * ch), (40, 40, 40))
    d = ImageDraw.Draw(h)
    fnt = ImageFont.truetype("arialbd.ttf", 16)
    for n, (s, p, c) in enumerate(pares):
        x, y = (n % cols) * cw + 5, (n // cols) * ch + 5
        for k, im in enumerate((p, c)):
            im = im.copy()
            im.thumbnail((195, 195))
            bg = Image.new("RGBA", im.size, (90, 90, 90, 255))
            bg.alpha_composite(im)
            h.paste(bg.convert("RGB"), (x + k * 205, y))
        d.text((x, y + 200), s, fill=(255, 220, 80), font=fnt)
    h.save(os.path.join(D, "previews", "caras_check.jpg"), quality=85)
    print(len(pares), "caras")


if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
