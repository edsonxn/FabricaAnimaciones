# -*- coding: utf-8 -*-
"""Terreno REAL de Minecraft Alpha 1.2.0 – Beta 1.7.3 a partir de la semilla (Gavilán, 23-dic-2026).
Réplica propia del generador (java.util.Random + ruido de Perlin por octavas + clima simplex + capa superficial con playas).
Lo que NO replica: cuevas, lagos, vetas ni árboles (dependen del estado de todo el chunk); los árboles los pone mundos.py.
  T = terreno(semilla, cx0, cz0, nx, nz)  → uint8[x, z, y] con ids del juego: 0 aire 1 piedra 2 pasto 3 tierra 7 bedrock 9 agua 12 arena 13 grava 79 hielo
Comprobación: python betagen.py  (colina de pack.png 116/76/-31, cámara 49,16 / 0,72; panorama 61,48 / 75 / -68,73)."""
import numpy as np
from numba import njit

MASK = (1 << 48) - 1


class JRandom:
    def __init__(self, s):
        self.s = (s ^ 0x5DEECE66D) & MASK

    def next(self, b):
        self.s = (self.s * 0x5DEECE66D + 0xB) & MASK
        r = self.s >> (48 - b)
        return r - (1 << b) if r >> (b - 1) else r

    def nextInt(self, n):
        if n & (n - 1) == 0:
            return (n * self.next(31)) >> 31 if n > 1 else (self.next(31), 0)[1]
        while True:
            b = self._n31(); v = b % n
            if b - v + (n - 1) < (1 << 31):
                return v

    def _n31(self):
        self.s = (self.s * 0x5DEECE66D + 0xB) & MASK
        return self.s >> 17

    def next31(self):
        return self._n31()

    def nextDouble(self):
        self.s = (self.s * 0x5DEECE66D + 0xB) & MASK
        a = self.s >> 22
        self.s = (self.s * 0x5DEECE66D + 0xB) & MASK
        return ((a << 27) + (self.s >> 21)) / float(1 << 53)


def _ri(R, n):                                                 # nextInt(n) correcto también para potencias de 2
    if n & (n - 1) == 0:
        return (n * R._n31()) >> 31
    return R.nextInt(n)


def _perlin(R):
    x, y, z = R.nextDouble() * 256, R.nextDouble() * 256, R.nextDouble() * 256
    p = list(range(256))
    for i in range(256):
        j = _ri(R, 256 - i) + i
        p[i], p[j] = p[j], p[i]
    return x, y, z, p + p


def _oct(R, n):
    L = [_perlin(R) for _ in range(n)]
    return np.array([q[:3] for q in L]), np.array([q[3] for q in L], dtype=np.int64)


@njit(cache=True)
def _g3(h, x, y, z):
    h &= 15
    u = x if h < 8 else y
    v = y if h < 4 else (x if (h == 12 or h == 14) else z)
    return (-u if h & 1 else u) + (-v if h & 2 else v)


@njit(cache=True)
def _g2(h, x, z):
    j = h & 15
    a = (1 - ((j & 8) >> 3)) * x
    b = 0.0 if j < 4 else (x if (j == 12 or j == 14) else z)
    return (-a if j & 1 else a) + (-b if j & 2 else b)


@njit(cache=True)
def _fade(t):
    return t * t * t * (t * (t * 6 - 15) + 10)


@njit(cache=True)
def ruido(O, P, x0, y0, z0, nx, ny, nz, sx, sy, sz):
    out = np.zeros((nx, nz, ny))
    amp = 1.0
    for o in range(len(O)):
        ox, oy, oz = O[o]
        p = P[o]
        fx, fy, fz = sx * amp, sy * amp, sz * amp
        k = 1.0 / amp
        for i in range(nx):
            X = (x0 + i) * fx + ox
            xi = int(np.floor(X)); xf = X - xi; xi &= 255; u = _fade(xf)
            for j in range(nz):
                Z = (z0 + j) * fz + oz
                zi = int(np.floor(Z)); zf = Z - zi; zi &= 255; w = _fade(zf)
                if ny == 1:
                    A = p[p[xi]] + zi; B = p[p[xi + 1]] + zi
                    a = _g2(p[A], xf, zf); a += u * (_g3(p[B], xf - 1, 0.0, zf) - a)
                    b = _g3(p[A + 1], xf, 0.0, zf - 1); b += u * (_g3(p[B + 1], xf - 1, 0.0, zf - 1) - b)
                    out[i, j, 0] += (a + w * (b - a)) * k
                    continue
                ant = -1; a = b = c = d = 0.0
                for q in range(ny):
                    Y = (y0 + q) * fy + oy
                    yi = int(np.floor(Y)); yf = Y - yi; yi &= 255; v = _fade(yf)
                    if q == 0 or yi != ant:                    # la rareza del juego: el gradiente se queda con el primer y de la celda
                        ant = yi
                        A = p[xi] + yi; AA = p[A] + zi; AB = p[A + 1] + zi
                        B = p[xi + 1] + yi; BA = p[B] + zi; BB = p[B + 1] + zi
                        a = _g3(p[AA], xf, yf, zf); a += u * (_g3(p[BA], xf - 1, yf, zf) - a)
                        b = _g3(p[AB], xf, yf - 1, zf); b += u * (_g3(p[BB], xf - 1, yf - 1, zf) - b)
                        c = _g3(p[AA + 1], xf, yf, zf - 1); c += u * (_g3(p[BA + 1], xf - 1, yf, zf - 1) - c)
                        d = _g3(p[AB + 1], xf, yf - 1, zf - 1); d += u * (_g3(p[BB + 1], xf - 1, yf - 1, zf - 1) - d)
                    e = a + v * (b - a); f = c + v * (d - c)
                    out[i, j, q] += (e + w * (f - e)) * k
        amp /= 2
    return out


_GR = np.array([[1, 1, 0], [-1, 1, 0], [1, -1, 0], [-1, -1, 0], [1, 0, 1], [-1, 0, 1], [1, 0, -1], [-1, 0, -1],
                [0, 1, 1], [0, -1, 1], [0, 1, -1], [0, -1, -1]], dtype=np.float64)


@njit(cache=True)
def _simplex(O, P, GR, x0, z0, nx, nz, sx, sz, lac):
    F2 = 0.5 * (np.sqrt(3.0) - 1); G2 = (3 - np.sqrt(3.0)) / 6
    out = np.zeros((nx, nz)); sx /= 1.5; sz /= 1.5
    per = 1.0; fr = 1.0
    for o in range(len(O)):
        p = P[o]; amp = 0.55 / per
        for i in range(nx):
            X = (x0 + i) * sx * fr + O[o, 0]
            for j in range(nz):
                Y = (z0 + j) * sz * fr + O[o, 1]
                s = (X + Y) * F2; a = int(np.floor(X + s)); b = int(np.floor(Y + s))
                t = (a + b) * G2; x = X - (a - t); y = Y - (b - t)
                i1, j1 = (1, 0) if x > y else (0, 1)
                a &= 255; b &= 255; n = 0.0
                for q in range(3):
                    di, dj = (0, 0) if q == 0 else ((i1, j1) if q == 1 else (1, 1))
                    xx = x - di + q * G2; yy = y - dj + q * G2
                    g = p[a + di + p[b + dj]] % 12
                    k = 0.5 - xx * xx - yy * yy
                    if k > 0:
                        n += k * k * k * k * (GR[g, 0] * xx + GR[g, 1] * yy)
                out[i, j] += 70.0 * n * amp
        fr *= lac; per *= 0.5
    return out


def _s64(x):
    x &= (1 << 64) - 1
    return x - (1 << 64) if x >> 63 else x


class Beta:
    def __init__(self, semilla):
        self.semilla = semilla
        R = JRandom(semilla)
        self.lo, self.hi, self.main, self.playa, self.sup, self.esc, self.prof, self.bosque = [
            _oct(R, n) for n in (16, 16, 8, 4, 4, 10, 16, 8)]
        self.tem = _oct(JRandom(_s64(semilla * 9871)), 4)
        self.hum = _oct(JRandom(_s64(semilla * 39811)), 4)
        self.ext = _oct(JRandom(_s64(semilla * 0x84a59)), 2)

    def clima(self, x, z, nx=16, nz=16):
        T = _simplex(*self.tem, _GR, x, z, nx, nz, .025, .025, .25)
        H = _simplex(*self.hum, _GR, x, z, nx, nz, .05, .05, 1 / 3)
        E = _simplex(*self.ext, _GR, x, z, nx, nz, .25, .25, 0.5882352941176471) * 1.1 + .5
        t = (T * .15 + .7) * .99 + E * .01
        t = 1 - (1 - t) ** 2
        h = (H * .15 + .5) * .998 + E * .002
        return np.clip(t, 0, 1), np.clip(h, 0, 1)

    def densidad(self, cx, cz):
        x, z = cx * 4, cz * 4
        d = 684.412
        t, h = self.clima(cx * 16, cz * 16)
        g = ruido(*self.esc, x, 10, z, 5, 1, 5, 1.121, 1.0, 1.121)[:, :, 0]
        p = ruido(*self.prof, x, 10, z, 5, 1, 5, 200.0, 1.0, 200.0)[:, :, 0]
        m = ruido(*self.main, x, 0, z, 5, 17, 5, d / 80, d / 160, d / 80)
        lo = ruido(*self.lo, x, 0, z, 5, 17, 5, d, d, d)
        hi = ruido(*self.hi, x, 0, z, 5, 17, 5, d, d, d)
        i = np.arange(5) * 3 + 1
        T = t[np.ix_(i, i)]; H = h[np.ix_(i, i)] * T
        k = 1 - (1 - H) ** 4
        s = np.minimum((g + 256) / 512 * k, 1)
        q = p / 8000
        q = np.where(q < 0, -q * .3, q) * 3 - 2
        neg = q < 0
        q = np.where(neg, np.maximum(q / 2, -1) / 1.4 / 2, np.minimum(q, 1) / 8)
        s = np.maximum(np.where(neg, 0, s), 0) + .5
        q = q * 17 / 16
        c = 17 / 2 + q * 4
        Y = np.arange(17)[None, None, :]
        o = (Y - c[:, :, None]) * 12 / s[:, :, None]
        o = np.where(o < 0, o * 4, o)
        a, b, e = lo / 512, hi / 512, (m / 10 + 1) / 2
        D = np.where(e < 0, a, np.where(e > 1, b, a + (b - a) * e)) - o
        f = np.clip((np.arange(17) - 13) / 3.0, 0, 1)[None, None, :]
        return D * (1 - f) - 10 * f, t, h

    def chunk(self, cx, cz):
        D, t, h = self.densidad(cx, cz)
        B = _llena(D, t)
        s = 1 / 32
        arena = ruido(*self.playa, cx * 16, cz * 16, 0, 16, 16, 1, s, s, 1.0)[:, 0, :]
        # ojo: la llamada del juego pone (x, z, 0): el eje «y» del ruido es z
        grava = ruido(*self.playa, cx * 16, 109.0134, cz * 16, 16, 1, 16, s, 1.0, s)[:, :, 0]
        piedra = ruido(*self.sup, cx * 16, cz * 16, 0, 16, 16, 1, s * 2, s * 2, s * 2)[:, 0, :]
        seed = (cx * 341873128712 + cz * 132897987541) & ((1 << 64) - 1)
        _superficie(B, arena, grava, piedra, t, h, np.uint64((seed ^ 0x5DEECE66D) & MASK))
        return B


@njit(cache=True)
def _llena(D, t):
    B = np.zeros((16, 16, 128), np.uint8)
    for i in range(4):
        for j in range(4):
            for k in range(16):
                for x in range(4):
                    for z in range(4):
                        for y in range(8):
                            u, w, v = x / 4, z / 4, y / 8
                            c = 0.0
                            for a in range(2):
                                for b in range(2):
                                    for e in range(2):
                                        c += D[i + a, j + b, k + e] * (u if a else 1 - u) * (w if b else 1 - w) * (v if e else 1 - v)
                            X, Z, Y = i * 4 + x, j * 4 + z, k * 8 + y
                            if c > 0:
                                B[X, Z, Y] = 1
                            elif Y < 64:
                                B[X, Z, Y] = 79 if (t[X, Z] < .5 and Y >= 63) else 9
    return B


@njit(cache=True)
def _desierto(t, h):
    h = h * t
    if t < .1: return False
    if h < .2: return not (t < .5) and t >= .95
    return False


@njit(cache=True)
def _superficie(B, arena, grava, piedra, t, h, s):
    M = np.uint64((1 << 48) - 1); A = np.uint64(0x5DEECE66D); C = np.uint64(0xB)
    def nd(s):
        s = (s * A + C) & M; a = s >> np.uint64(22); s = (s * A + C) & M
        return s, (float(a) * 134217728.0 + float(s >> np.uint64(21))) / 9007199254740992.0
    def ni(s, n):                                               # n = 5 o 4
        s = (s * A + C) & M; r = int(s >> np.uint64(17))
        return s, ((r * n) >> 31) if n == 4 else r % n
    for k in range(16):
        for l in range(16):                                     # B[l, k]: l = x, k = z
            s, r = nd(s); fa = arena[l, k] + r * .2 > 0
            s, r = nd(s); fg = grava[l, k] + r * .2 > 3
            s, r = nd(s); i1 = int(piedra[l, k] / 3 + 3 + r * .25)
            j1 = -1
            des = _desierto(t[l, k], h[l, k])
            top0, fil0 = (12, 12) if des else (2, 3)
            top, fil = top0, fil0
            for y in range(127, -1, -1):
                s, r5 = ni(s, 5)
                if y <= r5:
                    B[l, k, y] = 7; continue
                b = B[l, k, y]
                if b == 0:
                    j1 = -1; continue
                if b != 1: continue
                if j1 == -1:
                    if i1 <= 0:
                        top, fil = 0, 1
                    elif 60 <= y <= 65:
                        top, fil = top0, fil0
                        if fg: top, fil = 0, 13
                        if fa: top, fil = 12, 12
                    if y < 64 and top == 0: top = 9
                    j1 = i1
                    B[l, k, y] = top if y >= 63 else fil
                elif j1 > 0:
                    j1 -= 1; B[l, k, y] = fil
                    if j1 == 0 and fil == 12:
                        s, j1 = ni(s, 4); fil = 24


def terreno(semilla, x0, z0, nx, nz):
    """bloques [x0, x0+nx) × [z0, z0+nz) → uint8[nx, nz, 128]"""
    G = Beta(semilla)
    c0, c1, d0, d1 = x0 >> 4, (x0 + nx - 1) >> 4, z0 >> 4, (z0 + nz - 1) >> 4
    T = np.zeros(((c1 - c0 + 1) * 16, (d1 - d0 + 1) * 16, 128), np.uint8)
    for a in range(c0, c1 + 1):
        for b in range(d0, d1 + 1):
            T[(a - c0) * 16:(a - c0) * 16 + 16, (b - d0) * 16:(b - d0) * 16 + 16] = G.chunk(a, b)
    i, j = x0 - c0 * 16, z0 - d0 * 16
    return T[i:i + nx, j:j + nz]


def alturas(T):
    """y del bloque sólido más alto (sin agua) y del más alto (con agua)"""
    sol = (T != 0) & (T != 9)
    return 127 - np.argmax(sol[:, :, ::-1], 2), 127 - np.argmax((T != 0)[:, :, ::-1], 2)


COL = {0: (0, 0, 0), 1: (125, 125, 125), 2: (110, 170, 70), 3: (134, 96, 67), 7: (60, 60, 60), 9: (50, 80, 220), 12: (219, 207, 163),
       13: (150, 140, 140), 24: (210, 200, 150), 79: (170, 200, 255)}


def vista(T, ruta, marcas=(), esc=5):
    from PIL import Image, ImageDraw
    _, H = alturas(T)
    nx, nz = H.shape
    im = np.zeros((nz, nx, 3), np.uint8)
    for x in range(nx):
        for z in range(nz):
            c = COL.get(int(T[x, z, H[x, z]]), (255, 0, 255)); k = .55 + (H[x, z] - 60) / 60
            if z and H[x, z - 1] > H[x, z]: k *= .85
            im[z, x] = [min(255, max(0, int(q * k))) for q in c]
    I = Image.fromarray(im).resize((nx * esc, nz * esc), 0); d = ImageDraw.Draw(I)
    for x, z in marcas:
        d.ellipse([x * esc - 6, z * esc - 6, x * esc + 6, z * esc + 6], outline=(255, 0, 0), width=3)
    I.save(ruta)


if __name__ == "__main__":
    import sys, time
    t0 = time.time()
    T = terreno(3257840388504953787, 0, -112, 192, 192); H, _ = alturas(T)
    print("pack.png · camara suelo", H[49, 112], "· colina 116,-31:", H[116, 81], "· entorno\n", H[108:126, 73:90])
    vista(T, "../previews/_terreno_pack.png", [(49, 112), (116, 81)])
    T = terreno(2151901553968352745, -32, -160, 192, 192); H, _ = alturas(T)
    print("panorama · suelo bajo 61,-69:", H[61 + 32, -69 + 160], "(cámara y 75 → pies 73,4)")
    vista(T, "../previews/_terreno_pano.png", [(93, 91)])
    print(round(time.time() - t0, 1), "s")
