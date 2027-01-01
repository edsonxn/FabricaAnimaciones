"""Devuelve el recorte del pelo: las piezas de pelo salen del juego sin marca de transparencia. python exp/pelo.py ver|arregla npc/*.glb"""
import json, struct, sys, io, numpy as np; from PIL import Image
def lee(f):
    b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; return json.loads(b[20:20 + n]), b[28 + n:]
def acc(j, B, i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; t = {5126: "<f4", 5123: "<u2", 5125: "<u4", 5121: "u1"}[a["componentType"]]; k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a["type"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); s = v.get("byteStride", 0); z = np.dtype(t).itemsize * k
    return np.frombuffer(B, t, a["count"] * k, o).reshape(-1, k) if s in (0, z) else np.stack([np.frombuffer(B, t, k, o + q * s) for q in range(a["count"])])
def tex(j, B, m):
    p = j["materials"][m].get("pbrMetallicRoughness", {}).get("baseColorTexture"); 
    if not p: return None
    im = j["images"][j["textures"][p["index"]]["source"]]; v = j["bufferViews"][im["bufferView"]]; return Image.open(io.BytesIO(B[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]]))
def usos(j, B):
    "por pieza: material, triángulos y qué parte de lo que cubre en la textura es transparente"
    for a, m in enumerate(j["meshes"]):
        for b, p in enumerate(m["primitives"]):
            t = tex(j, B, p["material"]); I = acc(j, B, p["indices"]).ravel().astype(int); 
            if t is None: yield a, b, p, len(I) // 3, None; continue
            A = np.asarray(t.convert("RGBA"))[..., 3]; U = acc(j, B, p["attributes"]["TEXCOORD_0"])[I].reshape(-1, 3, 2); w = np.random.default_rng(0).dirichlet((1, 1, 1), 60); P = (w @ U).reshape(-1, 2) % 1; q = A[(P[:, 1] * (A.shape[0] - 1)).astype(int), (P[:, 0] * (A.shape[1] - 1)).astype(int)]; yield a, b, p, len(I) // 3, round(float((q < 100).mean()), 2)
if __name__ == "__main__":
    for f in sys.argv[2:]:
        j, B = lee(f); L = list(usos(j, B)); print(f.split("/")[-1], [(p["material"], n, t) for *_, p, n, t in L], flush=True)
        if sys.argv[1] == "arregla":
            D = {}
            for a, b, p, n, t in L:
                if t is None or t < .03 or t > .97 or n == max(q[3] for q in L): continue     # la pieza grande es el cuerpo: ahí el alfa es brillo, no recorte
                m = p["material"]
                if m not in D: c = json.loads(json.dumps(j["materials"][m])); c.update(alphaMode="MASK", alphaCutoff=.5, doubleSided=True, name=f"{c.get('name', '')}_pelo"); j["materials"].append(c); D[m] = len(j["materials"]) - 1
                p["material"] = D[m]
            if D:
                h = json.dumps(j, separators=(",", ":")).encode(); h += b" " * (-len(h) % 4); r = struct.pack("<II", len(h), 0x4E4F534A) + h + struct.pack("<II", len(B), 0x004E4942) + B; open(f, "wb").write(b"glTF" + struct.pack("<II", 2, 12 + len(r)) + r); print("   recorte en", len(D), "material(es)")
