# -*- coding: utf-8 -*-
"""Quita del arroyo las piececitas del juego que quedaron sueltas en el aire. Correr después de `lugar.py arroyo`: python sin_flotante.py"""
import json, os, struct, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); f = A + "/set/arroyo.glb"; b = bytearray(open(f, "rb").read()); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); base = 28 + n; q = 0
SUELTAS = [("g_190651", (-14.3, 7.3, 31.3), .8), ("g_198601", (13.5, 6.5, -41.2), 1.0), ("g_197848", (13.5, 6.5, -41.2), 1.0)]      # malla, centro, radio
for nd, C, R in [(nd, np.array(c), r) for nd in j["nodes"] for m, c, r in SUELTAS if nd.get("name") == m]:
    for p in j["meshes"][nd["mesh"]]["primitives"]:
        a, i = j["accessors"][p["attributes"]["POSITION"]], j["accessors"][p["indices"]]; va, vi = j["bufferViews"][a["bufferView"]], j["bufferViews"][i["bufferView"]]
        P = np.frombuffer(bytes(b), np.float32, a["count"] * 3, base + va.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, 3); t = {5125: np.uint32, 5123: np.uint16}[i["componentType"]]; o = base + vi.get("byteOffset", 0) + i.get("byteOffset", 0)
        I = np.frombuffer(bytes(b), t, i["count"], o).copy().reshape(-1, 3); z = (np.linalg.norm(P[I] - C, axis=2) < R).all(1); I[z] = I[z][:, :1]; q += int(z.sum()); b[o:o + I.nbytes] = I.tobytes()
open(f + ".tmp", "wb").write(b); os.replace(f + ".tmp", f); print("triángulos quitados:", q)
