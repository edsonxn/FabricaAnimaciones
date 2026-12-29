# -*- coding: utf-8 -*-
"""refs + relieve de los sitios de fo_malvados_15 en UNA sola lectura del .esm → bethesda_crudo/fo/mal_<n>_wl.json"""
import json, sys, numpy as np
from collections import Counter
sys.path.insert(0, "C:/FabricaAnimaciones/nucleo/atlas3d/bethesda"); import esm
C = "C:/FabricaAnimaciones/videos/_kit_atlas3d/bethesda_crudo/fo/"
M = np.array(json.load(open(C + "afin_mojave.json"))["_M"]); L = json.load(open("C:/FabricaAnimaciones/videos/fo_malvados_15/atlas/mapas/lugares.json", encoding="utf-8"))
def xy(uv): return np.linalg.solve(M[:2].T, np.array(uv) - M[2])
SIT = dict(novac=("novac", 9000), crimson=("crimson_caravan_company", 8000), mccarran=("camp_mccarran", 17000), legate=("legate_s_camp", 11000), griffin=("griffin_wares_sacked_caravan", 5000),
           cassidy=("cassidy_caravans_wreckage", 5000), dunn=("durable_dunn_s_sacked_caravan", 5000), outpost=("mojave_outpost", 7000), horowitz=("horowitz_farmstead", 5000))
if __name__ == "__main__":
    lec = esm.Lector("fo"); mods = lec.modelos(); refs, lands = lec.saca("WastelandNV")
    for n, (l, r) in SIT.items():
        x, y = xy(L[l]["uv"]); b = (x - r, y - r, x + r, y + r)
        o = [["meshes/" + m if not m.startswith("meshes/") else m, *q[1:]] for q in refs if b[0] <= q[1] <= b[2] and b[1] <= q[2] <= b[3] and (m := mods.get(q[0])) and m.endswith(".nif") and "marker" not in m]
        la = {k: v for k, v in lands.items() if (lambda a, c: not (a * 4096 + 4096 < b[0] or a * 4096 > b[2] or c * 4096 + 4096 < b[1] or c * 4096 > b[3]))(*map(int, k.split(",")))}
        json.dump(dict(mundo="WastelandNV", refs=o, land=la), open(C + f"mal_{n}_wl.json", "w", encoding="utf-8"))
        print("##", n, round(x), round(y), len(o), "refs", len(la), "celdas"); print("   ", [(m.split("/")[-1], c) for m, c in Counter(q[0] for q in o).most_common(45)])
