# -*- coding: utf-8 -*-
"""COPIA propia de vivo_ulises.glb con brazos y manos del tono de su cuello (el del kit no se toca) → atlas/modelos/vivo_ulises_s15.glb"""
import io, json, os, re, struct, numpy as np
from PIL import Image
from _mat import J, K
from _piel import acc
A = os.path.dirname(os.path.abspath(__file__)); j, b = J("vivo_ulises"); b = bytearray(b)
def tex(p): return j["textures"][j["materials"][p["material"]]["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]
def img(i): v = j["bufferViews"][j["images"][i]["bufferView"]]; o = v.get("byteOffset", 0); return np.asarray(Image.open(io.BytesIO(bytes(b[o:o+v["byteLength"]]))).convert("RGB")).astype(float)
def med(p, I, f=None):
    uv = acc(j, bytes(b), p["attributes"]["TEXCOORD_0"]); P = acc(j, bytes(b), p["attributes"]["POSITION"]); uv = uv if f is None else uv[f(P)]
    h, w = I.shape[:2]; return np.median(I[(uv[:,1] % 1 * (h-1)).astype(int), (uv[:,0] % 1 * (w-1)).astype(int)], 0)
pr = {n["name"]: j["meshes"][n["mesh"]]["primitives"][0] for n in j["nodes"] if "mesh" in n}
ca = pr["P_face:0"]; Ic = img(tex(ca))
for a, z in ((103, 107), (107, 110), (110, 115), (115, 121), (121, 128)): print("cara y", a, z, med(ca, Ic, lambda P: (P[:,1] >= a) & (P[:,1] < z)))
META = med(ca, Ic, lambda P: (P[:,1] < 118) & (P[:,2] > -4)); print("meta", META); hechas = set()
for n, p in pr.items():
    if not re.search("ArmsUlysses|LeftHand|RightHand", n): continue
    i = tex(p)
    if i in hechas: continue
    hechas.add(i); I = img(i); m = med(p, I); N = np.clip(I * (META / m), 0, 255); s = io.BytesIO(); Image.fromarray(N.astype("u1")).save(s, "JPEG", quality=95, subsampling=0); d = s.getvalue()
    while len(b) % 4: b.append(0)
    j["bufferViews"].append(dict(buffer=0, byteOffset=len(b), byteLength=len(d))); b += d; j["images"][i]["bufferView"] = len(j["bufferViews"]) - 1; j["images"][i]["mimeType"] = "image/jpeg"; print(n, m, "→", med(p, N))
while len(b) % 4: b.append(0)
j["buffers"][0]["byteLength"] = len(b); t = json.dumps(j, separators=(",", ":")).encode(); t += b" " * (-len(t) % 4); os.makedirs(os.path.join(A, "modelos"), exist_ok=True)
open(os.path.join(A, "modelos", "vivo_ulises_s15.glb"), "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(t) + len(b)) + struct.pack("<I4s", len(t), b"JSON") + t + struct.pack("<I4s", len(b), b"BIN\0") + bytes(b)); print("ok")
