# -*- coding: utf-8 -*-
"""Kit Atlas · MINECRAFT (13-dic-2026): piezas para armar un mundo con bloques DEL JUEGO (bloques.Mundo).
Cada pieza pone sus bloques con su tiempo de «pop» (aparecen bloque a bloque): árboles de abajo arriba y luego la copa,
casas por hileras, etc. `t` = cuándo empieza la pieza; `sube` = el grupo del suelo en que está (sube del papel con él).
  terreno(M, alturas, sube_de, …)   columnas de suelo con estratos (hierba · tierra · piedra con menas · lecho de roca)
  roble / abedul (M, x, y, z, …)    árboles del juego (tronco + copa de hojas en capas, como los de las llanuras)
  casa(M, x, y, z, …)               casita de aldea de llanura: cimiento de roca, esquinas de tronco, tablones, ventanas,
                                    puerta, tejado de escaleras y antorchas en la pared
  pozo(M, …) · cultivo(M, …) · farol(M, …)
"""
import math
import random

NUNCA = 1e9


def terreno(M, alto, sube_de, x0, z0, ancho, fondo, dentro, base=0, semilla=3, menas=True, deco=None):
    """alto(x, z) → y de la superficie (int); dentro(x, z) → bool (la zona que brota); sube_de(x, z) → t del grupo."""
    R = random.Random(semilla)
    for x in range(x0, x0 + ancho):
        for z in range(z0, z0 + fondo):
            if not dentro(x, z):
                continue
            h = alto(x, z)
            ts = sube_de(x, z)
            for y in range(base, h + 1):
                if y == base:
                    n = "bedrock"
                elif y == h:
                    n = deco(x, z) if deco else "grass_block"
                elif y >= h - 3:
                    n = "dirt"
                else:
                    n = "stone"
                    r = R.random()
                    if menas:
                        if r < .035:
                            n = "coal_ore"
                        elif r < .05:
                            n = "iron_ore"
                        elif r < .058:
                            n = "copper_ore"
                        elif r < .061 and y <= base + 3:
                            n = "diamond_ore"
                        elif r < .07:
                            n = "gravel"
                        elif r < .09:
                            n = "andesite"
                        elif r < .11:
                            n = "granite"
                if y < base + 3 and n == "stone":
                    n = "deepslate" if R.random() < .7 else "stone"
                M.pon(x, y, z, n, sube=ts, snowy="false", axis="y")


def _copa(M, x, y, z, hoja, t, sube, R, radio=2, alto_c=4):
    """copa del roble/abedul de las llanuras: 2 capas anchas (radio 2, sin esquinas al azar) + 2 estrechas arriba."""
    puestos = []
    for dy in range(alto_c):
        r = radio if dy < 2 else 1
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                esquina = abs(dx) == r and abs(dz) == r
                if esquina and (dy >= 2 or R.random() < .5):
                    continue
                if dy == alto_c - 1 and esquina:
                    continue
                if dx == 0 and dz == 0 and dy < alto_c - 1:
                    continue                             # el tronco
                puestos.append((x + dx, y + dy, z + dz, math.hypot(dx, dz) + dy * .4))
    puestos.sort(key=lambda p: p[3])
    for i, (px, py, pz, d) in enumerate(puestos):
        if M.get(px, py, pz) is None:
            M.pon(px, py, pz, hoja, sube=sube, pop=t + d * .07 + R.random() * .08, persistent="true", distance=1,
                  waterlogged="false")


def roble(M, x, y, z, t, sube, alto=5, semilla=1, tronco="oak_log", hoja="oak_leaves"):
    """árbol desde el suelo y (el bloque de tierra es y-1). Tronco de abajo arriba, luego la copa."""
    R = random.Random(semilla)
    for k in range(alto):
        M.pon(x, y + k, z, tronco, sube=sube, pop=t + k * .06, axis="y")
    _copa(M, x, y + alto - 3, z, hoja, t + alto * .06, sube, R)


def abedul(M, x, y, z, t, sube, alto=6, semilla=1):
    roble(M, x, y, z, t, sube, alto, semilla, "birch_log", "birch_leaves")


def casa(M, x, y, z, t, sube, ancho=7, fondo=6, alto=4, puerta="south", semilla=4, cada=.035):
    """casita de la aldea de llanura (x, z = esquina NO; y = primer bloque sobre el suelo). Sube por hileras."""
    R = random.Random(semilla)
    tt = [t]

    def p(px, py, pz, n, **kw):
        M.pon(px, py, pz, n, sube=sube, pop=tt[0] + R.random() * .12, **kw)
    x1, z1 = x + ancho - 1, z + fondo - 1
    # cimiento
    for i in range(x, x1 + 1):
        for k in range(z, z1 + 1):
            p(i, y, k, "cobblestone")
    tt[0] += .25
    cx = (x + x1) // 2
    for h in range(1, alto):
        for i in range(x, x1 + 1):
            for k in range(z, z1 + 1):
                borde = i in (x, x1) or k in (z, z1)
                if not borde:
                    continue
                esquina = i in (x, x1) and k in (z, z1)
                if esquina:
                    p(i, y + h, k, "oak_log", axis="y")
                elif puerta == "south" and k == z1 and i == cx and h <= 2:
                    p(i, y + h, k, "oak_door", facing="south", half="lower" if h == 1 else "upper", hinge="left",
                      open="false", powered="false")
                elif h == 2 and ((k in (z, z1) and abs(i - cx) == 2) or (i in (x, x1) and (k - z) in (2, 3))):
                    ew = "true" if k in (z, z1) else "false"
                    ns = "false" if k in (z, z1) else "true"
                    p(i, y + h, k, "glass_pane", east=ew, west=ew, north=ns, south=ns, waterlogged="false")
                else:
                    p(i, y + h, k, "oak_planks")
        tt[0] += cada * ancho
    # tejado a dos aguas (cumbrera a lo largo de x): escaleras desde los lados largos hacia el centro
    yt = y + alto
    mitad = (fondo + 1) // 2
    for s in range(mitad + 1):
        zn, zs = z - 1 + s, z1 + 1 - s
        for i in range(x - 1, x1 + 2):
            if zn < zs:
                p(i, yt + s, zn, "oak_stairs", facing="south", half="bottom", shape="straight", waterlogged="false")
                p(i, yt + s, zs, "oak_stairs", facing="north", half="bottom", shape="straight", waterlogged="false")
            elif zn == zs:
                p(i, yt + s, zn, "oak_slab", type="bottom", waterlogged="false")
        # hastiales (las paredes de los extremos rellenan el triángulo)
        for i in (x, x1):
            for k in range(zn + 1, zs):
                if s > 0 and M.get(i, yt + s - 1, k) is None:
                    p(i, yt + s - 1, k, "oak_planks")
        tt[0] += .12
    # antorchas a los lados de la puerta
    if puerta == "south":
        for dx in (-1, 1):
            M.pon(cx + dx, y + 3, z1 + 1, "wall_torch", sube=sube, pop=tt[0] + .1, facing="south")
    # mesa de trabajo dentro
    M.pon(x + 1, y + 1, z + 1, "crafting_table", sube=sube, pop=tt[0])
    return tt[0]


def pozo(M, x, y, z, t, sube):
    """pozo de aldea 4×4 (esquina NO): borde de roca, agua dentro, postes de valla y techo de losas."""
    k = 0
    for i in range(4):
        for j in range(4):
            borde = i in (0, 3) or j in (0, 3)
            M.pon(x + i, y, z + j, "cobblestone" if borde else "water", sube=sube, pop=t + k * .03, level=0)
            k += 1
            if borde:
                M.pon(x + i, y - 1, z + j, "cobblestone", sube=sube, pop=t)
    for i, j in ((0, 0), (3, 0), (0, 3), (3, 3)):
        for h in (1, 2):
            M.pon(x + i, y + h, z + j, "oak_fence", sube=sube, pop=t + .5 + h * .06, waterlogged="false")
    for i in range(4):
        for j in range(4):
            M.pon(x + i, y + 3, z + j, "cobblestone_slab", sube=sube, pop=t + .7 + (i + j) * .03, type="bottom",
                  waterlogged="false")


def cultivo(M, x, y, z, ancho, fondo, t, sube, semilla=5):
    """huerto de trigo con canal de agua en medio (el suelo y se vuelve tierra de cultivo)."""
    R = random.Random(semilla)
    for i in range(ancho):
        for j in range(fondo):
            if j == fondo // 2:
                M.pon(x + i, y, z + j, "water", sube=sube, level=0)
                continue
            M.pon(x + i, y, z + j, "farmland", sube=sube, moisture=7)
            M.pon(x + i, y + 1, z + j, "wheat", sube=sube, pop=t + (i + j) * .025 + R.random() * .1, age=7)
    for i in range(-1, ancho + 1):
        for j in (-1, fondo):
            M.pon(x + i, y, z + j, "oak_log", sube=sube, axis="x")
    for j in range(fondo):
        for i in (-1, ancho):
            M.pon(x + i, y, z + j, "oak_log", sube=sube, axis="z")


def farol(M, x, y, z, t, sube):
    for h in range(3):
        M.pon(x, y + h, z, "oak_fence", sube=sube, pop=t + h * .05, waterlogged="false")
    M.pon(x, y + 3, z, "torch", sube=sube, pop=t + .2)
