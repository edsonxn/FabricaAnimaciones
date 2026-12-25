# -*- coding: utf-8 -*-
"""25-dic (revisor), CPU, sobre los .glb ya extraídos (respaldo en _resp_25dic/):
 rancho  fuera las mallas *_lod del molino (cajas negras: eran el modelo de lejos encima del bueno) → queda UN molino con aspas y celosía recortada
 colina  túmulo con más relieve y borde fundido (alfa por vértice); la lápida gira hacia la cámara
 chance  el mismo borde fundido en su túmulo
 fajo    el fajo de billetes de antes de la guerra, con su verde a la luz"""
import io, math, sys, numpy as np
from PIL import Image
from _parcha_vivos import E
def tumulo(s, alto=1.0, base=-14.3):
    for d in s.J["nodes"]:
        if not d.get("name", "").startswith("burialmound"): continue
        for q in s.J["meshes"][d["mesh"]]["primitives"]:
            v = s.acc(q["attributes"]["POSITION"]).astype(float); aro = v[:, 1].min() < -1; v[:, 1] = (v[:, 1] - base) * alto + base; r = np.hypot(v[:, 0] / 165, v[:, 2] / 88)
            q["attributes"]["POSITION"] = s.mete(v); q["attributes"].pop("COLOR_0", None)
            if aro: q["attributes"]["COLOR_0"] = s.mete(np.c_[np.ones((len(v), 3)), .88 * np.clip((.93 - r) / .27, 0, 1)]); m = s.J["materials"][q["material"]]; m["alphaMode"] = "BLEND"; m.pop("alphaCutoff", None); print("  aro r", r.min().round(2), r.max().round(2))
def giray(s, n, g):
    d = next(x for x in s.J["nodes"] if x.get("name") == n); q = np.array(d.get("rotation", [0, 0, 0, 1.])); a = math.radians(g) / 2; y = [0, math.sin(a), 0, math.cos(a)]
    x1, y1, z1, w1 = y; x2, y2, z2, w2 = q; d["rotation"] = [w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2, w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2, w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2, w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2]
def sube(s, n, y):
    d = next(x for x in s.J['nodes'] if x.get('name') == n); t = list(d.get('translation', [0, 0, 0])); t[1] += y; d['translation'] = t; assert 'matrix' not in d
LAP = float(sys.argv[1]) if len(sys.argv) > 1 else 60
for n in ("sec_wolfhorn_rancho", "sec_wolfhorn_rancho_llano"):
    s = E(n); k = 0
    for m in s.J["meshes"]:
        p = [q for q in m["primitives"] if "_lod" not in s.J["materials"][q["material"]].get("name", "").lower()] if len(m["primitives"]) > 1 else m["primitives"]; k += len(m["primitives"]) - len(p); m["primitives"] = p
    print("lod fuera", k); s.guarda()
for n in ("sec_wolfhorn_colina", "sec_wolfhorn_colina_llano"): s = E(n); tumulo(s, 1.4); giray(s, "grave02a", LAP); [sube(s, k, 8) for k in ("burnedbook01", "harmonica01")]; s.guarda()
for n in ("sec_chance_tumba", "sec_chance_tumba_llano"): s = E(n); tumulo(s); s.guarda()
s = E("dinero"); im = s.J["images"][0]; v = s.J["bufferViews"][im["bufferView"]]; a = np.asarray(Image.open(io.BytesIO(s.B[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]])).convert("RGB")).astype(float)
g = a.mean(2, keepdims=True); a = np.clip((g * .45 + a * .55) * [.95, 1.2, .84] * 1.15, 0, 255).astype(np.uint8); f = io.BytesIO(); Image.fromarray(a).save(f, "JPEG", quality=93); d = f.getvalue(); s.B += b"\0" * (-len(s.B) % 4)
s.J["bufferViews"].append(dict(buffer=0, byteOffset=len(s.B), byteLength=len(d))); s.B += d; im["bufferView"] = len(s.J["bufferViews"]) - 1; im["mimeType"] = "image/jpeg"; s.n = "fajo_verde"; s.guarda()
