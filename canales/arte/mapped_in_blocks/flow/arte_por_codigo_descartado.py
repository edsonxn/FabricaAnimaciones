# -*- coding: utf-8 -*-
"""Arte del canal «Mapped in Blocks» (14-dic-2026): canal en INGLÉS de historia y secretos de Minecraft con el Kit Atlas voxel.
Idea: el MAPA que se levanta en BLOQUES. Todo propio (sin logo ni letra de Mojang):
  - fondo del banner = cuadro de NUESTRA demo `videos/_atlas_minecraft` (el mapa brotando en bloques, render propio);
  - letras = bloques dibujados por código (cara de pasto arriba, tierra al lado) con una rejilla 5x7 propia;
  - logo = bloque isométrico cuya cara de arriba es un MAPA (lago, caminos, árboles) con un alfiler rojo.
  BANNER_2560x1440.jpg (zona visible en todos los dispositivos = 1546x423 al centro), LOGO_800.jpg,
  _banner_zona_segura.jpg y _logo_chico.jpg para revisar.
python canales/arte/mapped_in_blocks/arte.py
"""
import os
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
F = "C:/Windows/Fonts/"
random.seed(7)

# rejilla 5x7 propia (solo las letras que hacen falta)
GLIFOS = {
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "I": ["111", "010", "010", "010", "010", "010", "111"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    " ": ["00", "00", "00", "00", "00", "00", "00"],
}
PASTO = [(96, 160, 56), (110, 176, 64), (84, 144, 48), (122, 186, 74)]
TIERRA = [(134, 96, 67), (121, 85, 58), (150, 108, 74), (106, 74, 50)]
PIEDRA = [(222, 222, 216), (236, 236, 230), (206, 206, 200)]


def textura(w, h, paleta, px):
    """Textura de píxeles grandes (px) con la paleta dada."""
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    for y in range(0, h, px):
        for x in range(0, w, px):
            d.rectangle([x, y, x + px - 1, y + px - 1], fill=random.choice(paleta))
    return im


def bloque_letra(c, caras):
    """Un píxel de letra = bloque: cara frontal clara (piedra) con borde de pasto arriba y canto de tierra abajo-derecha."""
    prof = max(3, c // 5)
    im = Image.new("RGBA", (c + prof, c + prof), (0, 0, 0, 0))
    # canto (profundidad) en tierra oscura
    canto = textura(c + prof, c + prof, [(t[0] * 6 // 10, t[1] * 6 // 10, t[2] * 6 // 10) for t in TIERRA], max(2, c // 8))
    m = Image.new("L", (c + prof, c + prof), 0)
    ImageDraw.Draw(m).polygon([(prof, prof), (c + prof, prof), (c + prof, c + prof), (prof, c + prof)], fill=255)
    im.paste(canto, (0, 0), m)
    frente = textura(c, c, PIEDRA, max(2, c // 8))
    ImageDraw.Draw(frente).rectangle([0, 0, c - 1, max(2, c // 4)], fill=None)
    pasto = textura(c, max(3, c // 3), PASTO, max(2, c // 8))
    frente.paste(pasto, (0, 0))
    ImageDraw.Draw(frente).rectangle([0, 0, c - 1, c - 1], outline=(40, 40, 40), width=max(1, c // 16))
    im.paste(frente, (0, 0))
    return im


def palabra(txt, c, sep=1):
    """Letras MACIZAS de bloques: máscara de la rejilla, cara de piedra con textura de píxel, tapa de pasto en cada celda
    sin vecino arriba y extrusión de tierra oscura hacia abajo-derecha (se lee como letra sólida, no como LED)."""
    cols = sum(len(GLIFOS[ch][0]) + sep for ch in txt) - sep
    prof = max(4, c // 3)
    W, H = cols * c + prof + 4, 7 * c + prof + 4
    celdas = set()
    x0 = 0
    for ch in txt:
        g = GLIFOS[ch]
        for fy, fila in enumerate(g):
            for fx, b in enumerate(fila):
                if b == "1":
                    celdas.add((x0 // c + fx, fy))
        x0 += (len(g[0]) + sep) * c
    px = max(2, c // 6)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # extrusión
    lado = textura(W, H, [(t[0] * 55 // 100, t[1] * 55 // 100, t[2] * 55 // 100) for t in TIERRA], px)
    m = Image.new("L", (W, H), 0)
    dm = ImageDraw.Draw(m)
    for k in range(1, prof + 1):
        for (cx, cy) in celdas:
            dm.rectangle([cx * c + k, cy * c + k, cx * c + c - 1 + k, cy * c + c - 1 + k], fill=255)
    im.paste(lado, (0, 0), m)
    # cara
    frente = textura(W, H, PIEDRA, px)
    pasto = textura(W, H, PASTO, px)
    mf = Image.new("L", (W, H), 0)
    mp = Image.new("L", (W, H), 0)
    df, dp = ImageDraw.Draw(mf), ImageDraw.Draw(mp)
    for (cx, cy) in celdas:
        df.rectangle([cx * c, cy * c, cx * c + c - 1, cy * c + c - 1], fill=255)
        if (cx, cy - 1) not in celdas:
            dp.rectangle([cx * c, cy * c, cx * c + c - 1, cy * c + max(px * 2, c // 3) - 1], fill=255)
    im.paste(frente, (0, 0), mf)
    im.paste(pasto, (0, 0), mp)
    # contorno fino de toda la letra
    borde = mf.filter(ImageFilter.MaxFilter(3))
    ol = Image.new("RGBA", (W, H), (30, 30, 30, 255))
    bm = Image.fromarray(np.clip(np.asarray(borde, np.int16) - np.asarray(mf, np.int16), 0, 255).astype(np.uint8))
    im.paste(ol, (0, 0), bm)
    return im


def sombra(im, r=14, op=200, d=(8, 10)):
    a = im.split()[3].filter(ImageFilter.GaussianBlur(r))
    s = Image.new("RGBA", im.size, (0, 0, 0, 0))
    s.putalpha(a.point(lambda v: v * op // 255))
    out = Image.new("RGBA", (im.width + d[0] + 2 * r, im.height + d[1] + 2 * r), (0, 0, 0, 0))
    out.alpha_composite(s, (r + d[0], r + d[1]))
    out.alpha_composite(im, (r, r))
    return out


def banner():
    W, H = 2560, 1440
    fondo = Image.open(os.path.join(AQUI, "_fondo_demo.png")).convert("RGB").resize((W, H), Image.LANCZOS)
    fondo = fondo.filter(ImageFilter.GaussianBlur(3))
    a = np.asarray(fondo).astype(np.float32)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    a *= np.clip(1.15 - 0.45 * r, 0.5, 1.1)[..., None]
    # franja central más oscura para que el texto se lea
    banda = np.exp(-((y - H / 2) / 260) ** 2)[..., None]
    a *= (1 - 0.32 * banda)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    # título en dos palabras de bloques: MAPPED IN BLOCKS en una línea si cabe en 1500 px
    t = palabra("MAPPED IN BLOCKS", 17)
    if t.width > 1480:
        t = t.resize((1480, int(t.height * 1480 / t.width)), Image.NEAREST)
    t = sombra(t)
    im.alpha_composite(t, ((W - t.width) // 2, H // 2 - t.height // 2 - 60))
    # lema
    f = ImageFont.truetype(F + "bahnschrift.ttf", 54)
    try:
        f.set_variation_by_name("Bold")
    except Exception:
        pass
    lema = "THE HIDDEN HISTORY BEHIND EVERY BLOCK"
    d = ImageDraw.Draw(im)
    bw = d.textlength(lema, font=f)
    px, py = (W - bw) / 2, H / 2 + 120
    d.rectangle([px - 34, py - 14, px + bw + 34, py + 70], fill=(18, 22, 16, 225), outline=(110, 176, 64, 255), width=4)
    d.text((px, py), lema, font=f, fill=(242, 242, 232))
    out = im.convert("RGB")
    out.save(os.path.join(AQUI, "BANNER_2560x1440.jpg"), quality=93)
    # revisión: zona segura marcada
    rv = out.copy()
    ImageDraw.Draw(rv).rectangle([(W - 1546) // 2, (H - 423) // 2, (W + 1546) // 2, (H + 423) // 2], outline=(255, 0, 0), width=6)
    rv.resize((1280, 720)).save(os.path.join(AQUI, "_banner_zona_segura.jpg"), quality=85)


def iso_cubo(L, top, izq, der):
    """Cubo isométrico de lado L con texturas cuadradas (top, izq, der) proyectadas."""
    import cv2
    W = int(L * 1.75)
    H = int(L * 2.0)
    lienzo = np.zeros((H, W, 4), np.uint8)
    cx = W / 2
    a = L * 0.866
    T = np.float32([[cx, 0], [cx + a, L / 2], [cx, L], [cx - a, L / 2]])          # arriba, derecha, abajo, izquierda (cara superior)
    caras = [
        (top, np.float32([[cx - a, L / 2], [cx, 0], [cx + a, L / 2], [cx, L]]), 1.0),
        (izq, np.float32([[cx - a, L / 2], [cx, L], [cx, 2 * L], [cx - a, 1.5 * L]]), 0.78),
        (der, np.float32([[cx, L], [cx + a, L / 2], [cx + a, 1.5 * L], [cx, 2 * L]]), 0.58),
    ]
    for tex, dst, luz in caras:
        t = np.asarray(tex.convert("RGB")).astype(np.float32) * luz
        t = np.clip(t, 0, 255).astype(np.uint8)
        h, w = t.shape[:2]
        src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
        M = cv2.getPerspectiveTransform(src, dst)
        warp = cv2.warpPerspective(t, M, (W, H), flags=cv2.INTER_NEAREST)
        mk = cv2.warpPerspective(np.full((h, w), 255, np.uint8), M, (W, H), flags=cv2.INTER_NEAREST)
        lienzo[mk > 0, :3] = warp[mk > 0]
        lienzo[mk > 0, 3] = 255
    return Image.fromarray(lienzo, "RGBA"), T


def cara_mapa(n=16, px=24):
    """Cara superior = mini mapa: pasto, lago, caminos cruzados, árboles y casitas."""
    g = [[random.choice(PASTO) for _ in range(n)] for _ in range(n)]
    for (x, y) in [(3, 10), (4, 10), (3, 11), (4, 11), (5, 11), (2, 11), (3, 12), (4, 12)]:
        g[y][x] = random.choice([(52, 92, 214), (60, 100, 224), (46, 84, 200)])
    for i in range(n):
        g[7][i] = (196, 160, 100) if i % 2 else (184, 148, 90)
        g[i][9] = (196, 160, 100) if i % 2 else (184, 148, 90)
    for (x, y) in [(1, 2), (2, 4), (12, 2), (14, 4), (13, 12), (11, 14), (6, 2), (15, 9), (0, 6), (6, 14)]:
        g[y][x] = random.choice([(34, 96, 34), (28, 84, 28), (40, 108, 40)])
    for (x, y) in [(11, 5), (12, 5), (7, 9), (7, 10), (11, 9), (12, 10)]:
        g[y][x] = (150, 108, 64)
    im = Image.new("RGB", (n * px, n * px))
    d = ImageDraw.Draw(im)
    for y in range(n):
        for x in range(n):
            d.rectangle([x * px, y * px, x * px + px - 1, y * px + px - 1], fill=g[y][x])
    return im


def cara_tierra(n=16, px=24):
    im = textura(n * px, n * px, TIERRA, px)
    franja = textura(n * px, 3 * px, PASTO, px)
    im.paste(franja, (0, 0))
    d = ImageDraw.Draw(im)
    for x in range(0, n * px, px):   # flecos de pasto
        if random.random() < 0.5:
            d.rectangle([x, 3 * px, x + px - 1, 4 * px - 1], fill=random.choice(PASTO))
    return im


def alfiler(h):
    """Alfiler de mapa rojo en píxeles grandes (cabeza redonda + punta)."""
    p = h // 12
    filas = ["0011100", "0111110", "1112111", "1111111", "0111110", "0011100", "0011100", "0001000", "0001000", "0001000", "0001000", "0001000"]
    im = Image.new("RGBA", (7 * p, len(filas) * p), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y, f in enumerate(filas):
        for x, b in enumerate(f):
            if b != "0":
                col = (255, 236, 236) if b == "2" else ((214, 40, 40) if y < 6 else (70, 70, 74))
                d.rectangle([x * p, y * p, x * p + p - 1, y * p + p - 1], fill=col, outline=(40, 10, 10) if y < 6 else None)
    return im


def logo():
    S = 800
    y, x = np.mgrid[0:S, 0:S].astype(np.float32)
    r = np.sqrt((x - S / 2) ** 2 + (y - S / 2) ** 2) / (S / 2)
    base = np.array([24, 30, 22], np.float32)[None, None] * np.clip(1.25 - 0.6 * r, 0.5, 1.25)[..., None]
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    cubo, T = iso_cubo(300, cara_mapa(), cara_tierra(), cara_tierra())
    ox, oy = (S - cubo.width) // 2, (S - cubo.height) // 2 + 40
    im.alpha_composite(sombra(cubo, r=18, op=170, d=(0, 18)), (ox - 18, oy - 18))
    pin = alfiler(230)
    # el alfiler se clava en el centro de la cara de arriba (casitas)
    cx, cy = ox + cubo.width / 2, oy + 300 / 2
    im.alpha_composite(sombra(pin, r=8, op=160, d=(10, 6)), (int(cx - pin.width / 2) - 8, int(cy - pin.height) - 8))
    out = im.convert("RGB")
    out.save(os.path.join(AQUI, "LOGO_800.jpg"), quality=94)
    m = Image.new("L", (S, S), 0)
    ImageDraw.Draw(m).ellipse([0, 0, S, S], fill=255)
    chico = Image.new("RGB", (S, S), (255, 255, 255))
    chico.paste(out, (0, 0), m)
    chico.resize((98, 98), Image.LANCZOS).save(os.path.join(AQUI, "_logo_chico.jpg"), quality=90)
    chico.resize((360, 360), Image.LANCZOS).save(os.path.join(AQUI, "_logo_circulo.jpg"), quality=90)


if __name__ == "__main__":
    banner()
    logo()
    print("listo")
