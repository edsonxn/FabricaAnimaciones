# -*- coding: utf-8 -*-
"""Quién tapa a quién (Gavilán, 24-dic): proyecta la cámara de la toma y mira si un árbol, roca o utilería queda delante de un protagonista (modelo con `ancla`).
  python -X utf8 tapa.py [T …]      informe      ·      despeja(E)  quita de las capas `arboles` los puntos que estorban (lo llama tomas.py)"""
import functools, glob, json, math, os, struct, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", "..")); sys.path.insert(0, os.path.join(R, "nucleo", "atlas3d"))
from chequeo import camara_en
D, PASO = 100 * 2732 / 4096, .15


@functools.lru_cache(None)
def medidas(url):                                  # (medio ancho / alto, mayor / alto)
    b = open(R + url, "rb").read(3_000_000); n = struct.unpack("<I", b[12:16])[0]
    if n + 20 > len(b): b = open(R + url, "rb").read()
    j = json.loads(b[20:20 + n]); P = [j["accessors"][p["attributes"]["POSITION"]] for m in j["meshes"] for p in m["primitives"]]
    x, y, z = [max(p["max"][i] for p in P) - min(p["min"][i] for p in P) for i in range(3)]; y = max(y, 1e-3); return max(x, z) / 2 / y, max(x, y, z) / y


def clave(v, t, d=0.):
    if v is None: return d
    if isinstance(v, (int, float)): return float(v)
    if t <= v[0][0]: return float(v[0][1])
    for a, b in zip(v, v[1:]):
        if t <= b[0]: return a[1] + (b[1] - a[1]) * (t - a[0]) / max(b[0] - a[0], 1e-6)
    return float(v[-1][1])


def lugar(c, t):
    q = c.get("camina")
    if not q: return c.get("u", .5), c.get("v", .5)
    return clave([[k[0], k[1]] for k in q], t), clave([[k[0], k[2]] for k in q], t)


def proyector(E, t):
    k = camara_en(E["camara"], t); ri, rg = math.radians(k["incl"]), math.radians(k["giro"]); o = ((k["u"] - .5) * 100, k["sobre"], (k["v"] - .5) * D); d = k["dist"]
    p = (o[0] + d * math.cos(ri) * math.sin(rg), o[1] + d * math.sin(ri), o[2] + d * math.cos(ri) * math.cos(rg)); f = [(b - a) / d for a, b in zip(p, o)]
    rx = (math.cos(rg), 0, -math.sin(rg)); up = (rx[1] * f[2] - rx[2] * f[1], rx[2] * f[0] - rx[0] * f[2], rx[0] * f[1] - rx[1] * f[0]); F = 1 / math.tan(math.radians(k["fov"] / 2))
    def pr(u, v, y):
        q = ((u - .5) * 100 - p[0], y - p[1], (v - .5) * D - p[2]); z = sum(a * b for a, b in zip(q, f))
        return (z, sum(a * b for a, b in zip(q, rx)) / max(z, .01) * F, sum(a * b for a, b in zip(q, up)) / max(z, .01) * F)       # x en ±1,78; y en ±1
    return pr, F


def bultos(E):
    """[(nombre, capa, punto, u, v, dy, alto, medio ancho, t0, t1)] de lo que no se mueve"""
    o = []
    for i, c in enumerate(E["capas"]):
        if c["tipo"] == "arboles" and c.get("modelos"):
            m = [medidas(g) for g in c["modelos"]]; ra = max(a for a, _ in m)
            for n, q in enumerate(c.get("puntos") or []):
                h = q[2] if len(q) > 2 and q[2] else c.get("alto", 2.6)
                if c.get("medida") == "mayor": h = h / min(b for _, b in m)
                o.append((f"arboles{i}[{n}]", i, n, q[0], q[1], 0, h, h * ra, c.get("crecer", [-9])[0], 1e9))
        elif c["tipo"] == "modelo" and not c.get("camina"):
            ra, _ = medidas(c["gltf"]); h = c.get("alto") or (c["ancho"] / 2 / ra if c.get("ancho") else 0)
            if h: o.append((c.get("ancla") or os.path.basename(c["gltf"])[:-4], i, None, c["u"], c["v"], c.get("dy"), h, h * ra, c.get("t0", -9), c.get("t1", 1e9)))
    return o


def estorbos(E):
    B, S, r = bultos(E), [(i, c) for i, c in enumerate(E["capas"]) if c["tipo"] == "modelo" and c.get("ancla") and c.get("alto")], {}
    t = 0.
    while t <= E["a"]:
        pr, F = proyector(E, t); V = []
        for b in B:
            if b[8] <= t < b[9]:
                y = clave(b[5], t); z, x0, y0 = pr(b[3], b[4], y); _, _, y1 = pr(b[3], b[4], y + b[6]); V.append((b, z, x0, y0, y1, b[7] / max(z, .01) * F))
                if b[2] is not None and z > .3:                                   # masa que se come la pantalla
                    w = max(0, min(1.78, x0 + V[-1][5]) - max(-1.78, x0 - V[-1][5])); al = max(0, min(1, y1) - max(-1, y0)); 
                    if w * al > 1.1: r.setdefault((b[0], b[1], b[2], "PANTALLA"), []).append(t)
                elif b[2] is not None and z > -b[7]: r.setdefault((b[0], b[1], b[2], "PANTALLA"), []).append(t)
        for i, c in S:
            if not c.get("t0", -9) <= t < c.get("t1", 1e9): continue
            u, v = lugar(c, t); y = clave(c.get("dy"), t); P = [pr(u, v, y + c["alto"] * k) for k in (.2, .5, .85)]
            if P[1][0] < .1 or abs(P[1][1]) > 1.7 or abs(P[1][2]) > .97: continue
            for b, z, x0, y0, y1, w in V:
                if b[1] == i or z > P[1][0] - .05: continue
                n = 0
                for _, x, yy in P:
                    k = (yy - y0) / max(y1 - y0, 1e-6)
                    if .0 < k < 1 and abs(x - x0) < w * (1 - k * .8 if "arboles" in b[0] else .8): n += 1
                if n >= 2 or (n and abs(P[2][1] - x0) < w * .5 and y0 < P[2][2] < y1): r.setdefault((b[0], b[1], b[2], c["ancla"]), []).append(t)
        t += PASO
    return r


def despeja(E, aviso=print, tol=.3):
    r = estorbos(E); fuera = {}
    for (n, i, k, a), ts in r.items():
        if k is not None and len(ts) * PASO >= tol: fuera.setdefault(i, {}).setdefault(k, []).append(a)
        elif k is None and len(ts) * PASO >= .6: aviso(f"   tapa: {n} delante de {a} {len(ts) * PASO:.1f} s ({ts[0]:.1f}-{ts[-1]:.1f})")
    for i, q in fuera.items(): c = E["capas"][i]; aviso(f"   quito {len(q)} de {len(c['puntos'])} en la capa {i}: " + ", ".join(sorted({a for v in q.values() for a in v}))); c["puntos"] = [p for k, p in enumerate(c["puntos"]) if k not in q]
    E["capas"] = [c for c in E["capas"] if not (c["tipo"] == "arboles" and c.get("puntos") == [])]; return E


if __name__ == "__main__":
    for f in ([os.path.join(A, "tomas", x + ".json") for x in sys.argv[1:]] or sorted(glob.glob(os.path.join(A, "tomas", "[GP]*.json")))):
        print(os.path.basename(f)); [print("  ", k[0], "→", k[3], f"{len(v) * PASO:.1f} s", f"{v[0]:.1f}-{v[-1]:.1f}") for k, v in sorted(estorbos(json.load(open(f, encoding='utf-8'))).items()) if len(v) * PASO >= .3]
