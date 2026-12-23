# -*- coding: utf-8 -*-
"""mc_pack_seed · ventanas de las tomas (segundos del VIDEO) y mundos que lleva cada una. Gavilán, 23-dic-2026."""
import math
from tiempos import w, f
import mundos as MU

_V = {"T1": ("intro_0", "intro_2"), "T2": ("intro_3", "intro_5"), "T3": ("imagenes_1", "imagenes_4"), "T4": ("dificil_2", "dificil_3"),
      "T5": ("dificil_5", "dificil_8"), "T6": ("panorama_2", "panorama_7"), "T7": ("pack_2", "pack_4"), "T8": ("pack_5", "pack_7"),
      "T9": ("pack_11", "pack_14"), "T10": ("cuadro_0", "cuadro_3"), "T11": ("herobrine_2", "herobrine_6"), "T12": ("tradicion_2", "tradicion_3"),
      "T15": ("tradicion_9", "tradicion_10"), "T13": ("vacia_1", "vacia_2"), "T14": ("cierre_0", "cierre_1")}
TOMAS = {k: (0.0 if k == "T1" else round(f(a)[0] - .3, 2), round(f(b)[1] + .3, 2)) for k, (a, b) in _V.items()}


def L(n, t):
    return round(t - TOMAS[n][0], 3)


COLINA = MU.Marco(14, -120, 192, girado=True, base=48)              # colina (116,−31) → (89, 89) del mapa; cámara (49,0) → (120.7, 156.8)


def T1():
    # el mar y la playa ya están detrás del icono; la COLINA crece de la falda a la cima cuando revientan los píxeles
    tp = L("T1", w("intro_0", "picture"))

    def s(a, c, K=8):
        d = math.hypot(a // K * K + 4 - 78, c // K * K + 4 - 72)
        return 0.0 if d > 30 else round(tp - .75 + (30 - d) / 30 * .55, 3)  # solo lo que tapa el icono: con 46 asomaba el hueco
    M = MU.colina(COLINA, s, MU.orilla(192), t_casc=L("T1", w("intro_0", "waterfall") - .6))
    MU.guarda("T1", M, vacio=True)


ISLA = MU.Marco(52, -96, 128, girado=True, base=44)                  # la isla de pack.png (x 96-135, z −52…−13) al centro (64, 64)


def isla(id_, t0, t_arb=.6, corona=None):
    """la colina de pack.png recortada como isla flotante (islas.bin, tipo 0), con malla fina del kit."""
    import numpy as np
    A = np.fromfile(MU.os.path.join(MU.SAL, "islas.bin"), np.uint8).reshape(-1, 40, 40, 60)[0].copy()
    A[A >= 17] = 0
    T = np.zeros((40, 40, 128), np.uint8); T[:, :, 44:104] = A
    M = MU.Mundo(ISLA)
    M.terreno(T, 96, -52, lambda a, c: round(t0 + math.hypot(a - 64, c - 64) / 60, 3))
    for i, (x, z, h) in enumerate(MU.ARBOLES.values()):
        if 98 <= x <= 133 and -50 <= z <= -15:
            M.roble(x, z, t0 + 1 + t_arb + i * .05, h, semilla=20 + i)
    M.matas(.05)
    for k in [k for k in M.B if k[1] == 0]: M.quita(*k)              # el «fondo bajo la base» de terreno() quedaba como plancha flotando debajo de la isla
    MU.guarda(id_, M, vacio=True)


def T2():
    isla("T2", L("T2", w("intro_4", "find") - .1))



NORTE = MU.Marco(20, -84, 128, girado=False, base=48)                # norte arriba: cámara (49, 0) → (29, 84); colina (116, −31) → (96, 53)


def T7():
    # «REBUILT the hill BLOCK BY BLOCK»: el mar brota del papel y la colina se arma bloque a bloque, de abajo arriba
    import random
    t = L("T7", w("pack_2", "they"))
    M = MU.colina(NORTE, MU.chunks((64, 64), t - .5, 170), MU.orilla(128), t_casc=L("T7", w("pack_4", "waterfall")) - .3, t_arb=lambda x, z, s: L("T7", w("pack_2", "math")) - .2, matas=.02)
    R = random.Random(2)
    for (a, y, c), b in M.B.items():
        if b["pop"] < 0 and y >= 17 and math.hypot(a - 96, c - 48) < 40:
            b["pop"] = round(t + .35 + (y - 17) * .115 + R.random() * .35, 3)
    MU.guarda("T7", M)


FOSO = (134, -31)                                                    # T8: centro real del foso (la mazmorra queda debajo)


def limite(x, z):                                                    # altura local hasta la que queda terreno fijo (embudo)
    return 8 + max(0.0, math.hypot(x + .5 - FOSO[0], z + .5 - FOSO[1]) - 7.5) * 2.6


def T8():
    MU.LECHO = False                                               # aquí el lecho de tierra y arena ES la toma
    """dos mallas: T8 (terreno con el foso y la mazmorra dentro) y T8tapa (el cerro que lo tapa y se levanta)."""
    import numpy as np
    import random
    TR = np.load(MU.os.path.join(MU.SAL, "_pack.npy"))
    A, B = TR.copy(), np.zeros_like(TR)
    b = COLINA.base
    for x in range(FOSO[0] - 18, FOSO[0] + 19):
        for z in range(FOSO[1] - 18, FOSO[1] + 19):
            q = limite(x, z)
            if q < 45:
                k = b + int(q) + 1
                A[x, z + 128, k:] = 0; B[x, z + 128, k:] = TR[x, z + 128, k:]
    borde = MU.orilla(192)
    t_ag, sale = L("T8", w("pack_7", "under") - .1), {}
    M = MU.Mundo(COLINA)
    M.terreno(A, 0, -128, lambda a, c: 0.0, borde)
    M.cavar([(116, 76, -31)])
    cs = [(116, 76, -31)] + MU.cae_agua(M)
    for i, q in enumerate(cs):
        M.p(*q, "water", sube=0.0, pop=-5, **({"alto": 1} if i > 1 and cs[i - 1][0] == q[0] else {}))
    R = random.Random(5)
    for i, (x, z, h) in enumerate(MU.ARBOLES.values()):
        if math.hypot(x - FOSO[0], z - FOSO[1]) > 19:                  # cima2 está en el borde: tapaba la mazmorra, se va con la tapa
            M.roble(x, z, -5, h, semilla=20 + i)
    X, Z, y0 = FOSO[0], FOSO[1], b + 8                               # mazmorra 9×9: piso, muros y generador
    for x in range(X - 5, X + 6):
        for z in range(Z - 5, Z + 6):
            m = max(abs(x - X), abs(z - Z))
            M.p(x, y0, z, "mossy_cobblestone" if R.random() < .5 else "cobblestone", sube=0.0)
            for y in range(y0 + 1, y0 + 12):
                M.q(x, y, z)
            if m == 5:
                for y in range(y0 + 1, y0 + (5 if x >= X else 3)):   # el muro de la cámara (oeste) va bajo para ver adentro
                    if not (z == Z and x < X):
                        M.p(x, y, z, "mossy_cobblestone" if R.random() < .35 else "cobblestone", sube=0.0)
    M.p(X, y0 + 1, Z, "spawner", sube=0.0)
    # bajo el agua: el parche donde se ve el fondo (arena y tierra revueltas, el terreno real)
    for (a, y, c), q in M.B.items():
        x, z = COLINA.x0 + COLINA.n - 1 - c, COLINA.z0 + a
        if q["nombre"] == "water" and 86 <= x <= 105 and -19 <= z <= -3 and y == 63 - b:
            q["fuera"] = round(t_ag + math.hypot(x - 96, z + 11) * .035, 3)
    M.matas(.03, pasto=False)
    MU.guarda("T8", M)
    N = MU.Mundo(COLINA)
    N.terreno(B, 0, -128, lambda a, c: 0.0, borde)
    for k in [k for k in N.B if k[1] == 0]:
        N.B.pop(k)
    for i, (x, z, h) in enumerate(MU.ARBOLES.values()):
        if math.hypot(x - FOSO[0], z - FOSO[1]) < 19:
            N.roble(x, z, -5, h, semilla=20 + i)
    N.matas(.04, pasto=False)
    MU.guarda("T8tapa", N)


# ---- T11: la colina de Herobrine, RECREADA a mano (el generador de Alpha 1.0.16 no está replicado; se anota en ESTADO.md)
HERO = MU.Marco(0, 0, 128, girado=False, base=56)
GRANDES = [(52, 58, 10), (74, 50, 11)]
CHICOS = [(38, 66, 5), (44, 48, 5), (60, 44, 4), (63, 66, 5), (84, 62, 5), (86, 44, 6), (68, 36, 5), (34, 52, 4)]


def hero_alto(x, z):
    h = 13.5 * math.exp(-((x - 62) ** 2 / 900 + (z - 46) ** 2 / 480)) + 2.2 * math.sin(x * .11 + 1) * math.cos(z * .09) + 1.4 * math.sin(x * .23 + z * .17)
    h += 9 * math.exp(-((x - 104) ** 2 + (z - 22) ** 2) / 420) + 8 * math.exp(-((x - 16) ** 2 + (z - 20) ** 2) / 380)
    return int(66 + h)


def roblon(M, x, z, t, alto, semilla, hojas=None):
    """roble grande (tronco alto y copas en ramas), con sus hojas anotadas."""
    import random
    R = random.Random(semilla); y, s = M.cima(x, z), M.subeR(x, z)
    copas = [(0, alto, 0, 2.6)] + [(round(3.4 * math.cos(q + semilla)), alto - 2 - i % 2 * 2, round(3.4 * math.sin(q + semilla)), 2.3) for i, q in enumerate((0, 1.5, 3.1, 4.6))]
    for k in range(alto + 1):
        M.p(x, y + k, z, "oak_log", sube=s, pop=t + k * .04, axis="y")
    for cx, cy, cz, r in copas:
        for i in range(-3, 4):
            for k in range(-3, 4):
                for j in range(-1, 3):
                    if math.sqrt(i * i + k * k + (j * 1.5) ** 2) > r + R.random() * .5:
                        continue
                    q = (x + cx + i, y + cy + j, z + cz + k)
                    a, c = M.m.loc(q[0], q[2])
                    if M.get(a, q[1] - M.m.base, c):
                        continue
                    M.p(*q, "oak_leaves", sube=s, pop=round(t + .35 + (j + 1) * .07 + R.random() * .2, 3))
                    if hojas is not None:
                        hojas.append(q)


def T11():
    import json
    import numpy as np
    H = "herobrine_2"
    T = np.zeros((128, 128, 128), np.uint8)
    for x in range(128):
        for z in range(128):
            h = hero_alto(x, z); T[x, z, :h - 3] = 1; T[x, z, h - 3:h] = 3; T[x, z, h] = 2
            if h < 63:
                T[x, z, h] = 3; T[x, z, h + 1:64] = 9
    t_col, t_mun = L("T11", w(H, "foggy") - .5), L("T11", w("herobrine_6", "world") - .3)

    def s(a, c, K=8):
        d = math.hypot(a // K * K + 4 - 62, c // K * K + 4 - 54)
        return round(t_col - .8 + d / 160, 3) if d < 44 else round(t_mun + (d - 44) / 45, 3)
    M = MU.Mundo(HERO)
    M.terreno(T, 0, 0, s, MU.orilla(128))
    hj = [[], []]
    for i, (x, z, h) in enumerate(GRANDES):
        roblon(M, x, z, L("T11", w(H, "two") - .1 + i * .35), h, 3 + i, hj[i])
    for i, (x, z, h) in enumerate(CHICOS):
        M.roble(x, z, L("T11", w(H, "eight") - .95 + i * .11), h, semilla=40 + i)
    M.matas(.05, pasto=False)
    MU.guarda("T11", M)
    json.dump(dict(hojas=[[HERO.loc(q[0], q[2])[0], q[1] - HERO.base, HERO.loc(q[0], q[2])[1]] for q in hj[0]], hojas2=[[q[0], q[1] - HERO.base, q[2]] for q in hj[1]]),
              open(MU.os.path.join(MU.SAL, "T11_hojas.json"), "w"))


def T5():
    """la colina que se reconstruye COMO SE VE: los bloques aparecen por distancia a la cámara de la foto, del frente al fondo."""
    import random
    t = L("T5", w("dificil_5", "rebuilt")); R = random.Random(3)
    M = MU.colina(COLINA, lambda a, c: 0.0, MU.orilla(192), t_casc=t + 1.7, t_arb=lambda x, z, s: -5, matas=.03)
    ox, oy, oz = COLINA.pto(49.16, 67.6, .72)
    COLS = {(a, c) for a, _, c in M.B}
    MAR = {(a, c) for (a, y, c), b in M.B.items() if b["nombre"] == "water" and y <= 15 and math.hypot(a - ox, c - oz) <= 48}   # el fondo del mar ya puesto no brota: se veía picado a través del agua
    for (a, y, c), b in M.B.items():
        dist = math.hypot(a - ox, c - oz)
        canto = any((a + i, c + k) not in COLS for i, k in ((1, 0), (-1, 0), (0, 1), (0, -1)))   # el canto y las charcas del fondo se quedaban parados
        if y >= 16 or (b["nombre"] != "water" and dist > 30 and (a, c) not in MAR) or canto or (b["nombre"] == "water" and dist > 48):
            b["pop"] = round(t - .1 + max(0, dist - 40) * .021 + (y - 15) * .012 + R.random() * .12, 3)
    MU.guarda("T5", M)


# ---- T10: la galería y el prado de noche del cuadro (recreado: el generador de Alpha 1.1.2 no está replicado)
GAL = MU.Marco(0, 0, 128, girado=False, base=60)
CRANEO = (70, 74)                                                    # centro real del cráneo; la pared del cuadro va en z = 96


def prado_alto(x, z):
    loma = 15 * math.exp(-((x - 40) ** 2 / 330 + (z - 34) ** 2 / 200)) + 9 * math.exp(-((x - 92) ** 2 / 500 + (z - 26) ** 2 / 160))
    return int(64 + loma + .9 * math.sin(x * .13) * math.cos(z * .12) * (z < 88))


def T10():
    import numpy as np
    import random
    R = random.Random(6)
    T = np.zeros((128, 128, 128), np.uint8)
    for x in range(128):
        for z in range(128):
            h = 64 if z >= 88 or (40 <= x <= 82 and z >= 58) else prado_alto(x, z)   # llano bajo la torre de Kminster y el cráneo: flotaban un bloque
            T[x, z, :h - 3] = 1; T[x, z, h - 3:h] = 3; T[x, z, h] = 2
    M = MU.Mundo(GAL)
    M.terreno(T, 0, 0, lambda a, c: 0.0, MU.orilla(128))
    for i in range(46):                                              # bosque oscuro del fondo, como la mancha negra del cuadro
        x, z = R.randrange(14, 112), R.randrange(16, 50)
        M.roble(x, z, -5, R.choice((4, 5, 6)), semilla=i)
    # Kminster: libreros (la investigación del equipo) y, encima, sus bloques de comandos
    tl, tc = L("T10", w("cuadro_2", "player")), L("T10", w("cuadro_2", "code") - .2)
    for i, (dx, dy) in enumerate([(-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]):
        M.p(50 + dx, 65 + dy, 78, "bookshelf", sube=0.0, pop=round(tl + i * .07, 3))
    for i, (dx, dy) in enumerate([(-1, 2), (0, 2), (1, 2), (-1, 3), (0, 3), (1, 3), (0, 4)]):
        M.p(50 + dx, 65 + dy, 78, "command_block", sube=0.0, pop=round(tc + i * .24, 3))
    # el cráneo: 13 de ancho × 15 de alto, hueso y cuencas; arde
    ts, X, Z, Y = L("T10", w("cuadro_3", "seed") - .1), *CRANEO, 65
    FR = ["...#######...", "..#########..", ".###########.", "#############", "#############", "#############", "##xxx###xxx##", "##xxx###xxx##", "###xx#x#xx###", ".#####x#####.", "..####x####..", "..#########..",
          "..#.#.#.#.#..", "..#########..", "...#.#.#.#..."]
    for j, fila in enumerate(FR):
        for i, ch in enumerate(fila):
            for k in range(9 if j < 11 else 5):
                x, y, z = X - 6 + i, Y + 14 - j, Z - k
                if ch == "." or (k in (0, 8) and j in (0, 1)) or (k == 8 and i in (0, 12)):
                    continue
                if ch == "x" and k < 2:
                    continue
                M.p(x, y, z, "black_wool" if ch == "x" else ("bone_block" if (i * 7 + j * 3 + k) % 11 else "quartz_block"), sube=0.0, pop=round(ts + (14 - j) * .06 + R.random() * .15, 3))
    tf = ts + 1.15
    for x in range(X - 6, X + 7):
        for z in range(Z - 8, Z + 1):
            a, c = GAL.loc(x, z); top = max((y for y in range(4, 22) if M.B.get((a, y, c), {}).get("nombre") in ("bone_block", "quartz_block")), default=None)
            if top and top > 14 and R.random() < .5:
                M.B[(a, top, c)]["nombre"] = "netherrack"
                M.pon(a, top + 1, c, "fire", sube=0.0, pop=round(tf + R.random() * .5, 3))
    M.matas(.06, sin=lambda a, c: c >= 95 or (abs(a - 63) < 9 and c > 80), pasto=False)
    MU.guarda("T10", M)
    for k in [k for k, b in M.B.items() if b["nombre"] in ("bookshelf", "command_block")]: M.quita(*k)
    MU.guarda("T10n", M)                                             # la misma noche sin la torre: es la que se ve en T3
    M = MU.Mundo(GAL)
    for x in range(36, 92):                                          # pared de tablones con el hueco de 4×4 y piso de la sala
        for y in range(65, 82):
            if 62 <= x <= 65 and 67 <= y <= 70:
                continue
            borde = 61 <= x <= 66 and 66 <= y <= 71
            M.p(x, y, 96, "spruce_planks" if borde else ("oak_log" if x % 9 == 0 else "oak_planks"), sube=0.0, **({"axis": "y"} if x % 9 == 0 and not borde else {}))
        for z in range(97, 116):
            M.p(x, 64, z, "spruce_planks" if (x + z) % 2 else "oak_planks", sube=0.0)
    for x in (57, 70):                                               # antorchas de verdad en la pared (las llamas flotaban)
        M.p(x, 67, 97, "wall_torch", sube=0.0, facing="south")
    MU.guarda("T10p", M, vacio=True)


# ---- T12: la misma semilla en dos generadores (64×64 cada una). 1.18 = montañas recreadas a mano
def T12():
    import numpy as np
    import random
    P = np.load(MU.os.path.join(MU.SAL, "_pano.npy"))
    mB = MU.Marco(28, -108, 64, girado=False, base=52)
    M = MU.Mundo(mB)
    M.terreno(P, -32, -176, lambda a, c: round(math.hypot(a - 32, c - 32) / 48, 3), MU.orilla(64, 1))
    R = random.Random(8); n = 0
    for _ in range(300):
        x, z = R.randrange(32, 88), R.randrange(-104, -48); a, c = mB.loc(x, z)
        if n < 16 and M.B.get((a, M.cima(x, z) - 1 - mB.base, c), {}).get("nombre") == "grass_block" and all((a + i, M.cima(x, z) - mB.base + 1, c + k) not in M.B for i in range(-3, 4) for k in range(-3, 4)):
            M.roble(x, z, M.subeR(x, z) + 1, R.choice((4, 5, 6)), semilla=n); n += 1
    M.matas(.04)
    MU.guarda("T12b", M)
    mM = MU.Marco(0, 0, 64, girado=False, base=52)
    F = [[R.random() * 6.28 for _ in range(4)] for _ in range(5)]
    N = MU.Mundo(mM, temp=.2, hum=.3)
    T = np.zeros((64, 64, 128), np.uint8); H = np.zeros((64, 64), int)
    for x in range(64):
        for z in range(64):
            d1, d2, d3 = math.hypot(x - 26, z - 24), math.hypot(x - 44, z - 34), math.hypot(x - 18, z - 42)
            h = 66 + 52 * max(0, 1 - d1 / 27) ** 1.35 + 36 * max(0, 1 - d2 / 21) ** 1.2 + 20 * max(0, 1 - d3 / 17)
            h += sum(3.2 / (i + 1) * math.sin(x * .16 * (i + 1) + f[0]) * math.cos(z * .15 * (i + 1) + f[1]) for i, f in enumerate(F))
            h = int(min(h, 122)); H[x, z] = h
            T[x, z, :h + 1] = 1
            if h < 78: T[x, z, h - 3:h] = 3; T[x, z, h] = 2
    N.terreno(T, 0, 0, lambda a, c: round(math.hypot(a - 28, c - 28) / 55, 3), MU.orilla(64, 1, semilla=3))
    for (a, y, c), b in N.B.items():
        g = y + 52
        lad = max(abs(H[min(a + 1, 63), c] - H[max(a - 1, 0), c]), abs(H[a, min(c + 1, 63)] - H[a, max(c - 1, 0)]))
        if b["nombre"] == "stone" and g > 84 + (a * 7 + c * 13) % 5 and g >= H[a, c] - (3 if g > 96 else 1) and lad < 9:
            b["nombre"] = "snow_block"
        elif b["nombre"] == "stone" and (g + (a + c) // 9) % 17 == 0:
            b["nombre"] = "calcite"
    for k in range(200):
        x, z = R.randrange(4, 60), R.randrange(4, 60)
        if 66 < H[x, z] < 78 and k % 4 == 0:                         # abetos del pie de monte
            y, s = N.cima(x, z), N.subeR(x, z)
            if any((x + i, y + 1 - 52, z + j) in N.B for i in (-1, 0, 1) for j in (-1, 0, 1)): continue
            for q in range(8): N.p(x, y + q, z, "spruce_log", sube=s, axis="y")
            for q in range(2, 10):
                r = 0 if q >= 8 else (2 if q % 2 == 0 and q < 6 else 1)
                for i in range(-r, r + 1):
                    for j in range(-r, r + 1):
                        if (abs(i) + abs(j) <= r + (r > 1)) and (x + i, y + q - 52, z + j) not in N.B and 0 <= x + i < 64 and 0 <= z + j < 64: N.p(x + i, y + q, z + j, "spruce_leaves", sube=s)
    MU.guarda("T12m", N)


# ---- T14: la sabana de Bedrock (recreada) en el mismo papel que la colina
def T14():
    import numpy as np
    import random
    R = random.Random(14); m = MU.Marco(0, 0, 192, girado=False, base=48)
    T = np.zeros((192, 192, 128), np.uint8)
    for x in range(192):
        for z in range(192):
            h = int(66 + 2.4 * math.sin(x * .07 + 1) * math.cos(z * .06) + 5 * math.exp(-((x - 60) ** 2 + (z - 60) ** 2) / 700) + 1.2 * math.sin(x * .19 + z * .13))
            T[x, z, :h - 3] = 1; T[x, z, h - 3:h] = 3; T[x, z, h] = 2
    M = MU.Mundo(m, temp=2.0, hum=0.0)
    M.terreno(T, 0, 0, lambda a, c: round(math.hypot(a // 8 * 8 + 4 - 96, c // 8 * 8 + 4 - 100) / 70, 3), MU.orilla(192, r=62, centro=(96, 96)))
    pos = [(82, 86), (112, 92), (70, 112), (104, 72), (126, 108), (62, 98), (60, 78), (128, 78), (134, 94), (72, 72), (92, 58)]   # el claro del frente queda libre: ahí cae el jugador
    for i, (x, z) in enumerate(pos):
        y, s = M.cima(x, z), M.subeR(x, z); h = 4 + i % 3; dx, dz = [(1, 0), (0, 1), (-1, 0), (0, -1)][i % 4]
        for k in range(h): M.p(x, y + k, z, "acacia_log", sube=s, axis="y")
        for lado, alto, r in ((1, 3, 3), (-1, 1, 2)):                # dos brazos en diagonal con su copa plana
            for k in range(alto): M.p(x + dx * lado * (k + 1), y + h - 1 + k + (lado < 0), z + dz * lado * (k + 1), "acacia_log", sube=s, axis="y")
            cx, cz, cy = x + dx * lado * alto, z + dz * lado * alto, y + h - 1 + alto + (lado < 0)
            for i2 in range(-r, r + 1):
                for k2 in range(-r, r + 1):
                    if abs(i2) + abs(k2) <= r + 1: M.p(cx + i2, cy, cz + k2, "acacia_leaves", sube=s)
                    if abs(i2) + abs(k2) <= r - 1: M.p(cx + i2, cy + 1, cz + k2, "acacia_leaves", sube=s)
    M.matas(.34, flores=.0)
    MU.guarda("T14", M)


PANO = MU.Marco(-32, -164, 192, girado=False, base=48)               # el terreno REAL del menú de 2011; la vista (61.48, 75, −68.73) cae en (93.48, 27, 95.27)
VISTA = (61.48, 76.62, -68.73)                                       # ojos = pies 75 + 1,62


def T6():
    import json
    import random
    import numpy as np
    import betagen as B
    P = np.load(MU.os.path.join(MU.SAL, "_pano.npy"))
    M = MU.Mundo(PANO)
    M.terreno(P, -32, -176, lambda a, c: round(math.hypot(a // 8 * 8 + 4 - 93, c // 8 * 8 + 4 - 95) / 95, 3), MU.orilla(192))
    # biomas de verdad (clima de la semilla), en losetas de 6×6
    G = B.Beta(2151901553968352745); t, h = np.zeros((224, 240)), np.zeros((224, 240))
    for cx in range(14):
        for cz in range(15):
            a, b = G.clima(-32 + cx * 16, -176 + cz * 16); t[cx * 16:cx * 16 + 16, cz * 16:cz * 16 + 16] = a; h[cx * 16:cx * 16 + 16, cz * 16:cz * 16 + 16] = b

    def bioma(t, h):
        h *= t
        if t < .1: return 0
        if h < .2: return 0 if t < .5 else (1 if t < .95 else 2)
        if h > .5 and t < .7: return 3
        if t < .5: return 4
        if t < .97: return 5 if h < .35 else 6
        return 7 if h < .45 else (8 if h < .9 else 9)
    ids = []
    for j in range(32):
        for k in range(32):
            a, c = k * 6 + 3, j * 6 + 3; x, z = PANO.x0 + a, PANO.z0 + c
            ids.append(bioma(t[x + 32, z + 176], h[x + 32, z + 176]) if M.V[a, c].any() and M.cima(x, z) > 63 else -1)
    print("   biomas:", {k: ids.count(k) for k in sorted(set(ids))})
    json.dump(dict(n=32, paso=6, id=ids, col=["#e8f4ff", "#d8c25a", "#f0dc8c", "#5a7a4a", "#4a8a78", "#a8b84a", "#2f8a2c", "#8fd04e", "#54c43c", "#18a050"]), open(MU.os.path.join(MU.SAL, "T6_biomas.json"), "w"))
    R, puestos = random.Random(5), []
    for _ in range(2600):
        x, z = R.randrange(-28, 156), R.randrange(-160, 24)
        den = {6: .55, 8: .6, 9: .8, 3: .35, 4: .5, 5: .12, 1: .05, 7: .03}.get(bioma(t[x + 32, z + 176], h[x + 32, z + 176]), 0)
        a, c = PANO.loc(x, z)
        if R.random() > den or len(puestos) > 230 or math.hypot(x - VISTA[0], z - VISTA[2]) < 9 or not M.V[a, c].any() or M.B.get((a, M.cima(x, z) - 1 - 48, c), {}).get("nombre") != "grass_block" or any(math.hypot(x - p, z - q) < 4.6 for p, q in puestos):
            continue
        puestos.append((x, z)); M.roble(x, z, M.subeR(x, z) + .9, R.choice((4, 5, 5, 6)), semilla=len(puestos))
    M.matas(.03)
    MU.guarda("T6", M)


HIELO = MU.Marco(0, 0, 128, girado=False, base=50)


MENA = (35, 16, 67)


def T13():
    """cueva de hielo RECREADA (26.4): una masa maciza con una sala hueca; por la boca se ven tres témpanos; una sola mena de esmeralda."""
    import random
    R = random.Random(13); M = MU.Mundo(HIELO, temp=0.0, hum=.4, pack=""); b = 50
    t_hi, t_km = L("T13", w("vacia_1", "frozen") - .3), L("T13", w("vacia_2", "three") - .25)
    t_ic = [L("T13", w("vacia_1", "three") - .6 + i * .2) for i in range(3)]
    TE = [(24, 20, 9, 24), (50, 9, 9, 28), (78, 20, 10, 20)]
    dentro = MU.orilla(128); ruido = lambda x, y, z: math.sin(x * .7 + y * .4) + math.sin(z * .6 - y * .5) + math.sin((x + z) * .33)  # noqa: E731

    def masa(x, y, z):                                               # la montaña de hielo, sin contar la sala
        q = ((x - 44) / 23) ** 4 + ((z - 88) / 25) ** 4
        return 0 <= y and (q < 1 if y <= 11 else q + (max(0, y - 9) / 25) ** 3 + ruido(x, y, z) * .035 < 1)

    def hueco(x, y, z):                                              # la sala (z 68–106) y su boca (hasta fuera)
        if y < 12: return False
        r = ruido(x * .13, y * .13, z * .13) * .09
        if z >= 68: return ((x - 44) / 15) ** 2 + ((y - 11) / 16) ** 2 + (max(0, z - 98) / 9) ** 2 + r < 1
        return ((x - 48) / 7.5) ** 2 + ((y - 11) / 12) ** 2 + r < 1
    solido = lambda x, y, z: masa(x, y, z) and not hueco(x, y, z)  # noqa: E731
    atras = lambda y, z: y > 11 and z > 92  # noqa: E731
    for x in range(20, 69):
        for z in range(62, 115):
            for y in range(0, 36):
                if not solido(x, y, z): continue
                ve = [(x + i, y + j, z + k) for i, j, k in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
                if all(solido(*q) and atras(q[1], q[2]) == atras(y, z) for q in ve): continue
                libre = not solido(x, y + 1, z); piso = y == 11 and hueco(x, 12, z)
                nom = ("snow_block" if ruido(x, 3, z) > .9 else "blue_ice" if ruido(x, 3, z) < -.9 else "packed_ice") if piso else ("snow_block" if libre and y > 11 else ("blue_ice" if ruido(x, y, z) > 1.0 else "packed_ice"))
                M.p(x, b + y, z, nom, sube=0.0, **(dict(fuera=round(t_km - .25 + abs(x - 44) * .008 + R.random() * .1, 3)) if atras(y, z) else {}))
    for x in range(128):                                             # el mar helado alrededor
        for z in range(128):
            if not dentro(x, z) or masa(x, 0, z): continue
            hielo = ruido(x * .3, 0, z * .3) > .75 and not (z < 62 and abs(x - 48) < 12)
            M.p(x, b + 11, z, "packed_ice" if hielo else "water", sube=0.0)
            if hielo and R.random() < .8: M.p(x, b + 12, z, "snow_block", sube=0.0)
            M.p(x, b, z, "blue_ice", sube=0.0)
            if any(not dentro(x + i, z + k) for i, k in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                for y in range(1, 11): M.p(x, b + y, z, "packed_ice", sube=0.0)      # el canto del mar es hielo: de lado no se ve hueco
    for _ in range(120):                                             # carámbanos del techo (nunca pegados a la cámara) y estalagmitas en las orillas
        x, z = R.randrange(31, 58), R.randrange(68, 91)
        if not hueco(x, 14, z): continue
        top = next((y for y in range(13, 34) if not hueco(x, y, z)), None)
        if top and top > 19 and R.random() < .8:
            q0 = t_hi + R.random() * 1.9; lar = min(R.randrange(3, 8), top - 19)
            for y in range(top - lar, top): M.p(x, b + y, z, "blue_ice" if R.random() < .4 else "packed_ice", sube=0.0, pop=round(q0 + (top - y) * .07, 3))
        elif abs(x - 44) > 10 and z > 71:
            for y in range(12, 12 + R.randrange(1, 4)): M.p(x, b + y, z, "packed_ice", sube=0.0)
    for (cx, cz, r, h), t in zip(TE, t_ic):                          # los tres témpanos
        for x in range(cx - r - 2, cx + r + 3):
            for z in range(cz - r - 2, cz + r + 3):
                for y in range(1, h + 13):
                    e = math.hypot(x - cx + 1.5 * math.sin(y * .5), z - cz + 1.2 * math.cos(y * .4)) + ruido(x, y, z) * .8
                    lim = r * (1 - max(0, y - 12) / h) ** .7 if y >= 12 else r * .95
                    if e < lim and (e > lim - 2.6 or y > h + 9) and dentro(x, z): M.p(x, b + y, z, "snow_block" if y > 12 and e > lim - .9 and ruido(x, y, z) > -.4 else ("blue_ice" if ruido(z, y, x) > 1.2 else "packed_ice"), sube=0.0, **(dict(pop=round(t + (y / (h + 13)) * .55 + R.random() * .1, 3)) if y > 11 else {}))   # lo sumergido está puesto desde el principio: el hielo que reemplaza al agua dejaba un hueco en el mar
    for i in range(-4, 5):                                           # la veta de piedra, a ras de la pared; la mena la enciende la capa
        for j in range(-3, 5):
            q = (MENA[0] + i, MENA[1] + j, MENA[2])
            if i * i * .5 + j * j * .8 + ruido(i * 1.7, j * 1.3, 1) * 1.6 < 5.2 and solido(*q): M.p(q[0], b + q[1], q[2], "stone" if R.random() < .8 else "andesite", sube=0.0)
    MU.guarda("T13", M, vacio=True)


CAMARA = MU.Marco(0, 0, 128, girado=False, base=40)


def T15():
    """Trial Chamber RECREADA (1.21): techo de tierra que se abre, cámara de toba y cobre; los focos los pinta focos_mc."""
    import json
    import random
    R = random.Random(21); M = MU.Mundo(CAMARA, pack=""); b = 40; C, HA = 64, 21
    t_ab = L("T15", w("tradicion_9", "underground") - .55)
    for x in range(16, 113):
        for z in range(16, 113):
            d = math.hypot(x - C, z - C)
            if d > 46 + 2 * math.sin(math.atan2(z - C, x - C) * 7): continue
            fu = round(t_ab + d * .035 + R.random() * .12, 3) if max(abs(x - C), abs(z - C)) < HA + 1 else MU.NUNCA
            s = round(d / 70, 3)
            for y, nom in ((26, "grass_block"), (25, "dirt"), (24, "dirt"), (23, "stone"), (22, "stone")):
                M.p(x, b + y, z, nom, sube=s, fuera=fu)
            if d > 42:
                for y in range(0, 22): M.p(x, b + y, z, "stone" if y > 9 else "deepslate", sube=s)
    RP = random.Random(5); arb = [(28, 44), (40, 30), (88, 30), (100, 50), (30, 74), (96, 82), (62, 24), (50, 50), (78, 66), (58, 80), (40, 92), (84, 98)]
    import numpy as np; M.S = np.zeros((128, 128))
    for i, (x, z) in enumerate(arb):                                 # «un prado cualquiera»: robles, matas y flores; los del centro se van con el techo
        d = math.hypot(x - C, z - C); M.S[M.m.loc(x, z)] = round(d / 70, 3)
        M.roble(x, z, -5, RP.choice((4, 5, 5, 6)), semilla=i + 1, y=b + 27, fuera=round(t_ab + d * .035 - .15, 3) if max(abs(x - C), abs(z - C)) < HA + 4 else MU.NUNCA)
    for (x, y, z), q in list(M.B.items()):
        if q["nombre"] == "grass_block" and M.get(x, y + 1, z) is None and RP.random() < .16:
            M.pon(x, y + 1, z, RP.choice(("short_grass",) * 9 + ("poppy", "dandelion", "dandelion")), sube=q["sube"], pop=q["sube"] + MU.DR + RP.random() * .5, fuera=q.get("fuera", MU.NUNCA))
    F = []
    for x in range(C - HA, C + HA + 1):
        for z in range(C - HA, C + HA + 1):
            i, j = x - C, z - C; m = max(abs(i), abs(j)); s = round(math.hypot(i, j) / 70, 3)
            piso = "chiseled_tuff_bricks" if i % 7 == 0 and j % 7 == 0 else ("polished_tuff" if i % 7 == 0 or j % 7 == 0 else ("waxed_oxidized_cut_copper" if m in (9, 10) else "tuff_bricks"))
            M.p(x, b + 3, z, piso, sube=s)
            if m == HA:
                for y in range(4, 22):
                    lado = i if abs(j) == HA else j
                    if y in (10, 11) and lado % 6 == 3 and abs(lado) < HA - 2:
                        F.append([x + .5, y + .5, z + .5, 0]) if y == 10 else M.p(x, b + y, z, "chiseled_tuff", sube=s)
                        continue
                    M.p(x, b + y, z, "chiseled_tuff_bricks" if y in (7, 15) else ("waxed_oxidized_cut_copper" if y == 21 or lado % 6 == 0 else ("polished_tuff" if y % 5 == 0 else "tuff_bricks")), sube=s)
    for (i, j) in ((-13, -13), (13, -13), (-13, 13), (13, 13)):       # pilares con su foco
        for y in range(4, 17):
            for a in (-1, 0, 1):
                for c in (-1, 0, 1):
                    if y == 9 and abs(a) + abs(c) == 1: F.append([C + i + a + .5, y + .5, C + j + c + .5, 0])
                    else: M.p(C + i + a, b + y, C + j + c, "chiseled_tuff" if y in (4, 16) else ("waxed_oxidized_cut_copper" if abs(a) == abs(c) == 1 else "tuff_bricks"), sube=.2)
    for i in range(-5, 6):                                           # tarima central con el generador de pruebas
        for j in range(-5, 6):
            m = max(abs(i), abs(j))
            M.p(C + i, b + 4, C + j, "polished_tuff" if m == 5 else "tuff_bricks", sube=.1)
            if m <= 3: M.p(C + i, b + 5, C + j, "waxed_oxidized_cut_copper" if m == 3 else "chiseled_tuff_bricks", sube=.1)
    M.p(C, b + 6, C, "trial_spawner", sube=.1)
    for i, j in ((-HA + 1, 0), (HA - 1, 0), (0, -HA + 1)): M.p(C + i, b + 4, C + j, "vault", sube=.3)
    for q in F: q[3] = R.choice((0, 1, 1, 2, 2, 3, 3))
    json.dump(F, open(MU.os.path.join(MU.SAL, "T15_focos.json"), "w"))
    MU.guarda("T15", M, vacio=True)


NIEBLA = MU.Marco(0, 0, 96, girado=False, base=58)


def T3():
    """el prado con niebla de la captura de Herobrine (recreado): claro, dos macizos de robles y una charca."""
    import numpy as np
    import random
    R = random.Random(31); T = np.zeros((96, 96, 128), np.uint8)
    for x in range(96):
        for z in range(96):
            h = int(65 + 1.6 * math.sin(x * .11) * math.cos(z * .09) + 6 * math.exp(-((x - 22) ** 2 + (z - 18) ** 2) / 260) + 5 * math.exp(-((x - 78) ** 2 + (z - 26) ** 2) / 300))
            ch = math.hypot((x - 34) / 1.5, z - 62) < 6 + math.sin(x * .8)
            if ch: h = 63
            T[x, z, :h - 3] = 1; T[x, z, h - 3:h] = 3; T[x, z, h] = 2
            if ch: T[x, z, 63] = 9; T[x, z, 62] = 12
    M = MU.Mundo(NIEBLA); M.terreno(T, 0, 0, lambda a, c: 0.0, MU.orilla(96, 1))
    pu = []
    while len(pu) < 40:
        x, z = R.randrange(6, 90), R.randrange(6, 72)
        if abs(x - 50) < 9 + (z - 6) * .10 or any(math.hypot(x - p, z - q) < 5 for p, q in pu) or T[x, z, 63] == 9: continue
        pu.append((x, z)); M.roble(x, z, -5, R.choice((4, 5, 5, 6)), semilla=len(pu))
    M.matas(.09, sin=lambda a, c: (abs(a - 51.5) < 4 and 16 < c < 60) or math.hypot(a - 51, c - 22) < 7)   # nada le tapa las piernas a Herobrine
    MU.guarda("T3", M)
    # la galería de los cuadros del juego (la pared sale DETRÁS de la foto y la foto queda colgada)
    M = MU.Mundo(GAL)
    for x in range(30, 103):
        for y in range(65, 86):
            pil = (x - 60) % 20 == 0                                 # los pilares caen ENTRE cuadros
            M.p(x, y, 100, "stripped_dark_oak_log" if pil else ("chiseled_stone_bricks" if y in (65, 84) else ("polished_andesite" if y == 85 else "white_terracotta")), sube=round(abs(x - 66) / 160, 3), **({"axis": "y"} if pil else {}))
            if pil: M.p(x, y, 101, "stripped_dark_oak_log", sube=round(abs(x - 66) / 160, 3), axis="y")
        for z in range(101, 124):
            M.p(x, 64, z, "dark_oak_planks" if (x // 2 + z) % 5 else "spruce_planks", sube=round(abs(x - 66) / 160, 3))
    MU.guarda("T3g", M, vacio=True)


MUNDOS = {"T1": T1, "T2": T2, "T3": T3, "T5": T5, "T6": T6, "T7": T7, "T8": T8, "T10": T10, "T11": T11, "T12": T12, "T13": T13, "T14": T14, "T15": T15}
