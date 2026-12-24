"""componentes sueltos de un .glb: python piezas.py modelo  → malla, nº, caja (x,y,z)"""
import sys, json, struct, numpy as np
b = open(f"C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_tes/{sys.argv[1]}.glb", "rb").read(); L = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20+L]); B = b[28+L:]
def acc(i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); n = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a["type"]]; d = np.dtype({5126: "f4", 5123: "u2", 5125: "u4", 5121: "u1"}[a["componentType"]]); return np.ndarray((a["count"], n), d, B, o, (v.get("byteStride", 0) or n * d.itemsize, d.itemsize)).copy()
for m in j["meshes"]:
    for p in m["primitives"]:
        v = acc(p["attributes"]["POSITION"]); f = acc(p["indices"]).reshape(-1, 3); _, q = np.unique(v.round(2), axis=0, return_inverse=True); q = q.ravel(); pa = np.arange(q.max() + 1)
        def r(x):
            while pa[x] != x: pa[x] = pa[pa[x]]; x = pa[x]
            return x
        for t in q[f]: a, b_, c = map(r, t); pa[b_] = a; pa[r(c)] = r(a)
        R = np.array([r(x) for x in q]); print(m["name"], j["materials"][p["material"]].get("name") if "material" in p else "", len(f), "caja", v.min(0).round(0), v.max(0).round(0), "comp", len(set(R)))
        if len(sys.argv) > 2:
            for c in list(dict.fromkeys(R))[:12]: w = v[R == c]; print("    ", len(w), w.min(0).round(0), w.max(0).round(0))
