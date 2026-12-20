# -*- coding: utf-8 -*-
"""mc_farlands · los MUNDOS de bloques de las tomas Atlas (Kit Atlas VOXEL, docs/estilo_atlas3d.md §11). Gavilán, 19-dic-2026.
  python videos/mc_farlands/atlas/mundos.py [T1 T3 …]   → atlas/voxel/<toma>.{json,bin,_atlas.png} + <toma>_mapa.jpg
Texturas VIEJAS del propio juego (MC_PACK=programmer_art: el look de Beta 2010-2011, la época de las Far Lands).

LAS FAR LANDS, generador propio (no hay mundo del juego que copiar en voxel): pasado ±12 550 821 el ruido de baja frecuencia del
terreno de Beta se desborda y la DENSIDAD deja de cambiar a lo largo del eje que cruzaste → el terreno sale ESTIRADO en ese eje
(túneles largos y rectos que corren hacia el horizonte) y, visto de frente, la cara es un muro de columnas con franjas de cuevas
que sube hasta el techo del mundo, con agua que sale de los huecos bajo el nivel del mar (minecraft.wiki, Far Lands › Edge Far
Lands / Corner Far Lands / Stack Far Lands). Aquí, en un mapa de 128×128 bloques (un mapa lleno del juego):
  densidad(x, y, z) = perfil(y, z) + .12·ruido(x, y, z)  → en el muro casi no depende de x (estirado), como en el juego.
"""
import math
import os
import random
import sys

import numpy as np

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
PLANTAS = ("short_grass", "poppy", "dandelion", "torch", "wall_torch", "fire")


# ------------------------------------------------------------------------------------------------ ruido
def ruido(x, z, esc, semilla):
    def h(i, j):
        return random.Random(i * 73856093 ^ j * 19349663 ^ semilla).random()
    fx, fz = x / esc, z / esc
    i, j = math.floor(fx), math.floor(fz)
    u, v = fx - i, fz - j
    u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - v) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * v


def _hash3(i, j, k, s):
    h = (i * 73856093) ^ (j * 19349663) ^ (k * 83492791) ^ (s * 2654435761)
    h = (h ^ (h >> 13)) * 1274126177
    return ((h ^ (h >> 16)) & 0xFFFFFF) / float(0xFFFFFF)


def ruido3(X, Y, Z, esc, semilla):
    """ruido de valor 3D suave (numpy; X, Y, Z = rejillas enteras del mismo tamaño), 0..1."""
    esc = np.asarray(esc, float)
    fx, fy, fz = X / esc[0], Y / esc[1], Z / esc[2]
    i, j, k = np.floor(fx).astype(np.int64), np.floor(fy).astype(np.int64), np.floor(fz).astype(np.int64)
    u, v, w = fx - i, fy - j, fz - k
    u, v, w = u * u * (3 - 2 * u), v * v * (3 - 2 * v), w * w * (3 - 2 * w)
    out = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                h = _hash3(i + a, j + b, k + c, semilla)
                out = out + h * (u if a else 1 - u) * (v if b else 1 - v) * (w if c else 1 - w)
    return out


# ------------------------------------------------------------------------------------------------ zona que brota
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


class ZonaGrande(Zona):
    """como Zona, pero la PARED (x < borde) brota en bloques de 16×16 columnas: menos caras escondidas entre grupos (la malla
    de un muro macizo pesa la mitad)."""

    def __init__(self, *a, borde=40, **k):
        super().__init__(*a, **k)
        self.borde = borde

    def sube(self, x, z):
        if x >= self.borde:
            return super().sube(x, z)
        gx, gz = x // 16, z // 16
        d = math.hypot(gx * 16 + 8 - self.f[0], gz * 16 + 8 - self.f[1])
        return round(self.t0 + d / self.vel, 3)


class ZonaMuro(Zona):
    """la pared brota (o vuelve a brotar) en columnas desde el camino hacia los lados: chunks de 8×8, coordenadas REALES."""
    def __init__(self, centro, radio, cx, t0, lado=.012, fondo=.004, borde=46, semilla=1):
        super().__init__(centro, radio, (cx, borde), t0, 1.0, semilla)
        self.cx, self.lado, self.fondo, self.borde = cx, lado, fondo, borde

    def sube(self, x, z):
        gx, gz = x // 8, z // 8
        mx, mz = gx * 8 + 4, gz * 8 + 4
        return round(self.t0 + abs(mx - self.cx) * self.lado + max(0, self.borde - mz) * self.fondo
                     + random.Random(gx * 7919 + gz * 104729 + self.s).random() * .08, 3)


class ZonaCamino(Zona):
    """★ «Walk in a STRAIGHT LINE»: el mundo CARGA por chunks de 8×8 delante del que camina (coordenadas REALES): el frente
    avanza hacia el norte desde z_ini a `vel` bloques/s; los chunks pegados al camino (x = cx) cargan antes que los de los lados
    (frente en cuña, como cuando el juego genera terreno delante de ti)."""
    K = 8

    def __init__(self, centro, radio, cx, z_ini, t0, vel=20.0, lado=.05, semilla=1):
        super().__init__(centro, radio, (cx, z_ini), t0, vel, semilla)
        self.cx, self.z_ini, self.lado = cx, z_ini, lado

    def sube(self, x, z):
        K = self.K
        gx, gz = x // K, z // K
        mx, mz = gx * K + K / 2, gz * K + K / 2
        d = max(0.0, self.z_ini - mz)
        return round(self.t0 + d / self.vel + abs(mx - self.cx) * self.lado
                     + random.Random(gx * 7919 + gz * 104729 + self.s).random() * .1, 3)


TODO = type("Todo", (), {"dentro": staticmethod(lambda x, z: True), "sube": staticmethod(lambda x, z: 0.0),
                         "listo": staticmethod(lambda x, z: 0.0), "c": (64, 64), "r": 999,
                         "radio": staticmethod(lambda x, z: 999)})()


def matas(M, cuantas=.2, libre=lambda x, z: False, semilla=9):
    RF = random.Random(semilla)
    for (x, y, z), b in list(M.B.items()):
        if b["nombre"] != "grass_block" or M.get(x, y + 1, z) is not None or libre(x, z):
            continue
        r = RF.random()
        n = "short_grass" if r < cuantas else ("poppy" if r < cuantas + .012 else ("dandelion" if r < cuantas + .025 else None))
        if n:
            M.pon(x, y + 1, z, n, sube=b["sube"], pop=b["sube"] + DR + .05 + RF.random() * .5)


def arboles(M, Z, alto, sitios, t_extra=.1, semilla=5, abedul=.0, pop=None):
    R = random.Random(semilla)
    for i, (x, z) in enumerate(sitios):
        if Z is not TODO and math.hypot(x + .5 - Z.c[0], z + .5 - Z.c[1]) > Z.radio(x, z) - 3:
            continue
        h = alto(x, z)
        t = (pop if pop is not None else Z.listo(x, z) + t_extra) + R.random() * .35
        (C.abedul if R.random() < abedul else C.roble)(M, x, h + 1, z, t, Z.sube(x, z), alto=R.choice((4, 5, 6)), semilla=i)


def sitios_bosque(alto, dentro_bosque, ocupado, agua, n=900, sep=4.2, semilla=5, x0=2, x1=N - 2):
    RT = random.Random(semilla)
    out = []
    for _ in range(n):
        x, z = RT.randrange(x0, x1), RT.randrange(2, N - 2)
        if ocupado(x, z) or not dentro_bosque(x, z) or alto(x, z) <= agua:
            continue
        if any(math.hypot(x - a, z - b) < sep for a, b in out):
            continue
        out.append((x, z))
    return out


# ================================================================================================ EL BORDE (gancho)
class Borde:
    """Llanura de Beta al ESTE y, desde la línea BORDE hacia el OESTE, la pared de las Far Lands (Edge) hasta el techo.
    El caminante viene del este por un camino de grava hacia el muro (se camina al oeste, como el que lleva años andando)."""
    SUELO = 12
    MAR = 10                          # «nivel del mar» del muro: los huecos por debajo se llenan de agua → cascadas
    BORDE = 46                        # x < BORDE = Far Lands (línea recta: el desborde ocurre en una coordenada exacta)
    TECHO = 84                        # el muro llega al techo (en Beta: y 128 = 2× el mar)
    CAMINO_Z = 66                     # el camino del caminante (este → oeste en el marco del generador)
    NORTE = True                      # en el mapa real: muro al NORTE (z < BORDE), camino x = CAMINO_Z hacia el norte

    def alto(self, x, z):
        n = ruido(x, z, 22, 31) * 5 + ruido(x, z, 8, 32) * 1.6
        h = self.SUELO - 2 + n
        if abs(z - self.CAMINO_Z) < 3:                    # el camino va casi plano
            h = h * .4 + (self.SUELO + 1) * .6
        if x < self.BORDE + 5:                            # al pie del muro el suelo baja un poco (charca de las cascadas)
            h -= (self.BORDE + 5 - x) * .45
        return int(round(h))

    def densidad(self):
        """rejilla (x < BORDE) × (y ≤ TECHO) × z de la densidad de la pared; > 0 = sólido."""
        X, Y, Z = np.meshgrid(np.arange(self.BORDE), np.arange(self.TECHO + 1), np.arange(N), indexing="ij")
        hr = Y / self.TECHO
        col = ruido3(X * 0, Y, Z, (1, 34, 3.6), 7) - .5        # columnas finas y altas (cambian en z, casi nada en y)
        fran = ruido3(X * 0, Y, Z, (1, 2.6, 14), 8) - .5       # ranuras horizontales (cuevas en franjas)
        gran = ruido3(X * 0, Y, Z, (1, 18, 22), 9) - .5        # bóvedas grandes
        estira = ruido3(X, Y, Z, (40, 9, 9), 10) - .5          # lo poco que cambia a lo largo de x (casi todo estirado)
        cima = ruido3(X * 0, Y * 0, Z, (1, 1, 7), 12)          # puntas de altura irregular cerca del techo
        d = (.16 - .34 * hr) + 1.7 * col * (.5 + hr) + 1.0 * fran + .45 * gran + .12 * estira
        d = np.where(Y > self.TECHO * (.78 + .22 * cima), -1, d)
        d = np.where(Y <= 2, 1, d)                              # piso de lecho de roca
        return d

    def construye(self, M, Z, t_muro=None, muro_vel=.03, sin_muro=False, camino=True, parte="todo", t_anios=None,
                  anios_vel=.035, t_casc=None):
        """t_muro = cuándo empieza a SUBIR el muro (bloques de abajo hacia arriba); None = ya estaba (brota con la zona).
        parte: 'todo' | 'suelo' (llanura, camino, charca, árboles) | 'muro' (la pared y sus cascadas, en su propio archivo
        para hundirla y volverla a brotar). t_anios: ★ «fourteen and a half YEARS later» → una fila de árboles crece a cada
        lado del camino, de sur a norte, detrás del caminante. t_casc: cuándo empiezan a caer las cascadas."""
        if parte in ("todo", "muro") and not sin_muro:
            self.muro(M, Z, t_muro, muro_vel, t_casc)
        if parte == "muro":
            return
        C.terreno(M, self.alto, Z.sube, self.BORDE, 0, N - self.BORDE, N, Z.dentro, base=0)
        R = random.Random(4)
        if camino:
            for x in range(self.BORDE, N):
                for z in range(self.CAMINO_Z - 1, self.CAMINO_Z + 1):
                    if not Z.dentro(x, z):
                        continue
                    h = self.alto(x, z)
                    if M.get(x, h, z):
                        M.quita(x, h, z)
                        M.pon(x, h, z, "gravel" if R.random() < .88 else "cobblestone", sube=Z.sube(x, z))
        # charca al pie del muro (adonde caen las cascadas)
        for x in range(self.BORDE, self.BORDE + 6):
            for z in range(N):
                if not Z.dentro(x, z):
                    continue
                h = self.alto(x, z)
                for y in range(h + 1, self.MAR + 1):
                    M.pon(x, y, z, "water", sube=Z.sube(x, z), level=0)
        anios = []
        if t_anios is not None:
            RA = random.Random(23)
            for x in range(self.BORDE + 12, N - 6, 7):
                for lado in (-1, 1):
                    xx, zz = x + RA.randint(-1, 1), self.CAMINO_Z + lado * RA.choice((5, 6, 7))
                    if Z.dentro(xx, zz):
                        anios.append((xx, zz))
            RT = random.Random(24)
            for i, (x, z) in enumerate(anios):
                h = self.alto(x, z)
                t = round(t_anios + (N - 6 - x) * anios_vel + RT.random() * .25, 3)
                C.roble(M, x, h + 1, z, t, Z.sube(x, z), alto=RT.choice((4, 5, 6)), semilla=100 + i)
        cl = getattr(self, "CLARO", None)                 # (x0, x1, z0, z1) sin árboles ni matas (la llegada de T9b)
        en_claro = lambda x, z: cl is not None and cl[0] <= x < cl[1] and cl[2] <= z < cl[3]  # noqa: E731
        ocupado = lambda x, z: abs(z - self.CAMINO_Z) < 4 or x < self.BORDE + 8 or en_claro(x, z) or any(  # noqa: E731
            abs(x - a) < 4 and abs(z - b) < 4 for a, b in anios)
        bosque = lambda x, z: ruido(x, z, 14, 40) > .55 or random.Random(x * 31 + z).random() < .03  # noqa: E731
        arboles(M, Z, self.alto, sitios_bosque(self.alto, bosque, ocupado, self.MAR, sep=4.6, x0=self.BORDE + 8), semilla=5)
        matas(M, libre=lambda x, z: abs(z - self.CAMINO_Z) < 2 or x < self.BORDE or en_claro(x, z))

    def muro(self, M, Z, t_muro, vel, t_casc=None):
        d = self.densidad()
        R = random.Random(11)
        sol = d > 0
        nx, ny, nz = sol.shape
        for x in range(nx):
            for z in range(nz):
                if not Z.dentro(x, z):
                    continue
                ts = Z.sube(x, z)
                col = sol[x, :, z]
                prof = 0                                          # sólidos seguidos por encima (de arriba abajo)
                profs = [0] * ny
                for y in range(ny - 1, -1, -1):
                    prof = prof + 1 if col[y] else 0
                    profs[y] = prof
                for y in range(ny):
                    if col[y]:
                        if profs[y] == 1 and y > 3:
                            n = "grass_block" if R.random() < .95 else "sand"
                        elif profs[y] <= 3 and y > 3:
                            n = "dirt"
                        elif y <= 1:
                            n = "bedrock"
                        else:
                            r = R.random()
                            n = "stone" if r > .07 else ("gravel" if r < .03 else ("coal_ore" if r < .055 else "dirt"))
                        # tiempos CUANTIZADOS (banda de 3 filas × grupo de G×G columnas): vecinos con el mismo pop se
                        # tapan entre sí y la cara interna no se exporta (con un pop por bloque el .bin pesaba 327 MB)
                        pop = -BQ.NUNCA if t_muro is None else round(
                            t_muro + (y // 3) * 3 * vel + random.Random(x // G * 7919 + z // G * 104729).random() * .1, 3)
                        M.pon(x, y, z, n, sube=ts, pop=pop, snowy="false", axis="y")
                    elif y <= self.MAR and y > 2:
                        # agua en los huecos bajo el mar: SOLO los que dan a la cara (x cerca del borde) → la vemos salir
                        if x >= self.BORDE - 6:
                            pop = -BQ.NUNCA if t_muro is None else round(t_muro + (y // 3) * 3 * vel + .3, 3)
                            M.pon(x, y, z, "water", sube=ts, pop=pop, level=0)
        # cascadas: de los huecos de la cara que están sobre el mar cae agua hasta la charca
        caras = [(z, y) for z in range(nz) for y in range(self.MAR + 3, ny - 6)
                 if not sol[nx - 1, y, z] and sol[nx - 1, y - 1, z] and Z.dentro(nx - 1, z)]
        R.shuffle(caras)
        hechas = []
        self.cascadas = []                                # [(x real, y del hueco, z real de la cara)] para la cámara
        for z, y in caras:
            if len(hechas) >= 9 or any(abs(z - z2) < 7 for z2 in hechas) or abs(z - self.CAMINO_Z) < getattr(self, "SIN_CASC", 0):
                continue
            hechas.append(z)
            self.cascadas.append((z, y, nx - 1) if self.NORTE else (nx - 1, y, z))
            for yy in range(y, max(self.alto(self.BORDE, z), self.MAR), -1):      # la charca (suelo) pone lo de abajo
                for xx, zz in (((nx - 1, z), (nx, z), (nx - 1, z + 1), (nx, z + 1)) if yy < y else ((nx - 1, z), (nx - 1, z + 1))):
                    if M.get(xx, yy, zz) is None and (yy == y or zz == z or not sol[min(xx, nx - 1), yy, min(zz, nz - 1)]):
                        pop = (-BQ.NUNCA if t_muro is None else round(
                            (t_casc if t_casc is not None else t_muro + (ny - 1) * vel + .4) + (y - yy) * .05, 3))
                        M.pon(xx, yy, zz, "water", sube=Z.sube(xx, zz), pop=pop, level=0)


class Ruido:
    """T2 (ruido_1-9, una toma seguida): cómo Minecraft arma el mundo y por qué se rompe. Coordenadas REALES (norte arriba).
    Sur (z ≥ 46): llanura de Infdev. Norte (z < 46, x ≥ 30): el Edge (misma densidad que Borde, estirada a lo largo de z).
    Esquina NO (x < 30, z < 46): el Stack (capas de tierra apiladas). Cada pieza va en su propio archivo (parte=…):
      suelo  · la llanura (brota radial)
      hojas  · ★ «SIXTEEN LAYERS… octaves, STACKED»: 16 láminas de ruido en lana gris (blanco = alto, negro = bajo)
      cubo   · ★ «every POINT… STONE, or AIR?»: un plano barre un cubo flotante; cada celda queda piedra o se va (vidrio)
      barras · ★ «the further you walk, the BIGGER the numbers… a hard CEILING»: columnas que crecen hacia el norte y se
               aplastan contra un techo de bedrock
      borde  · ★ «the same noise REPEATS, STRETCHED in one direction FOREVER»: el perfil de la frontera se copia hacia el norte
               (extrusión); «SWISS CHEESE»: se abren agujeros; «long dark TUNNELS»: antorchas; «trees on the RIM»
      pila   · ★ «LAYERS of land PILED on top of each other»: 6 capas caen del cielo (hondo < 0); 2 inundadas; «ABYSS»: un pozo
      relleno· ★ «the whole world into SOLID STONE»: pilares de chunk de piedra llenan el aire del sur, de norte a sur
    """
    SUELO = 12
    MAR = 10
    BORDE = 46                     # z < BORDE: Far Lands
    ESQ = 30                       # x < ESQ (y z < BORDE): el Stack
    TECHO = 84
    NORTE = False
    HOJAS = (96, 96, 18)           # centro y medio lado de las láminas / el cubo
    BARRA_X = 70
    REGLA = (63, 49)               # la regla de alturas, frente a la cara del Edge

    def alto(self, x, z):
        return int(round(self.SUELO - 2 + ruido(x, z, 22, 31) * 6 + ruido(x, z, 8, 32) * 1.8))

    def densidad(self):
        if not hasattr(self, "_d"):
            self._d = Borde().densidad()               # (z, y, x): estirada a lo largo de z (el eje que se desbordó)
        return self._d

    def construye(self, M, Z, parte="suelo", T=None):
        T = T or {}
        getattr(self, "_" + parte)(M, Z, T)

    # ---------------------------------------------------------------------------------------------------------- piezas
    def _todo(self, M, Z, T):                          # para el MAPA: la llanura y las Far Lands ya hechas
        self._suelo(M, Z, T)
        self._borde(M, Z, T)
        self._pila(M, Z, T)

    def _suelo(self, M, Z, T):
        dentro = lambda x, z: Z.dentro(x, z) and z >= self.BORDE  # noqa: E731
        C.terreno(M, self.alto, Z.sube, 0, self.BORDE, N, N - self.BORDE, dentro, base=0)
        ocupado = lambda x, z: abs(x - self.BARRA_X) < 4 or (abs(x - self.HOJAS[0]) < self.HOJAS[2] + 3  # noqa: E731
                                                             and abs(z - self.HOJAS[1]) < self.HOJAS[2] + 3) or z < self.BORDE + 4
        bosque = lambda x, z: ruido(x, z, 14, 40) > .6 or random.Random(x * 31 + z).random() < .02  # noqa: E731
        arboles(M, Z, self.alto, sitios_bosque(self.alto, bosque, ocupado, self.MAR, sep=4.6), semilla=5)
        matas(M, cuantas=.15)

    def _hojas(self, M, Z, T):
        cx, cz, r = self.HOJAS
        lana = ("black_wool", "gray_wool", "light_gray_wool", "white_wool")
        for i in range(16):
            esc = 40 / (1.6 ** (i / 2))                 # de grano grueso (abajo) a fino (arriba)
            y = 22 + i * 2
            t = round(T["t_hojas"] + i * T.get("hojas_paso", .12), 3)
            for x in range(cx - r, cx + r):
                for z in range(cz - r, cz + r):
                    v = ruido(x, z, esc, 50 + i)
                    M.pon(x, y, z, lana[min(3, int(v * 4))], sube=-BQ.NUNCA / 4, pop=t, fuera=T["t_hojas_fin"])

    def _cubo(self, M, Z, T):
        cx, cz, r = self.HOJAS
        y0, y1 = 16, 42
        X, Y, Zz = np.meshgrid(np.arange(cx - r, cx + r), np.arange(y0, y1), np.arange(cz - r, cz + r), indexing="ij")
        h = 24 + 8 * (ruido3(X, Y * 0, Zz, (20, 1, 20), 61) - .5) * 2
        d = (h - Y) / 6 + (ruido3(X, Y, Zz, (9, 7, 9), 62) - .5) * 1.4
        for (i, j, k), v in np.ndenumerate(d):
            x, y, z = int(X[i, j, k]), int(Y[i, j, k]), int(Zz[i, j, k])
            t = round(T["t_cubo"] + (y1 - 1 - y) * T.get("cubo_paso", .12), 3)
            if v > 0:
                arriba = d[i, j + 1, k] if j + 1 < d.shape[1] else -1
                n = "grass_block" if arriba <= 0 else "stone"
                M.pon(x, y, z, n, sube=-BQ.NUNCA / 4, pop=t, fuera=T["t_cubo_fin"], snowy="false")
            else:
                M.pon(x, y, z, "glass", sube=-BQ.NUNCA / 4, pop=t, fuera=round(t + .3, 3))

    def _barras(self, M, Z, T):
        x0 = self.BARRA_X
        techo = T.get("techo_y", 40)
        for k, z in enumerate(range(118, self.BORDE + 8, -4)):
            base = self.alto(x0, z) + 1
            alto = int(3 + (118 - z) * .75)
            tz = T["t_barras"] + k * T.get("barras_paso", .3)
            for y in range(base, min(base + alto, techo)):
                for dx in (0, 1):
                    for dz in (0, 1):
                        M.pon(x0 + dx, y, z + dz, "gold_block", sube=-BQ.NUNCA / 4,
                              pop=round(tz + (y - base) // 3 * .05, 3), fuera=T["t_barras_fin"])
        # las FRONTERAS (★ «blocks from the CENTER» / «BOTH directions» / «all THREE directions»): líneas de piedra luminosa
        # que se dibujan donde el número se desborda: z (a lo largo del muro), luego x (la esquina) y luego y (hacia arriba)
        fin = T["t_relleno"]
        xl = self.ESQ - 1
        puestas = set()
        for x in range(N - 1, xl - 1, -1):
            y = self.alto(x, self.BORDE) + 1
            puestas.add((x, y, self.BORDE))
            M.pon(x, y, self.BORDE, "glowstone", sube=-BQ.NUNCA / 4, pop=round(T["t_lin_z"] + (N - 1 - x) * .012, 3), fuera=fin)
        for x in range(xl - 1, -1, -1):
            y = self.alto(x, self.BORDE) + 1
            puestas.add((x, y, self.BORDE))
            M.pon(x, y, self.BORDE, "glowstone", sube=-BQ.NUNCA / 4, pop=round(T["t_lin_x"] + (xl - x) * .03, 3), fuera=fin)
        for z in range(self.BORDE - 1, -1, -1):
            M.pon(xl, 1, z, "glowstone", sube=-BQ.NUNCA / 4, pop=round(T["t_lin_x"] + (self.BORDE - 1 - z) * .02, 3), fuera=fin)
        y0 = self.alto(xl, self.BORDE) + 2
        for y in range(y0, self.TECHO + 1):
            M.pon(xl, y, self.BORDE, "glowstone", sube=-BQ.NUNCA / 4, pop=round(T["t_lin_y"] + (y - y0) * .014, 3), fuera=fin)
        # ★ «from the TOP of the map all the way DOWN to BEDROCK»: una regla de lana blanca y negra (tramos de 4) baja del techo
        # del mundo al suelo frente a la cara
        rx, rz = self.REGLA
        yb = self.alto(rx, rz)
        for y in range(self.TECHO, yb, -1):
            M.pon(rx, y, rz, "white_wool" if (y // 4) % 2 else "black_wool", sube=-BQ.NUNCA / 4,
                  pop=round(T["t_regla"] + (self.TECHO - y) * T.get("regla_paso", .024), 3),
                  fuera=round(T.get("t_antorchas", fin) - .2, 3) if T.get("t_antorchas") else fin)   # se va al acabar su frase
        for x in range(x0 - 3, x0 + 5):                 # el techo: una losa de bedrock encima de toda la fila
            for z in range(self.BORDE + 6, 122):
                M.pon(x, techo, z, "bedrock", sube=-BQ.NUNCA / 4, pop=round(T["t_techo"] + (122 - z) * .006, 3),
                      fuera=T["t_barras_fin"])

    def _borde(self, M, Z, T):
        d = self.densidad()
        sol = d > 0
        nz, ny, nx = sol.shape
        R = random.Random(11)
        ext, vel = T["t_ext"], T.get("ext_paso", .065)
        perfil = T["t_perfil"]
        # «SWISS CHEESE»: agujeros de 2×2 que atraviesan la pared entera (al abrirse se ve el cielo del otro lado)
        RQ = random.Random(77)
        cand = [(x, y) for x in range(42, 122) for y in range(18, 70)
                if sol[nz - 1, y:y + 2, x:x + 2].all() and sol[nz - 1, y - 1, x:x + 2].all()]
        RQ.shuffle(cand)
        self.quesos = []
        for x, y in cand:
            if len(self.quesos) >= 18:
                break
            if all(abs(x - a) >= 7 or abs(y - b) >= 7 for a, b in self.quesos):
                self.quesos.append((x, y))
        hueco = {}
        for i, (qx, qy) in enumerate(self.quesos):
            for dx in (0, 1):
                for dy in (0, 1):
                    hueco[(qx + dx, qy + dy)] = round(T["t_queso"] + i * .08, 3)
        for z in range(nz):
            for x in range(self.ESQ, nx):
                col = sol[z, :, x]
                prof, profs = 0, [0] * ny
                for y in range(ny - 1, -1, -1):
                    prof = prof + 1 if col[y] else 0
                    profs[y] = prof
                if z == nz - 1:
                    tz = round(perfil + (x % 8 == 0) * 0, 3)
                else:
                    tz = round(ext + ((nz - 2 - z) // 3) * 3 * vel + random.Random(x // G * 7919 + z // 3).random() * .05, 3)
                for y in range(ny):
                    if col[y]:
                        if profs[y] == 1 and y > 3:
                            n = "grass_block" if R.random() < .95 else "sand"
                        elif profs[y] <= 3 and y > 3:
                            n = "dirt"
                        elif y <= 1:
                            n = "bedrock"
                        else:
                            r = R.random()
                            n = "stone" if r > .07 else ("gravel" if r < .03 else ("coal_ore" if r < .055 else "dirt"))
                        pop = round(tz + (y // 3) * .012, 3) if z == nz - 1 else tz
                        fuera = hueco.get((x, y), BQ.NUNCA)
                        M.pon(x, y, z, n, sube=-BQ.NUNCA / 4, pop=pop, fuera=fuera, snowy="false", axis="y")
                    elif 2 < y <= self.MAR and z >= nz - 8:
                        M.pon(x, y, z, "water", sube=-BQ.NUNCA / 4, pop=round(tz + .2, 3), level=0)
        # el túnel: la corrida de aire más larga desde la cara hacia el norte, a media altura, cerca del centro
        mejor = (0, None)
        for x in range(56, 96):
            for y in range(22, 56):
                if sol[nz - 1, y, x] or not sol[nz - 1, y - 1, x]:
                    continue
                k = 0
                while k < nz - 1 and not sol[nz - 1 - k, y, x] and sol[nz - 1 - k, y - 1, x]:
                    k += 1
                if k > mejor[0]:
                    mejor = (k, (x, y))
        self.tunel = None
        if mejor[1]:
            x, y = mejor[1]
            self.tunel = (x, y, mejor[0])
            for i, k in enumerate(range(2, mejor[0], 5)):
                M.pon(x, y, nz - 1 - k, "torch", sube=-BQ.NUNCA / 4, pop=round(T["t_antorchas"] + i * .22, 3))
        # árboles en la orilla de arriba
        self.orilla = []
        RT = random.Random(31)
        for i, x in enumerate(range(self.ESQ + 4, nx - 4, 6)):
            z = nz - 1 - RT.randint(1, 4)
            col = np.nonzero(sol[z, :, x])[0]
            if not len(col) or col[-1] < 50:
                continue
            ytop = int(col[-1])
            self.orilla.append((x, ytop, z))
            C.roble(M, x, ytop + 1, z, round(T["t_orilla"] + i * .07, 3), -BQ.NUNCA / 4, alto=RT.choice((4, 5)), semilla=300 + i)

    def _pila(self, M, Z, T):
        R = random.Random(21)
        self.capas_pila = []
        inund = T.get("inundadas", (1, 4))
        pozo = T.get("pozo", (15, 22, 5.5))
        for i in range(6):
            base = 3 + i * 13
            ts = round(T["t_pila"] + i * T.get("pila_paso", .42), 3)
            self.capas_pila.append(base)
            for x in range(0, self.ESQ - 1):            # x = ESQ − 1 libre: ahí corre la línea de la frontera x
                for z in range(0, self.BORDE):
                    if not Z.dentro(x, z):
                        continue
                    fondo = base + int(ruido(x, z, 9, 70 + i) * 3)
                    tope = base + 5 + int(ruido(x, z, 12, 80 + i) * 4 + ruido(x, z, 4, 90 + i) * 2)
                    if ruido(x, z, 6, 100 + i) > .78:               # bocados: la capa no es lisa
                        tope -= 3
                    en_pozo = math.hypot(x - pozo[0], z - pozo[1]) < pozo[2]
                    for y in range(fondo, tope + 1):
                        n = "grass_block" if y == tope else ("dirt" if y > tope - 3 else "stone")
                        fu = round(T["t_pozo"] + (self.TECHO - y) * .012, 3) if en_pozo else BQ.NUNCA
                        M.pon(x, y, z, n, sube=ts, pop=-BQ.NUNCA, fuera=fu, snowy="false")
                    if i in inund and 1 < x < self.ESQ - 3 and 1 < z < self.BORDE - 2:
                        for y in range(tope + 1, base + 10):
                            fu = round(T["t_pozo"] + (self.TECHO - y) * .012, 3) if en_pozo else BQ.NUNCA
                            M.pon(x, y, z, "water", sube=ts, pop=round(T["t_agua"] + i * .1, 3), fuera=fu, level=0)
        for x in range(0, self.ESQ - 1):                        # el fondo del pozo: obsidiana (lo más hondo que se ve)
            for z in range(0, self.BORDE):
                if math.hypot(x - pozo[0], z - pozo[1]) < pozo[2] + .5:
                    for y in (0, 1):
                        M.pon(x, y, z, "obsidian", sube=round(T["t_pila"], 3), pop=-BQ.NUNCA)

    def _relleno(self, M, Z, T):
        hasta = T.get("relleno_y", 50)
        z0 = self.BORDE
        for gx in range(0, N // 8):
            for gz in range(z0 // 8, N // 8):
                t = round(T["t_relleno"] + (gz * 8 - z0) * T.get("relleno_paso", .02) + abs(gx * 8 + 4 - 64) * .004
                          + random.Random(gx * 31 + gz).random() * .08, 3)
                for x in range(gx * 8, gx * 8 + 8):
                    for z in range(max(gz * 8, z0), gz * 8 + 8):
                        if not Z.dentro(x, z):
                            continue
                        h = self.alto(x, z)
                        for y in range(h + 1, hasta):
                            M.pon(x, y, z, "stone", sube=-BQ.NUNCA / 4, pop=t)




# ------------------------------------------------------------------------------------------------ marco girado
# U20 (giro de cámara ≤ ±35°, norte arriba): el muro no puede quedar al oeste de un caminante que la cámara sigue por la espalda.
class Cima:
    """T5 · «The Far Lands BEHAVE wrong»: ARRIBA de las Far Lands, en medio de ellas (no frente al muro como T1/T2). Todo el
    mapa es Far Lands ESTIRADAS a lo largo de z (norte-sur): mirando al norte, cañones y túneles rectos hasta el horizonte;
    desde arriba, el mapa sale a rayas. Bajo el «mar» (MAR) toda cueva está INUNDADA (calamares) y de los techos de los
    cañones cae arena y grava a la vez (★ el lag)."""
    MAR = 24
    TECHO = 72
    SUELO = 24
    NORTE = False

    def densidad(self):
        X, Y, Z = np.meshgrid(np.arange(N), np.arange(self.TECHO + 1), np.arange(N), indexing="ij")
        hr = Y / self.TECHO
        col = ruido3(X, Y, Z * 0, (3.4, 30, 1), 21) - .5         # columnas finas (cambian en x, casi nada en y)
        fran = ruido3(X, Y, Z * 0, (12, 2.8, 1), 22) - .5         # repisas horizontales (cuevas en franjas)
        gran = ruido3(X, Y, Z * 0, (20, 16, 1), 23) - .5          # cañones grandes
        estira = ruido3(X, Y, Z, (9, 9, 46), 24) - .5             # lo poco que cambia a lo largo de z
        cima = ruido3(X, Y * 0, Z, (6, 1, 30), 25)
        d = (.2 - .36 * hr) + 1.6 * col * (.5 + hr) + .95 * fran + .5 * gran + .14 * estira
        d = np.where(Y > self.TECHO * (.74 + .26 * cima), -1, d)
        d = np.where(Y <= 2, 1, d)
        return d                                                   # [x, y, z]

    def construye(self, M, Z, parte="suelo", T=None):
        T = T or {}
        d = self.densidad()
        sol = d > 0
        R = random.Random(41)
        self.calamares, self.rayo, self.cuevas = [], None, []
        alto_max = -1
        for x in range(N):
            for z in range(N):
                if not Z.dentro(x, z):
                    continue
                col = sol[x, :, z]
                ny = len(col)
                prof, profs = 0, [0] * ny
                for y in range(ny - 1, -1, -1):
                    prof = prof + 1 if col[y] else 0
                    profs[y] = prof
                top = max([y for y in range(ny) if col[y]], default=0)
                if parte == "todo":                                # el MAPA: solo lo de arriba de cada columna
                    ys = [top] + ([y for y in range(top + 1, self.MAR + 1)] if top < self.MAR else [])
                else:
                    ys = range(ny)
                for y in ys:
                    if col[y]:
                        if parte == "arena":
                            continue
                        if profs[y] == 1 and y > 3:
                            n = "grass_block" if y > self.MAR else ("sand" if R.random() < .6 else "gravel")
                        elif profs[y] <= 3 and y > 3:
                            n = "dirt" if y > self.MAR else "sand"
                        elif y <= 1:
                            n = "bedrock"
                        else:
                            r = R.random()
                            n = "stone" if r > .07 else ("gravel" if r < .03 else ("coal_ore" if r < .055 else "dirt"))
                        M.pon(x, y, z, n, sube=Z.sube(x, z), snowy="false", axis="y")
                    elif y <= self.MAR and parte != "arena":
                        M.pon(x, y, z, "water", sube=Z.sube(x, z))
                        if y == self.MAR - 1 and not col[self.MAR] and 30 < z < 100 and R.random() < .02:
                            self.calamares.append((x, y - 1.2, z))
                if top > alto_max and 40 < x < 88 and 40 < z < 70 and col[top]:
                    alto_max, self.rayo = top, (x, top, z)
                # ★ «thousands of blocks of SAND and GRAVEL, all falling at the same time»: bajo cada techo de cañón
                # (aire con roca encima), por encima del mar: el bloque cae desde DENTRO de la roca (H más arriba) y
                # aterriza en el piso
                if parte == "arena":
                    H = T.get("arena_alto", 14)
                    for y in range(self.MAR + 1, ny - H - 1):
                        if col[y] and not col[y + 1] and col[y + 1 + H] and not col[y + 1:y + 1 + min(5, H)].any():
                            if R.random() < T.get("arena_dens", .5):
                                t = round(T["t_arena"] + R.random() * T.get("arena_dur", 2.2), 3)
                                M.pon(x, y + 1, z, "sand" if R.random() < .55 else "gravel", sube=t)
                                if R.random() < .35 and not col[y + 2]:
                                    M.pon(x, y + 2, z, "sand" if R.random() < .55 else "gravel", sube=round(t + .25, 3))
        self.cuevas = []


# Los generadores piensan en SU marco (muro en x < BORDE, camino hacia −x); con NORTE = True todo se escribe con x↔z: el muro
# queda al NORTE (z < BORDE) y el caminante avanza hacia el norte (cámara detrás, giro ≈ 0). Las Zonas y las tomas van en
# coordenadas REALES; el adaptador las traduce.
class Lejos:
    """T6 · lo que pasa MÁS LEJOS: al suroeste una llanura de «32 millones» (bloques que no existen: Steve cae a través de
    ellos; la luz se apaga); al norte, las FARTHER LANDS (una pared con los rasgos 3 veces más grandes que las Far Lands, que
    brota del centro hacia los lados); al sureste el NETHER: una alfombra del mundo normal de 8×8 parcelas que se encoge a una
    sola parcela de netherrack (★ «eight times SMALLER»), un mar de lava con islas y dos portales de obsidiana."""
    SUELO = 12
    MAR = 8                         # la lava del Nether
    TECHO = 84
    PARED = (24, 40)                # z de la pared de las Farther Lands (fondo, cara)
    LLANO = (8, 60, 66, 122)        # x0, x1, z0, z1 de la llanura de 32 millones
    NETHER = (68, 124, 60, 124)
    ALF = (72, 66, 6)               # alfombra: esquina (x, z) y lado de una parcela (8×8 parcelas)
    PORTAL1 = (86, 84)              # esquina oeste del marco (x) y z del portal que lleva a las Far Lands
    PORTAL2 = (106, 108)
    NORTE = False

    def densidad(self):
        z0, z1 = self.PARED
        X, Y, Z = np.meshgrid(np.arange(N), np.arange(self.TECHO + 1), np.arange(z0, z1 + 1), indexing="ij")
        hr = Y / self.TECHO
        col = ruido3(X, Y, Z * 0, (10, 90, 1), 51) - .5           # los mismos rasgos que las Far Lands, 3 veces más grandes
        fran = ruido3(X, Y, Z * 0, (36, 8.4, 1), 52) - .5
        gran = ruido3(X, Y, Z * 0, (60, 48, 1), 53) - .5
        cima = ruido3(X, Y * 0, Z * 0, (14, 1, 1), 54)
        d = (.16 - .34 * hr) + 1.7 * col * (.5 + hr) + 1.0 * fran + .45 * gran
        d = np.where(Y > self.TECHO * (.8 + .2 * cima), -1, d)
        d = np.where(Y <= 2, 1, d)
        return d                                                   # [x, y, z − z0]

    def alto(self, x, z):
        return int(round(self.SUELO + ruido(x, z, 18, 61) * 2.2 - 1))

    def construye(self, M, Z, parte="todo", T=None):
        T = T or {}
        NU = -BQ.NUNCA / 4
        R = random.Random(61)
        x0, x1, z0, z1 = self.LLANO
        tl = T.get("t_llano", 0)
        self.antorchas = []
        for x in range(x0, x1):                                    # la llanura de 32 millones (brota en círculo)
            for z in range(z0, z1):
                h = self.alto(x, z)
                su = round(tl + math.hypot(x - 34, z - 100) * .02 + R.random() * .05, 3)
                for y in range(max(0, h - 3), h + 1):
                    M.pon(x, y, z, "grass_block" if y == h else "dirt", sube=su, snowy="false")
                if R.random() < .05 and abs(x - 34) > 3:
                    M.pon(x, h + 1, z, "short_grass", sube=su)
        for i, (x, z) in enumerate([(22, 98), (30, 90), (42, 92), (48, 104), (26, 110), (40, 116)]):
            h = self.alto(x, z)
            M.pon(x, h + 1, z, "torch", sube=NU, pop=round(T.get("t_antorchas", 0) + i * .12, 3))
            self.antorchas.append((x, h + 1, z))
        # LAS FARTHER LANDS: brotan del centro hacia los lados (anillos de 4×4), la cara primero
        d = self.densidad()
        sol = d > 0
        pz0, pz1 = self.PARED
        tf = T.get("t_farther", 0)
        for x in range(N):
            for z in range(pz0, pz1 + 1):
                col = sol[x, :, z - pz0]
                prof = 0
                for y in range(self.TECHO, -1, -1):
                    if not col[y]:
                        prof = 0
                        continue
                    prof += 1
                    if z < pz1 and all(sol[x, y, k - pz0] for k in (z - 1, z + 1) if pz0 <= k <= pz1) \
                            and 0 < x < N - 1 and sol[x - 1, y, z - pz0] and sol[x + 1, y, z - pz0] \
                            and y < self.TECHO and col[y + 1] and y > 0 and col[y - 1]:
                        continue                                    # el interior macizo no se ve nunca: fuera
                    n = "grass_block" if prof == 1 and y > 3 else ("dirt" if prof <= 3 and y > 3 else
                                                                   ("bedrock" if y <= 1 else "stone"))
                    anillo = math.hypot((x - 64) // 4, (y - 30) // 4)
                    M.pon(x, y, z, n, sube=NU, pop=round(tf + anillo * T.get("farther_paso", .07) + (pz1 - z) * .01, 3),
                          snowy="false")
        # EL NETHER: lava con islas de netherrack (brota tras la alfombra)
        nx0, nx1, nz0, nz1 = self.NETHER
        tn = T.get("t_nether", 0)
        for x in range(nx0, nx1):
            for z in range(nz0, nz1):
                su = round(tn + math.hypot(x - 96, z - 92) * .012 + R.random() * .04, 3)
                isla = ruido(x, z, 9, 71) * 7 - 2.6
                for (px, pz) in (self.PORTAL1, self.PORTAL2):        # bajo cada portal, una isla segura
                    isla = max(isla, 4.5 - .55 * math.hypot(x - px - 2, z - pz))
                if isla > 0:
                    for y in range(4, self.MAR + 1 + int(isla)):
                        M.pon(x, y, z, "netherrack" if R.random() > .04 else "nether_quartz_ore", sube=su)
                else:
                    M.pon(x, self.MAR, z, "lava", sube=su)
        # LA ALFOMBRA del mundo normal: 8×8 parcelas de pasto; en «smaller» se van todas menos la de la esquina, que se
        # vuelve netherrack (8 bloques de aquí = 1 del Nether)
        ax, az, L = self.ALF
        ta, ts = T.get("t_alfombra", 0), T.get("t_chico", 0)
        for i in range(8 * L if parte != "todo" else 0):    # el MAPA no lleva la alfombra (se veía al encogerse)
            for j in range(8 * L):
                x, z = ax + i, az + j
                pasto = "grass_block" if (i // L + j // L) % 2 == 0 else "lime_wool"   # tablero: se cuentan las 8×8 parcelas
                if i < L and j < L:
                    M.pon(x, self.SUELO + 4, z, pasto, sube=round(ta + (i + j) * .01, 3), fuera=round(ts + 1.6, 3),
                          **({"snowy": "false"} if pasto == "grass_block" else {}))
                    M.pon(x, self.SUELO + 5, z, "netherrack", sube=NU, pop=round(ts + .95 + (i + j) * .02, 3))   # sobre el pasto
                    for y in range(self.MAR + 1, self.SUELO + 4):   # (sin pisar el pasto de la parcela)      # la parcela de netherrack queda sobre su columna
                        M.pon(x, y, z, "netherrack", sube=NU, pop=round(ts + 1.6 + (self.SUELO + 5 - y) * .04, 3))
                else:
                    k = max(i // L, j // L)                    # se encoge de fuera hacia la esquina, un anillo cada .14 s
                    M.pon(x, self.SUELO + 4, z, pasto, sube=round(ta + (i + j) * .01, 3),
                          fuera=round(ts + (7 - k) * .14 + R.random() * .03, 3),     # el anillo de FUERA primero
                          **({"snowy": "false"} if pasto == "grass_block" else {}))
        # LOS DOS PORTALES (marco de obsidiana 6×7, hueco 4×5 de portal morado, orientado este-oeste: se cruza hacia el norte)
        for (px, pz), tp in ((self.PORTAL1, T.get("t_portal1", 0)), (self.PORTAL2, T.get("t_portal2", 0))):
            y0 = self.MAR + 4
            for i in range(6):
                for j in range(7):
                    borde = i in (0, 5) or j in (0, 6)
                    M.pon(px + i, y0 + j, pz, "obsidian" if borde else "nether_portal", sube=NU,
                          pop=round(tp + j * .05 + (0 if borde else .45), 3), **({} if borde else {"axis": "x"}))


class Oeste:
    """T7 · Kurt y Wolfie: la casa del let's play al ESTE, un camino de grava hacia el OESTE (izquierda del cuadro, con el norte
    arriba), un lobo salvaje a medio camino, retoños que crecen en el «time-lapse» de las 800 horas y un poste con antorcha
    cada 8 bloques (★ «episode after episode»)."""
    SUELO = 12
    CZ = 70                          # z del camino
    CASA = (106, 59)
    NORTE = False

    def alto(self, x, z):
        h = self.SUELO + ruido(x, z, 20, 81) * 3 + ruido(x, z, 7, 82) * 1.2 - 1.5
        d = abs(z - self.CZ)                                      # 19-dic: el camino PLANO (antes escalones de 1 bloque)
        if d <= 5:                                                # y un margen plano para el lobo y la cámara a ras
            h = self.SUELO
        elif d <= 8:
            h = h * (d - 5) / 3 + self.SUELO * (8 - d) / 3
        if 98 <= x <= 118 and 54 <= z <= 74:                      # la explanada de la casa
            h = self.SUELO
        return int(round(h))

    def sitios_retonos(self):
        R = random.Random(84)
        out = []
        for x in range(22, 92, 5):
            out.append((x + R.randint(0, 2), self.CZ + (R.choice((-1, 1))) * R.randint(5, 9)))
        return out

    def construye(self, M, Z, parte="todo", T=None):
        T = T or {}
        NU = -BQ.NUNCA / 4
        R = random.Random(83)
        ret = set(self.sitios_retonos())
        for x in range(N):
            for z in range(N):
                if not Z.dentro(x, z):
                    continue
                su = Z.sube(x, z)
                h = self.alto(x, z)
                for y in range(max(0, h - 3), h + 1):
                    if y == h:
                        n = "gravel" if abs(z - self.CZ) <= 1 and 4 <= x <= 116 else "grass_block"
                    else:
                        n = "dirt"
                    M.pon(x, y, z, n, sube=su, snowy="false")
                if (x, z) not in ret and abs(z - self.CZ) > 6 and R.random() < .07 and not (98 <= x <= 118 and 54 <= z <= 74):
                    M.pon(x, h + 1, z, R.choice(("short_grass", "short_grass", "poppy", "dandelion")), sube=su)
        cx, cz = self.CASA
        C.casa(M, cx, self.SUELO + 1, cz, T.get("t_casa", 0), Z.sube(cx, cz), ancho=7, fondo=6, alto=4, puerta="south")
        C.cultivo(M, 100, self.SUELO, 56, 5, 5, T.get("t_casa", 0) + .4, Z.sube(100, 56))
        # bosque ralo a los lados del camino (lejos de los retoños)
        sit = [(x, z) for x, z in sitios_bosque(self.alto, lambda x, z: abs(z - self.CZ) > 10 and not (94 <= x <= 120 and 50 <= z <= 78),
                                               lambda x, z: False, -1, n=500, sep=6.5, semilla=85)
               if all(abs(x - a) + abs(z - b) > 4 for a, b in ret)]
        arboles(M, Z, self.alto, sit, t_extra=.15, semilla=86)
        # ★ las 800 HORAS: retoños que brotan y crecen hasta árbol mientras el día y la noche giran
        t0, t1 = T.get("t_lapso", 0), T.get("t_lapso_fin", 1)
        self.retonos = []
        for i, (x, z) in enumerate(sorted(ret)):
            h = self.alto(x, z)
            tp = round(t0 + (t1 - t0) * (i / max(1, len(ret) - 1)) * .6, 3)
            tg = round(tp + .9 + R.random() * (t1 - t0) * .35, 3)
            M.pon(x, h + 1, z, "oak_sapling", sube=NU, pop=tp, fuera=tg, stage=0)
            C.roble(M, x, h + 1, z, tg, NU, alto=R.choice((4, 5)), semilla=200 + i)
            self.retonos.append((x, h + 1, z))
        # ★ «episode after EPISODE»: un poste con antorcha cada 8 bloques, del este al oeste
        tp0 = T.get("t_postes", 0)
        self.postes = []
        for k, x in enumerate(range(100, 7, -8)):
            z = self.CZ - 3
            C.farol(M, x, self.alto(x, z) + 1, z, round(tp0 + k * T.get("postes_paso", .16), 3), NU)
            self.postes.append(x)


class Aventura:
    """T8a · Beta 1.8 (Adventure Update): la llanura vieja de Beta se REGENERA chunk a chunk (sale el chunk viejo, sube del
    papel el nuevo: colinas, nieve, bosque y desierto) y luego la pared de las Far Lands, intacta, se va deslizando al norte
    hasta perderse (★ «it didn't DELETE them… it PUSHED them away»). Tres piezas: 'viejo', 'nuevo', 'pared'."""
    SUELO = 12
    TECHO = 84
    PARED = (16, 40)
    SUR = 44                          # z donde empieza la llanura
    NORTE = False

    def alto_viejo(self, x, z):
        return int(round(self.SUELO + ruido(x, z, 24, 91) * 2.4 - 1))

    def alto_nuevo(self, x, z):
        h = self.SUELO + ruido(x, z, 26, 92) * 9 + ruido(x, z, 9, 93) * 3 - 4
        return int(round(h))

    def bioma(self, x, z):
        return "nieve" if x < 42 else ("bosque" if x < 86 else "desierto")

    def chunk_t(self, x, z, T):
        cx, cz = x // 8, (z - self.SUR) // 8
        filas = (N - self.SUR) // 8
        orden = (filas - 1 - cz) + abs(cx - 8) * .5               # del sur al norte, del centro a los lados
        return round(T["t_regen"] + orden * T.get("regen_paso", .17), 3)

    def construye(self, M, Z, parte="todo", T=None):
        T = T or {}
        NU = -BQ.NUNCA / 4
        R = random.Random(95)
        su0 = T.get("t_suelo", 0)
        if parte in ("viejo", "todo"):
            for x in range(N):
                for z in range(self.SUR, N):
                    h = self.alto_viejo(x, z)
                    fu = self.chunk_t(x, z, T) if parte == "viejo" else BQ.NUNCA
                    su = round(su0 + math.hypot(x // 8 * 8 - 60, z // 8 * 8 - 80) * .012, 3)
                    for y in range(max(0, h - 3), h + 1):
                        M.pon(x, y, z, "grass_block" if y == h else "dirt", sube=su, fuera=fu, snowy="false")
                    if R.random() < .05:
                        M.pon(x, h + 1, z, "short_grass", sube=su, fuera=fu)
        if parte == "nuevo":
            for x in range(N):
                for z in range(self.SUR, N):
                    h = self.alto_nuevo(x, z)
                    t = round(self.chunk_t(x, z, T) + .12, 3)
                    bi = self.bioma(x, z)
                    for y in range(max(0, h - 4), h + 1):
                        if y == h:
                            n = {"nieve": "snow_block", "bosque": "grass_block", "desierto": "sand"}[bi]
                        elif h - y <= 2:
                            n = "sand" if bi == "desierto" else "dirt"
                        else:
                            n = "sandstone" if bi == "desierto" else "stone"
                        M.pon(x, y, z, n, sube=t, snowy="false")
                    if bi == "desierto" and R.random() < .012:
                        for k in range(1, 3 + R.randint(0, 1)):
                            M.pon(x, h + k, z, "cactus", sube=t, age=0)
            sit = sitios_bosque(self.alto_nuevo, lambda x, z: z > self.SUR + 3 and self.bioma(x, z) != "desierto",
                                lambda x, z: False, -99, n=700, sep=4.6, semilla=96)
            RT = random.Random(97)
            for i, (x, z) in enumerate(sit):
                t = round(self.chunk_t(x, z, T) + .35 + RT.random() * .2, 3)
                tr = "spruce_log" if self.bioma(x, z) == "nieve" else "oak_log"
                ho = "spruce_leaves" if self.bioma(x, z) == "nieve" else "oak_leaves"
                C.roble(M, x, self.alto_nuevo(x, z) + 1, z, t, t - .3, alto=RT.choice((4, 5, 6)), semilla=300 + i,
                        tronco=tr, hoja=ho)
        if parte in ("pared", "todo"):
            z0, z1 = self.PARED
            X, Y, Zg = np.meshgrid(np.arange(N), np.arange(self.TECHO + 1), np.arange(z0, z1 + 1), indexing="ij")
            hr = Y / self.TECHO
            col = ruido3(X, Y, Zg * 0, (3.4, 30, 1), 101) - .5
            fran = ruido3(X, Y, Zg * 0, (12, 2.8, 1), 102) - .5
            gran = ruido3(X, Y, Zg * 0, (20, 16, 1), 103) - .5
            cima = ruido3(X, Y * 0, Zg * 0, (6, 1, 1), 104)
            d = (.16 - .34 * hr) + 1.7 * col * (.5 + hr) + 1.0 * fran + .45 * gran
            d = np.where(Y > self.TECHO * (.78 + .22 * cima), -1, d)
            d = np.where(Y <= 2, 1, d)
            sol = d > 0
            for x in range(N):
                for z in range(z0, z1 + 1):
                    c = sol[x, :, z - z0]
                    su = round(su0 + abs(x // 8 * 8 - 60) * .008, 3)
                    prof = 0
                    for y in range(self.TECHO, -1, -1):
                        if not c[y]:
                            prof = 0
                            continue
                        prof += 1
                        if z < z1 and 0 < x < N - 1 and 0 < y < self.TECHO and c[y + 1] and c[y - 1] \
                                and sol[x - 1, y, z - z0] and sol[x + 1, y, z - z0] \
                                and all(sol[x, y, k - z0] for k in (z - 1, z + 1) if z0 <= k <= z1):
                            continue
                        n = "grass_block" if prof == 1 and y > 3 else ("dirt" if prof <= 3 and y > 3 else
                                                                       ("bedrock" if y <= 1 else "stone"))
                        M.pon(x, y, z, n, sube=su, snowy="false")


class Llegada(Borde):
    """T9b · la LLEGADA: la pared de las Far Lands al OESTE (a la izquierda del cuadro, con el norte arriba), el camino que
    llega del este y, al pie de la pared, un nicho donde Steve se sube a las Far Lands; el cartel va junto al camino. Otra
    pared que la de T1 (otras semillas, más baja de frente y con el nicho)."""
    BORDE = 40
    CAMINO_Z = 74
    NORTE = False
    SEM = 207
    NICHO = 4                                         # bloques de hondo del nicho
    SIN_CASC = 14                                     # sin cascadas cerca del camino (Steve llega en seco)
    CLARO = (40, 62, 64, 86)                          # claro sin árboles ni matas: el pie del muro y el cartel

    def alto(self, x, z):
        """en el CLARO el suelo es PLANO a SUELO (con 4 bloques de transición): Steve, Wolfie y el cartel a la vista."""
        h = super().alto(x, z)
        x0, x1, z0, z1 = self.CLARO
        d = max(x0 - x, x - (x1 - 1), z0 - z, z - (z1 - 1), 0)
        if x0 <= x < 104:                              # el camino también va plano (Steve camina a altura fija)
            d = min(d, max(abs(z - self.CAMINO_Z) - 2, 0))
        if d >= 4:
            return h
        k = d / 4
        return int(round(self.SUELO * (1 - k) + h * k))

    def densidad(self):
        X, Y, Z = np.meshgrid(np.arange(self.BORDE), np.arange(self.TECHO + 1), np.arange(N), indexing="ij")
        hr = Y / self.TECHO
        col = ruido3(X * 0, Y, Z, (1, 30, 4.2), self.SEM + 0) - .5
        fran = ruido3(X * 0, Y, Z, (1, 3.2, 16), self.SEM + 1) - .5
        gran = ruido3(X * 0, Y, Z, (1, 20, 26), self.SEM + 2) - .5
        estira = ruido3(X, Y, Z, (40, 9, 9), self.SEM + 3) - .5
        cima = ruido3(X * 0, Y * 0, Z, (1, 1, 8), self.SEM + 5)
        d = (.2 - .34 * hr) + 1.7 * col * (.5 + hr) + 1.0 * fran + .45 * gran + .12 * estira
        d = np.where(Y > self.TECHO * (.8 + .2 * cima), -1, d)
        d = np.where((Y <= self.SUELO) & (X >= self.BORDE - 10), 1, d)   # el pie de la pared, macizo hasta el suelo
        cz = self.CAMINO_Z
        nicho = (X >= self.BORDE - self.NICHO) & (abs(Z - cz) <= 1) & (Y > self.SUELO) & (Y <= self.SUELO + 3)
        d = np.where(nicho, -1, d)
        return d


def pared_lejana(x0, x1, z0, z1, techo, semilla, esc=1.0):
    """densidad de una pared de Far Lands con la cara al SUR (z = z1), estirada hacia el norte → sol[x - x0, y, z - z0]."""
    X, Y, Z = np.meshgrid(np.arange(x0, x1), np.arange(techo + 1), np.arange(z0, z1 + 1), indexing="ij")
    hr = Y / techo
    col = ruido3(X, Y, Z * 0, (3.4 * esc, 30 * esc, 1), semilla) - .5
    fran = ruido3(X, Y, Z * 0, (12 * esc, 2.8 * esc, 1), semilla + 1) - .5
    gran = ruido3(X, Y, Z * 0, (20 * esc, 16 * esc, 1), semilla + 2) - .5
    est = ruido3(X, Y, Z, (9, 9, 40), semilla + 3) - .5
    cima = ruido3(X, Y * 0, Z * 0, (6 * esc, 1, 1), semilla + 4)
    d = (.16 - .34 * hr) + 1.7 * col * (.5 + hr) + 1.0 * fran + .45 * gran + .12 * est
    d = np.where(Y > techo * (.76 + .24 * cima), -1, d)
    return d > 0


def pon_pared(M, sol, x0, z0, nombre, sube=None, pop=None, y0=0):
    """pone la pared sin el interior macizo (lo que nunca se ve). nombre(x, y, z, prof) → bloque."""
    nx, ny, nz = sol.shape
    for i in range(nx):
        for k in range(nz):
            prof = 0
            for y in range(ny - 1, -1, -1):
                if not sol[i, y, k]:
                    prof = 0
                    continue
                prof += 1
                if 0 < i < nx - 1 and 0 < y < ny - 1 and 0 < k < nz - 1 and sol[i - 1, y, k] and sol[i + 1, y, k] \
                        and sol[i, y - 1, k] and sol[i, y + 1, k] and sol[i, y, k - 1] and sol[i, y, k + 1]:
                    continue
                x, z = x0 + i, z0 + k
                kw = {}
                if sube is not None:
                    kw["sube"] = sube(x, y, z)
                if pop is not None:
                    kw["sube"], kw["pop"] = -BQ.NUNCA / 4, pop(x, y, z)
                M.pon(x, y + y0, z, nombre(x, y, z, prof), **kw)


class Regreso:
    """T10 · ENABLE_FARLANDS: una plataforma al sur con un bloque de piedra cuyo BOTÓN se cae (★ «no BUTTON for it») y un
    bloque de comandos que brota (★ «special Java ARGUMENTS»); al norte, sobre un mar de lava, la pared de las Far Lands
    hecha de NETHERRACK sube de la lava por chunks (★ «the broken walls RISE over a sea of lava»); al este, trozos de la
    pared de END STONE brotan flotando en el vacío (★ «and the END»)."""
    SUELO = 12
    MAR = 9
    TECHO = 76
    NORTE = False
    PN = (0, 84, 18, 44)          # x0, x1, z0, z1 de la pared del Nether
    PE = (90, 126, 22, 50)        # la del End
    PLAT = (58, 106)              # esquina de la plataforma

    def construye(self, M, Z, parte="todo", T=None):
        T = T or {}
        NU = -BQ.NUNCA / 4
        R = random.Random(111)
        if parte == "pared":
            return self.pared(M, T, R)
        px, pz = self.PLAT
        tp = T.get("t_plat", 0)
        for i in range(12):                                         # la plataforma de piedra lisa
            for j in range(10):
                M.pon(px + i, self.SUELO, pz + j, "smooth_stone" if (i + j) % 7 else "stone", sube=round(tp + (i // 4 + j // 4) * .05, 3))
        bx, bz = px + 4, pz + 4
        M.pon(bx, self.SUELO + 1, bz, "stone", sube=NU, pop=round(tp + .4, 3))
        M.pon(bx, self.SUELO + 1, bz + 1, "stone_button", sube=NU, pop=round(tp + .25, 3), fuera=T.get("t_boton", BQ.NUNCA),
              face="wall", facing="south", powered="false")
        M.pon(px + 7, self.SUELO + 1, bz, "command_block", sube=NU, pop=T.get("t_comando", 0), facing="south",
              conditional="false")
        # el portal del Nether en la plataforma: el marco brota en «modern TERRAIN» y se enciende en «only show up in the NETHER»
        tpo, tpe = T.get("t_portal", 0), T.get("t_enciende", 0)
        for i in range(4):
            for j in range(5):
                borde = i in (0, 3) or j in (0, 4)
                M.pon(px + 6 + i, self.SUELO + 1 + j, pz + 1, "obsidian" if borde else "nether_portal", sube=NU,
                      pop=round((tpo + j * .06) if borde else tpe + j * .04, 3), **({} if borde else {"axis": "x"}))
        # el mar de lava del Nether (brota en «Nether») y su pared, que SUBE de la lava por chunks en «rise»
        tn, tr = T.get("t_lava", 0), T.get("t_sube", 0)
        x0, x1, z0, z1 = self.PN
        for x in range(0, 88):
            for z in range(z0, 100):
                su = round(tn + math.hypot(x // 8 * 8 - 40, z // 8 * 8 - 60) * .01, 3)
                M.pon(x, self.MAR - 1, z, "netherrack", sube=su)
                if z > z1 - 2 or x >= x1:
                    if ruido(x, z, 7, 112) > .78 and z > z1 + 3:
                        for y in range(self.MAR, self.MAR + 2):
                            M.pon(x, y, z, "netherrack", sube=su)
                    else:
                        M.pon(x, self.MAR, z, "lava", sube=su)
        # la pared del End: trozos flotando en el vacío que brotan bloque a bloque desde el centro
        e0, e1, ez0, ez1 = self.PE
        sole = pared_lejana(e0, e1, ez0, ez1, 56, 131, esc=.8)
        sole[:, :10, :] = False
        te = T.get("t_end", 0)
        pon_pared(M, sole, e0, ez0, lambda x, y, z, p: "end_stone",
                  pop=lambda x, y, z: round(te + math.hypot((x - 108) // 3, (y - 34) // 3) * .05, 3), y0=6)

    def pared(self, M, T, R):
        """la pared del Nether, en su propio archivo (hondo grande: sube ENTERA desde la lava, chunk a chunk)."""
        x0, x1, z0, z1 = self.PN
        tr = T.get("t_sube", 0)
        sol = pared_lejana(x0, x1, z0, z1, self.TECHO, 121)

        def nether(x, y, z, prof):
            r = R.random()
            if prof == 1 and r < .06:
                return "glowstone"
            return "netherrack" if r > .08 else ("soul_sand" if r < .04 else "nether_quartz_ore")
        pon_pared(M, sol, x0, z0, nether, sube=lambda x, y, z: round(tr + (abs(x // 8 * 8 - 40) // 8) * .16
                                                                     + random.Random(x // 8).random() * .1, 3))


class Cierre(Llegada):
    """T11 · el CIERRE: otra pared (otras semillas, sin nicho), sin nadie; el mundo carga hacia el oeste, la pared SUBE
    bloque a bloque en «the WALL is still standing»; en «WAITING for the next
    one to WALK there», con una antorcha al pie (las pisadas de luz las pone la toma)."""
    SEM = 307
    NICHO = 0
    CLARO = (40, 70, 66, 84)

    def construye(self, M, Z, parte="todo", T=None):
        T = T or {}
        Borde.construye(self, M, Z, t_muro=T.get("t_muro"), muro_vel=T.get("muro_vel", .03))
        x, z = self.BORDE + 2, self.CAMINO_Z + 2                          # la antorcha al pie, junto al camino
        M.pon(x, self.alto(x, z) + 1, z, "torch", sube=-BQ.NUNCA / 4, pop=T.get("t_antorcha", 0))


MUNDOS = {"borde": Borde, "ruido": Ruido, "cima": Cima, "lejos": Lejos, "oeste": Oeste, "aventura": Aventura, "llegada": Llegada, "regreso": Regreso, "cierre": Cierre}


class _MundoXZ:
    def __init__(self, M):
        self.M = M

    def pon(self, x, y, z, nombre, **kw):
        self.M.pon(z, y, x, nombre, **kw)

    def quita(self, x, y, z):
        self.M.quita(z, y, x)

    def get(self, x, y, z):
        return self.M.get(z, y, x)

    @property
    def B(self):
        return {(z, y, x): b for (x, y, z), b in self.M.B.items()}


class _ZonaXZ:
    def __init__(self, Z):
        self.Z = Z
        self.c = (Z.c[1], Z.c[0])
        self.r = Z.r

    def radio(self, x, z):
        return self.Z.radio(z, x)

    def dentro(self, x, z):
        return self.Z.dentro(z, x)

    def sube(self, x, z):
        return self.Z.sube(z, x)

    def listo(self, x, z):
        return self.Z.listo(z, x)


def real(W, x, z):
    """(x, z) del marco del generador → coordenadas reales del mapa."""
    return (z, x) if getattr(W, "NORTE", False) else (x, z)


def _construye(W, M, Z, args):
    if getattr(W, "NORTE", False):
        W.construye(_MundoXZ(M), Z if Z is TODO else _ZonaXZ(Z), **args)
    else:
        W.construye(M, Z, **args)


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
    _construye(W, Mm, TODO, {**args, "parte": "todo"})
    info = MP.pinta(Mm, os.path.join(SAL, f"{nombre}_mapa.jpg"), 0, 0, N)
    M = BQ.Mundo()
    _construye(W, M, Z, args)
    ex = dict(cascadas=getattr(W, "cascadas", []), quesos=getattr(W, "quesos", []), tunel=getattr(W, "tunel", None),
              orilla=getattr(W, "orilla", []), calamares=getattr(W, "calamares", []), antorchas_t6=getattr(W, "antorchas", []), retonos=getattr(W, "retonos", []), postes=getattr(W, "postes", []), rayo=getattr(W, "rayo", None), capas_pila=getattr(W, "capas_pila", []), mapa=info, antorchas=[], n=N, alturas=alturas(M), alturas_despues=alturas(M, True),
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
