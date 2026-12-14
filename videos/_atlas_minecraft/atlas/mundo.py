# -*- coding: utf-8 -*-
"""DEMO _atlas_minecraft (13-dic-2026): el mundo de bloques DEL JUEGO de la toma B (estilo_atlas3d §11).
  python videos/_atlas_minecraft/atlas/mundo.py   → atlas/voxel/zona.{json,bin,_atlas.png} + mapa_antes/despues.jpg
Mapa de 128×128 bloques (un mapa lleno del juego, escala 1:1). Brota SOLO la zona (círculo irregular de ~34 bloques):
llanura con la aldea (3 casas, pozo, huerto, faroles, caminos), bosque de roble y abedul, estanque. La zona sube del papel
en grupos de 4×4 columnas desde el sitio del cerdo hacia fuera; luego brotan bloque a bloque la hierba, las flores, los
árboles (tronco de abajo arriba y la copa) y las casas por hileras. La explosión del creeper borra un cráter (y la pared de
la casa) en `boom`; las caras que quedan al aire aparecen solas (bloques.py, ventanas de ocultación).
"""
import json
import math
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, os.path.join(RAIZ, "nucleo", "atlas3d", "minecraft"))
sys.path.insert(0, AQUI)
import bloques as BQ  # noqa: E402
import construir as C  # noqa: E402
import mapa as MP  # noqa: E402
from tiempos import T, loc  # noqa: E402

N = 128
ZC = (61.0, 63.0)                         # centro de la zona
ZR = 33.0
CERDO = (60, 72)                          # donde está el cerdo (y nace el creeper), mirando al norte, a la casa 1
PARED = (60, 66)                          # frente a la pared sur de la casa 1: ahí explota
SUELO = 9                                 # altura de la llanura (0 = lecho de roca)
DR, DP = .9, .32
G = 4
R = random.Random(13)


def ruido(x, z, esc, semilla):
    def h(i, j):
        return random.Random(i * 73856093 ^ j * 19349663 ^ semilla).random()
    fx, fz = x / esc, z / esc
    i, j = math.floor(fx), math.floor(fz)
    u, v = fx - i, fz - j
    u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - v) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * v


def radio_zona(x, z):
    a = math.atan2(z - ZC[1], x - ZC[0])
    return ZR + 3.2 * math.sin(3 * a + .7) + 2.0 * math.sin(7 * a + 2.1) + 1.2 * math.sin(11 * a)


def en_zona(x, z):
    return math.hypot(x + .5 - ZC[0], z + .5 - ZC[1]) < radio_zona(x, z)


ALDEA = (63, 58)


def alto(x, z):
    n = ruido(x, z, 18, 1) * 4 + ruido(x, z, 7, 2) * 1.5
    h = SUELO - 1 + n
    d = math.hypot(x - ALDEA[0], z - ALDEA[1])          # la aldea y el prado del cerdo: llano
    dc = math.hypot(x - CERDO[0], z - CERDO[1] + 3)
    k = min(1, max(0, (min(d - 14, dc - 7)) / 8))
    h = SUELO * (1 - k) + h * k
    if math.hypot(x - 84, z - 40) < 16:                  # loma al noreste (bosque)
        h += 3 * (1 - math.hypot(x - 84, z - 40) / 16)
    dl = math.hypot(x - 43, z - 76)                      # estanque al suroeste
    if dl < 6:
        h = min(h, SUELO - 2)
    return int(round(h))


AGUA = SUELO - 1


def grupo(x, z):
    gx, gz = x // G, z // G
    cx, cz = gx * G + G / 2, gz * G + G / 2
    d = math.hypot(cx - CERDO[0], cz - CERDO[1])
    j = random.Random(gx * 7919 + gz * 104729).random()
    return round(loc(T["zona0"]) + d / 26.0 + j * .12, 3)


def caminos():
    """caminos de tierra de la aldea (dirt_path), en bloques."""
    P = set()
    for x in range(48, 80):
        P.add((x, 57)); P.add((x, 58))
    for z in range(44, 76):
        P.add((65, z))
    for z in range(66, 71):
        P.add((61, z))
    return P


def construye(M, solo_zona):
    """arma el mundo en M (la zona para la malla, o los 128×128 enteros para el mapa)."""
    sube = (lambda x, z: grupo(x, z)) if solo_zona else (lambda x, z: 0.0)
    dentro = en_zona if solo_zona else (lambda x, z: True)
    CAM = caminos()

    def deco(x, z):
        return "dirt_path" if (x, z) in CAM else "grass_block"
    C.terreno(M, alto, sube, 0, 0, N, N, dentro, base=0, deco=deco)
    # agua del estanque
    for x in range(34, 54):
        for z in range(66, 86):
            if not dentro(x, z):
                continue
            h = alto(x, z)
            for y in range(h + 1, AGUA + 1):
                M.pon(x, y, z, "water", sube=sube(x, z), level=0)
            if h < AGUA:
                M.pon(x, h, z, "sand", sube=sube(x, z))
    listo = lambda x, z: sube(x, z) + DR      # noqa: E731
    # aldea
    t1 = listo(61, 63) + .15
    C.casa(M, 58, SUELO, 60, t1, sube(61, 62), ancho=7, fondo=6, alto=4, semilla=1)
    C.casa(M, 68, SUELO, 49, listo(71, 52) + .2, sube(71, 52), ancho=7, fondo=6, alto=4, semilla=2)
    C.casa(M, 49, SUELO, 49, listo(51, 51) + .25, sube(51, 51), ancho=5, fondo=5, alto=4, semilla=3)
    C.pozo(M, 67, SUELO, 61, listo(68, 62) + .2, sube(68, 62))
    for (x, z) in ((67, 61), (68, 61), (69, 61), (70, 61), (67, 62), (67, 63), (67, 64), (68, 64), (69, 64), (70, 64),
                   (70, 62), (70, 63), (68, 62), (69, 62), (68, 63), (69, 63)):
        M.quita(x, SUELO, z)                             # el pozo va DENTRO del suelo
    C.pozo(M, 67, SUELO, 61, listo(68, 62) + .2, sube(68, 62))
    C.cultivo(M, 70, SUELO, 66, 7, 5, listo(73, 68) + .2, sube(73, 68))
    for (x, z) in ((64, 56), (57, 66), (74, 59)):
        C.farol(M, x, SUELO + 1, z, listo(x, z) + .3, sube(x, z))
    # árboles: bosque al NE y al O, sueltos en el prado
    ocupado = lambda x, z: (48 <= x <= 80 and 44 <= z <= 72) or math.hypot(x - CERDO[0], z - CERDO[1]) < 6  # noqa: E731
    RT = random.Random(5)
    arboles = []
    for _ in range(900):
        x, z = RT.randrange(2, N - 2), RT.randrange(2, N - 2)
        bosque = math.hypot(x - 84, z - 40) < 22 or math.hypot(x - 36, z - 58) < 13
        if ocupado(x, z) or (not bosque and RT.random() > .07):
            continue
        if any(math.hypot(x - a, z - b) < 4.2 for a, b, _ in arboles):
            continue
        h = alto(x, z)
        if h < AGUA + 1:
            continue
        arboles.append((x, z, h))
    for i, (x, z, h) in enumerate(arboles):
        if solo_zona and math.hypot(x + .5 - ZC[0], z + .5 - ZC[1]) > radio_zona(x, z) - 3:
            continue
        t = listo(x, z) + .1 + RT.random() * .35
        if RT.random() < .3:
            C.abedul(M, x, h + 1, z, t, sube(x, z), alto=RT.choice((5, 6, 7)), semilla=i)
        else:
            C.roble(M, x, h + 1, z, t, sube(x, z), alto=RT.choice((4, 5, 6)), semilla=i)
    # hierba y flores sobre la hierba libre
    RF = random.Random(9)
    for (x, y, z), b in list(M.B.items()):
        if b["nombre"] != "grass_block" or M.get(x, y + 1, z) is not None:
            continue
        r = RF.random()
        n = "short_grass" if r < .28 else ("poppy" if r < .30 else ("dandelion" if r < .32 else None))
        pasillo = 56 <= x <= 65 and 66 <= z <= 82       # el pasillo del cerdo/creeper y de la cámara a ras: libre de matas
        if n and math.hypot(x - CERDO[0], z - CERDO[1]) > 1.5 and not pasillo:
            M.pon(x, y + 1, z, n, sube=b["sube"], pop=b["sube"] + DR + .05 + RF.random() * .5)


def explosion(M, t):
    """cráter del creeper frente a la pared de la casa 1: borra lo que cae dentro de una esfera con borde irregular."""
    ex, ey, ez = PARED[0] + .5, SUELO + 1.0, PARED[1] + .5
    rr = random.Random(21)
    fuera = []
    for (x, y, z), b in list(M.B.items()):
        d = math.dist((x + .5, y + .5, z + .5), (ex, ey, ez))
        lim = 3.1 * (.8 + .4 * random.Random(x * 31 + y * 17 + z * 7).random())
        if b["nombre"] in ("short_grass", "poppy", "dandelion", "wall_torch", "torch"):
            lim += 1.5
        if d < lim and b["nombre"] != "bedrock":
            b["fuera"] = t
            fuera.append([x, y, z, b["nombre"]])
    rr.shuffle(fuera)
    return dict(centro=[ex, ey, ez], bloques=fuera)


def main():
    salida = os.path.join(AQUI, "voxel")
    os.makedirs(salida, exist_ok=True)
    # 1) el mapa: el mundo entero, antes y después del cráter
    Mm = BQ.Mundo()
    construye(Mm, False)
    info = MP.pinta(Mm, os.path.join(salida, "mapa_antes.jpg"), 0, 0, N)
    explosion(Mm, 0)
    for k in [k for k, b in Mm.B.items() if b["fuera"] < BQ.NUNCA / 2]:
        Mm.B.pop(k)
    MP.pinta(Mm, os.path.join(salida, "mapa_despues.jpg"), 0, 0, N)
    # 2) la zona que brota, con sus tiempos (LOCALES de la toma B)
    M = BQ.Mundo()
    construye(M, True)
    ex = explosion(M, loc(T["boom"]))
    tex = {}
    for x, y, z, n in ex["bloques"]:
        b = M.get(x, y, z)
        tex[n] = M._forma(b)[0][0][0][0]["faces"] if M._forma(b)[0][0][0] else {}
    caras = {n: {k: f["texture"] for k, f in fs.items()} for n, fs in tex.items()}
    print(len(M.B), "bloques en la zona;", len(ex["bloques"]), "vuelan en la explosión")
    def alturas(M, despues):
        A = [0] * (N * N)
        for (x, y, z), b in M.B.items():
            if b["nombre"] in ("short_grass", "poppy", "dandelion", "torch", "wall_torch", "wheat") or "leaves" in b["nombre"] \
                    or (despues and b["fuera"] < BQ.NUNCA / 2) or ("log" in b["nombre"] and y > SUELO):
                continue
            if 0 <= x < N and 0 <= z < N and y + 1 > A[z * N + x]:
                A[z * N + x] = y + 1
        return A
    alt_antes = alturas(M, False)
    # antorchas (para sus llamas): punta de la llama en coordenadas de bloque, cuándo salen (sube/pop) y cuándo vuelan
    antorchas = []
    for (x, y, z), b in M.B.items():
        if b["nombre"] in ("torch", "wall_torch"):
            dz = .32 if b["nombre"] == "wall_torch" and b["props"].get("facing") == "south" else 0
            dy = .9 if b["nombre"] == "wall_torch" else .72
            antorchas.append([x + .5, y + dy, z + .5 - dz, round(max(b["sube"], b["pop"]) + .5, 3),
                              round(min(b["fuera"], 999), 3)])
    extra = dict(mapa=info, antorchas=antorchas, n=N, alturas=alt_antes, alturas_despues=alturas(M, True), zona=dict(centro=ZC, radio=ZR), cerdo=CERDO, pared=PARED, suelo=SUELO, G=G,
                 explosion=dict(ex, t=loc(T["boom"]), caras=caras), hierba=M.hierba, follaje=M.follaje)
    BQ.Mundo.guarda(M, salida, "zona", DR=DR, DP=DP, extra=extra)


if __name__ == "__main__":
    main()
