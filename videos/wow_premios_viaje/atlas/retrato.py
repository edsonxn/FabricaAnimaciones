# -*- coding: utf-8 -*-
"""Retrato (PNG transparente, cabeza y torso) de Sebelia, la tabernera del Monte Hyjal.  python retrato.py [salida.png] [giro] [segundo]
Dibujado por CPU desde el modelo del cliente de Forever: aspecto 129087, el ÚNICO de elfa de la noche mujer con ese tocado (recurso 17287; los otros dos
que lo usan son un elfo hombre, 28182, y una tauren, 32086). Coincide con la captura de method.gg de la PNJ 243815: cuernos naranjas, cristal morado,
banda verde, moño, marca verde en la mejilla. El cliente no guarda el nombre del PNJ: la identificación es por aspecto.
«sin_hombreras»: su aspecto las trae (objeto 716316), pero en el retrato de la captura no se ven; se entrega sin ellas.
Collar, tiara fina y arete ocultos: salen iguales en las cuatro elfas exportadas (los pone el exportador)."""
import io, json, os, re, struct, sys
import numpy as np
from PIL import Image, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(A, "modelos/sebelia/")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(A, "..", "pegatinas", "o_sebelia.png")
GIRO, SEG = float(sys.argv[2]) if len(sys.argv) > 2 else 36, float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
OCULTA, SS, ALTO = re.compile("FacialJewelry|Necklace|Headdress|EyeGlow", re.I), 2, 1100
nor = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)


class Glb:
    def __init__(s, f):
        b = open(f, "rb").read(); L = struct.unpack("<I", b[12:16])[0]; s.j = json.loads(b[20:20 + L]); s.b = memoryview(b)[28 + L:]
        s.N = s.j["nodes"]; s.par = {h: i for i, x in enumerate(s.N) for h in x.get("children", [])}
    def acc(s, i):
        a = s.j["accessors"][i]; v = s.j["bufferViews"][a["bufferView"]]; k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}[a["type"]]
        t = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}[a["componentType"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); w = np.dtype(t).itemsize * k; st = v.get("byteStride") or w
        x = np.frombuffer(s.b, t, a["count"] * k, o).reshape(-1, k) if st == w else np.stack([np.frombuffer(s.b, t, k, o + q * st) for q in range(a["count"])])
        return x / np.iinfo(t).max if a.get("normalized") else x
    def imagen(s, m):
        t = s.j["materials"][m].get("pbrMetallicRoughness", {}).get("baseColorTexture"); v = s.j["bufferViews"][int(s.j["images"][s.j["textures"][t["index"]]["source"]]["bufferView"])]; o = v.get("byteOffset", 0)
        return Image.open(io.BytesIO(s.b[o:o + v["byteLength"]]))


def trs(t, r, e):
    x, y, z, w = np.array(r, float) / np.linalg.norm(r); M = np.eye(4)
    M[:3, :3] = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]) * np.array(e, float); M[:3, 3] = t; return M


def mundos(g, pose):
    c = {}
    def w(i):
        if i not in c:
            x, p = g.N[i], pose.get(i, {}); M = np.array(x["matrix"], float).reshape(4, 4).T if "matrix" in x else trs(p.get("translation", x.get("translation", [0, 0, 0])), p.get("rotation", x.get("rotation", [0, 0, 0, 1])), p.get("scale", x.get("scale", [1, 1, 1])))
            c[i] = w(g.par[i]) @ M if i in g.par else M
        return c[i]
    return [w(i) for i in range(len(g.N))]


g = Glb(D + "cuerpo.glb"); an = next(a for a in g.j["animations"] if a["name"].startswith("Stand (ID 0 variation 0")); pose = {}
for ch in an["channels"]:
    s = an["samplers"][ch["sampler"]]; t, v = g.acc(s["input"])[:, 0], g.acc(s["output"]); q = SEG % max(t[-1], 1e-3); i = int(np.clip(np.searchsorted(t, q) - 1, 0, max(len(t) - 2, 0))); k = np.clip((q - t[i]) / max(t[min(i + 1, len(t) - 1)] - t[i], 1e-6), 0, 1)
    a, b = v[i].astype(float), v[min(i + 1, len(t) - 1)].astype(float); b = -b if ch["target"]["path"] == "rotation" and a @ b < 0 else b; pose.setdefault(ch["target"]["node"], {})[ch["target"]["path"]] = a + (b - a) * k
W0, W1 = mundos(g, {}), mundos(g, pose); nodo = lambda n: next(i for i, x in enumerate(g.N) if x.get("name") in ("bone_" + n, n)); mallas = []                  # (P, N, uv, I, textura, recorta)
sk = g.j["skins"][0]; J = np.stack([W1[n] for n in sk["joints"]]) @ g.acc(sk["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1)
for x in g.N:
    if "mesh" not in x or OCULTA.search(x["name"]): continue
    for p in g.j["meshes"][x["mesh"]]["primitives"]:
        at = p["attributes"]; P, N = g.acc(at["POSITION"]).astype(float), g.acc(at["NORMAL"]).astype(float); w = g.acc(at["WEIGHTS_0"]).astype(float); w /= np.maximum(w.sum(1, keepdims=True), 1e-9); M = np.einsum("nk,nkij->nij", w, J[g.acc(at["JOINTS_0"]).astype(int)])
        mallas.append((np.einsum("nij,nj->ni", M[:, :3, :3], P) + M[:, :3, 3], nor(np.einsum("nij,nj->ni", M[:, :3, :3], N)), g.acc(at["TEXCOORD_0"]).astype(float), g.acc(p["indices"])[:, 0].reshape(-1, 3), g.imagen(p["material"]), bool(re.search("Hair|Eyebrow", x["name"]))))
hy = W0[nodo("Head")][1, 3]                                                      # adjuntos: mismo criterio que colgarAdjuntos() de atlas.js
for f, tex, hueso, piv, dy in (("tocado", "tocado", "Head", "Head", 0), ("hombroL", "hombro", "ShoulderL", "ArmL", .042), ("hombroR", "hombro", "ShoulderR", "ArmR", .042)):
    if f.startswith("hombro") and "sin_hombreras" in sys.argv: continue
    h = Glb(D + f + ".glb"); T = np.eye(4); T[:3, 3] = W0[nodo(piv)][:3, 3] + [0, hy * dy, 0]; M = W1[nodo(hueso)] @ np.linalg.inv(W0[nodo(hueso)]) @ T; im = Image.open(D + tex + ".png")
    for x in h.N:
        if "mesh" not in x: continue
        for p in h.j["meshes"][x["mesh"]]["primitives"]:
            at = p["attributes"]; mallas.append((h.acc(at["POSITION"]) @ M[:3, :3].T + M[:3, 3], nor(h.acc(at["NORMAL"]) @ M[:3, :3].T), h.acc(at["TEXCOORD_0"]).astype(float), h.acc(p["indices"])[:, 0].reshape(-1, 3), im, True))
# cámara: 3/4, un poco por encima del pecho, con algo de perspectiva
c = W1[nodo("Head")][:3, 3]; an_ = np.radians(GIRO); Z = nor(np.array([np.cos(an_), .06, np.sin(an_)])); X = nor(np.cross([0, 1, 0], Z)); Y = np.cross(Z, X); R = np.stack([X, Y, Z]); LEJOS = 4.2
H = ALTO * SS; W = int(H * 1.1); ALTURA = .86; mira = np.array([c[0], c[1] - .055, c[2]]); esc = H / ALTURA


def raster(vert, w, h, sombra=False):
    zb = np.full((h, w), -1e9, "f4"); buf = None if sombra else np.zeros((h, w, 7), "f4")
    for m, (S, (P, N, uv, I, T, rec)) in enumerate(zip(vert, mallas)):
        al = TEX[m][1]; th, tw = al.shape
        for a in I:
            xs, ys, zs = S[a, 0], S[a, 1], S[a, 2]; x0, x1, y0, y1 = max(int(xs.min()), 0), min(int(xs.max()) + 1, w - 1), max(int(ys.min()), 0), min(int(ys.max()) + 1, h - 1)
            if x0 > x1 or y0 > y1: continue
            d = (ys[1] - ys[2]) * (xs[0] - xs[2]) + (xs[2] - xs[1]) * (ys[0] - ys[2])
            if abs(d) < 1e-7: continue
            yy, xx = np.mgrid[y0:y1 + 1, x0:x1 + 1]; l0 = ((ys[1] - ys[2]) * (xx - xs[2]) + (xs[2] - xs[1]) * (yy - ys[2])) / d; l1 = ((ys[2] - ys[0]) * (xx - xs[2]) + (xs[0] - xs[2]) * (yy - ys[2])) / d; l2 = 1 - l0 - l1
            z = l0 * zs[0] + l1 * zs[1] + l2 * zs[2]; k = (l0 >= -1e-4) & (l1 >= -1e-4) & (l2 >= -1e-4) & (z > zb[y0:y1 + 1, x0:x1 + 1])
            if not k.any(): continue
            l = np.stack([l0[k], l1[k], l2[k]], 1); q = l @ uv[a]
            if rec:
                u = q % 1; ok = al[(u[:, 1] * th).astype(int).clip(0, th - 1), (u[:, 0] * tw).astype(int).clip(0, tw - 1)] > .45
                if not ok.any(): continue
                kk = np.zeros_like(k); kk[k] = ok; k = kk; l, q = l[ok], q[ok]
            zb[y0:y1 + 1, x0:x1 + 1][k] = z[k]
            if not sombra: buf[y0:y1 + 1, x0:x1 + 1][k] = np.concatenate([l @ N[a], q, np.full((len(l), 1), m + 1), z[k][:, None]], 1)
    return zb, buf


TEX = [((np.asarray(T.convert("RGB")).astype("f4") / 255) ** 2.2, np.asarray(T.convert("RGBA"))[..., 3].astype("f4") / 255) for *_, T, _ in mallas]
def camara(P):
    q = (P - mira) @ R.T; f = LEJOS / (LEJOS - q[:, 2]); return np.stack([q[:, 0] * f * esc + W / 2, H / 2 - q[:, 1] * f * esc, q[:, 2]], 1)
_, B = raster([camara(m[0]) for m in mallas], W, H); hay = B[..., 5] > 0; ids = B[..., 5][hay].astype(int) - 1; col = np.zeros((len(ids), 3), "f4")
for m, (T, _) in enumerate(TEX):                                                 # textura con filtro bilineal
    k = ids == m
    if not k.any(): continue
    th, tw = T.shape[:2]; u = B[..., 3][hay][k] % 1 * tw - .5; v = B[..., 4][hay][k] % 1 * th - .5; x0, y0 = np.floor(u).astype(int), np.floor(v).astype(int); fx, fy = (u - x0)[:, None], (v - y0)[:, None]
    e = lambda i, h_: T[(y0 + h_) % th, (x0 + i) % tw]; col[k] = (e(0, 0) * (1 - fx) + e(1, 0) * fx) * (1 - fy) + (e(0, 1) * (1 - fx) + e(1, 1) * fx) * fy
n = nor(B[..., :3][hay]); n = np.where((n @ Z)[:, None] < 0, -n, n); yy, xx = np.nonzero(hay); z = B[..., 6][hay]; f = LEJOS / (LEJOS - z); P = np.stack([(xx - W / 2) / (f * esc), (H / 2 - yy) / (f * esc), z], 1) @ R + mira
# luz principal con sombra propia (mapa de profundidad), relleno frío, contraluz y brillo suave
K = nor(X * .55 + Y * .75 + Z * .85); KX = nor(np.cross([0, 1, 0], K)); KY = np.cross(K, KX); RS, es = 1400, 1400 / 1.9; luz = lambda P_: np.stack([(P_ - mira) @ KX * es + RS / 2, RS / 2 - (P_ - mira) @ KY * es, (P_ - mira) @ K], 1)
zs, _ = raster([luz(m[0]) for m in mallas], RS, RS, True); q = luz(P + n * .006); som = np.zeros(len(P), "f4")
for dx in range(-3, 4, 2):
    for dy in range(-3, 4, 2): som += zs[(q[:, 1] + dy).astype(int).clip(0, RS - 1), (q[:, 0] + dx).astype(int).clip(0, RS - 1)] < q[:, 2] + .008
som /= 16; dif = lambda l, w=0: np.clip((n @ l + w) / (1 + w), 0, 1)[:, None]; V = Z
L = np.array([1.0, .93, .82]) * 1.95 * dif(K, .15) * som[:, None] + np.array([.62, .74, 1.0]) * .55 * dif(nor(-X * .9 + Y * .2 + Z * .6), .4) + np.array([.50, .56, .60]) * (.42 + .22 * n[:, 1:2])
borde = (1 - np.clip(n @ V, 0, 1))[:, None] ** 3 * dif(nor(-X * .7 + Y * .5 - Z * .5), .3) * np.array([.75, .95, 1.0]) * .9; h_ = nor(K + V); bri = np.clip(n @ h_, 0, 1)[:, None] ** 38 * .16 * som[:, None]
c_ = col * L + borde * (.25 + col) + bri; c_ = np.clip(c_ * 1.05, 0, None); c_ = c_ * (1 + c_ / 6) / (1 + c_ * .55); img = np.zeros((H, W, 4), "f4"); img[..., :3][hay] = np.clip(c_, 0, 1); img[..., 3][hay] = 1
img = img.reshape(H // SS, SS, W // SS, SS, 4).mean((1, 3)); al = img[..., 3:]; rgb = np.where(al > 0, img[..., :3] / np.maximum(al, 1e-6), 0) ** (1 / 2.2)
im = Image.fromarray((np.concatenate([rgb, al], 2) * 255 + .5).astype("u1"), "RGBA"); r = im.getchannel("A").getbbox(); im = im.crop(r); os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); im.save(OUT); print(OUT, im.size)
