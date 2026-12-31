"""_pelo.py <vivo_x> <regex de nodo> <ganancia> [nodo ganancia …]: aclara la textura del pelo dentro del .glb (canas de Gibson: en el juego brilla plateada). Guarda la marca para no aclarar dos veces."""
import sys, json, struct, io, re, os, numpy as np
from PIL import Image
K = "C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_fo/"; f = K + sys.argv[1] + ".glb"; b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; J = json.loads(b[20:20 + n]); B = b[28 + n:]
if J.get("extras", {}).get("pelo"): sys.exit("ya aclarado")
P = [bytearray(B[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]]) for v in J["bufferViews"]]
for pat, g in zip(sys.argv[2::2], map(float, sys.argv[3::2])):
    for d in J["nodes"]:
        if "mesh" not in d or not re.search(pat, d.get("name", ""), re.I): continue
        for q in J["meshes"][d["mesh"]]["primitives"]:
            m = J["materials"][q["material"]]; p = m["pbrMetallicRoughness"]; im = J["images"][J["textures"][p["baseColorTexture"]["index"]]["source"]]; v = im["bufferView"]; a = np.asarray(Image.open(io.BytesIO(bytes(P[v]))).convert("RGBA")).astype(float); print(d["name"], "factor", p.get("baseColorFactor"), "media", a[..., :3].mean((0, 1)).round())
            c = a[..., :3]; gr = c.mean(2, keepdims=True); c = (gr * .65 + c * .35) * g * np.array([1.04, 1.0, .93]); a[..., :3] = 255 * (1 - np.exp(-c / 255 * 1.25)) / (1 - np.exp(-1.25)); o = io.BytesIO(); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA").save(o, "PNG"); P[v] = bytearray(o.getvalue()); im["mimeType"] = "image/png"; p["baseColorFactor"] = [1, 1, 1, 1]
J.setdefault("extras", {})["pelo"] = 1; O = bytearray()
for v, x in zip(J["bufferViews"], P): O += b"\0" * (-len(O) % 4); v["byteOffset"] = len(O); v["byteLength"] = len(x); O += x
O += b"\0" * (-len(O) % 4); J["buffers"][0]["byteLength"] = len(O); s = json.dumps(J, separators=(",", ":")).encode(); s += b" " * (-len(s) % 4)
open(f + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(s) + len(O)) + struct.pack("<I4s", len(s), b"JSON") + s + struct.pack("<I4s", len(O), b"BIN\0") + O); os.replace(f + ".tmp", f)
