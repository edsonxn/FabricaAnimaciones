# -*- coding: utf-8 -*-
"""LAND de Solstheim (Dragonborn.esm) + marcadores de campamentos de gigantes de Skyrim.esm. Solo lee los .esm."""
import json, os, sys
import numpy as np
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); os.chdir(RAIZ)
sys.path.insert(0, os.path.join(RAIZ, "nucleo", "atlas3d", "bethesda"))
import esm
esm.ESM["tes_db"] = os.path.dirname(esm.SK) + "/Dragonborn.esm"
C = "videos/_kit_atlas3d/bethesda_crudo/tes/"
if "marc" in sys.argv:
    m = esm.Lector("tes").marcadores("Tamriel")
    json.dump(m, open(C + "marcadores_tamriel.json", "w", encoding="utf-8"), ensure_ascii=False); print(len(m), str(m)[:300])
if "land" in sys.argv:
    refs, lands = esm.Lector("tes_db").saca("DLC2SolstheimWorld", None)
    json.dump(dict(mundo="DLC2SolstheimWorld", refs=[], land=lands), open(C + "solstheim_land.json", "w"))
    k = [tuple(map(int, a.split(","))) for a in lands]; print(len(lands), min(k), max(k), min(b for a, b in k), max(b for a, b in k))
    H = np.array([lands[a]["alt"] for a in lands]); print(H.min(), np.percentile(H, [5, 25, 50, 75, 95, 99.5]), H.max())
