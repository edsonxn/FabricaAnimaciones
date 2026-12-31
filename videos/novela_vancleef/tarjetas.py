# -*- coding: utf-8 -*-
"""Fuera las tarjetas de resplandor que el juego suma con luz (aditivas): aquí salen como disco café opaco detrás de la flama. python tarjetas.py [--mira] [set…]
Se reconocen por la IMAGEN (la misma del candelabro de la cocina), así que sirve para cualquier escenario; colapsa sus triángulos."""
import glob, hashlib, io, json, os, struct, sys, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); REF = A + "/set/_v/tarjetas.json"
T_ = {5126: ("<f4", 4), 5125: ("<u4", 4), 5123: ("<u2", 2), 5121: ("u1", 1)}
def abre(f): b = bytearray(open(f, "rb").read()); m = struct.unpack("<I", b[12:16])[0]; return b, json.loads(bytes(b[20:20 + m])), 28 + m
def huella(b, j, o0, mat):
    t = j["materials"][mat].get("pbrMetallicRoughness", {}).get("baseColorTexture")
    if t is None: return None
    x = j["textures"][t["index"]]; i = x.get("source"); i = x.get("extensions", {}).get("EXT_texture_webp", {}).get("source", i)
    if i is None or "bufferView" not in j["images"][i]: return None
    from PIL import Image
    v = j["bufferViews"][j["images"][i]["bufferView"]]; o = o0 + v.get("byteOffset", 0); return hashlib.md5(np.asarray(Image.open(io.BytesIO(bytes(b[o:o + v["byteLength"]]))).convert("RGB").resize((16, 16))).tobytes()).hexdigest()
def quita(f, H, mira=False):
    b, j, o0 = abre(f); n = 0
    for q in j["meshes"]:
        for p in q["primitives"]:
            if huella(b, j, o0, p.get("material", 0)) not in H: continue
            a = j["accessors"][p["indices"]]; v = j["bufferViews"][a["bufferView"]]; d, w = T_[a["componentType"]]; o = o0 + v.get("byteOffset", 0) + a.get("byteOffset", 0)
            I = np.frombuffer(bytes(b[o:o + a["count"] * w]), d).reshape(-1, 3).copy(); viva = (I[:, 0] != I[:, 1]).sum(); n += int(viva); I[:] = I[:, :1]; r = I.tobytes(); b[o:o + len(r)] = r; print("  ", os.path.basename(f), q.get("name"), viva, "triángulos")
    if n and not mira: open(f + ".n", "wb").write(b); os.replace(f + ".n", f)
    return n
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x[0] != "-"]; H = set(json.load(open(REF))) if os.path.exists(REF) else set()
    if not H: b, j, o0 = abre(A + "/set/cocina.glb"); q = [q for q in j["meshes"] if q.get("name") == "relleno_14"][0]; H = {huella(b, j, o0, q["primitives"][0]["material"])}; json.dump(sorted(H), open(REF, "w")); print("referencia", H)
    for f in ([A + f"/set/{x}.glb" for x in a] or sorted(glob.glob(A + "/set/*.glb"))):
        try: quita(f, H, "--mira" in sys.argv)
        except Exception as e: print(os.path.basename(f), type(e).__name__, e)
