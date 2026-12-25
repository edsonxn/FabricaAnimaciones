"""COPIA propia de vivo_empleado_2.glb: el .nif trae DOS mallas «Arms» (el traje y los brazos) y difusas() se quedó con la textura de la segunda: el traje salía de color piel."""
import json, os, struct
from _mat import J
A = os.path.dirname(os.path.abspath(__file__)); j, b = J("vivo_empleado_2")
P = {n["name"]: j["meshes"][n["mesh"]]["primitives"][0] for n in j["nodes"] if "mesh" in n}; m = lambda n: j["materials"][P[n]["material"]]["pbrMetallicRoughness"]
m("P_Arms")["baseColorTexture"] = dict(m("P_Arms01")["baseColorTexture"]); t = json.dumps(j, separators=(",", ":")).encode(); t += b" " * (-len(t) % 4); b = b[:len(b)]
open(os.path.join(A, "modelos", "vivo_empleado_2_s15.glb"), "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(t) + len(b)) + struct.pack("<I4s", len(t), b"JSON") + t + struct.pack("<I4s", len(b), b"BIN\0") + b); print("ok")
