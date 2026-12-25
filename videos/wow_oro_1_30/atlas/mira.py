# -*- coding: utf-8 -*-
"""Vista previa por CPU de un modelo grande (puntos por área, sin textura) con la cámara de una toma:  python mira.py <toma> <ancla del modelo> t t t → previews/_mira.jpg
Solo para ENCUADRE (edificios); dibuja además cada otro `modelo` como una caja de su alto."""
import json, math, os, struct, sys
import numpy as np
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); D = 100 * 2 / 3
def claves(k, t, d=0):
    if k is None: return d
    if not isinstance(k, list): return k
    if t <= k[0][0]: return k[0][1]
    for a, b in zip(k, k[1:]):
        if t <= b[0]: s = (t - a[0]) / max(1e-6, b[0] - a[0]); return a[1] + (b[1] - a[1]) * s
    return k[-1][1]
def puntos(f, n=1500000):
    b = open(f, "rb").read(); L = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + L]); bn = b[28 + L:]; T = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; tr = []
    def lee(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; k = 3 if a["type"] == "VEC3" else 1; return np.frombuffer(bn, T[a["componentType"]], a["count"] * k, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)
    for m in j["meshes"]:
        for p in m["primitives"]: tr.append(lee(p["attributes"]["POSITION"])[lee(p["indices"])[:, 0].astype(int)].reshape(-1, 3, 3))
    tr = np.concatenate(tr).astype(float); nn = np.cross(tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]); ar = np.linalg.norm(nn, axis=1); r = np.random.default_rng(1); i = r.choice(len(tr), n, p=ar / ar.sum()); a, c = r.random(n), r.random(n); q = a + c > 1; a[q], c[q] = 1 - a[q], 1 - c[q]
    return tr[i, 0] + (tr[i, 1] - tr[i, 0]) * a[:, None] + (tr[i, 2] - tr[i, 0]) * c[:, None], nn[i] / ar[i][:, None]
def camara(c, w=960, h=540):
    I, G = math.radians(c["incl"]), math.radians(c.get("giro", 0)); o = np.array([(c["u"] - .5) * 100, c.get("y", 0), (c["v"] - .5) * D]); d = np.array([math.sin(G) * math.cos(I), math.sin(I), math.cos(G) * math.cos(I)]); p = o + d * c["dist"]
    f = -d; s = np.cross(f, [0, 1, 0]); s /= np.linalg.norm(s); u = np.cross(s, f); e = h / 2 / math.tan(math.radians(17.5))
    return lambda q: (lambda v: (w / 2 + v @ s / (v @ f) * e, h / 2 - v @ u / (v @ f) * e, v @ f))(q - p)
if __name__ == "__main__":
    E = json.load(open(f"{A}/tomas/{sys.argv[1]}.json", encoding="utf-8")); M = next(c for c in E["capas"] if c.get("ancla") == sys.argv[2]); P, N = puntos("C:/FabricaAnimaciones" + M["gltf"] if M["gltf"].startswith("/") else M["gltf"]); ims = []
    g = math.radians(claves(M.get("giro"), 9, 0)); R = np.array([[math.cos(g), 0, math.sin(g)], [0, 1, 0], [-math.sin(g), 0, math.cos(g)]]); e = M["escala"]
    for t in map(float, sys.argv[3:]):
        k = E["camara"]; c = {n: claves([[q["t"], q.get(n, 0)] for q in k], t) for n in ("u", "v", "dist", "incl", "giro", "y")}
        W = P @ R.T * e + [(claves(M["u"], t) - .5) * 100, claves(M.get("dy"), t, 0), (claves(M["v"], t) - .5) * D]; x, y, z = camara(c)(W); im = np.full((540, 960, 3), (150, 190, 225), "u1"); lu = np.abs(N @ R.T @ np.array([-.5, .7, .5])); co = (60 + 180 * lu).clip(0, 255)
        ok = (z > .05) & (x >= 0) & (x < 959) & (y >= 0) & (y < 539); o = np.argsort(-z[ok]); X, Y, C = x[ok][o].astype(int), y[ok][o].astype(int), co[ok][o]
        for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)): im[Y + b, X + a] = C[:, None]
        im = Image.fromarray(im); dr = ImageDraw.Draw(im); dr.text((5, 5), f"{t}", fill="red")
        for q in E["capas"]:
            if q["tipo"] != "modelo" or q is M or not (q.get("t0", 0) <= t <= q.get("t1", 99)): continue
            if q.get("camina"): K = q["camina"]; u, v = claves([[a[0], a[1]] for a in K], t), claves([[a[0], a[2]] for a in K], t)
            else: u, v = claves(q["u"], t), claves(q["v"], t)
            b = np.array([(u - .5) * 100, claves(q.get("dy"), t, 0), (v - .5) * D]); al = q.get("alto", .3) * claves(q.get("zoom"), t, 1); a_, b_ = camara(c)(b), camara(c)(b + [0, al, 0]); w = abs(a_[1] - b_[1]) * .25
            if a_[2] > 0 and w < 400: dr.rectangle([a_[0] - w, min(a_[1], b_[1]), a_[0] + w, max(a_[1], b_[1])], outline="red", width=2)
        ims.append(im)
    S = Image.new("RGB", (1920, 540 * -(-len(ims) // 2))); [S.paste(i, (n % 2 * 960, n // 2 * 540)) for n, i in enumerate(ims)]; S.save(A + "/previews/_mira.jpg", quality=85)
