# -*- coding: utf-8 -*-
"""Deja solo los grupos de la SUPERFICIE de undercity.glb (ruinas de Lordaeron), sin cloacas ni la ciudad subterránea.
  python _superficie.py <entrada.glb> <salida.glb> [y_min]      (sin y_min: imprime el histograma de alturas por grupo)"""
import json, struct, sys, os
import numpy as np
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo\atlas3d")
import adelgazar as A

CT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}

def acc(j, b, i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]
    o = v.get("byteOffset", 0) + a.get("byteOffset", 0); n = NC[a["type"]]
    return np.frombuffer(b, CT[a["componentType"]], a["count"] * n, o).reshape(-1, n) if n > 1 else np.frombuffer(b, CT[a["componentType"]], a["count"], o)

j, b = A.leer(sys.argv[1])
rangos = []
for mi, m in enumerate(j["meshes"]):
    ys = []
    for p in m["primitives"]:
        P = acc(j, b, p["attributes"]["POSITION"]); I = acc(j, b, p["indices"])
        ys.append(P[np.unique(I), 1])
    y = np.concatenate(ys); rangos.append((mi, m.get("name", ""), float(y.min()), float(y.max())))
if len(sys.argv) < 4:
    for r in sorted(rangos, key=lambda r: -r[3])[:80]: print(f"{r[1]:40s} {r[2]:8.1f} {r[3]:8.1f}")
    print("...", len(rangos)); sys.exit()
ymin = float(sys.argv[3])
quedan = {r[0] for r in rangos if r[2] >= ymin}
mapa = {}; nuevas = []
for mi, m in enumerate(j["meshes"]):
    if mi in quedan: mapa[mi] = len(nuevas); nuevas.append(m)
j["meshes"] = nuevas
for n in j["nodes"]:
    if "mesh" in n:
        if n["mesh"] in mapa: n["mesh"] = mapa[n["mesh"]]
        else: del n["mesh"]
tmp = sys.argv[2] + ".tmp.glb"
js = json.dumps(j, separators=(",", ":")).encode(); js += b" " * ((-len(js)) % 4); bb = b + b"\0" * ((-len(b)) % 4)
with open(tmp, "wb") as f:
    f.write(struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(bb)))
    f.write(struct.pack("<II", len(js), 0x4E4F534A)); f.write(js); f.write(struct.pack("<II", len(bb), 0x004E4942)); f.write(bb)
A.adelgazar(tmp, sys.argv[2], ["__ninguna__"]); os.remove(tmp)
print(len(quedan), "grupos de", len(rangos))
