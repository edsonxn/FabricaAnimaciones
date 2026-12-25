# -*- coding: utf-8 -*-
"""El campamento del Drifter como lo pone el .esm: el cartel usa la malla billboardheliosnv con la textura de Sunset Sarsaparilla (textura alterna
que esm.py no lee). Cambia la imagen, y quita la guitarra suelta (la trae el músico) y la calcomanía sin textura bajo el saco (salía blanca).  CPU."""
import io, json, os, struct, sys
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo\atlas3d\bethesda")
import modelo as MO, bsa
from PIL import Image
P = r"C:\FabricaAnimaciones\videos\_kit_atlas3d\modelos_fo\sec_drifter_camp.glb"
b = open(P, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; g = json.loads(b[20:20 + n]); bi = b[20 + n + 8:]
T = MO._abre(MO.JUEGOS["fo"]["texturas"]); t = "textures/clutter/billboards/sunsetsarsaparilla_d.dds"
im = Image.open(io.BytesIO(bsa.buscar(T, t).lee(t))).convert("RGB"); f = io.BytesIO(); im.save(f, "JPEG", quality=93); d = f.getvalue()
k = next(i for i, x in enumerate(g["images"]) if x["name"] in ("bb12helios", "sunsetsarsaparilla_d"))
bi += b"\0" * (-len(bi) % 4); g["bufferViews"].append(dict(buffer=0, byteOffset=len(bi), byteLength=len(d))); bi += d + b"\0" * (-len(d) % 4)
g["images"][k] = dict(name="sunsetsarsaparilla_d", mimeType="image/jpeg", bufferView=len(g["bufferViews"]) - 1)
g["buffers"][0]["byteLength"] = len(bi)
for m in g["meshes"]:
    if m["name"].startswith("supermutantbedding"):
        m["primitives"] = [p for p in m["primitives"] if g["materials"][p["material"]]["pbrMetallicRoughness"].get("baseColorTexture")]
for q in g["nodes"]:
    if "mesh" in q and g["meshes"][q["mesh"]]["name"] == "acousticguitar":
        del q["mesh"]
j = json.dumps(g, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
open(P + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(j) + 8 + len(bi)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(bi), b"BIN\0") + bi)
os.replace(P + ".tmp", P); print("ok", len(bi))
