# -*- coding: utf-8 -*-
"""Achica las texturas incrustadas de un GLB (lado mayor <= MAX px) para que el navegador sin ventana lo cargue.
  python _texturas.py <entrada.glb> <salida.glb> [max=256]"""
import io, json, struct, sys, os
from PIL import Image
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo\atlas3d")
import adelgazar as A

ent, sal = sys.argv[1], sys.argv[2]
MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 256
j, b = A.leer(ent)
b = bytearray(b)
antes = 0
for im in j.get("images", []):
    if "bufferView" not in im:
        continue
    v = j["bufferViews"][im["bufferView"]]
    o, n = v.get("byteOffset", 0), v["byteLength"]
    antes += n
    img = Image.open(io.BytesIO(bytes(b[o:o + n])))
    img.load()
    if max(img.size) > MAX:
        k = MAX / max(img.size)
        img = img.resize((max(1, int(img.width * k)), max(1, int(img.height * k))), Image.LANCZOS)
    out = io.BytesIO()
    img.save(out, "PNG", optimize=True)
    nb = out.getvalue()
    b += b"\0" * ((-len(b)) % 4)
    j["bufferViews"].append({"buffer": 0, "byteOffset": len(b), "byteLength": len(nb)})
    b += nb
    im["bufferView"] = len(j["bufferViews"]) - 1
    im["mimeType"] = "image/png"
b += b"\0" * ((-len(b)) % 4)
j["buffers"] = [{"byteLength": len(b)}]
tmp = sal + ".tmp.glb"
js = json.dumps(j, separators=(",", ":")).encode(); js += b" " * ((-len(js)) % 4)
with open(tmp, "wb") as f:
    f.write(struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(b)))
    f.write(struct.pack("<II", len(js), 0x4E4F534A)); f.write(js); f.write(struct.pack("<II", len(b), 0x004E4942)); f.write(bytes(b))
A.adelgazar(tmp, sal, ["__ninguna__"]); os.remove(tmp)
print(f"texturas: {antes / 1e6:.1f} MB antes")
