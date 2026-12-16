# -*- coding: utf-8 -*-
"""mc_herobrine · los MUNDOS de bloques de las tomas Atlas (Kit Atlas VOXEL, docs/estilo_atlas3d.md §11).
  python videos/mc_herobrine/atlas/mundos.py [T1 T3 …]   → atlas/voxel/<toma>.{json,bin,_atlas.png} + <toma>_mapa.jpg
Texturas VIEJAS del propio juego (MC_PACK=programmer_art: el look de Alpha/Beta 2010, cuando nació el mito).
Cada toma tiene su mundo (o el mismo mundo con otros tiempos): los tiempos van horneados en la malla, en tiempo LOCAL
de la toma (tiempos.py). Mapa de 128×128 bloques (un mapa lleno del juego); brota solo la zona (círculo irregular).
  niebla  — colinas de Alpha con bosque de roble, lago y la COLINA de la foto (T1 gancho, T5 removido, T7 semilla, T8 cierre)
  costa   — colinas que caen al mar: túnel 2×2 que se cava solo, pirámide de arena que sale del agua, arboleda que pierde
            las hojas (T3, las «señales» del relato de 4chan)
  cueva   — galería de piedra a oscuras con las juntas por donde «se cuelan» los puntos blancos (T2, White Eyes)
  casa    — la casa a medio hacer del directo de Copeland, con su puerta y antorcha (T4)
  altar   — el altar de los mods: oro 3×3, netherrack, antorchas de redstone (T6)
"""
import math
import os
import random
import sys

os.environ.setdefault("MC_PACK", "programmer_art")
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, os.path.join(RAIZ, "nucleo", "atlas3d", "minecraft"))
sys.path.insert(0, AQUI)
import bloques as BQ  # noqa: E402
import construir as C  # noqa: E402
import mapa as MP  # noqa: E402

N = 128
DR, DP = .9, .32
G = 4
SAL = os.path.join(AQUI, "voxel")
PLANTAS = ("short_grass", "poppy", "dandelion", "torch", "wall_torch", "redstone_torch", "redstone_wall_torch", "fire")


def ruido(x, z, esc, semilla):
    def h(i, j):
        return random.Random(i * 73856093 ^ j * 19349663 ^ semilla).random()
    fx, fz = x / esc, z / esc
    i, j = math.floor(fx), math.floor(fz)
    u, v = fx - i, fz - j
    u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - v) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * v


class Zona:
    """círculo irregular que brota del papel en grupos de G×G columnas desde `foco`."""

    def __init__(self, centro, radio, foco, t0, vel=26.0, semilla=1):
        self.c, self.r, self.f, self.t0, self.vel, self.s = centro, radio, foco, t0, vel, semilla

    def radio(self, x, z):
        a = math.atan2(z - self.c[1], x - self.c[0]) + self.s
        return self.r + 3.2 * math.sin(3 * a + .7) + 2.0 * math.sin(7 * a + 2.1) + 1.2 * math.sin(11 * a)

    def dentro(self, x, z):
        return math.hypot(x + .5 - self.c[0], z + .5 - self.c[1]) < self.radio(x, z)

    def sube(self, x, z):
        gx, gz = x // G, z // G
        cx, cz = gx * G + G / 2, gz * G + G / 2
        d = math.hypot(cx - self.f[0], cz - self.f[1])
        return round(self.t0 + d / self.vel + random.Random(gx * 7919 + gz * 104729 + self.s).random() * .12, 3)

    def listo(self, x, z):
        return self.sube(x, z) + DR


TODO = type("Todo", (), {"dentro": staticmethod(lambda x, z: True), "sube": staticmethod(lambda x, z: 0.0),
                         "listo": staticmethod(lambda x, z: 0.0)})()


def matas(M, Z, cuantas=.22, libre=lambda x, z: False, semilla=9):
    RF = random.Random(semilla)
    for (x, y, z), b in list(M.B.items()):
        if b["nombre"] != "grass_block" or M.get(x, y + 1, z) is not None or libre(x, z):
            continue
        r = RF.random()
        n = "short_grass" if r < cuantas else ("poppy" if r < cuantas + .015 else ("dandelion" if r < cuantas + .03 else None))
        if n:
            M.pon(x, y + 1, z, n, sube=b["sube"], pop=b["sube"] + DR + .05 + RF.random() * .5)


def arboles(M, Z, alto, sitios, t_extra=.1, semilla=5, abedul=.0):
    R = random.Random(semilla)
    for i, (x, z) in enumerate(sitios):
        if Z is not TODO and math.hypot(x + .5 - Z.c[0], z + .5 - Z.c[1]) > Z.radio(x, z) - 3:
            continue
        h = alto(x, z)
        t = Z.listo(x, z) + t_extra + R.random() * .35
        (C.abedul if R.random() < abedul else C.roble)(M, x, h + 1, z, t, Z.sube(x, z), alto=R.choice((4, 5, 6)), semilla=i)


def sitios_bosque(alto, dentro_bosque, ocupado, agua, n=900, sep=4.2, semilla=5):
    RT = random.Random(semilla)
    out = []
    for _ in range(n):
        x, z = RT.randrange(2, N - 2), RT.randrange(2, N - 2)
        if ocupado(x, z) or not dentro_bosque(x, z) or alto(x, z) <= agua:
            continue
        if any(math.hypot(x - a, z - b) < sep for a, b in out):
            continue
        out.append((x, z))
    return out


def agua(M, Z, alto, nivel, x0, z0, x1, z1, fondo="sand"):
    for x in range(x0, x1):
        for z in range(z0, z1):
            if not Z.dentro(x, z):
                continue
            h = alto(x, z)
            if h >= nivel:
                continue
            for y in range(h + 1, nivel + 1):
                M.pon(x, y, z, "water", sube=Z.sube(x, z), level=0)
            if M.get(x, h, z):
                M.quita(x, h, z)
                M.pon(x, h, z, fondo, sube=Z.sube(x, z))


# ================================================================================================ NIEBLA (Alpha 2010)
class Niebla:
    SUELO = 12
    COLINA = (62, 40)                 # la colina de la foto (al norte de la zona)
    HERO = (63, 55)                   # donde está Herobrine: al borde del bosque, al pie de la colina
    LAGO = (40, 74)
    PELADA = (86, 76)                 # arboleda sin hojas (la del cierre)
    AGUA = 10

    def alto(self, x, z):
        n = ruido(x, z, 20, 1) * 6 + ruido(x, z, 8, 2) * 2
        h = self.SUELO - 3 + n
        dc = math.hypot(x - self.COLINA[0], z - self.COLINA[1])
        if dc < 22:
            h += 11 * (1 - dc / 22) ** 1.4
        if math.hypot(x - self.LAGO[0], z - self.LAGO[1]) < 9:
            h = min(h, self.AGUA - 2 + math.hypot(x - self.LAGO[0], z - self.LAGO[1]) / 4)
        dh = math.hypot(x - self.HERO[0], z - self.HERO[1])
        if dh < 6:                                       # rellano donde está la figura
            k = dh / 6
            h = h * k + (self.alto_hero()) * (1 - k)
        return int(round(h))

    def alto_hero(self):
        x, z = self.HERO
        n = ruido(x, z, 20, 1) * 6 + ruido(x, z, 8, 2) * 2
        dc = math.hypot(x - self.COLINA[0], z - self.COLINA[1])
        return self.SUELO - 3 + n + (11 * (1 - dc / 22) ** 1.4 if dc < 22 else 0)

    def construye(self, M, Z, pelada=None, claro=None):
        """pelada = t en que la arboleda del SE pierde las hojas (None = nunca); claro = (x0, z0, x1, z1) sin árboles."""
        en_claro = (lambda x, z: claro[0] <= x <= claro[2] and claro[1] <= z <= claro[3]) if claro else (lambda x, z: False)  # noqa
        C.terreno(M, self.alto, Z.sube, 0, 0, N, N, Z.dentro, base=0)
        agua(M, Z, self.alto, self.AGUA, 26, 60, 56, 90)
        libre = lambda x, z: math.hypot(x - self.HERO[0], z - self.HERO[1]) < 2.5  # noqa: E731
        ocupado = lambda x, z: libre(x, z) or math.hypot(x - self.HERO[0], z - self.HERO[1] - 9) < 7 or en_claro(x, z)  # noqa
        bosque = lambda x, z: (math.hypot(x - 64, z - 44) < 26 and z < self.HERO[1] - 1) or \
            math.hypot(x - self.PELADA[0], z - self.PELADA[1]) < 12 or random.Random(x * 31 + z).random() < .06  # noqa: E731
        arboles(M, Z, self.alto, sitios_bosque(self.alto, bosque, ocupado, self.AGUA), semilla=5)
        matas(M, Z, libre=lambda x, z: math.hypot(x - self.HERO[0], z - self.HERO[1] - 5) < 5 or en_claro(x, z))
        if pelada is not None:
            R = random.Random(3)
            for (x, y, z), b in M.B.items():
                if "leaves" in b["nombre"] and math.hypot(x - self.PELADA[0], z - self.PELADA[1]) < 12:
                    b["fuera"] = pelada + math.hypot(x - self.PELADA[0], z - self.PELADA[1]) * .05 + R.random() * .4


# ================================================================================================ COSTA (las señales)
class Costa:
    SUELO = 12
    MAR = 9                           # nivel del agua; el mar ocupa el este
    # túneles 2×2 que se cavan solos hacia el norte desde la cara sur del cerro (la cámara siempre mira desde el sur):
    # (x oeste del túnel, z de la boca, z del fondo, retraso)
    TUNELES = [(61, 77, 52, 0.0), (56, 76, 56, .7)]
    TY = 14
    PIRAMIDE = (87, 66)
    PELADA = (42, 72)

    def alto(self, x, z):
        n = ruido(x, z, 18, 7) * 4 + ruido(x, z, 7, 8) * 1.5
        costa = 80 + 6 * math.sin(z / 11)
        h = self.SUELO - 1 + n
        dl = math.hypot(x - 62, z - 62)
        if dl < 16:
            h += 9 * (1 - dl / 16) ** 1.2              # el cerro que atraviesa el túnel
        if x > costa:
            h = self.MAR - 4 - min(3, (x - costa) / 4)
        elif x > costa - 4:
            h = min(h, self.MAR + 1)
        return int(round(h))

    def construye(self, M, Z, t_tunel, t_pira, t_hojas):
        C.terreno(M, self.alto, Z.sube, 0, 0, N, N, Z.dentro, base=0)
        agua(M, Z, self.alto, self.MAR, 0, 0, N, N)
        ocupado = lambda x, z: x > 78 or (54 <= x <= 64 and z > 70)  # noqa: E731
        bosque = lambda x, z: math.hypot(x - self.PELADA[0], z - self.PELADA[1]) < 10 or \
            random.Random(x * 13 + z * 7).random() < .05  # noqa: E731
        arboles(M, Z, self.alto, sitios_bosque(self.alto, bosque, ocupado, self.MAR, sep=3.6), semilla=6)
        matas(M, Z, libre=lambda x, z: 54 <= x <= 64 and z > 70)
        # túneles 2×2: los bloques se van «cavando» de la boca hacia el fondo (fuera escalonado) y no vuelven
        for (x0, zb, zf, dt) in self.TUNELES:
            for z in range(zb, zf - 1, -1):
                for x in (x0, x0 + 1):
                    for y in (self.TY, self.TY + 1):
                        b = M.get(x, y, z)
                        if b and b["nombre"] != "water":
                            b["fuera"] = t_tunel + dt + (zb - z) * .06
                    for y in range(self.TY + 2, self.TY + 12):          # las matas/flores sobre el túnel no flotan
                        b = M.get(x, y, z)
                        if b and b["nombre"] in PLANTAS and M.get(x, y - 1, z) is None:
                            b["fuera"] = t_tunel + dt
        # pirámide de arena PERFECTA en el mar: sale capa a capa desde el fondo, bloque a bloque
        px, pz = self.PIRAMIDE
        fondo = self.alto(px, pz)
        k = 0
        for capa in range(9):
            r = 8 - capa
            for dx in range(-r, r + 1):
                for dz in range(-r, r + 1):
                    x, z, y = px + dx, pz + dz, fondo + 1 + capa
                    if M.get(x, y, z):
                        M.quita(x, y, z)
                    M.pon(x, y, z, "sand", sube=Z.sube(x, z), pop=t_pira + capa * .14 + (abs(dx) + abs(dz)) * .012)
                    k += 1
        # arboleda que pierde todas las hojas
        R = random.Random(4)
        for (x, y, z), b in M.B.items():
            if "leaves" in b["nombre"] and math.hypot(x - self.PELADA[0], z - self.PELADA[1]) < 10:
                b["fuera"] = t_hojas + math.hypot(x - self.PELADA[0], z - self.PELADA[1]) * .06 + R.random() * .45


# ================================================================================================ CUEVA (White Eyes)
class Cueva:
    """un cerro de piedra con una galería que entra desde el sur; la cámara entra y mira al fondo oscuro."""
    SUELO = 14
    BOCA = (64, 84)
    FONDO = (64, 52)                  # el fondo de la galería: ahí «aparecen» los ojos
    GY = 10                           # piso de la galería

    def alto(self, x, z):
        n = ruido(x, z, 16, 21) * 4 + ruido(x, z, 6, 22) * 1.5
        d = math.hypot(x - 64, z - 62)
        h = self.SUELO - 2 + n + (12 * (1 - d / 30) if d < 30 else 0)
        if z > self.BOCA[1] - 1 and abs(x - 64) <= 3 + (z - self.BOCA[1]) * .4:   # la rampa que llega a la boca (frente de roca)
            h = min(h, self.GY - 1 + max(0, z - self.BOCA[1] - 2) * .5)
        return int(round(h))

    def hueco(self, x, y, z):
        """la galería: serpentea un poco, 3-4 de ancho, 3-4 de alto, y una sala al fondo."""
        if z > self.BOCA[1] or z < self.FONDO[1] - 6:
            return False
        # recta (la cámara entra por ella sin rozar paredes), 5 de ancho y 4 de alto; sala al fondo
        sala = math.hypot(x - self.FONDO[0], (z - self.FONDO[1]) * 1.3) < 6.5
        if sala:
            return self.GY <= y <= self.GY + 5
        return 62 <= x <= 66 and self.GY <= y <= self.GY + 3 + (1 if ruido(x, z, 3, 24) > .6 else 0)

    def construye(self, M, Z, t_rocola=None):
        self._construye(M, Z)
        if t_rocola is not None:                         # la historia de 4chan: una rocola con el disco 13 en la galería
            x, z = 66, self.BOCA[1] - 10                      # pegada a la pared este, fuera del paso de la cámara
            M.quita(x, self.GY, z)
            M.pon(x, self.GY, z, "jukebox", sube=Z.sube(x, z), pop=t_rocola, has_record="true")

    def _construye(self, M, Z):
        C.terreno(M, self.alto, Z.sube, 0, 0, N, N, Z.dentro, base=0)
        for (x, y, z) in [k for k in M.B if self.hueco(*k)]:
            M.quita(x, y, z)
        R = random.Random(8)
        for (x, y, z), b in list(M.B.items()):        # grava y menas en las paredes de la galería, como en Alpha
            if b["nombre"] == "dirt" and y < self.SUELO - 2 and R.random() < .3:
                b["nombre"] = "gravel"
        fx, fz = self.FONDO
        for (x, y, z), b in list(M.B.items()):        # menas en la sala del fondo: que el muro no sea una placa lisa
            if b["nombre"] in ("stone", "dirt", "gravel") and abs(x - fx) <= 7 and fz - 7 <= z <= fz + 7 and \
                    self.GY - 1 <= y <= self.GY + 6 and R.random() < .1:
                b["nombre"] = R.choice(("coal_ore", "coal_ore", "iron_ore", "gravel"))
        matas(M, Z, cuantas=.15, libre=lambda x, z: z > self.BOCA[1] - 3 and math.hypot(x - self.BOCA[0], z - self.BOCA[1]) < 14)   # 15-dic: la cámara entra por la boca y se metía en una mata
        bx, bz = self.BOCA
        M.pon(bx - 2, self.GY + 2, bz - 1, "wall_torch", sube=Z.sube(bx, bz), facing="east")   # la antorcha de la boca
        M.pon(fx - 3, self.GY, fz - 2, "torch", sube=Z.sube(bx, bz))                           # la de la sala


# ================================================================================================ CASA (el directo)
class Casa:
    """la casa a medio hacer del directo: la PUERTA en el muro NORTE (la cámara, desde el sur, ve a quien está frente a
    ella); el muro sur se quedó en la primera hilada; las hiladas de arriba brotan en `t_casa` («the HALF-BUILT house»)."""
    SUELO = 10
    X, Z = 58, 56                     # esquina NO de la casa (9 × 8)
    W, D = 9, 8
    PUERTA = (61, 62)                 # x del hueco de la puerta (2 de ancho) en el muro norte (z = Z)

    def alto(self, x, z):
        n = ruido(x, z, 22, 31) * 3 + ruido(x, z, 8, 32) * 1.2
        h = self.SUELO - 1 + n
        d = math.hypot(x - 62, z - 60)
        k = min(1, max(0, (d - 9) / 8))
        return int(round(self.SUELO * (1 - k) + h * k))

    def construye(self, M, Z, t_casa):
        C.terreno(M, self.alto, Z.sube, 0, 0, N, N, Z.dentro, base=0)
        y0 = self.SUELO + 1
        R = random.Random(2)
        for x in range(self.X, self.X + self.W):
            for z in range(self.Z, self.Z + self.D):
                M.quita(x, self.SUELO, z)
                M.pon(x, self.SUELO, z, "oak_planks", sube=Z.sube(x, z))
        k = 0
        for y in range(y0, y0 + 4):
            for x in range(self.X, self.X + self.W):
                for z in range(self.Z, self.Z + self.D):
                    if not (x in (self.X, self.X + self.W - 1) or z in (self.Z, self.Z + self.D - 1)):
                        continue
                    if z == self.Z and x in self.PUERTA and y < y0 + 2:
                        continue                         # el hueco de la puerta
                    if z == self.Z + self.D - 1 and y > y0:
                        continue                         # el muro sur: solo la primera hilada
                    if x == self.X + self.W - 1 and y >= y0 + 2 - (z % 2):
                        continue                         # el muro este, a medio levantar
                    if y == y0 + 3 and (x + z) % 3 == 0:
                        continue                         # la última hilada, incompleta
                    n = "cobblestone" if y == y0 else "oak_planks"
                    if y >= y0 + 2:
                        M.pon(x, y, z, n, sube=Z.sube(x, z), pop=t_casa + k * .015 + R.random() * .05)
                        k += 1
                    else:
                        M.pon(x, y, z, n, sube=Z.sube(x, z))
        cx, cz = self.X, self.Z
        M.pon(cx + 1, y0, cz + 1, "crafting_table", sube=Z.sube(cx, cz))
        M.pon(cx + 7, y0, cz + 1, "furnace", sube=Z.sube(cx, cz), facing="south", lit="false")
        M.pon(self.PUERTA[0] + 3, y0 + 1, cz + 1, "wall_torch", sube=Z.sube(cx, cz), facing="south")
        for dy in range(3):
            M.pon(self.X - 2, y0 + dy, self.Z + 4, "dirt", sube=Z.sube(cx, cz))      # la columna de tierra para subir
        sitios = sitios_bosque(self.alto, lambda x, z: math.hypot(x - 62, z - 60) > 13,
                               lambda x, z: 52 <= x <= 74 and z > 62,      # claro al sur: la cámara sube sin cruzar copas
                               0,
                               n=500, sep=5.5, semilla=7)
        arboles(M, Z, self.alto, sitios, semilla=7)
        matas(M, Z, libre=lambda x, z: self.X - 3 <= x <= self.X + self.W + 1 and self.Z - 2 <= z <= self.Z + self.D + 6)


# ================================================================================================ PRADERA («Removed Herobrine»)
class Pradera:
    """llanura de flores con abedules y un estanque: el escenario abierto donde aparece y se esfuma en cada versión."""
    SUELO = 12
    ESTANQUE = (78, 70)

    def alto(self, x, z):
        h = self.SUELO - 1 + ruido(x, z, 26, 51) * 3 + ruido(x, z, 9, 52) * 1
        if math.hypot(x - self.ESTANQUE[0], z - self.ESTANQUE[1]) < 6:
            h = min(h, self.SUELO - 3 + math.hypot(x - self.ESTANQUE[0], z - self.ESTANQUE[1]) / 3)
        return int(round(h))

    CEREZO = (55, 56)

    def construye(self, M, Z, t_cerezo):
        C.terreno(M, self.alto, Z.sube, 0, 0, N, N, Z.dentro, base=0)
        agua(M, Z, self.alto, self.SUELO - 1, 68, 60, 90, 82)
        cx, cz = self.CEREZO                             # «Trails and TALES»: el cerezo de 1.20 brota en el claro
        C.roble(M, cx, self.alto(cx, cz) + 1, cz, t_cerezo, Z.sube(cx, cz), alto=6, semilla=3, tronco="cherry_log",
                hoja="cherry_leaves")
        centro = lambda x, z: (math.hypot(x - 64, z - 64) < 14 or math.hypot(x - 55, z - 56) < 4  # noqa: E731
                               or (abs(x - 64) < 22 and z > 62))     # claro al sur: las cámaras bajas no cruzan copas
        bosque = lambda x, z: random.Random(x * 17 + z * 29).random() < .35  # noqa: E731
        arboles(M, Z, self.alto, sitios_bosque(self.alto, bosque, centro, self.SUELO - 2, n=700, sep=6.5, semilla=8),
                semilla=8, abedul=.65)
        R = random.Random(11)
        for (x, y, z), b in list(M.B.items()):
            if b["nombre"] != "grass_block" or M.get(x, y + 1, z) is not None:
                continue
            r = R.random()
            cerca = math.hypot(x - 64, z - 64) < 16                  # en el claro, pasto bajo y ralo (cámara a ras)
            n = "short_grass" if r < (.07 if cerca else .25) else ("poppy" if r < (.1 if cerca else .31) else
                                                                   ("dandelion" if r < (.13 if cerca else .38) else None))
            if n:
                M.pon(x, y + 1, z, n, sube=b["sube"], pop=b["sube"] + DR + .05 + R.random() * .5)


# ================================================================================================ ALTAR (los mods)
class Altar:
    SUELO = 11
    C = (64, 62)

    def alto(self, x, z):
        n = ruido(x, z, 18, 41) * 3 + ruido(x, z, 7, 42) * 1.2
        d = math.hypot(x - self.C[0], z - self.C[1])
        k = min(1, max(0, (d - 6) / 8))
        return int(round(self.SUELO * (1 - k) + (self.SUELO - 1 + n) * k))

    ESCALERA = (69, 61)                 # boca del túnel de escalones (I Love You): baja hacia el este, 2 de ancho
    PASOS = 8
    CAMPO = [(56, 55), (73, 54), (58, 71), (71, 70), (52, 63), (76, 63)]   # antorchas de redstone que «pone» él

    def construye(self, M, Z, t_altar, t_fuego, t_nether=None, t_antorchas=None, t_pedestal=None,
                  t_campo=None, t_tunel=None, t_diamante=None, t_grava=None):
        C.terreno(M, self.alto, Z.sube, 0, 0, N, N, Z.dentro, base=0)
        cx, cz = self.C
        y = self.SUELO
        k = 0
        for dx in (-1, 0, 1):                           # 3×3 de oro EN el suelo
            for dz in (-1, 0, 1):
                M.quita(cx + dx, y, cz + dz)
                M.pon(cx + dx, y, cz + dz, "gold_block", sube=Z.sube(cx, cz), pop=t_altar + k * .08)
                k += 1
        tn = t_nether if t_nether is not None else t_altar + 1.0
        ta = t_antorchas if t_antorchas is not None else t_altar + 1.3
        M.pon(cx, y + 1, cz, "mossy_cobblestone", sube=Z.sube(cx, cz), pop=tn - .25)
        M.pon(cx, y + 2, cz, "netherrack", sube=Z.sube(cx, cz), pop=tn)
        for i, (dx, dz) in enumerate(((-1, 0), (1, 0), (0, -1), (0, 1))):
            M.pon(cx + dx, y + 1, cz + dz, "redstone_torch", sube=Z.sube(cx, cz), pop=ta + i * .14, lit="true")
        if t_pedestal is not None:                       # el pedestal de la estatua de MINECON (se va antes del altar)
            px, pz = cx, cz - 6
            for dx in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    M.pon(px + dx, y + 1, pz + dz, "smooth_stone", sube=Z.sube(px, pz), pop=t_pedestal + (abs(dx) + abs(dz)) * .05,
                          fuera=t_altar - .3)
        M.pon(cx, y + 3, cz, "fire", sube=Z.sube(cx, cz), pop=t_fuego, age=0, north="false", south="false",
              east="false", west="false", up="false")
        if t_campo is not None:                          # «placed redstone torches»: brotan por el claro, una a una
            for i, (x, z) in enumerate(self.CAMPO):
                M.pon(x, self.alto(x, z) + 1, z, "redstone_torch", sube=Z.sube(x, z), pop=t_campo + i * .22, lit="true")
        if t_tunel is not None:                          # túnel de escalones a cielo abierto hasta los diamantes
            ex, ez = self.ESCALERA
            for i in range(self.PASOS):
                x = ex + i
                piso = self.SUELO - 1 - i
                for z in (ez, ez + 1):
                    for y in range(piso + 1, self.SUELO + 8):      # se cava escalón a escalón, de la boca al fondo
                        b = M.get(x, y, z)
                        if b:
                            b["fuera"] = t_tunel + i * .3
                    M.quita(x, piso, z)
                    M.pon(x, piso, z, "cobblestone", sube=Z.sube(x, z))
                for k, z in enumerate(range(ez + 2, ez + 7)):     # 15-dic v2: pared SUR en terrazas (la cámara mira
                    for y in range(piso + 1 + k, self.SUELO + 8):   # desde el sur y veía solo la boca del túnel)
                        b = M.get(x, y, z)
                        if b:
                            b["fuera"] = t_tunel + i * .3
            fx = ex + self.PASOS
            for z in (ez, ez + 1):                       # el fondo: diamantes
                for y in range(self.SUELO - self.PASOS, self.SUELO + 8):
                    b = M.get(fx, y, z)
                    if b:
                        b["fuera"] = t_tunel + self.PASOS * .3
                M.quita(fx, self.SUELO - self.PASOS - 1, z)
                M.pon(fx, self.SUELO - self.PASOS - 1, z, "diamond_ore", sube=Z.sube(fx, z), pop=t_diamante or t_tunel + 2.6)
                M.pon(fx + 1, self.SUELO - self.PASOS, z, "diamond_ore", sube=Z.sube(fx, z), pop=t_diamante or t_tunel + 2.6)
            if t_grava is not None:                      # «he'd suffocate you»: la grava cae y tapa el túnel desde el fondo
                for i in range(self.PASOS, -1, -1):
                    x = ex + i
                    piso = self.SUELO - 1 - i
                    for z in (ez, ez + 1):
                        for y in range(piso + 1, self.SUELO + 1):
                            M.pon(x, y, z, "gravel", sube=Z.sube(x, z), pop=t_grava + (self.PASOS - i) * .12 + (y - piso) * .03)
        ex, ez = self.ESCALERA
        # 15-dic v2: claro al SUR del altar y a lo largo del túnel (las cámaras miran desde el sur/sureste: antes, troncos y
        # hojas tapaban el túnel, el diamante y la grava)
        tapa = lambda x, z: ((z > cz - 3 and math.hypot(x - cx, z - cz) < 23) or  # noqa: E731
                             (ex - 4 <= x <= ex + self.PASOS + 6 and ez - 6 <= z <= ez + 14))
        sitios = sitios_bosque(self.alto, lambda x, z: math.hypot(x - cx, z - cz) > 9, tapa, 0,
                               n=600, sep=4.5, semilla=9)
        arboles(M, Z, self.alto, sitios, semilla=9)
        matas(M, Z, libre=lambda x, z: math.hypot(x - cx, z - cz) < 4)


# ================================================================================================ EXPO (MINECON 2011, v2)
class Expo:
    """una plaza de convención en un claro: piso de cuarzo y lana, escenario al norte con columnas, y el pedestal de
    la estatua al centro; el pedestal y las alfombras brotan al nombrar MINECON."""
    SUELO = 11
    C = (64, 62)                       # el pedestal (la estatua encima)
    ESCENARIO = (64, 52)
    COLUMNA = (69, 51)                 # la columna este del escenario: detrás de ella se asoma él («hiding behind»)

    def alto(self, x, z):
        n = ruido(x, z, 20, 51) * 3 + ruido(x, z, 7, 52) * 1.2
        d = max(abs(x - 64) / 15, abs(z - 59) / 13)
        k = min(1, max(0, (d - 1) * 3))
        return int(round(self.SUELO * (1 - k) + (self.SUELO - 1 + n) * k))

    def construye(self, M, Z, t_plaza, t_pedestal):
        C.terreno(M, self.alto, Z.sube, 0, 0, N, N, Z.dentro, base=0)
        y = self.SUELO
        R = random.Random(5)
        for x in range(50, 79):                          # el piso de la plaza: cuarzo con franjas de lana, brota en ondas
            for z in range(47, 72):
                if max(abs(x - 64) / 14.5, abs(z - 59) / 12.5) > 1:
                    continue
                M.quita(x, y, z)
                nombre = "quartz_block" if (x + z) % 7 else "smooth_stone"
                if abs(x - 64) <= 1 and z > 54:
                    nombre = "red_wool"                  # la alfombra roja hasta el escenario
                M.pon(x, y, z, nombre, sube=Z.sube(x, z), pop=t_plaza + math.hypot(x - 64, z - 62) * .035)
                for yy in range(y + 1, y + 6):
                    M.quita(x, yy, z)
        ex, ez = self.ESCENARIO
        for x in range(ex - 6, ex + 7):                   # escenario de 1 de alto, lana negra y orilla amarilla
            for z in range(ez - 3, ez + 2):
                borde = z == ez + 1 or abs(x - ex) == 6
                M.pon(x, y + 1, z, "yellow_wool" if borde else "black_wool", sube=Z.sube(x, z),
                      pop=t_plaza + .6 + abs(x - ex) * .03)
        for cx_ in (ex - 5, ex + 5):                      # columnas de cuarzo a los lados
            for yy in range(y + 2, y + 7):
                M.pon(cx_, yy, ez - 1, "quartz_pillar", sube=Z.sube(cx_, ez), pop=t_plaza + .9 + (yy - y) * .08)
        for i, x in enumerate(range(ex - 4, ex + 5, 2)):  # estandartes de lana de colores sobre el escenario
            col = ("lime_wool", "orange_wool", "light_blue_wool", "magenta_wool", "yellow_wool")[i % 5]
            for yy in (y + 5, y + 4):
                M.pon(x, yy, ez - 3, col, sube=Z.sube(x, ez), pop=t_plaza + 1.1 + i * .1)
        px, pz = self.C                                  # el pedestal 3×3 de piedra lisa con remate de cuarzo
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1):
                M.pon(px + dx, y + 1, pz + dz, "smooth_stone", sube=Z.sube(px, pz), pop=t_pedestal + (abs(dx) + abs(dz)) * .05)
                M.pon(px + dx, y + 2, pz + dz, "quartz_slab" if (dx or dz) else "chiseled_quartz_block", sube=Z.sube(px, pz),
                      pop=t_pedestal + .25 + (abs(dx) + abs(dz)) * .05, **({"type": "bottom"} if (dx or dz) else {}))
        for (x, z) in ((52, 49), (76, 49), (52, 69), (76, 69)):   # faroles en las esquinas
            M.pon(x, y + 1, z, "oak_fence", sube=Z.sube(x, z), pop=t_plaza + .8)
            M.pon(x, y + 2, z, "lantern", sube=Z.sube(x, z), pop=t_plaza + .9)
        sitios = sitios_bosque(self.alto, lambda x, z: max(abs(x - 64) / 15, abs(z - 59) / 13) > 1.25, lambda x, z: False, 0,
                               n=500, sep=4.8, semilla=15)
        arboles(M, Z, self.alto, sitios, semilla=15)
        matas(M, Z, libre=lambda x, z: max(abs(x - 64) / 15, abs(z - 59) / 13) < 1.15)


MUNDOS = {"pradera": Pradera, "niebla": Niebla, "costa": Costa, "cueva": Cueva, "casa": Casa, "altar": Altar, "expo": Expo}


def alturas(M, despues=False):
    A = [0] * (N * N)
    for (x, y, z), b in M.B.items():
        if b["nombre"] in PLANTAS or "leaves" in b["nombre"] or b["nombre"] == "water" \
                or (despues and b["fuera"] < BQ.NUNCA / 2):
            continue
        if 0 <= x < N and 0 <= z < N and y + 1 > A[z * N + x]:
            A[z * N + x] = y + 1
    return A


def guarda(nombre, mundo, Z, args, extra=None):
    """arma el mundo entero (para el MAPA) y la zona que brota (para la malla) y guarda los dos."""
    os.makedirs(SAL, exist_ok=True)
    W = MUNDOS[mundo]()
    Mm = BQ.Mundo()
    W.construye(Mm, TODO, **args)
    info = MP.pinta(Mm, os.path.join(SAL, f"{nombre}_mapa.jpg"), 0, 0, N)
    M = BQ.Mundo()
    W.construye(M, Z, **args)
    antorchas = []
    for (x, y, z), b in M.B.items():
        if b["nombre"] in ("torch", "wall_torch", "redstone_torch", "redstone_wall_torch"):
            dy = .9 if "wall" in b["nombre"] else .72
            antorchas.append([x + .5, y + dy, z + .5, round(max(b["sube"], b["pop"]) + .5, 3), round(min(b["fuera"], 999), 3),
                              "redstone" in b["nombre"]])
    ex = dict(mapa=info, antorchas=antorchas, n=N, alturas=alturas(M), alturas_despues=alturas(M, True),
              zona=dict(centro=Z.c, radio=Z.r), suelo=W.SUELO, G=G, hierba=M.hierba, follaje=M.follaje, mundo=mundo)
    ex.update(extra or {})
    BQ.Mundo.guarda(M, SAL, nombre, DR=DR, DP=DP, extra=ex)
    print(nombre, mundo, len(M.B), "bloques")
    return W, M


if __name__ == "__main__":
    import tomas_def                                    # noqa: E402  (qué mundo y con qué tiempos lleva cada toma)
    pedidas = sys.argv[1:] or list(tomas_def.MUNDOS_TOMA)
    for t in pedidas:
        mundo, Z, args = tomas_def.MUNDOS_TOMA[t]()
        guarda(t, mundo, Z, args)
    for v in os.listdir(SAL):                           # las pruebas del 15-dic no van al video
        if v.startswith("_prueba_"):
            os.remove(os.path.join(SAL, v))
