import json, sys
from collections import Counter
sys.path.insert(0, "C:/FabricaAnimaciones/nucleo/atlas3d/bethesda"); import esm
C = "C:/FabricaAnimaciones/videos/_kit_atlas3d/bethesda_crudo/fo/"
lec = esm.Lector("fo"); mods = lec.modelos()
for n, m_ in (("freeside", "FreesideWorld"), ("freeside_n", "FreesideNorthWorld")):
    refs, lands = lec.saca(m_); o = [["meshes/" + m if not m.startswith("meshes/") else m, *q[1:]] for q in refs if (m := mods.get(q[0])) and m.endswith(".nif") and "marker" not in m]
    json.dump(dict(mundo=m_, refs=o, land=lands), open(C + f"mis_{n}_wl.json", "w", encoding="utf-8")); print("##", n, len(o), len(lands), [(q[0].split("/")[-1], [round(v) for v in q[1:4]], round(q[6]*57.3)) for q in o if "king" in q[0] or "elvis" in q[0] or "school" in q[0]], Counter(q[0].split("/")[-1] for q in o).most_common(40))
