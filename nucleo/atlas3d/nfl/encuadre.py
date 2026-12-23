# -*- coding: utf-8 -*-
"""ENCUADRE SIN GPU (22-dic-2026, Tlacuache): dibuja en esquema lo que verá la cámara de una toma NFL y avisa de piezas encimadas.
Usa la misma matemática que el motor (cámara `curvaMono`, rutas Hermite, reloj lineal), así que se corrige un encuadre en segundos,
sin hacer fila por la tarjeta gráfica. No reemplaza a los cuadros de verdad: sirve para llegar a ellos ya corregido.

  python nucleo/atlas3d/nfl/encuadre.py <toma.json> <hoja.jpg> t1 t2 …      hoja con un esquema por segundo
  python nucleo/atlas3d/nfl/encuadre.py <toma.json> --choques               pares de piezas a menos de .78 yd (se atraviesan)
"""
import json
import math
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 960, 540
MAPA, D = 100.0, 100.0


def lineal(k, t):
    if t <= k[0][0]:
        return k[0][1]
    for (a, va), (b, vb) in zip(k, k[1:]):
        if t <= b:
            return va + (vb - va) * (t - a) / max(b - a, 1e-6)
    return k[-1][1]


def mono(ts, ys, t):
    n = len(ts)
    if n == 1 or t <= ts[0]:
        return ys[0]
    if t >= ts[-1]:
        return ys[-1]
    d = [(ys[i + 1] - ys[i]) / max(ts[i + 1] - ts[i], 1e-6) for i in range(n - 1)]
    m = [0.0] * n
    for i in range(1, n - 1):
        if d[i - 1] * d[i] > 0:
            h0, h1 = ts[i] - ts[i - 1], ts[i + 1] - ts[i]
            w1, w2 = 2 * h1 + h0, h1 + 2 * h0
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    i = 0
    while i < n - 2 and t > ts[i + 1]:
        i += 1
    h = ts[i + 1] - ts[i]
    s = (t - ts[i]) / h
    s2, s3 = s * s, s ** 3
    return (2 * s3 - 3 * s2 + 1) * ys[i] + (s3 - 2 * s2 + s) * h * m[i] + (-2 * s3 + 3 * s2) * ys[i + 1] + (s3 - s2) * h * m[i + 1]


def pos(R, t):
    if t <= R[0][0]:
        return R[0][1], R[0][2]
    if t >= R[-1][0]:
        return R[-1][1], R[-1][2]
    i = 0
    while t > R[i + 1][0]:
        i += 1
    a, b = R[i], R[i + 1]
    dt = b[0] - a[0]
    s = (t - a[0]) / dt

    def tan(k):
        if k == 0 or k == len(R) - 1:
            return 0, 0
        p, q, n = R[k - 1], R[k], R[k + 1]
        if q[1:] == p[1:] or q[1:] == n[1:]:
            return 0, 0
        return (n[1] - p[1]) / (n[0] - p[0]), (n[2] - p[2]) / (n[0] - p[0])
    m0, m1 = tan(i), tan(i + 1)
    h = 2 * s ** 3 - 3 * s ** 2 + 1, s ** 3 - 2 * s ** 2 + s, -2 * s ** 3 + 3 * s ** 2, s ** 3 - s ** 2
    return tuple(h[0] * a[c + 1] + h[1] * dt * m0[c] + h[2] * b[c + 1] + h[3] * dt * m1[c] for c in (0, 1))


class Vista:
    def __init__(self, E, t):
        k = E["camara"]
        ts = [q["t"] for q in k]
        C = lambda f, d=0: mono(ts, [q.get(f, d) for q in k], t)  # noqa: E731
        u, v, di, inc, g, self.fov, y = C("u"), C("v"), C("dist"), math.radians(C("incl")), math.radians(C("giro")), C("fov", 35), C("y")
        o = ((u - .5) * MAPA, y, (v - .5) * 2 * (100 / 3.0))                     # v: 66,7 yd de alto de mapa
        self.p = (o[0] + di * math.cos(inc) * math.sin(g), o[1] + di * math.sin(inc), o[2] + di * math.cos(inc) * math.cos(g))
        f = [o[i] - self.p[i] for i in range(3)]
        n = math.hypot(*f)
        self.f = [q / n for q in f]
        r = (-self.f[2], 0, self.f[0])
        n = math.hypot(*r)
        self.r = [q / n for q in r]
        f_, r_ = self.f, self.r
        self.u = (r_[1] * f_[2] - r_[2] * f_[1], r_[2] * f_[0] - r_[0] * f_[2], r_[0] * f_[1] - r_[1] * f_[0])

    def __call__(self, x, y, z):
        d = (x - self.p[0], y - self.p[1], z - self.p[2])
        dot = lambda a: sum(i * j for i, j in zip(a, d))  # noqa: E731
        zf = dot(self.f)
        if zf < .2:
            return None
        k = H / 2 / math.tan(math.radians(self.fov) / 2) / zf
        return W / 2 + dot(self.r) * k, H / 2 - dot(self.u) * k, k, zf


def capa(E):
    return next(c for c in E["capas"] if c["tipo"] == "jugadores_nfl")


def en(E, t):
    c = capa(E)
    for j in c["jugadores"]:
        if j.get("aparece") is not None and t < j["aparece"]:
            continue
        rel = j.get("reloj") or c.get("reloj") or [[0, 0], [999, 999]]
        yield j, pos(j["ruta"], lineal(rel, t))


def separa(js, fijos=(), t1=14.0, lim=.90, paso=.1, vueltas=60):
    """SEPARADOR: rehace las rutas (t de jugada) para que ninguna pieza atraviese a otra. Empuja solo lo necesario, suaviza el
    desvío en el tiempo y no toca a los `fijos` (los que llevan el balón). Cambia `js` en sitio."""
    n = int(t1 / paso) + 1
    js = [j for j in js if len(j.get("ruta") or []) > 0 and not j.get("reloj")]
    O = [[list(pos(j["ruta"], k * paso)) for k in range(n)] for j in js]
    P = [[list(q) for q in r] for r in O]
    peso = [0.0 if j["id"] in fijos else 1.0 for j in js]
    ker = [math.exp(-(i / 3.0) ** 2) for i in range(-6, 7)]
    for v in range(vueltas):
        toca = False
        for k in range(n):
            for a in range(len(js)):
                for b in range(a + 1, len(js)):
                    w = peso[a] + peso[b]
                    if not w:
                        continue
                    dx, dz = P[b][k][0] - P[a][k][0], P[b][k][1] - P[a][k][1]
                    d = math.hypot(dx, dz)
                    if d >= lim - .01:
                        continue
                    toca = True
                    if d < .05:
                        dx, dz, d = .3, 1.0, 1.04
                    e = (lim - math.hypot(P[b][k][0] - P[a][k][0], P[b][k][1] - P[a][k][1])) * 1.05
                    P[a][k][0] -= dx / d * e * peso[a] / w; P[a][k][1] -= dz / d * e * peso[a] / w  # noqa: E702
                    P[b][k][0] += dx / d * e * peso[b] / w; P[b][k][1] += dz / d * e * peso[b] / w  # noqa: E702
        if not toca:
            break
        if v < vueltas - 8:                                                 # las últimas vueltas solo separan
            for r, o in zip(P, O):
                for c in (0, 1):
                    des = [q[c] - w_[c] for q, w_ in zip(r, o)]
                    for k in range(n):
                        t_, s_ = 0.0, 0.0
                        for i, kk in enumerate(ker):
                            q = min(n - 1, max(0, k + i - 6))
                            t_ += kk * des[q]; s_ += kk  # noqa: E702
                        r[k][c] = o[k][c] + t_ / s_
    for j, r, o in zip(js, P, O):
        if max(math.dist(a, b) for a, b in zip(r, o)) > .02:
            j["ruta"] = [[round(k * paso, 2), round(q[0], 3), round(q[1], 3)] for k, q in enumerate(r)]
    return js


def fuente(n):
    return ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", max(8, int(n)))


def cuadro(E, t):
    im = Image.new("RGB", (W, H), "#2f7a2c")
    g = ImageDraw.Draw(im)
    V = Vista(E, t)

    def linea(pts, col, w=1):
        q = [V(*p) for p in pts]
        for a, b in zip(q, q[1:]):
            if a and b:
                g.line([a[0], a[1], b[0], b[1]], fill=col, width=w)
    for x in range(-50, 51, 5):
        linea([(x, 0, z) for z in range(-27, 28, 2)], "#dfe8df", 3 if abs(x) == 50 else 1)
    for z in (-26.7, 26.7):
        linea([(x, 0, z) for x in range(-60, 61, 2)], "#ffffff", 3)
    for x in (-60, 60):
        linea([(x, 0, z) for z in range(-27, 28, 2)], "#ffffff", 3)
    for q in capa(E).get("pintura") or []:
        if q["t0"] <= t <= q.get("t1", 999):
            a = V(q["x"], 0, q["z"])
            if a:
                g.text((a[0], a[1]), q["texto"], font=fuente(q["alto"] * a[2] * .7), fill="#ffff66", anchor="mm")
    P = []
    for j, (x, z) in en(E, t):
        a, b = V(x, 0, z), V(x, 1.62 * j.get("alto", 1), z)
        if a and b and a[1] - b[1] > 2 and a[3] > 1.2:
            P.append((a[3], j, a, b))
    for _, j, a, b in sorted(P, key=lambda q: -q[0]):
        k = a[2] * .42
        col = {"PHI": "#00616a", "REF": "#222222"}.get(j["eq"].split("_")[0], "#f0f0ee")
        g.rectangle([a[0] - k, b[1] + (a[1] - b[1]) * .25, a[0] + k, a[1]], fill=col, outline="#000000")
        g.ellipse([b[0] - k * .55, b[1], b[0] + k * .55, b[1] + (a[1] - b[1]) * .3], fill=col, outline="#000000")
        g.text((a[0], (a[1] + b[1]) / 2 + 2), str(j.get("num", "")), font=fuente(k * .9), fill="#ffffff" if col != "#f0f0ee" else "#12305f", anchor="mm")
    for c in E["capas"]:
        for i in c.get("items", []):
            if i["tipo"] == "etiqueta" and i["t0"] <= t <= i.get("t1", 999):
                s = next((q for q in P if q[1]["id"] == i.get("sigue")), None)
                if s:
                    hh = i.get("alto", .085) * H
                    y = s[3][1] - hh * .9 - i.get("sube", 0) * s[3][2]
                    g.rectangle([s[3][0] - hh * 1.5, y - hh * .35, s[3][0] + hh * 1.5, y + hh * .35], outline="#ffef00", width=2)
                    g.text((s[3][0], y), i["titulo"], font=fuente(hh * .32), fill="#ffef00", anchor="mm")
    g.text((8, 6), f"{t:.1f}s", font=fuente(20), fill="#ffffff")
    return im


def choques(E, lim=.78):
    T, c = E["a"], capa(E)
    malos = {}
    t = 0.0
    while t <= T:
        q = list(en(E, t))
        for a in range(len(q)):
            for b in range(a + 1, len(q)):
                d = math.dist(q[a][1], q[b][1])
                if d < lim:
                    k = f"{q[a][0]['eq']}{q[a][0].get('num')}-{q[b][0]['eq']}{q[b][0].get('num')}"
                    m = malos.setdefault(k, [t, t, d])
                    m[1], m[2] = t, min(m[2], d)
        t += .1
    return malos


if __name__ == "__main__":
    E = json.load(open(sys.argv[1], encoding="utf-8"))
    if sys.argv[2] == "--choques":
        for k, (a, b, d) in sorted(choques(E).items()):
            print(f"  {k:14s} {a:5.1f}-{b:5.1f} s  mín {d:.2f}")
        raise SystemExit
    ts = [float(q) for q in sys.argv[3:]]
    h = Image.new("RGB", (W * 2, H * ((len(ts) + 1) // 2)))
    for i, t in enumerate(ts):
        h.paste(cuadro(E, t), ((i % 2) * W, i // 2 * H))
    h.save(sys.argv[2], quality=85)
