# -*- coding: utf-8 -*-
"""Puerta y puente de Ventormenta sacados del modelo completo (170 MB → solo lo que se ve): se recorta por triángulos y se mueve el origen al
tablero del puente, delante de la puerta.  Ejes: +X = hacia Elwynn (afuera), 1 unidad = 1 yarda.  → modelos/puerta_ventormenta.glb"""
import json, os, re, struct
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); F = "E:/FabricaAnimaciones/wowexport/world/wmo/azeroth/buildings/stormwind/stormwind.glb"; O = os.path.join(A, "modelos/puerta_ventormenta.glb")
ORIGEN = np.array([40, -5.6, 0], "f4")
b = open(F, "rb").read(); L = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + L]); bn = memoryview(b)[28 + L:]
T = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; K = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}


def lee(i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; k = K[a["type"]]
    return np.frombuffer(bn, T[a["componentType"]], a["count"] * k, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)


out, N = bytearray(), dict(asset=dict(version="2.0"), scene=0, scenes=[dict(nodes=[])], nodes=[], meshes=[], materials=[], textures=[], images=[], samplers=j.get("samplers", []), accessors=[], bufferViews=[], buffers=[{}])
for k in ("extensionsUsed", "extensionsRequired"):
    if k in j: N[k] = j[k]


def vista(x, tg=None):
    while len(out) % 4: out.append(0)
    N["bufferViews"].append(dict(buffer=0, byteOffset=len(out), byteLength=len(x), **({"target": tg} if tg else {}))); out.extend(x); return len(N["bufferViews"]) - 1


def acc(x, tipo, comp, tg, **kw):
    N["accessors"].append(dict(bufferView=vista(x.tobytes(), tg), componentType=comp, count=len(x), type=tipo, **kw)); return len(N["accessors"]) - 1


MAT, IMG, pos, tri = {}, {}, {}, 0
def material(i):
    if i in MAT: return MAT[i]
    m = json.loads(json.dumps(j["materials"][i])); t = m.get("pbrMetallicRoughness", {}).get("baseColorTexture")
    for q in ("normalTexture", "occlusionTexture", "emissiveTexture"): m.pop(q, None)
    if t:
        s = j["textures"][t["index"]]; g = s["source"]
        if g not in IMG:
            im = j["images"][g]; v = j["bufferViews"][int(im["bufferView"])]; x = v.get("byteOffset", 0)
            N["images"].append(dict(bufferView=vista(bytes(bn[x:x + v["byteLength"]])), mimeType=im.get("mimeType", "image/png"))); N["textures"].append({**s, "source": len(N["images"]) - 1}); IMG[g] = len(N["textures"]) - 1
        t["index"] = IMG[g]
    N["materials"].append(m); MAT[i] = len(N["materials"]) - 1; return MAT[i]


junta = {}
for x in j["nodes"]:
    if "mesh" not in x: continue
    for p in j["meshes"][x["mesh"]]["primitives"]:
        ip = p["attributes"]["POSITION"]; P = pos.setdefault(ip, lee(ip)); I = lee(p["indices"])[:, 0].reshape(-1, 3).astype(np.int64); c = P[I].mean(1)
        ok = (c[:, 0] > -140) & (abs(c[:, 2]) < 176) & (c[:, 1] > -45) & ((c[:, 0] > -62) | (c[:, 1] > 2))
        if ok.any(): junta.setdefault((material(p["material"]), ip, p["attributes"].get("NORMAL"), p["attributes"].get("TEXCOORD_0")), []).append(I[ok])
for (m, ip, no, uv), Is in junta.items():
    I = np.concatenate(Is); us, inv = np.unique(I, return_inverse=True); q = (pos[ip][us] - ORIGEN).astype("f4"); tri += len(I)
    at = dict(POSITION=acc(q, "VEC3", 5126, 34962, min=q.min(0).tolist(), max=q.max(0).tolist()))
    if no is not None: at["NORMAL"] = acc(lee(no)[us].astype("f4"), "VEC3", 5126, 34962)
    if uv is not None: at["TEXCOORD_0"] = acc(lee(uv)[us].astype("f4"), "VEC2", 5126, 34962)
    N["meshes"].append(dict(primitives=[dict(attributes=at, indices=acc(inv.reshape(-1).astype("u4"), "SCALAR", 5125, 34963), material=m)]))
    N["nodes"].append(dict(name=f"puerta_{len(N['nodes'])}", mesh=len(N["meshes"]) - 1)); N["scenes"][0]["nodes"].append(len(N["nodes"]) - 1)
while len(out) % 4: out.append(0)
N["buffers"][0]["byteLength"] = len(out)
if not N["samplers"]: N.pop("samplers")
c = json.dumps(N, separators=(",", ":")).encode(); c += b" " * (-len(c) % 4)
open(O, "wb").write(b"glTF" + struct.pack("<II", 2, 28 + len(c) + len(out)) + struct.pack("<I", len(c)) + b"JSON" + c + struct.pack("<I", len(out)) + b"BIN\0" + bytes(out))
print(O, os.path.getsize(O) // 1048576, "MB ·", tri, "triángulos ·", len(N["meshes"]), "mallas ·", len(N["images"]), "texturas")
