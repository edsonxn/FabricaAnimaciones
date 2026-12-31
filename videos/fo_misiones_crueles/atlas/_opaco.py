# -*- coding: utf-8 -*-
"""Fachadas del Strip: Bethesda guarda el DESGASTE en el alfa y el glb lo recortaba en agujeros (aletas del Lucky 38, muro del Ultra-Luxe). Pasa a OPACO los muros; letreros, bombillas, rejas y plantas siguen recortados.
  python -X utf8 _opaco.py [--ver]"""
import io, json, os, re, struct, sys
import numpy as np
from PIL import Image
MF = "C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_fo/"
MURO = r"ultralux(hotelfront|dome)$|lucky38(top|base)|gamorrah|gomorrah$|nv_stripwall|nv_thetops-(casino|hotel)(\.\d+)?$|wallcorner|gomorraext|gamor"
for n in ("sec_strip_noche.glb", "sec_gomorra_puerta.glb", "sec_gomorra_puerta_abierto.glb"):
    f = MF + n
    if not os.path.exists(f): print("no está", n); continue
    b = open(f, "rb").read(); k = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + k]); B = b[28 + k:]; q = {}; cache = {}
    for x in j["nodes"]:
        if "mesh" in x and re.search(MURO, x["name"], re.I):
            for p in j["meshes"][x["mesh"]]["primitives"]:
                if "material" in p: q[p["material"]] = x["name"]
    for i, no in sorted(q.items(), key=lambda z: z[1]):
        m = j["materials"][i]; t = m.get("pbrMetallicRoughness", {}).get("baseColorTexture")
        if m.get("alphaMode") != "MASK" or not t: continue
        im = j["textures"][t["index"]]; im = im.get("source", next(iter(im.get("extensions", {}).values()), {}).get("source")); 
        if im not in cache:
            v = j["bufferViews"][j["images"][im]["bufferView"]]; I = Image.open(io.BytesIO(B[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]])).convert("RGBA"); cache[im] = float((np.asarray(I)[..., 3] < 255 * m.get("alphaCutoff", .5)).mean())
        h = cache[im]; op = h < .5 and "Decal" not in m["name"]; print(n[4:-4], no, m["name"], j["images"][im].get("name"), f"hueco {h:.0%}", "→ OPACO" if op else "sigue")
        if op: m["alphaMode"] = "OPAQUE"; m.pop("alphaCutoff", None)
    if "--ver" in sys.argv: continue
    if "strip" in n:                                      # las aletas y el muro solo tenían cara de un lado: por detrás quedaba nada más la calcomanía del desgaste, hecha jirones
        def cal(p):
            t = j["materials"][p["material"]].get("pbrMetallicRoughness", {}).get("baseColorTexture") if "material" in p else None
            if not t: return False
            x = j["textures"][t["index"]]; return j["images"][x.get("source", next(iter(x.get("extensions", {}).values()), {}).get("source"))].get("name") == "apartmentpre01dcl"
        for m in j["meshes"]:
            r_ = [p for p in m["primitives"] if not cal(p)]
            if r_: m["primitives"] = r_
        for m in j["materials"]: m["doubleSided"] = True
    s = json.dumps(j, separators=(",", ":")).encode(); s += b" " * (-len(s) % 4); r = b[20 + k:]
    d = struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(s) + len(r)) + struct.pack("<I4s", len(s), b"JSON") + s + r
    open(f + ".tmp", "wb").write(d); os.replace(f + ".tmp", f)
