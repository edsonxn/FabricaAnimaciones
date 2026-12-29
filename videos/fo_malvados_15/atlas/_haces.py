# -*- coding: utf-8 -*-
"""28-dic: los HACES de luz de los letreros (textura de niebla que se desliza, aditiva en el juego) salían recortados como jirones blancos: fuera. python -X utf8 _haces.py"""
import glob, json, os, re, struct
MF = "C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_fo/"
usa = set(re.findall(r'[\w]+\.glb', " ".join(open(f"tomas/T{i}.json", encoding="utf-8").read() for i in range(1, 6))))
for n in sorted(usa):
    f = MF + n
    if not os.path.exists(f): continue
    b = open(f, "rb").read(); k = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + k]); q = []
    def img(p):
        t = j["materials"][p["material"]].get("pbrMetallicRoughness", {}).get("baseColorTexture") if "material" in p else None
        if not t: return ""
        x = j["textures"][t["index"]]; s = x.get("source", next(iter(x.get("extensions", {}).values()), {}).get("source")); return str(j["images"][s].get("name"))
    for x in j["nodes"]:
        if "mesh" not in x: continue
        m = j["meshes"][x["mesh"]]; r = [p for p in m["primitives"] if not re.search(r"fogscroll|lightbeam|fxglow|godray", img(p), re.I)]
        if len(r) < len(m["primitives"]):
            q.append((x["name"], len(m["primitives"]) - len(r)))
            if r: m["primitives"] = r
            else: del x["mesh"]
    if not q: continue
    print(n, q)
    if not n.startswith("sec_") : continue
    s = json.dumps(j, separators=(",", ":")).encode(); s += b" " * (-len(s) % 4); r = b[20 + k:]
    open(f + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 20 + len(s) + len(r)) + struct.pack("<I4s", len(s), b"JSON") + s + r); os.replace(f + ".tmp", f)
