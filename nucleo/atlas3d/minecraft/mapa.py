# -*- coding: utf-8 -*-
"""Kit Atlas · MINECRAFT (13-dic-2026): el MAPA del juego (objeto «mapa lleno») del mundo armado con bloques.Mundo.
Un píxel = un bloque, con los colores de mapa del juego (MapColor) y el sombreado por altura del vecino norte (más alto =
claro, igual = medio, más bajo = oscuro); agua con el damero de profundidad. Va sobre el papel map_background.png del juego:
textura de 4096 px (papel ×64, borde de 7 px → 448; 128 bloques × 25 px).
  pinta(M, salida, x0, z0, n=128, marcas=[(x, z, 'player', giro)])  →  (png, info con la escala para el motor)
"""
import os

from PIL import Image

from bloques import MC

# colores de MapColor (Java): base RGB; el juego los multiplica por 180/220/255/135 ÷ 255 según la pendiente
COL = {"GRASS": (127, 178, 56), "SAND": (247, 233, 163), "WOOL": (199, 199, 199), "FIRE": (255, 0, 0), "ICE": (160, 160, 255),
       "METAL": (167, 167, 167), "PLANT": (0, 124, 0), "SNOW": (255, 255, 255), "CLAY": (164, 168, 184), "DIRT": (151, 109, 77),
       "STONE": (112, 112, 112), "WATER": (64, 64, 255), "WOOD": (143, 119, 72), "QUARTZ": (255, 252, 245),
       "COLOR_YELLOW": (229, 229, 51), "GOLD": (250, 238, 77), "DEEPSLATE": (100, 100, 100)}
BLOQUE = {"grass_block": "GRASS", "dirt": "DIRT", "dirt_path": "DIRT", "farmland": "DIRT", "coarse_dirt": "DIRT",
          "stone": "STONE", "cobblestone": "STONE", "cobblestone_slab": "STONE", "andesite": "STONE", "gravel": "STONE",
          "oak_planks": "WOOD", "oak_log": "WOOD", "oak_stairs": "WOOD", "oak_slab": "WOOD", "oak_fence": "WOOD",
          "oak_door": "WOOD", "crafting_table": "WOOD", "birch_log": "SAND", "oak_leaves": "PLANT", "birch_leaves": "PLANT",
          "short_grass": "PLANT", "wheat": "PLANT", "poppy": "PLANT", "dandelion": "PLANT", "water": "WATER",
          "sand": "SAND", "hay_block": "COLOR_YELLOW", "bell": "GOLD", "bedrock": "STONE", "deepslate": "DEEPSLATE"}


def pinta(M, salida, x0, z0, n=128, marcas=(), ignora=("short_grass", "poppy", "dandelion"), fondo_tablones=True):
    cols = {}
    for (x, y, z), b in M.B.items():
        if not (x0 <= x < x0 + n and z0 <= z < z0 + n):
            continue
        if b["nombre"] in ignora or b["nombre"] not in BLOQUE:
            continue
        if (x, z) not in cols or y > cols[(x, z)][0]:
            cols[(x, z)] = (y, b["nombre"])
    agua_fondo = {}
    for (x, y, z), b in M.B.items():
        if b["nombre"] == "water":
            agua_fondo[(x, z)] = agua_fondo.get((x, z), 0) + 1
    im = Image.new("RGB", (n, n), (0, 0, 0))
    papel = Image.open(os.path.join(MC, "textures", "map", "map_background.png")).convert("RGB")
    fondo = papel.resize((n, n)).getpixel((n // 2, n // 2))
    for i in range(n):
        for j in range(n):
            x, z = x0 + i, z0 + j
            if (x, z) not in cols:
                im.putpixel((i, j), fondo)
                continue
            y, nom = cols[(x, z)]
            base = COL[BLOQUE[nom]]
            if nom == "water":
                d = agua_fondo.get((x, z), 1) * 2 + ((i + j) & 1)
                k = 180 if d < 5 else (220 if d < 10 else 255)
                k = {180: 255, 220: 220, 255: 180}[k] if True else k
            else:
                yn = cols.get((x, z - 1), (y, nom))[0]
                k = 255 if y > yn else (220 if y == yn else 180)
            im.putpixel((i, j), tuple(int(c * k / 255) for c in base))
    # sobre el papel del juego (map_background 64 px ×64 = 4096; borde de 7 px)
    P = papel_rgba = Image.open(os.path.join(MC, "textures", "map", "map_background.png")).convert("RGBA").resize((4096, 4096), Image.NEAREST)
    if fondo_tablones:                   # lo transparente del papel rasgado deja ver los tablones de roble (1 bloque = 1024 px)
        tab = Image.open(os.path.join(MC, "textures", "block", "oak_planks.png")).convert("RGBA").resize((1024, 1024), Image.NEAREST)
        F = Image.new("RGBA", (4096, 4096))
        for i in range(4):
            for j in range(4):
                F.paste(tab, (i * 1024, j * 1024))
        F.alpha_composite(papel_rgba)
        P = F
    m = im.resize((n * 25, n * 25), Image.NEAREST).convert("RGBA")
    P.alpha_composite(m, (448, 448))
    for (x, z, tipo, giro) in marcas:
        d = Image.open(os.path.join(MC, "textures", "map", "decorations", tipo + ".png")).convert("RGBA")
        d = d.resize((8 * 25, 8 * 25), Image.NEAREST).rotate(-giro, resample=Image.NEAREST)
        P.alpha_composite(d, (int(448 + (x - x0 + .5) * 25 - d.width / 2), int(448 + (z - z0 + .5) * 25 - d.height / 2)))
    P.convert("RGB").save(salida, quality=95)
    # escala para el motor: el mapa mide 100 de ancho; bloque = 100·25/4096 unidades; (x0, z0) en u = 448/4096
    return dict(bloque=100 * 25 / 4096, u0=448 / 4096, v0=448 / 4096, x0=x0, z0=z0, n=n)
