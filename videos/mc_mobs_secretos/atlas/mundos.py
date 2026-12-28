# -*- coding: utf-8 -*-
"""mc_mobs_secretos · los MUNDOS de bloques de las tomas (Kit Atlas VOXEL, docs/estilo_atlas3d.md §11). Gavilán, 27-dic-2026.
  python -X utf8 videos/mc_mobs_secretos/atlas/mundos.py [T1 …]   → atlas/voxel/<id>.{json,bin,_atlas.png} + <id>_mapa.jpg
Base adaptada de mc_pack_seed (Marco, Mundo, papel, guarda, agua). Aquí NO hay semilla real: el terreno sale de una función de
alturas (campo) y todo va en coordenadas del MAPA (Marco sin girar, base 0): x este, y arriba, z sur. Texturas modernas."""
import json, math, os, random, sys, time
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
sys.path[:0] = [AQUI, os.path.join(RAIZ, "nucleo", "atlas3d", "minecraft")]
import bloques as BQ  # noqa: E402
import mapa as MP  # noqa: E402
SAL = os.path.join(AQUI, "voxel")
DR, DP, NUNCA = .9, .32, BQ.NUNCA
ID = {1: "stone", 2: "grass_block", 3: "dirt", 7: "bedrock", 9: "water", 12: "sand", 13: "gravel", 24: "sandstone", 79: "ice"}
PLANTAS = ("short_grass", "poppy", "dandelion", "torch", "wall_torch", "fire", "dead_bush")
MP.BLOQUE.update({"sandstone": "SAND", "ice": "ICE", "packed_ice": "ICE", "blue_ice": "ICE", "snow_block": "SNOW", "acacia_log": "WOOD",
                  "acacia_leaves": "PLANT", "spruce_leaves": "PLANT", "spruce_log": "WOOD", "mossy_cobblestone": "STONE", "tuff": "STONE"})


class Marco:
    def __init__(self, x0, z0, n, girado=True, base=48):
        """x0, z0 = mínimo real que cubre el mapa; n = lado en bloques; base = y real que cae en el papel."""
        self.x0, self.z0, self.n, self.g, self.base = x0, z0, n, girado, base

    def loc(self, x, z):                    # bloque real → bloque del mapa
        return (z - self.z0, self.x0 + self.n - 1 - x) if self.g else (x - self.x0, z - self.z0)

    def pto(self, x, y, z):                 # punto real (continuo) → punto del mapa
        return ((z - self.z0, y - self.base, self.x0 + self.n - x) if self.g else (x - self.x0, y - self.base, z - self.z0))

    def dic(self):
        return dict(x0=self.x0, z0=self.z0, n=self.n, girado=self.g, base=self.base)


class _B(dict):
    """los bloques enterrados no se guardan (no dan caras), pero cuentan como vecinos."""
    oculto = None

    def get(self, k, d=None):
        r = dict.get(self, k)
        if r is None and self.oculto is not None:
            return self.oculto(k) or d
        return r


LECHO = True


class Mundo(BQ.Mundo):
    def __init__(self, marco, temp=.8, hum=.4, pack=""):
        BQ.PACK = pack
        super().__init__(temp, hum)
        self.B = _B(); self.m = marco; self.pack = pack

    def _forma(self, b):                    # el agua con agua encima llena el cubo (16/16), como en el juego: con 14/16 la cascada salía en rebanadas
        if b["nombre"] != "water" or not b["props"].get("alto"):
            return super()._forma(b)
        if not hasattr(self, "_fagua"):
            cara = lambda d: dict(texture="block/water_still", tintindex=0, cullface=d)  # noqa: E731
            self._fagua = ([([dict(faces={d: cara(d) for d in BQ.DIRS}, **{"from": [0, 0, 0], "to": [16, 16, 16]})], False, 0, 0)], False, False, "agua")
        return self._fagua

    def p(self, x, y, z, nombre, **k):      # pon en coordenadas REALES
        a, c = self.m.loc(x, z)
        self.pon(a, y - self.m.base, c, nombre, **k)

    def q(self, x, y, z):
        a, c = self.m.loc(x, z)
        self.quita(a, y - self.m.base, c)

    # ------------------------------------------------------------------ terreno de un array [x, z, y] (origen X0, Z0)
    def terreno(self, T, X0, Z0, sube, dentro=lambda a, c: True, pasto=True, corte=None, bajo=False):
        """sube(a, c) → segundo en que brota la columna (coordenadas del mapa); solo guarda lo que puede verse."""
        m, n, b = self.m, self.m.n, self.m.base
        V = np.zeros((n, n, 128 - b), np.uint8)                     # [a, c, y local]
        for a in range(n):
            for c in range(n):
                if not dentro(a, c):
                    continue
                x, z = (m.x0 + n - 1 - c, m.z0 + a) if m.g else (m.x0 + a, m.z0 + c)
                i, j = x - X0, z - Z0
                if 0 <= i < T.shape[0] and 0 <= j < T.shape[1]:
                    V[a, c] = T[i, j, b:]
        V[:, :, 0] = np.where((V[:, :, 0] == 9) | (V[:, :, 0] == 0), np.where(V.any(2), 3, 0), V[:, :, 0])   # fondo bajo la base
        if LECHO:                                                   # tierra bajo el agua → arena: con el tinte del agua la tierra se ve MORADA
            up = np.zeros_like(V); up[:, :, :-1] = V[:, :, 1:]
            V[((V == 2) | (V == 3)) & (up == 9)] = 12
        S = np.array([[sube(a, c) for c in range(n)] for a in range(n)], np.float32)
        self.V, self.S = V, S
        sol = (V != 0) & (V != 9) & (V != 79)
        Z = np.pad(sol, 1)
        vis = np.zeros_like(sol)
        for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1)) + (((0, 0, -1),) if bajo else ()):   # bajo: techos de cueva y panzas de isla
            vis |= ~Z[1 + d[0]:Z.shape[0] - 1 + d[0], 1 + d[1]:Z.shape[1] - 1 + d[1], 1 + d[2]:Z.shape[2] - 1 + d[2]]
        SP = np.pad(S, 1, mode="edge")                              # frontera entre grupos: se ve mientras uno sube y el otro no
        fr = np.zeros_like(S, bool)
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            fr |= SP[1 + d[0]:SP.shape[0] - 1 + d[0], 1 + d[1]:SP.shape[1] - 1 + d[1]] != S
        cimaY = np.where(V.any(2), V.shape[2] - 1 - np.argmax((V != 0)[:, :, ::-1], 2), 0)
        vis |= fr[:, :, None] & (np.arange(V.shape[2])[None, None, :] >= cimaY[:, :, None] - 4)     # solo 4 de fondo: suben casi juntos
        ag = V == 9
        AP = np.pad(ag, ((1, 1), (1, 1), (1, 1)))
        arriba = ~AP[1:-1, 1:-1, 2:]
        lado = np.zeros_like(ag)
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            lado |= (Z[1 + d[0]:Z.shape[0] - 1 + d[0], 1 + d[1]:Z.shape[1] - 1 + d[1], 1:-1] | AP[1 + d[0]:AP.shape[0] - 1 + d[0], 1 + d[1]:AP.shape[1] - 1 + d[1], 1:-1]) == 0
        ver = (sol & vis) | (ag & (arriba | lado)) | (V == 79)
        for a, c, y in zip(*np.nonzero(ver)):
            nom = ID[int(V[a, c, y])]
            self.pon(int(a), int(y), int(c), nom, sube=float(S[a, c]))
        cache = {}

        def oculto(k):
            a, y, c = k
            if 0 <= a < n and 0 <= c < n and 0 <= y < V.shape[2] and V[a, c, y] and not ver[a, c, y]:
                kk = (int(V[a, c, y]), float(S[a, c]))
                if kk not in cache:
                    cache[kk] = dict(nombre=ID[kk[0]], props={}, sube=kk[1], pop=-NUNCA, fuera=NUNCA)
                return cache[kk]
            return None
        self.B.oculto = oculto

    def cavar(self, pts):
        """quita bloques REALES (x, y, z) y destapa a sus vecinos enterrados."""
        m = self.m
        for x, y, z in pts:
            a, c = m.loc(x, z); y -= m.base
            self.V[a, c, y] = 0; self.quita(a, y, c)
            for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                k = (a + d[0], y + d[1], c + d[2])
                if dict.get(self.B, k) is None and 0 <= k[1] and self.V[k[0], k[2], k[1]]:
                    self.pon(*k, ID[int(self.V[k[0], k[2], k[1]])], sube=float(self.S[k[0], k[2]]))

    def cima(self, x, z):
        """y REAL del primer aire sobre el suelo en (x, z) real."""
        a, c = self.m.loc(x, z)
        col = self.V[a, c]
        s = np.nonzero((col != 0) & (col != 9))[0]
        return int(s[-1]) + 1 + self.m.base if len(s) else self.m.base

    def subeR(self, x, z):
        a, c = self.m.loc(x, z)
        return float(self.S[a, c])

    def roble(self, x, z, t, alto=5, semilla=1, y=None, fuera=NUNCA, tronco="oak_log", hoja="oak_leaves", hojas=None):
        """el roble chico del juego (2 capas de 5×5 y 2 de 3×3 con esquinas al azar), en coordenadas reales."""
        R = random.Random(semilla); y = self.cima(x, z) if y is None else y; s = self.subeR(x, z)
        for dy in range(alto - 3, alto + 1):
            r = 1 if dy >= alto - 1 else 2
            for i in range(-r, r + 1):
                for k in range(-r, r + 1):
                    if abs(i) == r and abs(k) == r and (dy == alto or R.random() < .5):
                        continue
                    if (i, k) == (0, 0) and dy < alto:
                        continue
                    a, c = self.m.loc(x + i, z + k)
                    if not (0 <= a < self.m.n and 0 <= c < self.m.n) or self.get(a, y + dy - self.m.base, c):
                        continue
                    self.p(x + i, y + dy, z + k, hoja, sube=s, pop=t + .3 + (dy - alto + 3) * .07 + R.random() * .14, fuera=fuera)
                    if hojas is not None:
                        hojas.append((x + i, y + dy, z + k))
        for k in range(alto):
            self.p(x, y + k, z, tronco, sube=s, pop=t + k * .05, fuera=fuera, axis="y")

    def matas(self, cuantas=.03, semilla=9, flores=.012, sin=lambda x, z: False, pasto=True):
        R = random.Random(semilla)
        for (a, y, c), b in list(self.B.items()):
            if b["nombre"] != "grass_block" or self.get(a, y + 1, c) is not None:
                continue
            r = R.random()
            if sin(a, c) or r > cuantas + flores:
                continue
            if r < cuantas and not pasto: continue                   # el pasto alto llegó en Beta 1.6: en mundos Alpha no va
            self.pon(a, y + 1, c, "short_grass" if r < cuantas else R.choice(("poppy", "dandelion")), sube=b["sube"], pop=b["sube"] + DR + R.random() * .5)


def chunks(foco, t0, vel, K=8, rnd=.12, semilla=1):
    """chunks de K×K que brotan desde `foco` (mapa) hacia fuera a `vel` bloques/s."""
    def s(a, c):
        ga, gc = a // K, c // K
        d = math.hypot(ga * K + K / 2 - foco[0], gc * K + K / 2 - foco[1])
        return round(t0 + d / vel + random.Random(ga * 7919 + gc * 104729 + semilla).random() * rnd, 3)
    return s


def orilla(n, margen=3, r=None, centro=None, semilla=1):
    """borde irregular: cuadrado mordido (r=None) o mancha de radio r."""
    def d(a, c):
        if r is not None:
            x, y = a + .5 - centro[0], c + .5 - centro[1]
            t = math.atan2(y, x) + semilla
            return math.hypot(x, y) < r + r * .06 * math.sin(3 * t + .7) + r * .035 * math.sin(7 * t + 2.1) + 1.2 * math.sin(11 * t)
        m = min(a, c, n - 1 - a, n - 1 - c)
        q = a if min(c, n - 1 - c) == m else c
        return m >= margen + 1.6 * math.sin(q * .31 + semilla) + 1.2 * math.sin(q * .83 + 2)
    return d


def papel(ruta, M=None, vacio=False, n=128):
    """el mapa lleno del juego con el mundo pintado (o el papel en blanco), para cualquier lado n ≤ 192."""
    px = 3200 / n
    P = Image.open(os.path.join(BQ.MC, "textures", "map", "map_background.png")).convert("RGBA").resize((4096, 4096), 0)
    tab = Image.open(os.path.join(BQ.MC, "textures", "block", "oak_planks.png")).convert("RGBA").resize((1024, 1024), 0)
    F = Image.new("RGBA", (4096, 4096))
    for i in range(16):
        F.paste(tab, (i % 4 * 1024, i // 4 * 1024))
    F.alpha_composite(P)
    if not vacio:
        cols, agua = {}, {}
        for (x, y, z), b in M.B.items():
            if b["nombre"] in MP.BLOQUE and b["nombre"] not in PLANTAS and 0 <= x < n and 0 <= z < n:
                if (x, z) not in cols or y > cols[(x, z)][0]:
                    cols[(x, z)] = (y, b["nombre"])
        im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
        for (x, z), (y, nom) in cols.items():
            base = MP.COL[MP.BLOQUE[nom]]
            if nom == "water":
                f = 0
                for k in range(1, 12):
                    if M.V[x, z, max(y - k, 0)] != 9: break
                    f = k
                k = 255 if f * 2 + (x + z & 1) < 5 else (220 if f * 2 + (x + z & 1) < 10 else 180)
            else:
                yn = cols.get((x, z - 1), (y, 0))[0]; k = 255 if y > yn else (220 if y == yn else 180)
            im.putpixel((x, z), tuple(int(q * k / 255) for q in base) + (255,))
        F.alpha_composite(im.resize((3200, 3200), 0), (448, 448))
    F.convert("RGB").save(ruta, quality=94)
    return dict(bloque=100 * px / 4096, u0=448 / 4096, v0=448 / 4096, x0=0, z0=0, n=n)


def guarda(id_, M, extra=None, vacio=False):
    t0 = time.time()
    n = M.m.n
    os.makedirs(SAL, exist_ok=True)
    BQ.PACK = M.pack
    info = papel(os.path.join(SAL, id_ + "_mapa.jpg"), M, vacio, n)
    A = [0] * (n * n)
    for (x, y, z), b in M.B.items():
        if b["nombre"] in PLANTAS or "leaves" in b["nombre"] or b["nombre"] == "water" or not (0 <= x < n and 0 <= z < n):
            continue
        A[z * n + x] = max(A[z * n + x], y + 1)
    BQ.Mundo.guarda(M, SAL, id_, DR=DR, DP=DP, extra=dict(mapa=info, n=n, alturas=A, marco=M.m.dic(), antorchas=[], **(extra or {})))
    agua(id_)
    print(id_, len(M.B), "bloques", round(time.time() - t0, 1), "s", flush=True)


AGUA = 252                                                          # alfa del agua en el atlas horneado (la original ~180 deja ver el fondo como escalera)


def agua(id_):
    """le da cuerpo al agua: sube el alfa de su casilla en <id>_atlas.png."""
    from PIL import Image
    J = json.load(open(os.path.join(SAL, id_ + ".json"), encoding="utf-8")); k = J["tiles"].get("block/water_still")
    if k is None:
        return
    cel, _, W, H = J["celda"]; f = os.path.join(SAL, id_ + "_atlas.png"); im = Image.open(f).convert("RGBA"); por = W // cel
    caja = (k % por * cel, k // por * cel, k % por * cel + cel, k // por * cel + cel); q = im.crop(caja); a0 = q.getextrema()[3]
    q.putalpha(AGUA); im.paste(q, caja); im.save(f); print("  agua", id_, a0, "→", q.getextrema()[3])


# ================================================================================================= piezas de este video
import construir as CO  # noqa: E402


def ruido(x, z, s=0):
    """ondas suaves sin repetición visible, −1…1."""
    return (math.sin(x * .071 + s) + math.sin(z * .083 + s * 1.7) + math.sin((x + z) * .047 + s * .6) + .5 * math.sin(x * .19 - z * .13 + s)) / 3.5


def campo(alto, n=128, sube=lambda a, c: -10.0, dentro=lambda a, c: True, temp=.8, hum=.4):
    """mundo n×n con alto(x, z) = y del bloque de pasto; tierra 3 abajo y piedra hasta el fondo."""
    M = Mundo(Marco(0, 0, n, girado=False, base=0), temp, hum)
    T = np.zeros((n, n, 128), np.uint8)
    for x in range(n):
        for z in range(n):
            h = int(alto(x, z)); T[x, z, 1:h - 3] = 1; T[x, z, max(h - 3, 1):h] = 3; T[x, z, h] = 2; T[x, z, 0] = 7
    M.terreno(T, 0, 0, sube, dentro)
    return M


def bosque(M, zona, cuantos, semilla=5, lejos=5, altos=(4, 5, 6), tipos=("oak",)):
    """robles/abedules al azar donde zona(x, z) sea cierta, separados `lejos` bloques."""
    R, ya, n = random.Random(semilla), [], M.m.n
    for _ in range(cuantos * 30):
        if len(ya) >= cuantos: break
        x, z = R.randrange(4, n - 4), R.randrange(4, n - 4)
        if not zona(x, z) or any(math.hypot(x - a, z - b) < lejos for a, b in ya) or (M.get(x, M.cima(x, z) - 1, z) or {}).get("nombre") != "grass_block": continue
        ya.append((x, z)); q = R.choice(tipos)
        M.roble(x, z, -NUNCA / 4, R.choice(altos) + (q == "birch"), semilla=len(ya) + semilla, tronco=q + "_log", hoja=q + "_leaves")
    return ya


def suelo(M, x, z, nombre, **k):
    a = M.cima(x, z) - 1; M.pon(x, a, z, nombre, sube=M.subeR(x, z), **k)


def elenco():
    M = campo(lambda x, z: 4, 64); guarda("elenco", M)


G1 = 12                                                             # T1: y del pasto en la aldea (el primer bloque libre es 13)


def T1():
    """aldea de noche. CASA abierta (x 59-67, z 64-72): techo a dos aguas con la cumbrera norte-sur, la mitad OESTE entera y la ESTE caída."""
    P = -NUNCA / 4

    def alto(x, z):
        d = max(0, math.hypot(x - 63, (z - 68) * .9) - 27)          # llano en la aldea; lomas alrededor, más altas al norte
        return G1 + min(13, d * (.34 if z < 50 else .2)) * (1 + .45 * ruido(x, z, 2)) + (1.2 * ruido(x * 2, z * 2, 5) if d > 3 else 0)
    M = campo(alto)
    y = G1
    for x in range(59, 68):                                          # piso (al ras del pasto) y cimiento
        for z in range(64, 73):
            borde = x in (59, 67) or z in (64, 72); M.pon(x, y, z, "cobblestone" if borde else "oak_planks", sube=-10.)
            if not borde: continue
            esq = x in (59, 63, 67) and z in (64, 72) or x in (59, 67) and z == 68
            roto = {(64, 72): 2, (65, 72): 1, (66, 72): 1, (67, 72): 3, (67, 71): 1, (67, 70): 2, (67, 69): 2, (67, 68): 3, (67, 67): 3}.get((x, z), 4)   # la esquina sureste, desmoronada
            for h in range(1, roto + 1):
                if z == 72 and x == 61 and h <= 2:
                    M.pon(x, y + h, z, "oak_door", facing="south", half="lower" if h == 1 else "upper", hinge="left", open="false", powered="false", sube=-10.); continue
                ew = z in (64, 72)
                if h == 2 and ((x, z) in ((61, 64), (65, 64), (59, 66), (59, 70), (67, 66))):
                    M.pon(x, y + h, z, "glass_pane", east=str(ew).lower(), west=str(ew).lower(), north=str(not ew).lower(), south=str(not ew).lower(), waterlogged="false", sube=-10.); continue
                M.pon(x, y + h, z, "oak_log" if esq else "cobblestone" if h == 1 else "oak_planks", **({"axis": "y"} if esq else {}), sube=-10.)
    st = lambda x, yy, z, f: M.pon(x, yy, z, "oak_stairs", facing=f, half="bottom", shape="straight", waterlogged="false", sube=-10.)  # noqa: E731
    for i in range(5):                                               # faldón oeste entero (x 58-62) y cumbrera en x = 63
        for z in range(63, 74): st(58 + i, y + 4 + i, z, "east")
    for z in range(63, 74):
        if z not in (69, 70): M.pon(63, y + 9, z, "oak_slab", type="bottom", waterlogged="false", sube=-10.)
    for i, zs in enumerate(((63, 64, 65), (63,), (), (), ())):       # del este quedan pedazos junto al hastial norte
        for z in zs: st(68 - i, y + 4 + i, z, "west")
    for z in (64, 72):                                               # hastiales: la mitad este se cayó con el techo
        for i in range(1, 5):
            for x in range(59 + i, 64 if z == 72 or i > 2 else 65): M.pon(x, y + 4 + i, z, "oak_planks", sube=-10.)
        for x in range(59, 64 if z == 72 else 66): M.pon(x, y + 4, z, "oak_log" if x in (59, 63, 67) else "oak_planks", **({"axis": "y"} if x in (59, 63, 67) else {}), sube=-10.)
    for z in range(65, 72): M.pon(59, y + 4, z, "oak_planks", sube=-10.)
    for z in range(65, 67): M.pon(67, y + 4, z, "oak_planks", sube=-10.)
    # dentro: tocadiscos con antorcha detrás, librero, cofre, alfombra
    M.pon(62, y + 1, 66, "jukebox", sube=-10.)
    for x, z, n in ((60, 65, "bookshelf"), (61, 65, "bookshelf"), (60, 71, "crafting_table"), (60, 66, "barrel")): M.pon(x, y + 1, z, n, sube=-10., **({"facing": "up", "open": "false"} if n == "barrel" else {}))
    M.pon(60, y + 2, 65, "bookshelf", sube=-10.)
    for x in (64, 65, 66):
        for z in (68, 69, 70): M.pon(x, y + 1, z, "light_blue_carpet" if (x, z) != (65, 69) else "white_carpet", sube=-10.)
    for x, z in ((62, 65), (64, 65)): M.pon(x, y + 3, z, "wall_torch", facing="south", sube=-10.)
    for x, z, n in ((68, 73, "oak_planks"), (69, 71, "cobblestone"), (66, 74, "cobblestone"), (69, 74, "oak_planks")): M.pon(x, M.cima(x, z), z, n, sube=-10.)     # escombro
    # la aldea por los cuatro lados: casas, pozo, huerto, faroles y camino
    for i, (x, z) in enumerate(((42, 52), (78, 47), (83, 70), (40, 76), (56, 92), (76, 92))):
        CO.casa(M, x, M.cima(x + 3, z + 3) - 1, z, P, -10., semilla=4 + i)
    CO.pozo(M, 72, M.cima(73, 60), 59, P, -10.); CO.cultivo(M, 48, G1, 62, 7, 5, P, -10.)
    casas = [(42, 52), (78, 47), (83, 70), (40, 76), (56, 92), (76, 92)]
    en_casa = lambda x, z: 57 <= x <= 69 and 62 <= z <= 75 or any(a - 2 <= x <= a + 8 and b - 2 <= z <= b + 8 for a, b in casas) or 70 <= x <= 77 and 57 <= z <= 64 or 46 <= x <= 56 and 60 <= z <= 68  # noqa: E731
    for t in range(0, 128):                                          # camino que serpentea de sur a norte y una rama este-oeste
        for w_ in (-1, 0, 1):
            for x, z in ((int(71 + 3 * math.sin(t * .09)) + w_, t), (t, int(80 + 2 * math.sin(t * .11)) + w_)):
                if 34 <= x <= 96 and 34 <= z <= 108 and not en_casa(x, z) and random.Random(x * 131 + z).random() < .86: suelo(M, x, z, "dirt_path")
    for x, z in ((57, 78), (74, 77), (68, 56), (52, 82), (80, 84), (64, 60)): CO.farol(M, x, M.cima(x, z), z, P, -10.)
    bosque(M, lambda x, z: not en_casa(x, z) and not (55 < x < 73 and 60 < z < 112) and (math.hypot(x - 63, z - 68) > 24 or random.Random(x * 7 + z).random() < .05), 120, tipos=("oak", "oak", "birch"))
    M.matas(.07, flores=.02, sin=lambda a, c: en_casa(a, c))
    guarda("T1", M)


ID.update({30: "netherrack", 31: "lava", 32: "end_stone", 33: "deepslate", 34: "soul_sand"})
MP.BLOQUE.update({"deepslate": "STONE", "end_stone": "SAND", "netherrack": "STONE", "black_concrete": "STONE"})


def _elips(T, c, r, v=0, s=1, k=.18):                                # hueco (o relleno) de borde irregular
    for x in range(int(c[0] - r[0] - 2), int(c[0] + r[0] + 3)):
        for y in range(int(c[1] - r[1] - 2), int(c[1] + r[1] + 3)):
            for z in range(int(c[2] - r[2] - 2), int(c[2] + r[2] + 3)):
                if 0 <= x < T.shape[0] and 0 <= z < T.shape[1] and 0 < y < 127 and ((x - c[0]) / r[0]) ** 2 + ((y - c[1]) / r[1]) ** 2 + ((z - c[2]) / r[2]) ** 2 < 1 + k * 3 * ruido(x * 3 + y * 5, z * 3 + y * 4, s): T[x, z, y] = v


def _mena(x, y, z, hondo=27):                                         # nombre del bloque de roca en (x, y, z): vetas de 2-3 bloques, siempre las mismas
    r = random.Random((x // 2) * 73856093 ^ (y // 2) * 19349663 ^ (z // 2) * 83492791).random(); d = y < hondo; p = "deepslate_" if d else ""
    for lim, n in ((.02, "coal_ore"), (.034, "iron_ore"), (.042, "gold_ore"), (.047, "redstone_ore"), (.052, "lapis_ore"), (.058 if d else .052, "diamond_ore")):
        if r < lim: return p + n
    return "deepslate" if d else ("andesite" if r > .965 else "granite" if r > .94 else "stone")


CZ = 92                                                              # T13: el corte del mundo (caras que miran a la cámara) va en z = CZ
T13G = 36                                                            # y del pasto junto al corte


def T13(t=None):
    """un mundo cortado como pastel: Nether abajo (T13n), sobremundo en medio (T13), isla del End arriba (T13e). Cada uno es su malla para poder moverla.
    Los tiempos de los bloques que desaparecen salen de tomas.t13_tiempos()."""
    import tomas as TM
    q = TM.t13_tiempos(); R = random.Random(13); n = 128; B0 = 22
    # ---- sobremundo
    def alto(x, z):
        d = max(0, 74 - z); return T13G + min(13, d * .3) * (1 + .5 * ruido(x, z, 3)) + (1 if ruido(x * 2, z * 2, 4) > .5 and z < 86 else 0)
    T = np.zeros((n, n, 128), np.uint8)
    for x in range(n):
        for z in range(CZ):
            h = int(alto(x, z)); T[x, z, B0:27] = 33; T[x, z, 27:h - 3] = 1; T[x, z, h - 3:h] = 3; T[x, z, h] = 2; T[x, z, B0] = 7
    for c, r, s in (((41, 29, 91), (11, 3.4, 9), 1), ((86, 27, 90), (9, 3, 8), 5), ((66, 26, 92), (6, 1.8, 5), 8), ((14, 30, 91), (8, 3, 8), 11), ((112, 30, 91), (9, 3.4, 8), 14)): _elips(T, c, r, 0, s)
    for x in range(78, 95):
        for z in range(82, CZ):
            for y in (24, 25):
                if T[x, z, y] == 0 and T[x, z, y - 1]: T[x, z, y] = 31    # charco de lava en la cueva
    M = Mundo(Marco(0, 0, n, girado=False, base=0)); M.terreno(T, 0, 0, lambda a, c: -10.0, bajo=True)
    for k in [k for k in M.B if k[1] == 0]: M.quita(*k)
    nom = lambda x, y, z: _mena(x, y, z) if T[x, z, y] in (1, 33) else ID[int(T[x, z, y])]  # noqa: E731
    for (x, y, z), b in list(M.B.items()):
        if b["nombre"] in ("stone", "deepslate"): b["nombre"] = _mena(x, y, z)
    # bloques que se van: {(x, y, z): t}. Los de los endermen y la columna que se vacía van con hora exacta; los demás, cada vez más seguido
    fuera = dict(q["fijos"]); quieto = q["quietos"]
    for x in range(6, 122):
        for z in range(70, CZ):
            for y in range(B0, 48):
                if not T[x, z, y] or (x, y, z) in fuera or (x, y, z) in quieto: continue
                u = R.random(); orilla_ = min(1, (z - 69) / 9)
                if u < q["cuantos"] * orilla_: fuera[(x, y, z)] = round(q["t0"] + (q["t1"] - q["t0"]) * (R.random() ** .75), 1)
    for (x, y, z), tf in fuera.items():
        if not T[x, z, y]: continue
        M.pon(x, y, z, nom(x, y, z), sube=-10., fuera=tf, **({"axis": "y"} if T[x, z, y] == 33 else {}))
        for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            k = (x + d[0], y + d[1], z + d[2])
            if 0 <= k[0] < n and 0 <= k[2] < CZ and T[k[0], k[2], k[1]] and dict.get(M.B, k) is None: M.pon(*k, nom(*k), sube=-10.)
    bosque(M, lambda x, z: z < 70 or (z < 80 and (x < 26 or x > 100)), 95, tipos=("oak", "oak", "birch"))
    M.matas(.09, flores=.03)
    for (x, y, z), b in list(M.B.items()):                            # la mata se va con su bloque
        if b["nombre"] in PLANTAS and (x, y - 1, z) in fuera: b["fuera"] = fuera[(x, y - 1, z)]
    for x in range(n):                                                # el hueco entre mundos: negro, no una raya de cielo
        for y in range(1, B0):
            M.pon(x, y, 30, "black_concrete", sube=-10.)
        for z in range(CZ, n): M.pon(x, 0, z, "black_concrete", sube=-10.)
    guarda("T13", M)
    # ---- Nether
    N = np.zeros((n, n, 128), np.uint8)
    for x in range(n):
        for z in range(32, CZ):
            N[x, z, 1] = N[x, z, 18] = 7; f = 4 + int(1.6 * ruido(x * 2, z * 2, 7) + 1.2); te = 14 - int(1.8 * ruido(x * 2.3, z * 2.1, 9) + .9)
            N[x, z, 2:f + 1] = 30; N[x, z, te:18] = 30
            if f < 4: N[x, z, f + 1:5] = 31
            if z < 46: N[x, z, 2:18] = 30
    for i in range(16):                                              # columnas de netherrack del suelo al techo
        cx, cz = R.randrange(6, 122), R.randrange(50, 86); r = R.uniform(1.6, 3)
        for x in range(cx - 4, cx + 5):
            for z in range(cz - 4, cz + 5):
                for y in range(2, 18):
                    if 0 <= x < n and math.hypot(x - cx, z - cz) < r + abs(y - 9) * .22 + .5 * ruido(x * 5, y * 7 + z, i): N[x, z, y] = 30
    H = Mundo(Marco(0, 0, n, girado=False, base=0)); H.terreno(N, 0, 0, lambda a, c: -10.0, bajo=True)
    for k in [k for k in H.B if k[1] == 0]: H.quita(*k)
    for (x, y, z), b in list(H.B.items()):
        if b["nombre"] == "netherrack":
            r = random.Random((x // 2) * 7919 ^ (y // 2) * 104729 ^ (z // 2) * 1299709).random()
            if r < .05: b["nombre"] = "nether_quartz_ore"
            elif r < .075: b["nombre"] = "nether_gold_ore"
            elif r < .10 and y < 7: b["nombre"] = "magma_block"
            elif r < .17 and y < 7: b["nombre"] = "soul_sand"
    for i in range(34):                                               # racimos de piedra luminosa colgados del techo
        x, z = R.randrange(4, 124), R.randrange(52, CZ); y = 17
        while y > 5 and N[x, z, y]: y -= 1
        for d in range(9): H.pon(min(n - 1, max(0, x + R.randrange(-1, 2))), y - R.randrange(0, 3), min(CZ - 1, z + R.randrange(-1, 2)), "glowstone", sube=-10.)
    guarda("T13n", H)
    # ---- End
    D = np.zeros((n, n, 128), np.uint8)
    for (cx, cz, rx, rz, top, g_) in ((86, 68, 27, 17, 60, 9), (30, 60, 9, 7, 64, 5), (52, 48, 7, 5, 56, 4)):
        for x in range(n):
            for z in range(CZ):
                d = math.hypot((x - cx) / rx, (z - cz) / rz) * (1 + .16 * ruido(x * 2, z * 2, cx))
                if d < 1: h = top + int(1.4 * ruido(x, z, 6)); D[x, z, h - int(g_ * (1 - d * d) + 1.5 * abs(ruido(x * 4, z * 4, 3))):h + 1] = 32
    E = Mundo(Marco(0, 0, n, girado=False, base=0)); E.terreno(D, 0, 0, lambda a, c: -10.0, bajo=True)
    for k in [k for k in E.B if k[1] == 0]: E.quita(*k)
    for cx, cz, r, h in ((74, 64, 2.4, 11), (89, 60, 3, 15), (101, 68, 2.2, 9)):
        for x in range(cx - 4, cx + 5):
            for z in range(cz - 4, cz + 5):
                if math.hypot(x - cx, z - cz) <= r:
                    for y in range(57, 61 + h): E.pon(x, y, z, "obsidian", sube=-10.)
        E.pon(cx, 61 + h, cz, "bedrock", sube=-10.)
    guarda("T13e", E)


T14G = 12
T14FILA = [("phantom", 50, 3), ("creeper", 54, 1), ("strider", 56, 1), ("zombie", 58, 1), ("parrot", 60, 1), ("iron_golem", 62, 2), ("ghast", 65, 3), ("creaking", 69, 1), ("rabbit", 71, 1), ("warden", 73, 2), ("ravager", 76, 2), ("axolotl", 79, 1), ("enderman", 81, 1)]
T14Z = 56                                                            # la fila de los trece


def T14():
    """el jardín de una casa de jugador (no de aldea): cerca, flores, estanque y el hoyo de un bloque; detrás, el prado con trece lámparas."""
    import tomas as TM
    P = -NUNCA / 4; g = T14G; t_tapa, t_lam = TM.t14_tiempos()

    def alto(x, z):
        d = max(0, math.hypot((x - 66) * .8, z - 70) - 30); return g + min(12, d * (.25 if z < 50 else .2)) * (1 + .4 * ruido(x, z, 8)) + (1.2 * ruido(x * 2, z * 2, 3) if d > 4 else 0)
    M = campo(alto); H = [(66, g, 82)]; M.cavar(H)                   # EL HOYO
    M.pon(66, g, 82, "dirt", sube=-10., pop=t_tapa)
    CO.casa(M, 45, g, 74, P, -10., ancho=11, fondo=9, alto=5, semilla=3)
    camb = {"oak_planks": "birch_planks", "oak_log": "spruce_log", "oak_stairs": "spruce_stairs", "oak_slab": "spruce_slab", "oak_door": "spruce_door", "cobblestone": "stone_bricks"}
    for (x, y, z), b in list(M.B.items()):
        if 43 <= x <= 57 and 72 <= z <= 84 and y >= g and b["nombre"] in camb: b["nombre"] = camb[b["nombre"]]
    for x in range(46, 55):                                          # dentro: piso, muebles y luz
        for z in range(75, 82): M.pon(x, g, z, "spruce_planks", sube=-10.)
    for x, z, n in ((46, 75, "bookshelf"), (47, 75, "bookshelf"), (48, 75, "bookshelf"), (54, 75, "crafting_table"), (53, 75, "barrel"), (54, 78, "bookshelf")): M.pon(x, g + 1, z, n, sube=-10., **({"facing": "up", "open": "false"} if n == "barrel" else {}))
    for x in (47, 50, 53): M.pon(x, g + 3, 75, "wall_torch", facing="south", sube=-10.)
    CER = [(x, 74) for x in range(57, 83) if x not in (65, 66, 67)] + [(82, z) for z in range(75, 93)] + [(x, 92) for x in range(45, 82)] + [(44, z) for z in range(84, 93)]; C_ = set(CER)
    for x, z in CER:
        v = lambda a, b: str((x + a, z + b) in C_).lower()  # noqa: E731
        M.pon(x, M.cima(x, z), z, "birch_fence", north=v(0, -1), south=v(0, 1), east=v(1, 0), west=v(-1, 0), waterlogged="false", sube=-10.)
    for x in (64, 68):                                               # postes de la puerta con farol
        for h in (1, 2): M.pon(x, g + h, 74, "stripped_spruce_log", axis="y", sube=-10.)
        M.pon(x, g + 3, 74, "torch", sube=-10.)
    for z in range(57, 92):
        for x in (65, 66, 67):
            if not (z in range(80, 85)) and random.Random(x * 9 + z).random() < .8 and z not in (T14Z, T14Z + 1) and z > 58: suelo(M, x, z, random.Random(x * 5 + z * 3).choice(("gravel", "coarse_dirt", "gravel", "andesite")))
    for i in range(6):                                               # estanque
        for j in range(4):
            if (i in (0, 5)) and (j in (0, 3)): continue
            M.cavar([(74 + i, g, 85 + j)]); M.pon(74 + i, g, 85 + j, "water", level=0, sube=-10.); M.pon(74 + i, g - 1, 85 + j, "sand", sube=-10.)
    F_ = ("cornflower", "allium", "oxeye_daisy", "red_tulip", "pink_tulip", "azure_bluet", "white_tulip"); R = random.Random(8)
    for x in range(58, 82):
        if x not in (64, 65, 66, 67, 68) and R.random() < .75: M.pon(x, g + 1, 75, R.choice(F_), sube=-10.)
    for x in range(46, 56):
        if x not in (49, 50, 51) and R.random() < .8: M.pon(x, g + 1, 84, R.choice(F_), sube=-10.)
    k = 0
    for m, x0, an in T14FILA:                                         # las trece lámparas (apagadas; las encendidas son lamparas_mc)
        for x in range(x0, x0 + an):
            for z in range(T14Z, T14Z + (2 if an > 1 else 1)): M.pon(x, g + 1, z, "redstone_lamp", lit="false", sube=-10., pop=t_lam[m])
        k += 1
    libre = lambda x, z: 42 <= x <= 84 and 70 <= z <= 94 or 46 <= x <= 86 and 46 <= z <= 72  # noqa: E731
    bosque(M, lambda x, z: not libre(x, z) and not (56 < x < 78 and 92 < z < 112) and (math.hypot(x - 66, z - 70) > 30 or random.Random(x * 5 + z).random() < .12), 110, semilla=21, tipos=("birch", "oak", "birch"))
    M.matas(.10, flores=.03, sin=lambda a, c: 43 <= a <= 82 and 72 <= c <= 92 or 48 <= a <= 84 and 54 <= c <= 59)
    M.matas(.035, flores=.012, semilla=4, sin=lambda a, c: not (57 <= a <= 81 and 76 <= c <= 91) or abs(a - 66) < 4 and c > 78)
    guarda("T14", M)


PLANTAS += ("cornflower", "allium", "oxeye_daisy", "red_tulip", "pink_tulip", "azure_bluet", "white_tulip")
T11G = 10
T11FUEGO = []                                                        # se llena al hornear y se guarda en voxel/T11_fuego.json


def T11():
    """plaza de una aldea recién saqueada: disco de piedra, calle al norte por donde entra el ravager, casas ardiendo."""
    P = -NUNCA / 4; g = T11G; R = random.Random(11)

    def alto(x, z):
        d = max(0, math.hypot((x - 64) * .85, (z - 56) * .8) - 32); return g + min(15, d * (.4 if z < 40 else .22)) * (1 + .4 * ruido(x, z, 6)) + (1.2 * ruido(x * 2, z * 2, 9) if d > 3 else 0)
    M = campo(alto)
    casas = [(48, 44, 8, 7, 0), (72, 43, 8, 7, 1), (45, 28, 9, 7, 1), (74, 27, 8, 7, 0), (84, 54, 7, 7, 0), (35, 56, 8, 7, 1), (50, 84, 8, 7, 0), (74, 85, 8, 7, 0)]
    fuego = []
    for i, (x, z, a, f, arde) in enumerate(casas):
        CO.casa(M, x, g, z, P, -10., ancho=a, fondo=f, alto=4 + i % 2, semilla=20 + i)
        for xx in range(x + 1, x + a - 1):
            for zz in range(z + 1, z + f - 1): M.pon(xx, g, zz, "oak_planks", sube=-10.)
        M.pon(x + a - 2, g + 1, z + 1, "bookshelf", sube=-10.); M.pon(x + a - 2, g + 1, z + 2, "barrel", facing="up", open="false", sube=-10.)
        if arde:                                                      # medio techo comido por el fuego: vigas negras y llamas en el borde
            for (px, py, pz), b in list(M.B.items()):
                if x - 1 <= px <= x + a and z - 1 <= pz <= z + f and py >= g + 3:
                    q = (px - x) / a + .35 * (py - g) / 8 + .25 * R.random()
                    if q > .72 and b["nombre"] in ("oak_stairs", "oak_slab", "oak_planks", "oak_log"): M.quita(px, py, pz)
                    elif q > .55 and b["nombre"] in ("oak_planks", "oak_log"): b["nombre"] = "coal_block"
            tope = {}
            for (px, py, pz) in M.B:
                if x <= px <= x + a - 1 and z <= pz <= z + f - 1 and py > g: tope[(px, pz)] = max(py, tope.get((px, pz), 0))
            for (px, pz), py in tope.items():
                if py >= g + 2 and (px - x) / a > .4 and R.random() < .42: fuego.append([px, py + 1, pz])
    ocup = lambda x, z, m=2: any(a - m <= x <= a + w_ + m and b - m <= z <= b + f + m for a, b, w_, f, _ in casas)  # noqa: E731
    for x in range(40, 90):
        for z in range(10, 100):
            d = math.hypot(x - 64, z - 62); calle = abs(x - 64 + 1.2 * math.sin(z * .13)) < 2.6 and z < 104 or abs(z - 62) < 2 and 42 < x < 86
            if ocup(x, z, -1): continue
            if d < 5.4: suelo(M, x, z, "polished_andesite" if 4.3 < d or d < 1.2 else R.choice(("stone_bricks", "stone_bricks", "stone_bricks", "cracked_stone_bricks", "mossy_stone_bricks")))
            elif d < 11 + 1.5 * ruido(x * 3, z * 3, 4): suelo(M, x, z, R.choice(("gravel", "coarse_dirt", "gravel", "cobblestone", "coarse_dirt")))
            elif calle and R.random() < .88: suelo(M, x, z, R.choice(("coarse_dirt", "gravel", "coarse_dirt", "andesite", "gravel")))
    CO.pozo(M, 74, g + 1, 66, P, -10.); CO.cultivo(M, 38, g, 68, 7, 6, P, -10.)
    for x, z in ((41, 70), (42, 71), (39, 69), (43, 72)): M.quita(x, g + 1, z)
    for x, z in ((53, 54), (75, 53), (52, 70), (68.0, 74), (60, 40), (68, 38)): CO.farol(M, int(x), g + 1, int(z), P, -10.)
    for x, z, h in ((54, 66, 1), (55, 67, 1), (54, 67, 2), (73, 57, 1), (57, 48, 1), (70, 50, 1), (71, 50, 2), (59, 36, 1)):         # pacas y barriles tirados por la incursión
        for q in range(h): M.pon(x, g + 1 + q, z, "hay_block", axis=R.choice("xyz"), sube=-10.)
    for x, z in ((56, 55), (71, 56), (58, 71), (69, 47), (59, 45)): M.pon(x, g + 1, z, R.choice(("oak_planks", "cobblestone", "barrel")), sube=-10., **({}))
    fuego += [[54, g + 3, 67], [71, g + 3, 50]]
    for b in M.B.values():
        if b["nombre"] == "barrel": b["props"] = dict(facing="up", open="false")
    bosque(M, lambda x, z: math.hypot((x - 64) * .85, (z - 56) * .8) > 34, 100, semilla=31, tipos=("oak", "oak", "birch"))
    M.matas(.07, flores=.015, sin=lambda a, c: math.hypot(a - 64, c - 62) < 13 or abs(a - 64) < 5 or ocup(a, c))
    json.dump(fuego, open(os.path.join(AQUI, "voxel", "T11_fuego.json"), "w")); guarda("T11", M)


T12S = 23                                                            # y del agua de arriba; las chinampas van en T12S + 1


def trajinera(M, x, z, colores, y=T12S, **k):
    """trajinera de Xochimilco a lo largo de x (13 bloques): casco plano, mesa y bancas, techo de arco y portada de flores."""
    a, b, c_ = colores; P = lambda i, h, j, n, **kw: M.pon(x + i, y + h, z + j, n, sube=-10., **{**k, **kw})  # noqa: E731
    for i in range(13):
        for j in range(5):
            if i in (0, 12) and j in (0, 4): continue
            P(i, 0, j, "spruce_planks")
            if j in (0, 4) and 1 <= i <= 11 or i in (0, 12): P(i, 1, j, a + "_concrete" if i % 2 else b + "_concrete")
    for i in range(3, 10):
        P(i, 1, 2, "spruce_planks")
        if i % 2: P(i, 1, 1, "spruce_slab", type="bottom", waterlogged="false"); P(i, 1, 3, "spruce_slab", type="bottom", waterlogged="false")
    for i in (2, 6, 10):
        for j in (0, 4):
            for h in (2, 3): P(i, h, j, "spruce_fence", north="false", south="false", east="false", west="false", waterlogged="false")
    for i in range(1, 12):                                           # techo de lona en arco
        for j in range(5): P(i, 5 if 0 < j < 4 else 4, j, (c_ if j in (0, 4) else a if i % 3 else b) + "_wool")
    R = random.Random(x + z)
    for j in range(5):                                               # portada: arco pintado con flores
        for h in range(2, 7):
            if h - 2 + abs(j - 2) * .9 >= 2.7 and (h < 6 or abs(j - 2) < 2) or h == 6 and j == 2: P(12, h, j, R.choice((a, b, c_, "yellow", "magenta")) + "_concrete")
    for j in (1, 2, 3): P(11, 6, j, "orange_tulip" if j != 2 else "poppy")


def ahuejote(M, x, z, alto, s):
    """el sauce flaco de las orillas de las chinampas"""
    R = random.Random(s); y = M.cima(x, z)
    for h in range(3, alto + 2):
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                if (i or j) and (abs(i) + abs(j) < 2 or R.random() < (.55 if h < alto - 1 else .1)) and M.get(x + i, y + h, z + j) is None: M.pon(x + i, y + h, z + j, "birch_leaves", sube=-10.)
    for h in range(alto): M.pon(x, y + h, z, "oak_log", axis="y", sube=-10.)
    M.pon(x, y + alto, z, "birch_leaves", sube=-10.); M.pon(x, y + alto + 1, z, "birch_leaves", sube=-10.)


def T12():
    """canales de Xochimilco: laguna honda (x 34-94, z 38-108) rodeada de chinampas con ahuejotes, trajineras, y los volcanes al fondo."""
    g = T12S + 1; R = random.Random(12); n = 128; T = np.zeros((n, n, 128), np.uint8); ag = np.zeros((n, n), bool); chin = {}
    laguna = lambda x, z: ((x - 64) / 31) ** 6 + ((z - 73) / 36) ** 6 < 1 + .12 * ruido(x * 2, z * 2, 3)  # noqa: E731
    for x in range(n):
        for z in range(n):
            canal = (x + (7 if (z // 17) % 2 else 0)) % 15 < 4 or z % 17 < 3; fuera_ = z < 12 or x < 6 or x > 121 or z > 122
            if laguna(x, z): f = 8 + int(1.3 * ruido(x, z, 5) + 1); T[x, z, 0:f + 1] = 13 if ruido(x * 3, z * 3, 8) > .35 else 12; ag[x, z] = True
            elif canal and not fuera_: T[x, z, 0:15] = 3; ag[x, z] = True
            else:
                h = g + (0 if not fuera_ else int(max(0, (12 - z) * .5) + max(0, 6 - x) * .4 + max(0, x - 121) * .4))
                for cx, cz, al, ra in ((100, 2, 40, 34), (26, 0, 27, 30)):             # el Popocatépetl y el Iztaccíhuatl, a escala de bloques
                    d = math.hypot(x - cx, (z - cz)) / ra
                    if d < 1: h = max(h, g + int(al * (1 - d) ** 1.35 * (1 + .1 * ruido(x * 3, z * 3, cx))))
                T[x, z, 0:h - 3] = 1; T[x, z, h - 3:h] = 3; T[x, z, h] = 2; chin[(x, z)] = h
                if h > g + 11: T[x, z, h - 3:h + 1] = 1
    M = Mundo(Marco(0, 0, n, girado=False, base=0)); M.terreno(T, 0, 0, lambda a, c: -10.0)
    for (x, z), h in chin.items():
        if h > g + 19 + 2 * ruido(x * 4, z * 4, 2) and M.get(x, h, z): M.B[(x, h, z)]["nombre"] = "snow_block"
    for x in range(n):
        for z in range(n):
            if ag[x, z]:
                M.pon(x, T12S, z, "water", level=0, sube=-10.); f = M.cima(x, z) if M.get(x, 8, z) else 9
                y = int(np.max(np.nonzero(T[x, z])[0])) + 1
                if laguna(x, z) and R.random() < (.16 if z > 80 or x < 42 or x > 86 else .05): M.pon(x, y, z, R.choice(("seagrass", "seagrass", "kelp")), sube=-10.)
    orilla = lambda x, z: any(0 <= x + i < n and 0 <= z + j < n and ag[x + i, z + j] for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)))  # noqa: E731
    k = 0
    for (x, z), h in sorted(chin.items()):
        if h != g: continue
        if orilla(x, z):
            if (x * 7 + z * 3) % 5 == 0 and not (56 < x < 72 and z > 104): ahuejote(M, x, z, 7 + (x * 3 + z) % 4, x * n + z); k += 1
            continue
        lote = (x // 5 + z // 4 * 3) % 5                                  # surcos: cempasúchil, maíz, zanahoria, flores
        if lote == 4 or R.random() < .04: continue
        if lote in (1, 2): M.pon(x, g, z, "farmland", moisture=7, sube=-10.); M.pon(x, g + 1, z, *(("wheat",) if lote == 1 else ("carrots",)), age=7, sube=-10.)
        else: M.pon(x, g + 1, z, "orange_tulip" if lote == 0 else R.choice(("dandelion", "poppy", "allium", "oxeye_daisy")), sube=-10.)
    for x, z, w_ in ((14, 58, 0), (104, 66, 1), (22, 92, 2)):
        if (x, z) in chin or True:
            for (a, b, c_) in [k_ for k_ in M.B if x - 1 <= k_[0] <= x + 7 and z - 1 <= k_[2] <= z + 6 and k_[1] > g]: M.quita(a, b, c_)
            for i in range(x - 1, x + 8):
                for j in range(z - 1, z + 7): M.pon(i, g, j, "grass_block", sube=-10.)
            CO.casa(M, x, g, z, -NUNCA / 4, -10., semilla=40 + w_)
    trajinera(M, 58, 41, ("red", "yellow", "lime"))
    for i in range(46):                                              # lirio acuático en las orillas
        x, z = R.randrange(34, 94), R.choice((R.randrange(38, 44), R.randrange(100, 108)))
        if ag[x, z] and M.get(x, T12S + 1, z) is None and M.get(x, T12S, z)["nombre"] == "water": M.pon(x, T12S + 1, z, "lily_pad", sube=-10.)
    guarda("T12", M)
    # las chinampas de la laguna: solo se ven con la cámara fuera del agua (debajo está la sala de los 1 200)
    C_ = Mundo(Marco(0, 0, n, girado=False, base=0)); U = np.zeros((n, n, 128), np.uint8); isla = {}
    for xa, xb in ((36, 43), (47, 57), (72, 81), (85, 92)):
        for za, zb in ((40, 47), (51, 59), (70, 78), (82, 90), (94, 103)):
            for x in range(xa, xb + 1):
                for z in range(za, zb + 1):
                    if laguna(x, z) and not (x in (xa, xb) and z in (za, zb)): U[x, z, 14:g] = 3; U[x, z, g] = 2; isla[(x, z)] = (xa, xb, za, zb)
    C_.terreno(U, 0, 0, lambda a, c: -10.0)
    for k_ in [k_ for k_ in C_.B if k_[1] < 14]: C_.quita(*k_)
    for (x, z), (xa, xb, za, zb) in sorted(isla.items()):
        if x in (xa, xb) or z in (za, zb):
            if (x * 5 + z * 3) % 7 == 0 and not (z > 92 and 55 < x < 73): ahuejote(C_, x, z, 6 + (x + z) % 4, x * n + z)
            continue
        lote = (xa * 3 + za + (z - za) // 4) % 4
        if lote in (1, 2): C_.pon(x, g, z, "farmland", moisture=7, sube=-10.); C_.pon(x, g + 1, z, "wheat" if lote == 1 else "carrots", age=7, sube=-10.)
        elif R.random() < .93: C_.pon(x, g + 1, z, "orange_tulip" if lote == 0 else R.choice(("allium", "poppy", "dandelion")), sube=-10.)
    guarda("T12c", C_)
    B_ = Mundo(Marco(0, 0, n, girado=False, base=0)); trajinera(B_, 56, 62, ("yellow", "magenta", "cyan")); guarda("T12b", B_)


T10G = 12                                                             # piso de la cueva (el primer bloque libre es 13)
T10L = ((56, 65), (72, 64), (54, 53), (74, 52), (60, 45), (68, 45))    # linternas de alma


def T10():
    """Deep Dark: cueva cerrada (x 34-94, z 26-100) con sculk, una calzada de la ciudad antigua y su marco de pizarra reforzada al norte."""
    g = T10G; F = g + 1; R = random.Random(10); n = 128; T = np.zeros((n, n, 128), np.uint8); T[:, :, 0:44] = 33
    for x in range(n):
        for z in range(n):
            d = ((x - 64) / 31) ** 2 + ((z - 63) / 38) ** 2 + .16 * ruido(x * 2, z * 2, 3)
            if d < 1:
                te = F + 5 + 13 * (1 - d) ** .55 + 1.6 * ruido(x * 3, z * 3, 6); pi = F + (int(3.2 * max(0, d - .62) / .38 + .5) if d > .62 else 0)
                if ruido(x * 6, z * 6, 9) > .72: te -= 3 + 2 * R.random()                                         # estalactitas
                T[x, z, pi:int(max(te, pi + 3))] = 0
    M = Mundo(Marco(0, 0, n, girado=False, base=0)); M.terreno(T, 0, 0, lambda a, c: -10.0, bajo=True)
    for (x, y, z), b in list(M.B.items()):
        if b["nombre"] != "deepslate": continue
        q = ruido(x * 2.2 + y, z * 2.2 - y, 17) + (.25 if y <= g + 2 else 0) + (.35 if math.hypot(x - 64, z - 58) < 6 else 0)
        if q > .42: M.pon(x, y, z, "sculk", sube=-10.)
        elif R.random() < .10: M.pon(x, y, z, "cobbled_deepslate" if R.random() < .7 else "tuff", sube=-10.)
    libre = lambda x, z: T[x, z, F] == 0 and T[x, z, g] != 0  # noqa: E731
    for z in range(38, 80):                                          # calzada gastada
        for x in range(60, 69):
            if libre(x, z) and math.hypot(x - 64, z - 58) > 3.2 and R.random() < (.92 if z < 52 else .55): M.pon(x, g, z, R.choice(("deepslate_tiles", "deepslate_tiles", "cracked_deepslate_tiles", "deepslate_bricks")) if x not in (60, 68) else "polished_deepslate", sube=-10.)
    for h in range(3):                                               # gradas y marco
        for x in range(54 + h, 75 - h):
            for z in range(34, 42 - h): M.pon(x, F + h, z, "deepslate_bricks" if (x + z + h) % 5 else "cracked_deepslate_bricks", sube=-10.)
    for x in range(57, 72):
        for y in range(F + 3, F + 12):
            if x in (57, 58, 70, 71) or y in (F + 3, F + 11, F + 10): M.pon(x, y, 37, "reinforced_deepslate", sube=-10.)
    for x, z in T10L:
        for h in range(2): M.pon(x, F + h, z, "polished_deepslate" if h else "chiseled_deepslate", sube=-10.)
        M.pon(x, F + 2, z, "soul_lantern", hanging="false", waterlogged="false", sube=-10.)
    for x, z, al in ((49, 60, 7), (80, 57, 8), (50, 44, 9), (78, 42, 9)):   # pilares rotos de la ciudad
        for h in range(al):
            for i in (0, 1):
                for j in (0, 1):
                    if h < al - 2 or R.random() < .5: M.pon(x + i, F + h, z + j, R.choice(("deepslate_bricks", "deepslate_tiles", "cracked_deepslate_bricks")), sube=-10.)
    for x, z in ((58, 61), (70, 56), (61, 52), (75, 66), (52, 70)):
        if libre(x, z): M.pon(x, F, z, "sculk_shrieker", can_summon="true", shrieking="false", waterlogged="false", sube=-10.)
    for x, z in ((60, 63), (69, 60), (57, 56), (67, 50), (62, 68), (73, 70)):
        if libre(x, z): M.pon(x, F, z, "sculk_sensor", power=0, sculk_sensor_phase="inactive", waterlogged="false", sube=-10.)
    for x, z in ((54, 60), (73, 58)): M.pon(x, g, z, "sculk_catalyst", bloom="false", sube=-10.)
    guarda("T10", M)


PLANTAS += ("seagrass", "kelp", "wheat", "carrots", "soul_lantern", "sculk_sensor", "sculk_shrieker")
# ================================================================================================= T8 · PALE GARDEN (p6_1-5)
T8G = 10
BQ.FOLLAJE_FIJO["pale_oak_leaves"] = (255, 255, 255)            # sin tinte: en el juego la copa del roble pálido es gris clara, no verde
MP.BLOQUE.update({"pale_moss_block": "STONE", "pale_oak_log": "SAND", "pale_oak_leaves": "SNOW", "pale_moss_carpet": "STONE"})


def roble_palido(M, x, z, alto, s, colgantes=.16, radio=4):
    """roble pálido del juego: tronco de 2x2, copa ancha y aplanada y musgo que cuelga."""
    R = random.Random(s); y = M.cima(x, z); hoja = set()
    for h, r in ((alto - 2, radio), (alto - 1, radio), (alto, radio - 1), (alto + 1, radio - 2)):
        for i in range(-r, r + 2):
            for j in range(-r, r + 2):
                d = max(abs(i - .5), abs(j - .5)); e = abs(i - .5) + abs(j - .5)
                if e > r * 1.62 or d > r - .4 and R.random() < .35: continue
                if (i in (0, 1) and j in (0, 1)) and h < alto + 1: continue
                if 0 <= x + i < 128 and 0 <= z + j < 128 and M.get(x + i, y + h, z + j) is None: M.pon(x + i, y + h, z + j, "pale_oak_leaves", sube=-10.); hoja.add((x + i, y + h, z + j))
    for i in (0, 1):
        for j in (0, 1):
            yb = M.cima(x + i, z + j)
            for h in range(yb, y + alto + 1): M.pon(x + i, h, z + j, "pale_oak_log", axis="y", sube=-10.)
    for a, b, c in sorted(hoja):
        if (a, b - 1, c) in hoja or M.get(a, b - 1, c) is not None or R.random() > colgantes: continue
        n = R.randint(1, 4)
        for k in range(1, n + 1):
            if M.get(a, b - k, c) is not None: break
            M.pon(a, b - k, c, "pale_hanging_moss", tip=str(k == n).lower(), sube=-10.)


def T8():
    """Pale Garden de día con tormenta: un claro largo (x 57-72, z 40-84) entre robles pálidos; el corazón del creaking al fondo."""
    g = T8G; R = random.Random(8)

    def alto(x, z):
        d = max(0, abs(x - 64.5) - 9, (38 - z) * .8, z - 90); return g + min(9, d * .16) * (1 + .5 * ruido(x, z, 4)) + (1.1 * ruido(x * 2, z * 2, 7) if d > 2 else 0)
    M = campo(alto)
    for (x, y, z), b in list(M.B.items()):
        if b["nombre"] == "grass_block": b["nombre"] = "pale_moss_block"
    ya = []; claro = lambda x, z: 56 <= x <= 73 and 38 <= z <= 92  # noqa: E731
    fijos = [(53, 62), (75, 58), (52, 49), (74, 47), (60, 35), (68, 33), (54, 74), (76, 70)]
    for i, (x, z) in enumerate(fijos): roble_palido(M, x, z, 7 + i % 3, 80 + i); ya.append((x, z))
    for _ in range(6000):
        x, z = R.randrange(6, 120), R.randrange(6, 120)
        if claro(x, z) or claro(x + 2, z) or any(math.hypot(x - a, z - b) < 7.2 for a, b in ya): continue
        ya.append((x, z)); roble_palido(M, x, z, R.choice((6, 7, 8, 9)), len(ya) + 300)
    xc, zc = 60, 35                                                  # el corazón del creaking late dentro del tronco del fondo, con resina
    M.pon(xc + 1, M.cima(56, 38) + 1, zc + 1, "creaking_heart", axis="y", creaking_heart_state="awake", natural="true", sube=-10.)
    tr = {(a + i, b + j) for a, b in ya for i in (0, 1) for j in (0, 1)}
    for x in range(30, 100):
        for z in range(24, 100):
            y = M.cima(x, z); r = R.random()
            if (x, z) in tr or M.get(x, y, z) is not None: continue
            if r < .20 and not (abs(x - 64) < 3 and z > 44): M.pon(x, y, z, "pale_moss_carpet", bottom="true", north="none", south="none", east="none", west="none", sube=-10.)
            elif r < .225 and abs(x - 64) > 2.5: M.pon(x, y, z, R.choice(("open_eyeblossom", "closed_eyeblossom", "closed_eyeblossom")), sube=-10.)
    for x, z, n in ((58, 57, 3), (71, 63, 2), (58, 69, 2)):          # troncos caídos
        for i in range(n): M.pon(x + i, M.cima(x + i, z), z, "pale_oak_log", axis="x", sube=-10.)
    guarda("T8", M)


PLANTAS += ("pale_hanging_moss", "open_eyeblossom", "closed_eyeblossom", "pale_moss_carpet")
# ================================================================================================= T4 · LA MISMA VOZ A LOS DOS LADOS (p10_4-6)
T4G = 12
MP.BLOQUE.update({"spruce_planks": "WOOD", "stone_bricks": "STONE", "snow": "SNOW"})


def abeto(M, x, z, alto, s):
    """pino del juego con nieve encima de cada rama"""
    R = random.Random(s); y = M.cima(x, z); r = 0; tope = {}
    for h in range(alto + 1, 1, -1):
        r = {0: 0, 1: 1}.get(alto + 1 - h, 1 + (alto + 1 - h) % 3 if alto + 1 - h < 6 else 1 + (alto - h) % 3)
        for i in range(-r, r + 1):
            for j in range(-r, r + 1):
                if abs(i) == r and abs(j) == r and r > 0 or not (0 <= x + i < 128 and 0 <= z + j < 128) or M.get(x + i, y + h, z + j) is not None: continue
                M.pon(x + i, y + h, z + j, "spruce_leaves", sube=-10.); tope[(x + i, z + j)] = max(tope.get((x + i, z + j), 0), y + h)
    for h in range(alto): M.pon(x, y + h, z, "spruce_log", axis="y", sube=-10.)
    for (a, b), h in tope.items():
        if M.get(a, h + 1, b) is None: M.pon(a, h + 1, b, "snow", layers=1, sube=-10.)


def T4():
    """cabaña en la nieve, abierta por el sur como casa de muñecas: a la izquierda el frío, en medio la puerta (x = 62), dentro el cuarto y arriba el estudio."""
    P = -NUNCA / 4; g = T4G; F = g + 1; R = random.Random(4)

    def alto(x, z):
        d = max(0, math.hypot((x - 63) * .8, (z - 62) * .8) - 24); return g + min(22, d * (.55 if z < 45 else .22)) * (1 + .4 * ruido(x, z, 3)) + (1.3 * ruido(x * 2, z * 2, 5) if d > 3 else 0)
    M = campo(alto, temp=0.0, hum=.5)
    for (x, y, z), b in list(M.B.items()):
        if b["nombre"] == "grass_block": b["nombre"] = "snow_block"
    p = lambda x, y, z, n, **k: M.pon(x, y, z, n, sube=-10., **k)  # noqa: E731
    X0, X1, Z0, Z1, S = 62, 74, 53, 61, F + 4                         # muros (la cara sur, z = 62, no existe: es el corte)
    for x in range(X0, X1 + 1):                                      # pisos: planta baja y tapanco
        for z in range(Z0, Z1 + 1): p(x, g, z, "spruce_planks"); p(x, S, z, "spruce_planks" if z > Z0 and X0 < x < X1 else "stripped_spruce_log", **({} if z > Z0 and X0 < x < X1 else dict(axis="x" if z == Z0 else "z")))
        p(x, S, Z1, "stripped_spruce_log", axis="x"); p(x, g, Z1, "stone_bricks")
    for h in range(4):                                               # planta baja
        for z in range(Z0, Z1 + 1):
            for x in (X0, X1):
                if x == X0 and z == 58 and h < 2: continue            # hueco de la puerta
                pie = z in (Z0, Z1); vent = h == 1 or h == 2; esv = vent and (z in (55,) if x == X0 else z in (56, 57, 58))
                if esv: p(x, F + h, z, "glass_pane", north="true", south="true", east="false", west="false", waterlogged="false")
                else: p(x, F + h, z, "spruce_log" if pie else "stone_bricks" if h == 0 else "spruce_planks", **(dict(axis="y") if pie else {}))
        for x in range(X0 + 1, X1): p(x, F + h, Z0, "stone_bricks" if h == 0 or 67 <= x <= 69 else "spruce_planks") if not (h in (1, 2) and x in (64, 65, 72)) else p(x, F + h, Z0, "glass_pane", north="false", south="false", east="true", west="true", waterlogged="false")
    for h, m in (("lower", 0), ("upper", 1)): pass
    A = S + 1                                                        # tapanco bajo techo a dos aguas (cumbrera en x = 68)
    for i in range(0, 8):
        for z in range(Z0 - 1, Z1 + 2):
            for x, f_ in ((X0 - 1 + i, "east"), (X1 + 1 - i, "west")):
                if x == 68: p(68, S + i, z, "spruce_slab", type="bottom", waterlogged="false"); continue
                p(x, S + i, z, "spruce_stairs", facing=f_, half="bottom", shape="straight", waterlogged="false")
                if M.get(x, S + i + 1, z) is None: p(x, S + i + 1, z, "snow", layers=1)
        for x in range(X0 + i, X1 + 1 - i):                           # hastial del fondo con ventana redonda
            if i and (x, i) not in ((67, 3), (68, 3), (69, 3), (68, 4), (67, 2), (68, 2), (69, 2)): p(x, S + i, Z0, "spruce_planks")
            elif i: p(x, S + i, Z0, "glass_pane", north="false", south="false", east="true", west="true", waterlogged="false")
    for i in (1, 2):                                                 # rodapié del tapanco
        for z in range(Z0 + 1, Z1 + 1): p(X0 + i, S + i, z, "spruce_planks"); p(X1 - i, S + i, z, "spruce_planks")
    # estudio de arriba: alfombra, paneles de lana (el cuarto donde se graba), tocadiscos, cofres
    for x in range(65, 72):
        for z in range(56, 61): p(x, A, z, "gray_carpet" if (x + z) % 2 else "light_gray_carpet")
    for x, h, n in ((65, 0, "jukebox"), (66, 0, "note_block"), (65, 1, "potted_fern" if False else "barrel"), (71, 0, "bookshelf"), (70, 0, "barrel"), (71, 1, "bookshelf")): p(x, A + h, 54, n, **(dict(facing="up", open="false") if n == "barrel" else {}))
    for x in (66, 70): p(x, A + 2, 54, "lantern", hanging="true", waterlogged="false") if False else None
    # sala: chimenea, mesa, bancas, librero, cama, alfombra y linternas
    for x in (67, 68, 69):
        for h in range(4): p(x, F + h, 54, "stone_bricks") if not (x == 68 and h < 2) else None
    p(68, F, 54, "campfire", facing="south", lit="true", signal_fire="false", waterlogged="false")
    for h in range(0, 9): p(68, S + h, Z0 - 1, "stone_bricks")
    for x in range(64, 72):
        for z in range(56, 61): p(x, F, z, "red_carpet" if x in (64, 71) or z in (56, 60) else "orange_carpet" if (x + z) % 2 else "white_carpet")
    for x, h, z, n in ((71, 0, 54, "bookshelf"), (71, 1, 54, "bookshelf"), (72, 0, 54, "bookshelf"), (72, 0, 57, "crafting_table"), (72, 0, 59, "barrel"), (63, 0, 54, "barrel"), (63, 1, 54, "hay_block"), (73, 0, 60, "hay_block")): p(x, F + h, z, n, **(dict(facing="up", open="false") if n == "barrel" else dict(axis="y") if n == "hay_block" else {}))
    for x, z in ((65, 57), (71, 57)): p(x, S - 1, z, "lantern", hanging="true", waterlogged="false")
    p(61, F + 2, 60, "wall_torch", facing="west")
    # fuera: senda pisada, cerca, leña y otras cabañas con luz
    for x in range(40, 62):
        for z in (57, 58, 59):
            if R.random() < .75: suelo(M, x, z, R.choice(("coarse_dirt", "gravel", "snow_block")))
    C_ = {(x, 52) for x in range(44, 60)} | {(44, z) for z in range(52, 57)}
    for x, z in C_:
        v = lambda a, b: str((x + a, z + b) in C_).lower()  # noqa: E731
        p(x, M.cima(x, z), z, "spruce_fence", north=v(0, -1), south=v(0, 1), east=v(1, 0), west=v(-1, 0), waterlogged="false")
    for x, z, h in ((59, 54, 3), (60, 54, 3), (59, 55, 2), (60, 55, 1)):
        for q in range(h): p(x, F + q, z, "spruce_log", axis="z")
    casas = [(40, 36, 0), (84, 40, 1), (90, 66, 2), (30, 66, 3), (58, 30, 4)]
    camb = {"oak_planks": "spruce_planks", "oak_log": "spruce_log", "oak_stairs": "spruce_stairs", "oak_slab": "spruce_slab", "oak_door": "spruce_door", "cobblestone": "stone_bricks"}
    for x, z, s in casas:
        antes = set(M.B); CO.casa(M, x, M.cima(x + 3, z + 3) - 1, z, P, -10., semilla=40 + s)
        for k in set(M.B) - antes:
            b = M.B[k]; b["nombre"] = camb.get(b["nombre"], b["nombre"])
            if "stairs" in b["nombre"] and M.get(k[0], k[1] + 1, k[2]) is None: p(k[0], k[1] + 1, k[2], "snow", layers=1)
    libre = lambda x, z: 36 <= x <= 82 and 47 <= z <= 96 or any(a - 4 <= x <= a + 10 and b - 4 <= z <= b + 9 for a, b, _ in casas)  # noqa: E731
    ya = []
    for _ in range(4000):
        x, z = R.randrange(5, 122), R.randrange(5, 122)
        if len(ya) > 150: break
        if libre(x, z) and not (x, z) in ((49, 48),) or any(math.hypot(x - a, z - b) < 5 for a, b in ya): continue
        ya.append((x, z)); abeto(M, x, z, R.choice((6, 7, 8, 9)), len(ya))
    for x, z, h in ((54, 50, 8), (47, 47, 9), (79, 55, 9), (80, 62, 7)): abeto(M, x, z, h, x)
    for x in range(20, 108):                                          # capita de nieve suelta para que el llano no sea una plancha
        for z in range(20, 108):
            y = M.cima(x, z)
            if M.get(x, y, z) is None and (M.get(x, y - 1, z) or {}).get("nombre") == "snow_block" and ruido(x * 5, z * 5, 1) > .15: p(x, y, z, "snow", layers=1 + (ruido(x * 5, z * 5, 1) > .45))
    guarda("T4", M)
    D = Mundo(Marco(0, 0, 128, girado=False, base=0), 0.0, .5); D.V = M.V; D.S = M.S       # la puerta aparte: tiembla y se quita
    for h, m in ((0, "lower"), (1, "upper")): D.pon(62, F + h, 58, "oak_door", facing="east", half=m, hinge="left", open="false", powered="false", sube=-10.)
    guarda("T4b", D)


PLANTAS += ("snow", "lantern", "campfire", "gray_carpet", "light_gray_carpet", "red_carpet", "orange_carpet", "white_carpet")
# ================================================================================================= T2 · DISPAROS EN CÁMARA LENTA (p12_3-6)
T2G = 10
MP.BLOQUE.update({k: "SAND" for k in ("smooth_sandstone", "cut_sandstone", "chiseled_sandstone", "orange_terracotta", "terracotta", "yellow_terracotta", "white_terracotta", "red_terracotta", "brown_terracotta", "gold_block", "quartz_block")})
ID.update({35: "terracotta", 36: "orange_terracotta", 37: "yellow_terracotta", 38: "white_terracotta", 39: "red_terracotta", 40: "brown_terracotta"})
BOOM1, BOOM2 = (57.5, T2G + 1.6, 61.5), (87.5, T2G + 1.6, 62.0)      # centros de las dos explosiones: la lenta (muro) y la de la casa
TEXDE = {"oak_log": "oak_log", "oak_planks": "oak_planks", "cobblestone": "cobblestone", "glass_pane": "glass", "oak_door": "oak_planks", "oak_stairs": "oak_planks", "oak_slab": "oak_planks", "wall_torch": None,
         "sandstone": "sandstone", "smooth_sandstone": "sandstone_top", "cut_sandstone": "cut_sandstone", "chiseled_sandstone": "chiseled_sandstone", "sandstone_wall": "sandstone", "sandstone_stairs": "sandstone"}


def arranca(M, id_, C, r, filtro=lambda k, b: True):
    """saca de M los bloques a menos de r del centro C → zona aparte `id_` (se apaga al estallar) + voxel/<id_>_cajas.json para escombro_mc."""
    D = Mundo(Marco(0, 0, M.m.n, girado=False, base=0), .8, .4); D.V = M.V; D.S = M.S; it = []; R = random.Random(8)
    for k, b in list(M.B.items()):
        d = math.dist((k[0] + .5, k[1] + .5, k[2] + .5), C)
        if b["nombre"] in TEXDE and filtro(k, b) and d < r + R.random() * .9 - .2:
            dict.__setitem__(D.B, k, b); del M.B[k]
            if TEXDE[b["nombre"]]: it.append([*k, TEXDE[b["nombre"]]])
    json.dump(it, open(os.path.join(SAL, id_ + "_cajas.json"), "w")); print("  arranca", id_, len(it)); return D


def T2():
    """desierto con mesetas de terracota, a pleno sol: de oeste a este, el campo de tiro de los sonidos, un muro en ruinas, el duelo TNT-creeper, la casa de un jugador y el pedestal."""
    g = T2G; F = g + 1; R = random.Random(2); FR = [36, 35, 36, 38, 36, 37, 35, 39, 36, 35, 40, 36, 38, 37, 36, 35]

    def alto(x, z):
        d = max(0, 47 - z); dun = 1.8 * ruido(x * 2.1, z * 2.1, 4) + 1.2 if z > 72 or z < 52 else 0
        pared = 0
        if z < 40:
            q = ruido(x * 2.2, 3, 1) * 6 + ruido(x * 5.5, z * 2, 2) * 2.5; borde = 34 + q
            if z < borde: pared = 9 + (5 if z < borde - 5 else 0) + (6 if z < borde - 11 else 0) + (5 if ruido(x * 1.4, 1, 6) > .25 and z < borde - 4 else 0)
        return g + max(0, dun) + pared
    M = Mundo(Marco(0, 0, 128, girado=False, base=0), 2.0, 0.0); T = np.zeros((128, 128, 128), np.uint8)
    for x in range(128):
        for z in range(128):
            h = int(alto(x, z)); T[x, z, 0] = 7; T[x, z, 1:h + 1] = 24
            if h > g + 7:
                for y in range(g + 1, h + 1): T[x, z, y] = FR[(y + (1 if ruido(x, z, 9) > .2 else 0)) % 16]
            else: T[x, z, max(h - 3, 1):h + 1] = 12
    M.terreno(T, 0, 0, lambda a, c: -10.0, lambda a, c: True)
    p = lambda x, y, z, n, **k: M.pon(x, y, z, n, sube=-10., **k)  # noqa: E731
    # campo de tiro (x 34-46): plataforma de arenisca, tres dispensadores hacia el este, tres dianas, la mesa del compositor
    for x in range(33, 48):
        for z in range(56, 63): suelo(M, x, z, "cut_sandstone" if x in (33, 47) or z in (56, 62) else "smooth_sandstone")
    for i, z in enumerate((57, 59, 61)):
        p(39, F, z, "chiseled_sandstone"); p(39, F + 1, z, "dispenser", facing="east", triggered="false")
        p(46, F, z, "sandstone_wall", up="true", north="none", south="none", east="none", west="none", waterlogged="false"); p(46, F + 1, z, "target", power="0")
    for x, z, n in ((34, 57, "jukebox"), (35, 57, "note_block"), (34, 58, "bookshelf")): p(x, F, z, n)
    # muro en ruinas (x 52-62): lo que se lleva la explosión lenta
    for x in range(52, 64):
        hh = 2 + (x * 7 % 3) + (2 if x in (53, 57, 61) else 0)
        for h in range(hh): p(x, F + h, 59, "chiseled_sandstone" if h == hh - 1 and x in (53, 57, 61) else "cut_sandstone" if (x + h) % 4 == 0 else "sandstone")
    for x, z in ((53, 58), (61, 58), (52, 60)): p(x, F, z, "sandstone_stairs", facing="north", half="bottom", shape="straight", waterlogged="false")
    # arena del duelo (x 67-77)
    for x in range(66, 79):
        for z in range(57, 65): suelo(M, x, z, "smooth_sandstone" if 67 <= x <= 77 and 58 <= z <= 63 else "cut_sandstone")
    # la casa del jugador (x 84-91, z 54-59) con su cuarto armado, su huerto y su cerca
    CO.casa(M, 84, F - 1, 54, -NUNCA / 4, -10., ancho=8, fondo=6, alto=5, semilla=21)
    for x, h, z, n, k in ((85, 0, 55, "chest", {}), (86, 0, 55, "bookshelf", {}), (86, 1, 55, "bookshelf", {}), (89, 0, 55, "furnace", dict(facing="south", lit="false")), (90, 0, 55, "barrel", dict(facing="up", open="false")), (90, 1, 55, "potted_cactus", {}), (87, 0, 57, "red_carpet", {}), (88, 0, 57, "white_carpet", {}), (87, 0, 56, "white_carpet", {}), (88, 0, 56, "red_carpet", {})): p(x, F + h, z, n, **k)
    CO.cultivo(M, 93, g, 56, 4, 5, -NUNCA / 4, -10., semilla=3)
    for x in range(85, 91):
        for z in (61, 62, 63): suelo(M, x, z, R.choice(("sandstone", "gravel", "smooth_sandstone")))
    # pedestal del famoso (x 102-108)
    for x in range(101, 110):
        for z in range(56, 64): suelo(M, x, z, "quartz_block" if (x + z) % 2 else "smooth_sandstone")
    for x in range(103, 108):
        for z in range(57, 60): p(x, F, z, "quartz_block")
    for x in range(104, 107):
        for z in range(57, 60): p(x, F + 1, z, "gold_block")
    # cactus y matorral
    libre = lambda x, z: 30 <= x <= 112 and 50 <= z <= 90  # noqa: E731
    for _ in range(1500):
        x, z = R.randrange(4, 124), R.randrange(40, 122)
        if libre(x, z) and not (R.random() < .02 and z < 56) or 97 <= x <= 114 and z < 60: continue
        y = M.cima(x, z)
        if (M.get(x, y - 1, z) or {}).get("nombre") != "sand" or any(M.get(x + a, y, z + b) for a, b in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))): continue
        if R.random() < .16:
            for h in range(R.choice((2, 3, 3))): p(x, y + h, z, "cactus", age="0")
        elif R.random() < .3: p(x, y, z, "dead_bush")
    for x, z, h in ((49, 56, 3), (64, 55, 3), (81, 57, 2), (65, 66, 2), (31, 60, 3)):
        for q in range(h): p(x, F + q, z, "cactus", age="0")
    D1 = arranca(M, "T2b", BOOM1, 5.2); D2 = arranca(M, "T2c", BOOM2, 5.9, lambda k, b: k[1] >= F and k[2] >= 57)
    guarda("T2", M); guarda("T2b", D1); guarda("T2c", D2)


PLANTAS += ("cactus", "potted_cactus", "wall_torch")
# ================================================================================================= T9 · TOAST (p5_1-4)
T9G = 10


def cerezo(M, x, z, alto, s):
    """cerezo del juego: tronco que se abre en dos ramas y copa ancha y aplastada, rosa."""
    R = random.Random(s); y = M.cima(x, z); pon = lambda a, b, c, n, **k: M.pon(a, b, c, n, sube=-10., **k) if 0 <= a < 128 and 0 <= c < 128 and M.get(a, b, c) is None else None  # noqa: E731
    for h in range(alto): pon(x, y + h, z, "cherry_log", axis="y")
    lad = R.choice((-1, 1)); C = [(x, y + alto + 1, z, 3)]
    for q, h0 in ((lad, alto - 3), (-lad, alto - 2)):
        L = R.choice((2, 3))
        for i in range(1, L + 1): pon(x + q * i, y + h0, z, "cherry_log", axis="x")
        for h in range(1, 3): pon(x + q * L, y + h0 + h, z, "cherry_log", axis="y")
        C.append((x + q * L, y + h0 + 3, z + R.choice((-1, 0, 1)), 3))
    for a, b, c, r in C:
        for dy, rr in ((-1, r), (0, r), (1, r - 1), (2, r - 2)):
            for i in range(-rr, rr + 1):
                for k in range(-rr, rr + 1):
                    if i * i + k * k <= rr * rr + 1 and not (dy == -1 and (i * i + k * k < 3 or R.random() < .35)): pon(a + i, b + dy, c + k, "cherry_leaves")


def T9():
    """arboleda de cerezos de mañana: claro florido con cabaña rosa, cerca y senda."""
    g = T9G; F = g + 1; R = random.Random(9)

    def alto(x, z):
        d = max(0, math.hypot(x - 66, (z - 66) * 1.05) - 17); return g + min(20, d * (.17 if z < 52 else .12)) * (1 + .35 * ruido(x, z, 5)) + (1.1 * ruido(x * 2, z * 2, 7) if d > 2 else 0)
    M = campo(alto, temp=.8, hum=.4); p = lambda x, y, z, n, **k: M.pon(x, y, z, n, sube=-10., **k)  # noqa: E731
    CO.casa(M, 71, g, 47, -NUNCA / 4, -10., ancho=8, fondo=6, alto=5, semilla=9)
    camb = {"oak_planks": "birch_planks", "oak_log": "cherry_log", "oak_stairs": "cherry_stairs", "oak_slab": "cherry_slab", "oak_door": "cherry_door", "cobblestone": "stone_bricks"}
    for k, b in list(M.B.items()): b["nombre"] = camb.get(b["nombre"], b["nombre"])
    for x, h, z, n, k in ((72, 1, 48, "bookshelf", {}), (72, 2, 48, "bookshelf", {}), (77, 1, 48, "barrel", dict(facing="up", open="false")), (75, 1, 49, "pink_carpet", {}), (74, 1, 49, "white_carpet", {})): p(x, g + h, z, n, **k)
    for x, z in ((71, 54), (73, 54), (76, 54), (78, 54)): p(x, F, z, R.choice(("pink_tulip", "allium", "white_tulip")))
    x, z = 74, 53
    for z in range(53, 68):                                           # senda de la puerta al claro
        for a in (x, x + 1): suelo(M, a, z, R.choice(("gravel", "coarse_dirt", "gravel")))
        if z % 3 == 0: x -= 1
    C_ = {(a, 46) for a in range(82, 92)} | {(82, b) for b in range(46, 60)} | {(a, 60) for a in range(82, 92)}
    for a, b in C_:
        if a == 82 and b in (53, 54): continue
        v = lambda i, j: str((a + i, b + j) in C_ and not (a + i == 82 and b + j in (53, 54))).lower()  # noqa: E731
        p(a, M.cima(a, b), b, "cherry_fence", north=v(0, -1), south=v(0, 1), east=v(1, 0), west=v(-1, 0), waterlogged="false")
    ya = [(52, 56), (56, 49), (64, 50), (85, 70), (50, 66), (88, 44), (47, 47), (60, 41), (69, 41), (80, 41)]
    for i, (a, b) in enumerate(ya): cerezo(M, a, b, 4 + i % 2, 100 + i)
    for _ in range(3000):
        a, b = R.randrange(6, 122), R.randrange(6, 122)
        if len(ya) > 88: break
        if math.hypot(a - 66, b - 66) < 22 or (45 <= b and 58 <= a <= 92 and b < 100) or any(math.hypot(a - i, b - j) < 8 for i, j in ya): continue
        ya.append((a, b)); cerezo(M, a, b, R.choice((4, 5, 6)), len(ya))
    lib = lambda a, b: 57 <= a <= 74 and 59 <= b <= 76  # noqa: E731
    for a in range(4, 124):                                           # pétalos bajo los cerezos, flores y pasto en el claro
        for b in range(4, 124):
            y = M.cima(a, b)
            if (M.get(a, y - 1, b) or {}).get("nombre") != "grass_block" or M.get(a, y, b) is not None: continue
            d = min(math.hypot(a - i, b - j) for i, j in ya); r = R.random()
            if d < 5.5 and r < .5: p(a, y, b, "pink_petals", facing=R.choice(("north", "south", "east", "west")), flower_amount=R.choice((2, 3, 4)))
            elif lib(a, b): continue                              # el escenario de los conejos, limpio: una flor en primer plano los tapaba
            elif r < .13: p(a, y, b, "short_grass")
            elif r < .26: p(a, y, b, R.choice(("oxeye_daisy", "pink_tulip", "allium", "cornflower", "dandelion", "azure_bluet", "white_tulip")))
    guarda("T9", M)


PLANTAS += ("pink_petals", "pink_carpet")
# ================================================================================================= T6 · LA CIUDAD VACÍA DEL CIELO (p8_3) y su aldea (T6b, p8_5)
T6G = 66
MP.BLOQUE.update({"mossy_stone_bricks": "STONE", "cracked_stone_bricks": "STONE", "stone_bricks": "STONE", "moss_block": "GRASS", "chiseled_stone_bricks": "STONE"})
PIEDRA = ("stone_bricks", "mossy_stone_bricks", "mossy_stone_bricks", "mossy_stone_bricks", "cracked_stone_bricks", "mossy_cobblestone")
T6TUMBA = (70, 60)                                                   # la lápida (bloque x, z); la losa sale hacia el sur


def T6():
    """ciudad de piedra en ruinas sobre una isla flotante comida por el musgo: avenida oeste-este, arquería al norte, casas sin techo y una tumba; debajo, nubes y un valle."""
    g = T6G; F = g + 1; R = random.Random(6); n = 128; T = np.zeros((n, n, 128), np.uint8)
    for x in range(n):                                               # el valle, muy abajo
        for z in range(n):
            h = int(9 + 5 * ruido(x, z, 3) + 3 * ruido(x * 2.3, z * 2.1, 8)); T[x, z, 0] = 7; T[x, z, 1:h] = 1; T[x, z, h] = 2
            if h < 7: T[x, z, h] = 12; T[x, z, h + 1:8] = 9
    ISLAS = ((64, 55, 31, 17.5, g, 25), (17, 48, 9, 7, g + 5, 11), (112, 44, 11, 8, g - 6, 12), (104, 72, 5, 4, g + 7, 7), (24, 76, 5, 4.5, g - 9, 7))
    for cx, cz, rx, rz, top, gr in ISLAS:
        for x in range(n):
            for z in range(n):
                d = math.hypot((x - cx) / rx, (z - cz) / rz) * (1 + .13 * ruido(x * 2.2, z * 2.2, cx))
                if d >= 1: continue
                h = top + (int(2.5 * max(0, (46 - z) / 9)) if top == g and z < 46 else 0); b = h - int(gr * (1 - d ** 1.5) * (.75 + .3 * ruido(x * 4, z * 4, 2)) + 1.5 + 2 * abs(ruido(x * 7, z * 6, 5)))
                T[x, z, b:h + 1] = 1; T[x, z, max(b, h - 2):h] = 3; T[x, z, h] = 2
    M = Mundo(Marco(0, 0, n, girado=False, base=0), .7, .8); M.terreno(T, 0, 0, lambda a, c: -10.0, bajo=True)
    p = lambda x, y, z, q, **k: M.pon(x, y, z, q, sube=-10., **k)  # noqa: E731
    en = lambda x, z: 0 <= x < n and 0 <= z < n and T[x, z, g] == 2 and T[x, z, g + 1] == 0  # noqa: E731
    for x in range(34, 96):                                          # avenida gastada
        for z in range(56, 64):
            if en(x, z) and R.random() < (.93 if 57 <= z <= 62 else .5): p(x, g, z, R.choice(PIEDRA + ("moss_block",)))
    for i, x in enumerate(range(40, 90, 5)):                         # arquería: pilares cada 5 y arco entre ellos; dos vanos caídos
        alto = 7 if i not in (3, 7) else 4
        for h in range(alto): p(x, F + h, 53, "chiseled_stone_bricks" if h == 0 else R.choice(PIEDRA)); p(x, F + h, 52, R.choice(PIEDRA))
        if i in (3, 7) or i + 1 in (3, 7) or x + 5 > 85: continue
        for j in range(1, 5):
            for z in (52, 53):
                p(x + j, F + 6, z, R.choice(PIEDRA)); p(x + j, F + 7, z, R.choice(PIEDRA)) if R.random() < .75 else None
                if j in (1, 4): p(x + j, F + 5, z, "stone_brick_stairs", facing="west" if j == 1 else "east", half="top", shape="straight", waterlogged="false")
    def ruina(x0, z0, an, fo, al, s):                                # casa sin techo, con huecos de ventana y puerta
        r = random.Random(s); y0 = max((M.cima(a, b) for a in (x0, x0 + an) for b in (z0, z0 + fo)), default=F)
        for a in range(x0, x0 + an + 1):
            for b in range(z0, z0 + fo + 1):
                if not (0 <= a < n and T[a, b, g]): continue
                p(a, y0 - 1, b, r.choice(PIEDRA))
                if not (a in (x0, x0 + an) or b in (z0, z0 + fo)): continue
                hh = al - int(2.6 * abs(ruido(a * 9, b * 9, s)) + r.random() * 1.6) + (2 if (a, b) == (x0, z0) else 0)
                for h in range(hh):
                    if h in (0, 1) and b == z0 + fo and a == x0 + an // 2 or h in (2, 3) and ((a - x0) % 3 == 2 and b in (z0, z0 + fo) or (b - z0) % 3 == 2 and a in (x0, x0 + an)): continue
                    p(a, y0 + h, b, r.choice(PIEDRA))
    for a in ((42, 43, 7, 6, 6, 1), (53, 41, 8, 7, 9, 2), (65, 42, 7, 6, 7, 3), (76, 43, 8, 6, 6, 4), (108, 42, 6, 5, 5, 5), (14, 45, 5, 5, 6, 6)): ruina(*a)
    for x0, al in ((60, 15), (74, 11)):                               # dos torres rotas al fondo
        for h in range(al):
            for a in range(4):
                for b in range(4):
                    if a in (0, 3) or b in (0, 3):
                        if h > al - 4 and R.random() < .25 * (h - al + 5): continue
                        p(x0 + a, F + 3 + h, 38 + b, R.choice(PIEDRA))
    for x, z, h in ((41, 66, 2), (47, 67, 1), (84, 66, 3), (90, 62, 2), (79, 67, 1)):   # muñones de columna en primer plano, lejos de la tumba
        for k in range(h):
            if en(x, z): p(x, F + k, z, R.choice(PIEDRA))
    tx, tz = T6TUMBA                                                 # la tumba
    for h in range(2): p(tx, F + h, tz, ("mossy_stone_bricks", "chiseled_stone_bricks")[h])
    p(tx, F + 2, tz, "stone_brick_slab", type="bottom", waterlogged="false")
    for z in (tz + 1, tz + 2): p(tx, F, z, "mossy_cobblestone_slab", type="bottom", waterlogged="false")
    for x, z, q in ((tx - 1, tz, "fern"), (tx + 1, tz, "short_grass")): p(x, F, z, q)
    for (x, y, z), b in list(M.B.items()):                            # musgo encima de los muros, enredadera en las caras sur, pasto y azaleas
        if y < 40 or not 0 <= z + 1 < n: continue
        q = b["nombre"]; arr = M.get(x, y + 1, z)
        if q in PIEDRA and arr is None and y > g and R.random() < .55: p(x, y + 1, z, "moss_carpet")
        if q in PIEDRA and y > g and M.get(x, y, z + 1) is None and R.random() < .30 and ruido(x * 5, y * 4, 3) > -.1: p(x, y, z + 1, "vine", north="true", south="false", east="false", west="false", up="false")
        if q == "grass_block" and arr is None and z < 65 and not (66 <= x <= 73 and 57 <= z):
            r = R.random()
            if r < .20: p(x, y + 1, z, "short_grass")
            elif r < .26: p(x, y + 1, z, "fern")
            elif r < .29: p(x, y + 1, z, R.choice(("azalea", "flowering_azalea")))
            elif r < .32: p(x, y + 1, z, R.choice(("oxeye_daisy", "azure_bluet", "dandelion")))
    for x, z in ((35, 60), (92, 55), (108, 39), (13, 52)):
        y = M.cima(x, z)
        if y > 40: M.roble(x, z, -NUNCA / 4, 5, semilla=x, hoja="azalea_leaves")
    bosque(M, lambda x, z: M.cima(x, z) < 30, 60, semilla=12)
    guarda("T6", M)
    # ---- la aldea del final, a la MISMA altura (se prende cuando la ciudad se apaga)
    def alto(x, z): d = max(0, math.hypot(x - 66, z - 60) - 20); return g + min(14, d * (.26 if z < 50 else .12)) * (1 + .4 * ruido(x, z, 6))
    B = campo(alto, temp=.7, hum=.8); q_ = lambda x, y, z, nm, **k: B.pon(x, y, z, nm, sube=-10., **k)  # noqa: E731
    C_ = ((55, 47), (69, 46), (80, 52), (46, 56), (40, 40), (88, 40))
    for i, (x, z) in enumerate(C_): CO.casa(B, x, B.cima(x + 3, z + 3) - 1, z, -NUNCA / 4, -10., semilla=30 + i)
    camb = {"oak_planks": "spruce_planks", "oak_stairs": "spruce_stairs", "oak_slab": "spruce_slab", "oak_door": "spruce_door", "oak_log": "stripped_oak_log"}
    for b in B.B.values(): b["nombre"] = camb.get(b["nombre"], b["nombre"])
    CO.pozo(B, 63, g, 51, -NUNCA / 4, -10.)
    casa_ = lambda x, z: any(a - 1 <= x <= a + 7 and b - 1 <= z <= b + 6 for a, b in C_) or 62 <= x <= 67 and 50 <= z <= 55  # noqa: E731
    for x in range(44, 92):
        for w_ in (0, 1, 2):
            z = 57 + w_                                              # recto: en cada quiebre asomaba una cuña negra (el sendero es 1/16 más bajo)
            if not casa_(x, z): suelo(B, x, z, "dirt_path")
    for x, z, q in ((61, 55, "hay_block"), (61, 54, "hay_block"), (75, 55, "composter"), (59, 55, "barrel")): q_(x, B.cima(x, z), z, q, **({"axis": "y"} if q == "hay_block" else {"level": 0} if q == "composter" else {"facing": "up", "open": "false"}))
    for (x, y, z), b in list(B.B.items()):
        if b["nombre"] != "grass_block" or B.get(x, y + 1, z) is not None or 64 <= x <= 70 and 58 <= z <= 68: continue
        r = R.random(); fl = ruido(x * 3, z * 3, 4) > .35
        if r < .13: q_(x, y + 1, z, "short_grass")
        elif r < (.40 if fl else .16): q_(x, y + 1, z, R.choice(("poppy", "poppy", "dandelion", "cornflower")))
    bosque(B, lambda x, z: not casa_(x, z) and (z < 42 or math.hypot(x - 66, z - 60) > 27), 80, semilla=8, tipos=("birch", "oak", "birch"))
    guarda("T6b", B)


# ================================================================================================= T7 · EL GHAST Y EL GATO (p7_0-3)
T7G = 12                                                             # piso del cuarto; la lava queda en y = 8
T7MURO = 40                                                          # cara sur del muro liso donde cae la sombra
MP.BLOQUE.update({"nether_bricks": "STONE", "basalt": "STONE", "blackstone": "STONE", "warped_nylium": "GRASS", "warped_wart_block": "PLANT", "crimson_nylium": "STONE"})
ID.update({41: "blackstone", 42: "warped_nylium", 43: "basalt"})


def T7():
    """salón del Nether: muro liso de netherrack al norte (z 40), lago de lava, y al sur, metido en el risco, un estudio con la pared abierta hacia la lava."""
    g = T7G; F = g + 1; R = random.Random(7); n = 128; T = np.zeros((n, n, 128), np.uint8)
    for x in range(n):
        for z in range(n):
            te = 47 + 4 * ruido(x * 2, z * 2, 3); T[x, z, 0] = 7; T[x, z, 1:5] = 30; T[x, z, 5:9] = 31
            lado = min(x - 22 - 3 * ruido(z * 3, 1, 2), 106 - x - 3 * ruido(z * 3, 5, 4))
            if z < T7MURO or lado < 0: T[x, z, 1:92] = 30; continue
            if lado < 9: T[x, z, 5:int(9 + (9 - lado) ** 1.5 * .5 + 1.4 * ruido(x * 5, z * 5, 1))] = 30       # talud
            if z < T7MURO + 3 and ruido(x * 4, z, 8) > .1: T[x, z, 5:10] = 30
            if z >= 82: T[x, z, 5:(g + 1 if 50 <= x <= 80 else g + 6 + int(3 * ruido(x * 3, z * 2, 6)))] = 30
            elif z >= 78 and ruido(x * 5, z * 5, 2) > (81 - z) * .25 - .1: T[x, z, 5:11] = 30
            T[x, z, int(te):92] = 30
            if ruido(x * 5, z * 5, 9) > .78 and z < 78: T[x, z, int(te) - 5 - int(4 * R.random()):92] = 30
    M = Mundo(Marco(0, 0, n, girado=False, base=0), 2., 0.); M.terreno(T, 0, 0, lambda a, c: -10.0, bajo=True); p = lambda x, y, z, q, **k: M.pon(x, y, z, q, sube=-10., **k)  # noqa: E731
    for (x, y, z), b in list(M.B.items()):
        if b["nombre"] != "netherrack": continue
        r = random.Random((x // 2) * 7919 ^ (y // 2) * 104729 ^ (z // 2) * 1299709).random(); muro = z == T7MURO - 1 and 40 <= x <= 92 and y < 48
        if muro: continue                                             # el muro de la sombra, liso
        if r < .04: b["nombre"] = "nether_quartz_ore"
        elif r < .06: b["nombre"] = "nether_gold_ore"
        elif r < .12 and y < 12: b["nombre"] = "magma_block"
        elif r < .22 and z < 82: b["nombre"] = "blackstone"
    for _ in range(26):                                              # piedra luminosa en el techo y las orillas, nunca sobre el muro
        x, z = R.randrange(24, 104), R.randrange(44, 78); y = 90
        while y > 20 and T[x, z, y]: y -= 1
        for d in range(12): p(x + R.randrange(-1, 2), y - R.randrange(0, 4), z + R.randrange(-1, 2), "glowstone")
    for x0, z0, h in ((33, 62, 19), (96, 58, 24), (36, 50, 28), (98, 70, 14)):   # columnas de basalto que salen de la lava
        for a in range(-2, 3):
            for b in range(-2, 3):
                for y in range(5, 8 + h - int(3 * math.hypot(a, b)) - R.randrange(0, 3)):
                    if math.hypot(a, b) < 2.4: p(x0 + a, y, z0 + b, "basalt", axis="y")
    for x0, an in ((42, 4), (88, 5), (34, 3)):                       # cascadas de lava que enmarcan el muro
        for y in range(9, 45):
            for a in range(an): p(x0 + a, y, T7MURO + (0 if x0 != 34 else 3), 'lava', level=0)
    # el estudio: x 57-73, z 82-94, techo en y 18; la pared norte es un ventanal sin vidrio
    for x in range(56, 75):
        for z in range(82, 97):
            p(x, g, z, "spruce_planks" if (x + z) % 7 else "dark_oak_planks")
            for y in range(F, 25):
                if y >= 18: p(x, y, z, "dark_oak_planks" if y == 18 else "netherrack")
                elif x in (56, 74) or z == 96: p(x, y, z, "stripped_spruce_log" if z % 4 == 2 and z != 96 else "spruce_planks", **({"axis": "y"} if z % 4 == 2 and z != 96 else {}))
                elif z == 82:
                    if y == F or x in (57, 73): p(x, y, z, "stripped_dark_oak_log" if x in (57, 73) else "dark_oak_planks", **({"axis": "y"} if x in (57, 73) else {}))
                    elif y == 17: p(x, y, z, "dark_oak_slab", type="top", waterlogged="false")
    for x in (*range(44, 56), *range(75, 86)):                        # fachada del risco a los lados del ventanal
        for z in range(82, 90):
            for y in range(F, 22 + int(3 * ruido(x * 5, z * 4, 2))): p(x, y, z, "netherrack")
    for x in range(58, 73): p(x, 17, 88, "dark_oak_log", axis="x")
    for x, z in ((60, 86), (70, 86), (65, 91)): p(x, 17, z, "lantern", hanging="true", waterlogged="false")
    for x, y, z, q, k in ((57, 13, 84, "bookshelf", {}), (57, 14, 84, "bookshelf", {}), (57, 15, 84, "bookshelf", {}), (57, 13, 85, "bookshelf", {}), (57, 14, 85, "bookshelf", {}), (57, 13, 86, "jukebox", {}), (57, 13, 87, "barrel", dict(facing="up", open="false")), (57, 14, 87, "potted_warped_fungus", {}),
                          (73, 13, 84, "note_block", {}), (73, 14, 84, "note_block", {}), (73, 13, 85, "note_block", {}), (73, 13, 86, "bookshelf", {}), (73, 14, 86, "bookshelf", {}), (73, 15, 86, "bookshelf", {}), (73, 13, 87, "bookshelf", {}),
                          (69, 13, 84, "spruce_planks", {}), (70, 13, 84, "note_block", {}), (71, 13, 84, "spruce_planks", {})): p(x, y, z, q, **k)
    for x in range(61, 67): p(x, F, 83, "spruce_planks"); p(x, F, 84, "spruce_slab", type="top", waterlogged="false")   # repisa del ventanal
    for x in (62, 63): p(x, F + 1, 84, "red_carpet"); p(x, F + 1, 83, "red_carpet")
    for x in range(62, 71):
        for z in range(86, 93): p(x, F, z, "orange_carpet" if x in (62, 70) or z in (86, 92) else "brown_carpet")
    guarda("T7", M)


# ================================================================================================= T3 · LAVA, FRÍO Y EL STRIDER QUE NO SOBREVIVIÓ (p11_1-4)
T3G = 11                                                             # y del nilio en la playa; la superficie de la lava está en y = 10


def T3():
    """bosque distorsionado (azul verdoso) a la orilla de un mar de lava: playa ancha al sur, hongos gigantes a los lados, pilares de basalto y cascadas de lava al fondo."""
    g = T3G; F = g + 1; R = random.Random(3); n = 128; T = np.zeros((n, n, 128), np.uint8)
    for x in range(n):
        for z in range(n):
            T[x, z, 0] = 7; T[x, z, 1:6] = 30; T[x, z, 6:10] = 31; or_ = 60 + 2.2 * ruido(x * 3, 1, 4) + 7 * max(0, abs(x - 66) - 20) * -.09
            if z >= or_:
                h = g if z >= or_ + 1.2 else g - 1; h += int(min(9, max(0, abs(x - 66) - 17) * .3 + max(0, z - 88) * .2) * (1 + .4 * ruido(x * 2, z * 2, 7)))
                T[x, z, 1:h] = 30; T[x, z, h] = 42
            for ix, iz, ir in ((62, 44, 3.6), (76, 48, 4.2), (51, 47, 4.4), (69, 36, 5), (88, 40, 6), (40, 38, 6)):
                if math.hypot(x - ix, z - iz) < ir + 1.2 * ruido(x * 5, z * 5, 6): T[x, z, 1:g] = 30; T[x, z, g] = 42
            if z >= or_ + 4 and ruido(x * 4, z * 4, 12) > .52: T[x, z, g if T[x, z, g] == 42 else g + 1] = 30 if T[x, z, g] == 42 else 0
            if z < 26: T[x, z, 1:int(22 + 14 * (1 - z / 26) + 8 * ruido(x * 2.4, z * 2, 5))] = 30
            te = int(62 + 5 * ruido(x * 2, z * 2, 9) - (8 if ruido(x * 4, z * 4, 1) > .6 else 0)); T[x, z, te:92] = 30
    M = Mundo(Marco(0, 0, n, girado=False, base=0), 2., 0.); M.terreno(T, 0, 0, lambda a, c: -10.0, bajo=True)
    p = lambda x, y, z, q, **k: M.pon(x, y, z, q, sube=-10., **k) if 0 <= x < n and 0 <= z < n else None  # noqa: E731
    for (x, y, z), b in list(M.B.items()):
        if b["nombre"] == "netherrack":
            r = random.Random((x // 2) * 7919 ^ (y // 2) * 104729 ^ (z // 2) * 1299709).random(); b["nombre"] = "nether_quartz_ore" if r < .05 else "magma_block" if r < .12 and y < 12 else "blackstone" if r < .2 else "netherrack"
    for _ in range(14):
        x0, z0 = R.randrange(8, 120), R.randrange(28, 50); h = R.randrange(4, 15); r0 = R.uniform(1.2, 2.6)
        if 54 < x0 < 80 and z0 > 30 or min(math.hypot(x0 - a, z0 - b) for a, b in ((51, 47), (88, 40), (40, 38))) < 7: continue
        for a in range(-3, 4):
            for b in range(-3, 4):
                d = math.hypot(a, b)
                if d < r0:
                    for y in range(6, 10 + h - int(2.5 * d) - R.randrange(0, 2)): p(x0 + a, y, z0 + b, "basalt" if R.random() < .9 else "blackstone", **{"axis": "y"})
    for x0 in (30, 57, 84, 104):                                       # cascadas de lava del paredón
        for y in range(9, 30):
            for a in range(3):
                z = 26
                while z > 2 and not T[x0 + a, z, y]: z -= 1
                p(x0 + a, y, z + 1, "lava", level=0)
    suelo = lambda x, z: next((y + 1 for y in range(40, 0, -1) if M.get(x, y, z) is not None), 1)      # noqa: E731 — NO usar M.cima en el Nether: devuelve el techo

    def hongo(x, z, al, s):                                            # hongo distorsionado gigante
        r = random.Random(s); y = suelo(x, z)
        for h in range(al): p(x, y + h, z, "warped_stem", axis="y")
        rr = 3 if al > 8 else 2
        for dy, q in ((-1, rr), (0, rr), (1, rr - 1), (2, rr - 2)):
            for a in range(-rr, rr + 1):
                for b in range(-rr, rr + 1):
                    m = max(abs(a), abs(b))
                    if m > q or dy == -1 and m < rr or dy == -1 and r.random() < .35 or (a, b) == (0, 0) and dy < 1 or m == q == rr and abs(a) == abs(b) and r.random() < .6: continue
                    p(x + a, y + al + dy - 1, z + b, "shroomlight" if r.random() < .09 else "warped_wart_block")
    ya = [(50, 62), (47, 69), (83, 63), (86, 70), (55, 61), (78, 61), (62, 44), (76, 48), (51, 47), (69, 36), (88, 40), (40, 38)]
    for i, (x, z) in enumerate(ya): hongo(x, z, (8, 11, 9, 12, 7, 9, 9, 11, 8, 13, 12, 14)[i], 60 + i)
    for _ in range(900):
        x, z = R.randrange(5, 123), R.randrange(60, 122)
        if len(ya) > 46: break
        if 52 <= x <= 82 or any(math.hypot(x - a, z - b) < 6 for a, b in ya) or (M.get(x, suelo(x, z) - 1, z) or {}).get("nombre") != "warped_nylium": continue
        ya.append((x, z)); hongo(x, z, R.randrange(6, 13), len(ya))
    for (x, y, z), b in list(M.B.items()):
        if b["nombre"] != "warped_nylium" or M.get(x, y + 1, z) is not None: continue
        r = R.random(); esc = 60 <= x <= 71 and 60 <= z <= 67 or 62 <= x <= 69 and z <= 78
        if esc: continue
        if r < .22: p(x, y + 1, z, "nether_sprouts" if r < .12 else "warped_roots")
        elif r < .25: p(x, y + 1, z, "warped_fungus")
    for x, z in ((57, 63), (57, 66), (77, 64), (78, 67), (57, 70)): p(x, suelo(x, z), z, R.choice(("warped_fungus", "warped_roots", "nether_sprouts")))
    for x, z in ((61, 68), (62, 68), (63, 68), (68, 68), (69, 68), (70, 69), (60, 67), (71, 68)): p(x, suelo(x, z), z, "nether_sprouts")
    for cx, cz, cr in ((61.6, 66.8, 1.5), (68.6, 68.0, 1.3), (64.6, 69.2, .9), (70.6, 64.4, 1.4), (59.6, 64.0, 1.3), (66.4, 63.2, .9), (72.6, 67.0, 1.2), (65.8, 72.0, 1.3)):      # calvas de netherrack al ras: que el piso no sea una alfombra
        for x in range(int(cx - 2), int(cx + 4)):
            for z in range(int(cz - 2), int(cz + 4)):
                y = suelo(x, z) - 1; b = M.get(x, y, z)
                if b and b.get("nombre") == "warped_nylium" and math.hypot(x + .5 - cx, z + .5 - cz) < cr: p(x, y, z, "netherrack")
    guarda("T3", M)


# ================================================================================================= T5 · LA GALLETA Y EL NÚMERO MÁS GRANDE (p9_2-4)
T5G = 12
MP.BLOQUE.update({"jungle_log": "WOOD", "jungle_leaves": "PLANT", "podzol": "PODZOL" if "PODZOL" in MP.COL else "DIRT"})


def T5():
    """selva a mediodía con un claro largo que corre al este (la avenida del número): tocón del loro, percha, bambú, melones y un estanque."""
    g = T5G; F = g + 1; R = random.Random(5)
    claro = lambda x, z: 57 <= z <= 71 + 3 * math.sin(x * .13) and x > 14 or math.hypot((x - 32) / 15, (z - 78) / 17) < 1 or (z - 71) < (100 - 71) and 8 < x < 44 and z > 60 or 57 <= z < 103 - (x - 22) * .33 and x > 20  # noqa: E731

    def alto(x, z):
        d = 0 if claro(x, z) else min(abs(z - 57), abs(z - 73)); return g + (min(13, d * .3) * (1 + .4 * ruido(x, z, 5)) if z < 57 else min(5, d * .12))
    M = campo(alto, temp=.95, hum=.9); p = lambda x, y, z, q, **k: M.pon(x, y, z, q, sube=-10., **k) if 0 <= x < 128 and 0 <= z < 128 and M.get(x, y, z) is None else None  # noqa: E731

    def arbol(x, z, al, s):
        r = random.Random(s); y = M.cima(x, z); gordo = al > 14
        for h in range(al):
            for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)) if gordo else ((0, 0),): p(x + a, y + h, z + b, "jungle_log", axis="y")
            if h > 1 and r.random() < .5: p(x, y + h, z + (2 if gordo else 1), "vine", north="true", south="false", east="false", west="false", up="false")
        for k, (cy, rr) in enumerate(((al, 4 if gordo else 3), (al - 4, 2)) if al > 8 else ((al, 3),)):
            ox, oz = (0, 0) if k == 0 else (r.choice((-3, 3)), r.choice((-1, 2)))
            for dy, q in ((-1, rr), (0, rr), (1, rr - 1)):
                for a in range(-q, q + 1):
                    for b in range(-q, q + 1):
                        if a * a + b * b <= q * q + 1.5 and not (dy == -1 and r.random() < .4): p(x + a + ox, y + cy + dy, z + b + oz, "jungle_leaves")
    ya = []
    for _ in range(6000):
        x, z = R.randrange(3, 125), R.randrange(3, 125)
        if len(ya) > 170: break
        if claro(x, z) or claro(x, min(127, z + 3)) or claro(x, max(0, z - 2)) and z > 70 or any(math.hypot(x - a, z - b) < 5 for a, b in ya) or z > 92 and x < 60: continue
        ya.append((x, z)); arbol(x, z, R.choice((6, 7, 9, 11, 13, 16) if z < 57 else (5, 6, 7)), len(ya))
    p(36, F, 75, "stripped_jungle_log", axis="y")                      # el tocón del loro silvestre
    for q in ((35, 74, "fern"), (37, 74, "short_grass"), (22, 72, "melon")): p(q[0], F, q[1], q[2])
    p(29, F, 75, "jungle_fence", north="false", south="false", east="false", west="false", waterlogged="false"); p(29, F + 1, 75, "jungle_slab", type="bottom", waterlogged="false")   # percha del loro de casa
    for x, z in ((18, 66), (19, 67), (18, 68), (17, 66)):                       # bambú
        for h in range(R.randrange(5, 9)): p(x, F + h, z, "bamboo", age=1, leaves="large" if h > 4 else "small" if h > 2 else "none", stage=0)
    for (x, y, z), b in list(M.B.items()):
        if b["nombre"] != "grass_block" or M.get(x, y + 1, z) is not None: continue
        r = R.random(); esc = 24 <= x <= 41 and 70 <= z <= 92 or z in (63, 64, 65, 66, 71, 72, 73) and claro(x, z)
        if esc: continue
        if claro(x, z): r *= 3
        if r < .16: p(x, y + 1, z, "short_grass")
        elif r < .28: p(x, y + 1, z, "fern")
        elif r < .33 and not claro(x, z): p(x, y + 1, z, "jungle_leaves")
        elif .33 <= r < .34: p(x, y + 1, z, R.choice(("melon", "blue_orchid")))
    guarda("T5", M)


PLANTAS += ("moss_carpet", "vine", "fern", "azalea", "flowering_azalea", "oxeye_daisy", "azure_bluet", "cornflower", "nether_sprouts", "warped_roots", "warped_fungus", "bamboo", "blue_orchid", "red_carpet", "orange_carpet", "brown_carpet", "potted_warped_fungus", "lantern")
MUNDOS = dict(elenco=elenco, T6=T6, T7=T7, T3=T3, T5=T5, T9=T9, T2=T2, T8=T8, T4=T4, T1=T1, T13=T13, T14=T14, T11=T11, T12=T12, T10=T10)
if __name__ == "__main__":
    for t in sys.argv[1:] or list(MUNDOS): MUNDOS[t]()
