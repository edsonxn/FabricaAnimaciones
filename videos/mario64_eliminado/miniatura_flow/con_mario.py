# -*- coding: utf-8 -*-
"""Miniatura final (9-dic-2026): fondo + textos de Flow (Nano Banana, sin personajes: su filtro tumba a los de Nintendo)
+ el arte oficial de Mario de SM64 (mario.wiki.gallery, reescalado con Real-ESRGAN) pegado encima por código.
Los textos siguen siendo los de Nano Banana; aquí solo se compone la figura.
  python videos/mario64_eliminado/miniatura_flow/con_mario.py [1|2]
"""
import os, sys
from PIL import Image, ImageFilter, ImageEnhance, ImageChops

D = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(D)
CFG = {  # fondo: (alto de Mario, x, y del borde inferior)
    "1": dict(alto=640, x=12, base=845),
    "2": dict(alto=640, x=12, base=845),
}


def mario_rgba():
    src = Image.open(os.path.join(D, "src", "mario_jump.png")).convert("RGBA")
    x4 = os.path.join(D, "src", "mario_x4.png")
    if os.path.exists(x4):
        rgb = Image.open(x4).convert("RGB")
        a = src.split()[3].resize(rgb.size, Image.LANCZOS)
        a = a.filter(ImageFilter.GaussianBlur(.6))
        rgb.putalpha(a)
        return rgb
    return src.resize((src.width * 4, src.height * 4), Image.LANCZOS)


def componer(n):
    c = CFG[n]
    fondo = Image.open(os.path.join(D, f"flow_{n}.jpg")).convert("RGB").resize((1280, 720), Image.LANCZOS)
    m = mario_rgba()
    bb = m.getbbox(); m = m.crop(bb)
    esc = c["alto"] / m.height
    m = m.resize((round(m.width * esc), c["alto"]), Image.LANCZOS)
    m = ImageEnhance.Contrast(m).enhance(1.06)
    x, y = c["x"], c["base"] - m.height
    lienzo = fondo.convert("RGBA")
    a = m.split()[3]
    # sombra hacia la llave + resplandor dorado/violeta de borde (que no parezca recortado)
    for rad, col, alfa, dx, dy in ((26, (0, 0, 0), 170, 14, 10), (14, (255, 214, 90), 150, 0, 0), (5, (255, 255, 255), 230, 0, 0)):
        capa = Image.new("RGBA", lienzo.size, col + (0,))
        mask = Image.new("L", lienzo.size, 0)
        mask.paste(a.filter(ImageFilter.MaxFilter(3 if rad < 10 else 9)), (x + dx, y + dy))
        mask = mask.filter(ImageFilter.GaussianBlur(rad))
        mask = mask.point(lambda v: min(255, v * alfa // 160))
        capa.putalpha(mask)
        lienzo = Image.alpha_composite(lienzo, capa)
    lienzo.alpha_composite(m, (x, y))
    out = lienzo.convert("RGB")
    ruta = os.path.join(D, f"con_mario_{n}.jpg")
    out.save(ruta, quality=93)
    return ruta


if __name__ == "__main__":
    for n in (sys.argv[1:] or ["1", "2"]):
        print(componer(n))
