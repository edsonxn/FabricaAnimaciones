# -*- coding: utf-8 -*-
"""28-dic: baul_abierto.glb = el MISMO baúl del juego con su tapa (nodo Top) girada sobre la bisagra trasera. Solo JSON, sin Blender."""
import json, math, struct
import numpy as np
MF = "C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_fo/"
b = open(MF + "baul.glb", "rb").read(); k = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + k])
i = next(i for i, n in enumerate(j["nodes"]) if n.get("name", "").startswith("Top")); a = math.radians(-105); hx, hy = 0, 0      # el nodo Top ya tiene su origen en la bisagra
T = lambda x, y: np.array([[1, 0, 0, x], [0, 1, 0, y], [0, 0, 1, 0], [0, 0, 0, 1.]]); R = np.array([[math.cos(a), -math.sin(a), 0, 0], [math.sin(a), math.cos(a), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.]])
H = T(hx, hy) @ R @ T(-hx, -hy); j["nodes"].append(dict(name="bisagra", matrix=H.T.flatten().tolist(), children=[i])); q = len(j["nodes"]) - 1
padre = next((n for n in j["nodes"][:-1] if i in n.get("children", [])), None)
if padre: padre["children"] = [q if c == i else c for c in padre["children"]]; print("padre", {x: padre[x] for x in padre if x != "children"})
else: s = j["scenes"][j.get("scene", 0)]; s["nodes"] = [q if c == i else c for c in s["nodes"]]
s = json.dumps(j, separators=(",", ":")).encode(); s += b" " * (-len(s) % 4); r = b[20 + k:]
open(MF + "baul_abierto.glb", "wb").write(struct.pack("<4sII", b"glTF", 2, 20 + len(s) + len(r)) + struct.pack("<I4s", len(s), b"JSON") + s + r); print("baul_abierto.glb")
