# -*- coding: utf-8 -*-
"""¿Cada animación pedida existe en su modelo? (si falta, el kit la cambia por otra sin avisar)   python videos/wow_premios_viaje/atlas/anims.py"""
import functools, glob, json, os, struct
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", ".."))
@functools.lru_cache(None)
def tiene(g):
    b = open(R + g, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; return {a.get("name", "").split(" (")[0] for a in json.loads(b[20:20 + n]).get("animations", [])}
mal = 0
for f in sorted(glob.glob(A + "/tomas/*.json")):
    for c in json.load(open(f, encoding="utf-8")).get("capas", []):
        if c.get("tipo") != "modelo" or not c.get("anims"): continue
        try: h = tiene(c["gltf"])
        except OSError: print(os.path.basename(f), "NO EXISTE", c["gltf"]); mal += 1; continue
        for a in c["anims"]:
            if a[1] not in h: print(os.path.basename(f)[:-5], c.get("ancla"), os.path.basename(c["gltf"]), "falta", a[1], "en", a[0]); mal += 1
print("faltan" if mal else "todas existen", mal)
