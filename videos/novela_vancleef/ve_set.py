# -*- coding: utf-8 -*-
"""foto de sets en CPU, con lo que va pintado sin luz (sierra, cielo) a la vista: python ve_set.py a.glb,b.glb ojo(x,y,z) mira(x,y,z) [ojo mira …]  → previews/_x.jpg"""
import json, os, struct, sys, traza
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); T = os.environ.get("TEMP", "/tmp")
def clara(f):
    b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); toca = 0
    for m in j["materials"]:
        p = m.get("pbrMetallicRoughness", {})
        if m.get("emissiveTexture") and p.get("baseColorFactor", [1])[0] == 0: p["baseColorFactor"] = [1, 1, 1, 1]; p["baseColorTexture"] = m["emissiveTexture"]; toca = 1
    if not toca: return f
    k = json.dumps(j).encode(); k += b" " * (-len(k) % 4); d = os.path.join(T, "_clara_" + os.path.basename(f)); open(d, "wb").write(b[:8] + struct.pack("<I", 20 + len(k) + len(b) - 20 - n) + struct.pack("<I", len(k)) + b"JSON" + k + b[20 + n:]); return d
def ve(gl, tomas, fov=40, W=960, H=540, sal="_x", c=2, amb=.6):
    L = [(clara(f"{A}/set/{g}.glb"), 0, 0, 0, 0, 1, "matas") for g in gl]; o = Image.new("RGB", (W * c, H * -(-len(tomas) // c)))
    for k, (d, m) in enumerate(tomas): o.paste(traza.foto(L, d, m, fov, W, H, niebla=1e7, amb=amb), (k % c * W, k // c * H))
    o.save(f"{A}/previews/{sal}.jpg", quality=90)
if __name__ == "__main__": q = [tuple(map(float, x.split(","))) for x in sys.argv[2:]]; ve(sys.argv[1].split(","), list(zip(q[::2], q[1::2])))
