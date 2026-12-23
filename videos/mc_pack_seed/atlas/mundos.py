# -*- coding: utf-8 -*-
"""mc_pack_seed · los MUNDOS de bloques de las tomas Atlas (Kit Atlas VOXEL, docs/estilo_atlas3d.md §11). Gavilán, 23-dic-2026.
  python -X utf8 videos/mc_pack_seed/atlas/mundos.py [T1 …]   → atlas/voxel/<id>.{json,bin,_atlas.png} + <id>_mapa.jpg
El terreno es el REAL de la semilla (betagen.py: réplica del generador de Alpha 1.2–Beta 1.7.3, comprobada contra el icono y
contra las coordenadas publicadas). Todo se escribe en coordenadas REALES del mundo; el MARCO las pasa a las del mapa:
  girado=True  → el «arriba» del papel es el ESTE (así la cámara de pack.png, que mira al este, cabe en ±35° de giro)
  girado=False → norte arriba (T7, donde se leen coordenadas)
"""
import json, math, os, random, sys, time
import numpy as np
from PIL import Image
os.environ.setdefault("MC_PACK", "programmer_art")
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
    def __init__(self, marco, temp=.8, hum=.4, pack="programmer_art"):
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
    def terreno(self, T, X0, Z0, sube, dentro=lambda a, c: True, pasto=True, corte=None):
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
        for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1)):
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
    """le da cuerpo al agua: sube el alfa de su casilla en <id>_atlas.png (T8 no: ahí el fondo ES la toma; T13 menos: témpanos)."""
    from PIL import Image
    if id_.startswith("T8"):
        return
    J = json.load(open(os.path.join(SAL, id_ + ".json"), encoding="utf-8")); k = J["tiles"].get("block/water_still")
    if k is None:
        return
    cel, _, W, H = J["celda"]; f = os.path.join(SAL, id_ + "_atlas.png"); im = Image.open(f).convert("RGBA"); por = W // cel
    caja = (k % por * cel, k // por * cel, k % por * cel + cel, k // por * cel + cel); q = im.crop(caja); a0 = q.getextrema()[3]
    q.putalpha(228 if id_ == "T13" else AGUA); im.paste(q, caja); im.save(f); print("  agua", id_, a0, "→", q.getextrema()[3])


# ================================================================================================= la colina de pack.png
ARBOLES = dict(cima1=(120, -41, 6), cima2=(117, -36, 4), der1=(133, -28, 5), der2=(143, -23, 5), inf1=(110, -38, 5), inf2=(105, -24, 5),
               d1=(111, -16, 4), d2=(113, -13, 5), r3=(121, -13, 5), izq=(95, -39, 4), izq2=(111, -49, 5), dder=(129, -8, 5))
CASCADA = [(115, y, -31) for y in range(76, 71, -1)] + [(114, 71, -31), (114, 70, -31), (113, 70, -31), (113, 69, -31), (112, 69, -31), (112, 68, -31), (111, 68, -31), (110, 68, -31)]


def cae_agua(M, x=115, y=76, z=-31, tope=26):
    """el agua como en el juego: cae mientras haya aire debajo y, si topa, corre un bloque al oeste (sin saltos en diagonal: se veían cubos sueltos)."""
    aire = lambda x, y: M.V[(*M.m.loc(x, z), y - M.m.base)] == 0  # noqa: E731
    sal = []
    while len(sal) < tope and aire(x, y):
        sal.append((x, y, z))
        if aire(x, y - 1): y -= 1
        else: x -= 1
    return sal


def colina(marco, sube, dentro=lambda a, c: True, t_arb=lambda x, z, s: s + DR + .1, t_casc=0, arboles=True, matas=.03, semilla_extra=7, pack="programmer_art"):
    """el terreno real de pack.png con sus árboles (sitios sacados del icono), la cascada de (116, 76, −31) y bosque alrededor."""
    T = np.load(os.path.join(SAL, "_pack.npy"))
    M = Mundo(marco, pack=pack)
    M.terreno(T, 0, -128, sube, dentro)
    M.cavar([(116, 76, -31)])
    cs = [(116, 76, -31)] + cae_agua(M)
    for i, q in enumerate(cs):
        M.p(*q, "water", sube=M.subeR(q[0], q[2]), pop=t_casc + i * .055, **({"alto": 1} if i > 1 and cs[i - 1][0] == q[0] else {}))
    if arboles:
        for i, (x, z, h) in enumerate(ARBOLES.values()):
            M.roble(x, z, t_arb(x, z, M.subeR(x, z)), h, semilla=20 + i)
        R, puestos = random.Random(semilla_extra), [(x, z) for x, z, _ in ARBOLES.values()]
        n = marco.n
        for _ in range(700):                                     # bosque fuera del encuadre del icono (detrás y a los lados)
            x, z = R.randrange(marco.x0 + 4, marco.x0 + n - 4), R.randrange(marco.z0 + 4, marco.z0 + n - 4)
            ang = math.degrees(math.atan2(z - .72, x - 49.16))
            if x > 49 and -43 < ang < -3 and x < 175 or any(math.hypot(x - p, z - q) < 5.5 for p, q in puestos):
                continue
            a, c = marco.loc(x, z)
            if not dentro(a, c) or M.B.get((a, M.cima(x, z) - 1 - marco.base, c), {}).get("nombre") != "grass_block" or M.cima(x, z) < 65:
                continue
            puestos.append((x, z))
            M.roble(x, z, t_arb(x, z, M.subeR(x, z)), R.choice((4, 5, 6)), semilla=len(puestos))
    if matas:
        M.matas(matas, pasto=False)
    return M


if __name__ == "__main__":
    import tomas_def as TD
    for t in sys.argv[1:] or list(TD.MUNDOS):
        TD.MUNDOS[t]()
