# -*- coding: utf-8 -*-
"""Saca un pedazo de un edificio enorme (WMO de wow.export en GLB) a un GLB chico, en las MISMAS coordenadas [Ajolote 21-dic-2026].

  python nucleo/atlas3d/recorta_wmo.py <wmo.glb>                       lista los grupos con su caja real (x, y, z)
  python nucleo/atlas3d/recorta_wmo.py <wmo.glb> <salida.glb> "<regex>" deja solo los grupos cuyo nombre cumple la regex

Ventormenta entera pesa 170 MB; el salón del trono solo, unos pocos: la toma carga en segundos y nada de afuera estorba.
wow.export comparte UN búfer de vértices entre todas las mallas, por eso aquí se compacta: vértices usados, texturas usadas."""
import json, re, struct, sys
import numpy as np
T = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
N = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def leer(ruta):
    b = open(ruta, "rb").read(); L = struct.unpack("<I", b[12:16])[0]
    return json.loads(b[20:20 + L]), memoryview(b)[28 + L:]


def datos(j, B, i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; n = N[a["type"]]; d = np.dtype(T[a["componentType"]])
    o = v.get("byteOffset", 0) + a.get("byteOffset", 0); paso = v.get("byteStride", 0)
    if paso and paso != n * d.itemsize:
        return np.lib.stride_tricks.as_strided(np.frombuffer(B, d, offset=o, count=1), (a["count"], n), (paso, d.itemsize)).copy()
    return np.frombuffer(B, d, a["count"] * n, o).reshape(a["count"], n)


def main():
    ent, sal, pat = sys.argv[1], (sys.argv[2:3] or [None])[0], re.compile(sys.argv[3] if len(sys.argv) > 3 else ".", re.I)
    j, B = leer(ent); cache = {}; D = lambda i: cache.setdefault(i, datos(j, B, i))
    nodos = [n for n in j["nodes"] if "mesh" in n and pat.search(n["name"])]
    if not sal:
        G = {}
        for n in nodos:
            g = G.setdefault(re.sub(r"\d$", "", n["name"]), [0, [], []])
            for p in j["meshes"][n["mesh"]]["primitives"]:
                ix = D(p["indices"]).ravel(); q = D(p["attributes"]["POSITION"])[ix]; g[0] += len(ix) // 3; g[1].append(q.min(0)); g[2].append(q.max(0))
        for k, (t, a, b) in sorted(G.items(), key=lambda x: -x[1][0]):
            a, b = np.min(a, 0), np.max(b, 0); print(f"{k:34s} {t:6d} tri  x {a[0]:7.1f} {b[0]:7.1f}  y {a[1]:6.1f} {b[1]:6.1f}  z {a[2]:7.1f} {b[2]:7.1f}")
        return
    J = dict(asset=j["asset"], scene=0, scenes=[dict(nodes=[0])], nodes=[dict(name="recorte", children=[])], meshes=[], materials=[], textures=[], images=[], samplers=j.get("samplers", []), accessors=[], bufferViews=[], buffers=[{}])
    trozos, pos = [], 0

    def vista(b, **k):
        nonlocal pos
        b = bytes(b); r = (-len(b)) % 4; J["bufferViews"].append(dict(buffer=0, byteOffset=pos, byteLength=len(b), **k)); trozos.append(b + b"\0" * r); pos += len(b) + r
        return len(J["bufferViews"]) - 1

    def acc(m, tipo, **k):
        ct = {v: q for q, v in T.items()}[m.dtype.type]; J["accessors"].append(dict(bufferView=vista(m.tobytes()), componentType=ct, count=len(m), type=tipo, **k)); return len(J["accessors"]) - 1
    im, tx, mt = {}, {}, {}

    def textura(i):
        if i not in tx:
            t = dict(j["textures"][i]); s = t["source"]
            if s not in im:
                g = j["images"][s]; v = j["bufferViews"][g["bufferView"]]; o = v.get("byteOffset", 0)
                im[s] = len(J["images"]); J["images"].append(dict(mimeType=g["mimeType"], name=g.get("name", ""), bufferView=vista(B[o:o + v["byteLength"]])))
            t["source"] = im[s]; tx[i] = len(J["textures"]); J["textures"].append(t)
        return tx[i]

    def material(i):
        if i not in mt:
            m = json.loads(json.dumps(j["materials"][i]))
            for d in (m, m.get("pbrMetallicRoughness", {})):
                for k, v in d.items():
                    if isinstance(v, dict) and "index" in v: v["index"] = textura(v["index"])
            mt[i] = len(J["materials"]); J["materials"].append(m)
        return mt[i]
    for n in nodos:
        ps = []
        for p in j["meshes"][n["mesh"]]["primitives"]:
            u, inv = np.unique(D(p["indices"]).ravel(), return_inverse=True); at = {}
            for k, i in p["attributes"].items():
                m = D(i)[u]; ex = dict(min=m.min(0).tolist(), max=m.max(0).tolist()) if k == "POSITION" else {}
                if j["accessors"][i].get("normalized"): ex["normalized"] = True
                at[k] = acc(m, j["accessors"][i]["type"], **ex)
            q = dict(attributes=at, indices=acc(inv.astype(np.uint32).reshape(-1, 1), "SCALAR"))
            if "material" in p: q["material"] = material(p["material"])
            ps.append(q)
        nn = {k: v for k, v in n.items() if k != "children"}; nn["mesh"] = len(J["meshes"]); J["meshes"].append(dict(name=n["name"], primitives=ps))
        J["nodes"][0]["children"].append(len(J["nodes"])); J["nodes"].append(nn)
    J["buffers"] = [dict(byteLength=pos)]
    for k in ("samplers", "textures", "images", "materials"):
        if not J[k]: del J[k]
    js = json.dumps(J, separators=(",", ":")).encode(); js += b" " * ((-len(js)) % 4); cu = b"".join(trozos)
    open(sal, "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(cu)) + struct.pack("<II", len(js), 0x4E4F534A) + js + struct.pack("<II", len(cu), 0x004E4942) + cu)
    print(f"{sal}: {len(nodos)} mallas, {(28 + len(js) + len(cu)) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
