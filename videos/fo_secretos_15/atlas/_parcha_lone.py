# -*- coding: utf-8 -*-
"""Las pintadas de ADENTRO del remolque (wiki: «on the interior left-hand wall»): la exportación las dejaba mirando hacia afuera y de cabeza. Se ponen en la cara de
adentro de la pared z+, derechas, una debajo de otra (la de arriba salía del corte del techo) y con el azul oscuro aclarado para que se lea.  CPU. Repetible."""
import io, json, os, struct
import numpy as np
from PIL import Image
D = r"C:\FabricaAnimaciones\videos\_kit_atlas3d\modelos_fo" + "\\"
#         u0,  v0,  u1,  v1,  x centro, y centro, ancho, alto, brillo
TX = {"nv_graffiti_gen_07": (0, .578, .48, .662, 38, 171, 310, 30, 1.35), "nv_graffiti_gen_15": (.48, .125, .86, .24, 60, 141, 280, 40, 3.0),
      "nv_graffiti_gen_19": (.56, .38, .87, .525, 118, 101, 214, 50, 3.0), "nv_hv_graffiti06": (.63, .08, .81, .24, -128, 128, 62, 56, 1.0)}
for n in ("sec_lone_remolque_abierto", "sec_lone_remolque"):
    P = D + n + ".glb"; b = open(P, "rb").read(); L = struct.unpack("<I", b[12:16])[0]; g = json.loads(b[20:20 + L]); bi = bytearray(b[20 + L + 8:])
    if any(q["name"].endswith("_dentro") for q in g["nodes"]): print(n, "ya estaba"); continue
    def mete(d):
        bi.extend(b"\0" * (-len(bi) % 4)); g["bufferViews"].append(dict(buffer=0, byteOffset=len(bi), byteLength=len(d))); bi.extend(d); return len(g["bufferViews"]) - 1
    def acc(a, tipo, comp=5126):
        x = dict(bufferView=mete(a.tobytes()), componentType=comp, count=len(a), type=tipo)
        if tipo == "VEC3": x.update(min=a.min(0).tolist(), max=a.max(0).tolist())
        if tipo == "SCALAR": x["count"] = a.size
        g["accessors"].append(x); return len(g["accessors"]) - 1
    for q in g["nodes"]:
        if q["name"] not in TX: continue
        u0, v0, u1, v1, x, y, w, h, br = TX[q["name"]]; pr = g["meshes"][q["mesh"]]["primitives"][0]
        im = g["images"][g["textures"][g["materials"][pr["material"]]["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]]; bv = g["bufferViews"][im["bufferView"]]
        T = Image.open(io.BytesIO(bytes(bi[bv.get("byteOffset", 0):bv.get("byteOffset", 0) + bv["byteLength"]]))).convert("RGBA"); W, H = T.size
        C = T.crop((int(u0 * W), int(v0 * H), int(u1 * W), int(v1 * H))); C = C.resize((C.width * 4, C.height * 4), Image.LANCZOS)
        A = np.asarray(C).astype(float); A[..., :3] = np.clip(A[..., :3] * br + (30 if br > 1 else 0), 0, 255); f = io.BytesIO(); Image.fromarray(A.astype(np.uint8)).save(f, "PNG")
        g["images"].append(dict(name=q["name"] + "_dentro", mimeType="image/png", bufferView=mete(f.getvalue()))); g["textures"].append(dict(source=len(g["images"]) - 1))
        g["materials"].append(dict(name=q["name"] + "_dentro", alphaMode="MASK", alphaCutoff=.4, doubleSided=False, pbrMetallicRoughness=dict(baseColorTexture=dict(index=len(g["textures"]) - 1), metallicFactor=0, roughnessFactor=.9)))
        z = lambda X: 110 - .19 * X - 3.2                                    # cara de adentro de la pared (medida con rayos)
        a, c = x + w / 2, x - w / 2                                          # desde adentro, la izquierda del que mira es x+
        V = np.array([[a, y + h / 2, z(a)], [c, y + h / 2, z(c)], [c, y - h / 2, z(c)], [a, y - h / 2, z(a)]], np.float32); N = np.tile(np.array([[-.187, 0, -.982]], np.float32), (4, 1))
        UV = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], np.float32); I = np.array([0, 3, 2, 0, 2, 1], np.uint16)
        e1, e2 = V[3] - V[0], V[2] - V[0]; assert np.cross(e1, e2)[2] < 0
        g["meshes"].append(dict(name=q["name"] + "_dentro", primitives=[dict(attributes=dict(POSITION=acc(V, "VEC3"), NORMAL=acc(N, "VEC3"), TEXCOORD_0=acc(UV, "VEC2")), indices=acc(I, "SCALAR", 5123), material=len(g["materials"]) - 1)]))
        q.update(mesh=len(g["meshes"]) - 1, name=q["name"] + "_dentro", translation=[0, 0, 0], rotation=[0, 0, 0, 1], scale=[1, 1, 1])
    bi.extend(b"\0" * (-len(bi) % 4)); g["buffers"][0]["byteLength"] = len(bi); j = json.dumps(g, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
    open(P + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(j) + 8 + len(bi)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(bi), b"BIN\0") + bytes(bi)); os.replace(P + ".tmp", P); print(n, "ok")
