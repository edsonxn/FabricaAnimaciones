# -*- coding: utf-8 -*-
"""2.ª pasada a las pintadas de adentro (24-dic): la pared se curva hacia adentro arriba y se comía media línea de «EVERYONE IS GONE»; se bajan dos líneas y las letras van de un solo color
(el aclarado dejaba halos). Reescribe en su sitio posiciones e imágenes nuevas.  CPU. Repetible: parte siempre de los nodos *_dentro."""
import io, json, os, struct
import numpy as np
from PIL import Image
D = r"C:\FabricaAnimaciones\videos\_kit_atlas3d\modelos_fo" + "\\"
TX = {"nv_graffiti_gen_07": ((0, .574, .48, .665), 38, 156, 290, 29, (236, 214, 92)), "nv_graffiti_gen_15": ((.48, .125, .86, .23), 60, 131, 280, 36, (232, 236, 230)),
      "nv_graffiti_gen_19": ((.56, .38, .87, .525), 90, 103, 200, 44, (150, 196, 236))}
for n in ("sec_lone_remolque_abierto", "sec_lone_remolque"):
    P = D + n + ".glb"; b = open(P, "rb").read(); L = struct.unpack("<I", b[12:16])[0]; g = json.loads(b[20:20 + L]); bi = bytearray(b[20 + L + 8:])
    def mete(d):
        bi.extend(b"\0" * (-len(bi) % 4)); g["bufferViews"].append(dict(buffer=0, byteOffset=len(bi), byteLength=len(d))); bi.extend(d); return len(g["bufferViews"]) - 1
    atl = next(i for i in g["images"] if i.get("name") == "nv_graffiti_01"); bv = g["bufferViews"][atl["bufferView"]]
    T = Image.open(io.BytesIO(bytes(bi[bv.get("byteOffset", 0):bv.get("byteOffset", 0) + bv["byteLength"]]))).convert("RGBA"); W, H = T.size
    for q in g["nodes"]:
        k = q["name"].replace("_dentro", "")
        if k not in TX or not q["name"].endswith("_dentro"): continue
        (u0, v0, u1, v1), x, y, w, h, col = TX[k]; pr = g["meshes"][q["mesh"]]["primitives"][0]
        C = T.crop((int(u0 * W), int(v0 * H), int(u1 * W), int(v1 * H))).split()[3]; C = C.resize((C.width * 6, C.height * 6), Image.BICUBIC)
        al = np.clip((np.asarray(C).astype(float) - 40) * 1.6, 0, 255); R = np.random.default_rng(3); ru = np.asarray(Image.fromarray((R.random((C.height // 8, C.width // 8)) * 255).astype(np.uint8)).resize(C.size, Image.BICUBIC)) / 255.
        A = np.zeros((C.height, C.width, 4), np.uint8); A[..., :3] = np.clip(np.array(col)[None, None] * (.82 + .24 * ru[..., None]), 0, 255); A[..., 3] = al
        f = io.BytesIO(); Image.fromarray(A).save(f, "PNG"); m = g["materials"][pr["material"]]; im = g["images"][g["textures"][m["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]]
        im["bufferView"] = mete(f.getvalue()); m["alphaCutoff"] = .35
        z = lambda X: 110 - .19 * X - 3.6; a, c = x + w / 2, x - w / 2
        V = np.array([[a, y + h / 2, z(a)], [c, y + h / 2, z(c)], [c, y - h / 2, z(c)], [a, y - h / 2, z(a)]], np.float32); ac = g["accessors"][pr["attributes"]["POSITION"]]
        ac.update(bufferView=mete(V.tobytes()), byteOffset=0, min=V.min(0).tolist(), max=V.max(0).tolist()); print(n, k)
    bi.extend(b"\0" * (-len(bi) % 4)); g["buffers"][0]["byteLength"] = len(bi); j = json.dumps(g, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
    open(P + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(j) + 8 + len(bi)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(bi), b"BIN\0") + bytes(bi)); os.replace(P + ".tmp", P)
