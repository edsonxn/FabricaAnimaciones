# -*- coding: utf-8 -*-
"""la pista de McCarran (torre de control, aviones, tiendas) vive en el mundo WastelandNVmini → mal_pista_wl.json"""
import json, sys
from collections import Counter
sys.path.insert(0, "C:/FabricaAnimaciones/nucleo/atlas3d/bethesda"); import esm
C = "C:/FabricaAnimaciones/videos/_kit_atlas3d/bethesda_crudo/fo/"
lec = esm.Lector("fo"); mods = lec.modelos(); refs, lands = lec.saca("WastelandNVmini")
o = [["meshes/" + m if not m.startswith("meshes/") else m, *q[1:]] for q in refs if (m := mods.get(q[0])) and m.endswith(".nif") and "marker" not in m]
print(len(refs), len(o), len(lands), [(min(q[i] for q in o), max(q[i] for q in o)) for i in (1, 2, 3)])
b = (-12000, -42000, 20000, -14000)
o = [q for q in o if b[0] <= q[1] <= b[2] and b[1] <= q[2] <= b[3]]
la = {k: v for k, v in lands.items() if (lambda a, c: not (a * 4096 + 4096 < b[0] or a * 4096 > b[2] or c * 4096 + 4096 < b[1] or c * 4096 > b[3]))(*map(int, k.split(",")))}
json.dump(dict(mundo="WastelandNVmini", refs=o, land=la), open(C + "mal_pista_wl.json", "w", encoding="utf-8"))
print(len(o), len(la)); print([(m.split("/")[-1], c) for m, c in Counter(q[0] for q in o).most_common(90)])
for q in o:
    if any(k in q[0] for k in ("tower", "door", "plane", "terminal", "monorail", "ladder", "stairs", "jet")): print(q[0].split("/")[-1], [round(v, 2) for v in q[1:]])
o2 = [["meshes/" + m if not m.startswith("meshes/") else m, *q[1:]] for q in refs if (m := mods.get(q[0])) and m.endswith(".nif") and "marker" not in m]
b = (9000, 13500, 18500, 23500)
json.dump(dict(mundo="WastelandNVmini", refs=[q for q in o2 if b[0] <= q[1] <= b[2] and b[1] <= q[2] <= b[3]], land={k: v for k, v in lands.items() if (lambda a, c: not (a * 4096 + 4096 < b[0] - 9000 or a * 4096 > b[2] + 9000 or c * 4096 + 4096 < b[1] - 9000 or c * 4096 > b[3] + 9000))(*map(int, k.split(",")))}), open(C + "mal_crimson_mini_wl.json", "w", encoding="utf-8"))
print("CRIMSON", Counter(q[0].split("/")[-1] for q in o2 if b[0] <= q[1] <= b[2] and b[1] <= q[2] <= b[3]).most_common(60))
print("TORRE", [(q[0].split("/")[-1], [round(v, 1) for v in q[1:]]) for q in o2 if abs(q[1] + 2380) < 700 and abs(q[2] + 28167) < 700 and q[3] > 11000])
