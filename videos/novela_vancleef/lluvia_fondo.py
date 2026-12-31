# -*- coding: utf-8 -*-
"""python lluvia_fondo.py → set/fondo_colina_lluvia.glb: el mismo fondo_colina con los cerros apagados (la sierra es emisiva: no obedece a la luz de la escena, así que el nublado va en su textura). Volver a correr si cambia fondo_colina.glb."""
import io, json, os, struct, numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)) + "/set/"; b = open(A + "fondo_colina.glb", "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); B = bytearray(b[28 + n:])
m = next(m for m in j["materials"] if m["name"].startswith("sierra")); bv = j["bufferViews"][j["images"][j["textures"][m["emissiveTexture"]["index"]]["source"]]["bufferView"]]; o = bv.get("byteOffset", 0)
x = np.asarray(Image.open(io.BytesIO(bytes(B[o:o + bv["byteLength"]]))).convert("RGB")).astype(np.float32) / 255; g = (x @ np.float32([.30, .59, .11]))[..., None]; x = (g + (x - g) * .26) * np.float32([.60, .655, .70])
k = io.BytesIO(); Image.fromarray((x.clip(0, 1) * 255).astype(np.uint8)).save(k, "JPEG", quality=88); k = k.getvalue(); assert len(k) <= bv["byteLength"], "no cabe"; B[o:o + len(k)] = k; bv["byteLength"] = len(k)
J = json.dumps(j, separators=(",", ":")).encode(); J += b" " * (-len(J) % 4); open(A + "fondo_colina_lluvia.glb", "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(J) + len(B)) + struct.pack("<II", len(J), 0x4E4F534A) + J + struct.pack("<II", len(B), 0x004E4942) + bytes(B)); print("set/fondo_colina_lluvia.glb")
