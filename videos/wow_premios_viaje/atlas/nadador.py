# -*- coding: utf-8 -*-
"""El guardia con las animaciones de nadar (el de npc_ok no las trae): python nadador.py → modelos/guardia_extra.glb. Mismo cuerpo y texturas que npc_ok/nov_guardia."""
import json, os, struct
A = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(A, "modelos/guardia_botas.glb"); O = "E:/FabricaAnimaciones/wowexport/creatures/nov_guardia.glb"
QUIERO = ("Stand (", "Run (", "Swim (", "SwimIdle (", "SwimRun (", "Drown (", "Drowned (", "EmotePoint (", "EmoteTalk (", "WAShovelLoop (", "WAStandDrink (", "KneelLoop (", "EmoteNo (", "Attack1H (", "Attack2H (", "Ready1H (", "SitChairMed (")


def lee(f):
    b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; return json.loads(b[20:20 + n]), b[28 + n:]


k, kb = lee(K); o, ob = lee(O); nk = [x.get("name") for x in k["nodes"]]; no = [x.get("name") for x in o["nodes"]]
print("nodos iguales:", nk == no, len(nk), len(no)); idx = {n: i for i, n in enumerate(nk)}
an = [a for a in o["animations"] if a["name"].startswith(QUIERO) and "variation 0" in a["name"]]; print([a["name"] for a in an])
vis = set(); bn = bytearray(kb)
usados = set()                                                                  # se quitan las animaciones de npc_ok y entran las elegidas del original
for a in k["animations"]:
    for s in a["samplers"]: usados |= {s["input"], s["output"]}
mapa = {}


def pasa(i):
    if i in mapa: return mapa[i]
    c = dict(o["accessors"][i]); v = o["bufferViews"][c["bufferView"]]; o0 = v.get("byteOffset", 0) + c.get("byteOffset", 0); t = {"SCALAR": 1, "VEC3": 3, "VEC4": 4}[c["type"]] * {5126: 4, 5122: 2, 5123: 2, 5120: 1, 5121: 1}[c["componentType"]]
    assert "byteStride" not in v or v["byteStride"] == t
    while len(bn) % 4: bn.append(0)
    k["bufferViews"].append(dict(buffer=0, byteOffset=len(bn), byteLength=t * c["count"])); bn.extend(ob[o0:o0 + t * c["count"]]); c["bufferView"] = len(k["bufferViews"]) - 1; c.pop("byteOffset", None); k["accessors"].append(c); mapa[i] = len(k["accessors"]) - 1; return mapa[i]


L = []
for a in an:
    a = json.loads(json.dumps(a)); a["channels"] = [c for c in a["channels"] if no[c["target"]["node"]] in idx]
    for c in a["channels"]: c["target"]["node"] = idx[no[c["target"]["node"]]]
    for s in a["samplers"]: s["input"], s["output"] = pasa(s["input"]), pasa(s["output"])
    L.append(a)
k["animations"] = L; k["buffers"][0]["byteLength"] = len(bn)
while len(bn) % 4: bn.append(0)
c = json.dumps(k, separators=(",", ":")).encode(); c += b" " * (-len(c) % 4); s = os.path.join(A, "modelos", "guardia_extra.glb")
open(s, "wb").write(b"glTF" + struct.pack("<II", 2, 28 + len(c) + len(bn)) + struct.pack("<I", len(c)) + b"JSON" + c + struct.pack("<I", len(bn)) + b"BIN\0" + bytes(bn)); print(s, os.path.getsize(s) // 10**6, "MB")
