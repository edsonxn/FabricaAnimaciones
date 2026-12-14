# -*- coding: utf-8 -*-
"""La LETRA de Minecraft (13-dic-2026, estilo_atlas3d §11): la fuente bitmap del juego tal cual (font/include/default.json →
textures/font/ascii.png, accented.png, nonlatin_european.png), con su ancho por glifo, su espacio de 4 y su sombra (1 px de
la interfaz, color × 0,25). Todo en píxeles de la interfaz (GUI) × `esc` = píxeles de pantalla, sin suavizado.
  texto("¡Progreso realizado!", esc=4, color=(255, 255, 85)) → imagen RGBA
"""
import json
import os

from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
MC = os.path.join(RAIZ, "videos", "_kit_atlas3d", "modelos_mc")
AMARILLO, BLANCO, GRIS, VERDE, ROJO, AQUA = (255, 255, 85), (255, 255, 255), (170, 170, 170), (85, 255, 85), (255, 85, 85), (85, 255, 255)
_G = None


def _carga():
    """glifo → (imagen recortada del ancho real, alto del proveedor, ascent) en píxeles GUI."""
    global _G
    if _G is not None:
        return _G
    _G = {}
    prov = json.load(open(os.path.join(MC, "font", "include", "default.json"), encoding="utf-8"))["providers"]
    for p in reversed(prov):                      # el primero de la lista gana: se carga al final
        if p.get("type") != "bitmap":
            continue
        ruta = os.path.join(MC, "textures", *p["file"].split(":")[1].split("/"))
        im = Image.open(ruta).convert("RGBA")
        filas = p["chars"]
        cw, ch = im.width // len(filas[0]), im.height // len(filas)
        alto = p.get("height", 8)
        k = alto / ch
        for j, fila in enumerate(filas):
            for i, c in enumerate(fila):
                if c in ("\u0000", " "):
                    continue
                g = im.crop((i * cw, j * ch, (i + 1) * cw, (j + 1) * ch))
                caja = g.getchannel("A").getbbox()
                ancho = caja[2] if caja else 0
                g = g.crop((0, 0, max(ancho, 1), ch))
                if k != 1:
                    g = g.resize((max(1, round(g.width * k)), alto), Image.NEAREST)
                _G[c] = (g, alto, p.get("ascent", 7), round(ancho * k))
    return _G


def ancho(s):
    G = _carga()
    return sum(4 if c == " " else (G[c][3] + 1 if c in G else 6) for c in s)


def texto(s, esc=4, color=BLANCO, sombra=True, alfa=255):
    """renglón con la letra del juego; 3 px GUI de margen arriba para los acentos de mayúscula."""
    G = _carga()
    w, top = ancho(s) + 1, 3
    lienzo = Image.new("RGBA", (w, 8 + top + 2), (0, 0, 0, 0))
    x = 0
    for c in s:
        if c == " ":
            x += 4
            continue
        if c not in G:
            x += 6
            continue
        g, alto, asc, a = G[c]
        y = top + 7 - asc
        msk = g.getchannel("A")
        if sombra:
            lienzo.paste(Image.new("RGBA", g.size, tuple(int(v * .25) for v in color) + (alfa,)), (x + 1, y + 1), msk)
        lienzo.paste(Image.new("RGBA", g.size, tuple(color) + (alfa,)), (x, y), msk)
        x += a + 1
    return lienzo.resize((lienzo.width * esc, lienzo.height * esc), Image.NEAREST)


def sprite(ruta, esc=4):
    """sprite de la interfaz (textures/gui/sprites/…png) a escala entera."""
    im = Image.open(os.path.join(MC, "textures", *ruta.split("/"))).convert("RGBA")
    return im.resize((im.width * esc, im.height * esc), Image.NEAREST)


if __name__ == "__main__":
    t = texto("¡Progreso realizado! Así nació el creeper · Pólvora ñ ¿?", 4, AMARILLO)
    t.save(os.path.join(RAIZ, "videos", "_atlas_minecraft", "previews", "_letra.png"))
    print(t.size)
