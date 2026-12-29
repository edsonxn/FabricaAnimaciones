# -*- coding: utf-8 -*-
"""el Strip de detalle (TheStripWorldNew) → mal_strip_wl.json"""
import json, sys
from collections import Counter
sys.path.insert(0, "C:/FabricaAnimaciones/nucleo/atlas3d/bethesda"); import esm
C = "C:/FabricaAnimaciones/videos/_kit_atlas3d/bethesda_crudo/fo/"
lec = esm.Lector("fo"); mods = lec.modelos(); refs, lands = lec.saca("TheStripWorldNew")
o = [["meshes/" + m if not m.startswith("meshes/") else m, *q[1:]] for q in refs if (m := mods.get(q[0])) and m.endswith(".nif") and "marker" not in m]
json.dump(dict(mundo="TheStripWorldNew", refs=o, land=lands), open(C + "mal_strip_wl.json", "w", encoding="utf-8"))
print(len(o), len(lands), [(min(q[i] for q in o), max(q[i] for q in o)) for i in (1, 2, 3)])
for q in o:
    if "architecture/strip" in q[0] and any(k in q[0] for k in ("gam", "gom", "lucky", "ultra", "tops", "vault21", "stripwall-c", "embassy", "monorail")): print(q[0].split("/")[-1], [round(v, 2) for v in q[1:]])
print(Counter(q[0].split("/")[-1] for q in o).most_common(70))
