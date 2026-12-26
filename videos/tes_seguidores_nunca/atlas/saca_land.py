# -*- coding: utf-8 -*-
"""LAND + refs de Tamriel alrededor de los lugares del video (una sola lectura del .esm)."""
import json, os, sys
RAIZ = r"C:/FabricaAnimaciones"; os.chdir(RAIZ); sys.path.insert(0, RAIZ + "/nucleo/atlas3d/bethesda")
import esm
C = json.load(open("videos/tes_seguidores_nunca/atlas/coords.json", encoding="utf-8")); R = 13500
L = {k: C[k][2:4] for k in ("hillgrund", "luz_oscura", "establo_markarth", "darkwater", "riverwood")}
refs, land = esm.Lector("tes").saca("Tamriel", None)
print(len(refs), len(land))
for k, (x, y) in L.items():
    r = [q for q in refs if abs(q[1] - x) < R and abs(q[2] - y) < R]
    l = {c: v for c, v in land.items() if abs(int(c.split(",")[0]) * 4096 + 2048 - x) < R + 2048 and abs(int(c.split(",")[1]) * 4096 + 2048 - y) < R + 2048}
    json.dump(dict(mundo="Tamriel", refs=r, land=l), open(f"videos/_kit_atlas3d/bethesda_crudo/tes/seg_{k}.json", "w")); print(k, len(r), len(l))
# las bases (números) → ruta del .nif, como hace esm.main
mods = esm.Lector("tes").modelos()
for k in L:
    p = f"videos/_kit_atlas3d/bethesda_crudo/tes/seg_{k}.json"; d = json.load(open(p)); o = []
    for b, *r in d["refs"]:
        m = mods.get(b)
        if m and m.endswith(".nif") and "marker" not in m: o.append(["meshes/" + m if not m.startswith("meshes/") else m, *r])
    d["refs"] = o; json.dump(d, open(p, "w")); print(k, len(o))
