# -*- coding: utf-8 -*-
"""Papel mundo_ruta + losas de los 11 farmeos para el cierre de roca_1 (8-dic-2026).
  python atlas/papel/armar_mundo_ruta.py   → papel/mundo_ruta_{papel,base,base_orla,losas}.jpg
Papel = el de wow_bandas_9dic (Kalimdor + Reinos del Este, rect [[12000, 8500], [42500, 25656]]), copiado TAL CUAL.
Losas = armadas aquí con losas.py de Bandas y los mapas M que ya usa este video (rects_zona_m.json), una por zona de farmeo."""
import json, os, shutil, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armar_sur as S

AQ, V = S.AQ, S.V
R = "mundo_ruta"
BP = os.path.join(os.path.dirname(V), "wow_bandas_9dic", "atlas", "papel")
for s in ("papel", "base", "base_orla"):
    shutil.copy2(os.path.join(BP, f"{R}_{s}.jpg"), os.path.join(AQ, f"{R}_{s}.jpg"))
shutil.copy2(os.path.join(AQ, f"{R}_papel.jpg"), os.path.join(V, "mapas", f"{R}.jpg"))
RECTS = json.load(open(os.path.join(V, "mapas", "_rects.json"), encoding="utf-8"))
rz = json.load(open(os.path.join(AQ, "rects_zona_m.json"), encoding="utf-8"))
zm = json.load(open(os.path.join(AQ, "zonas_m.json"), encoding="utf-8"))
ZON = ["silithus", "ungoro", "feralas", "baldios", "cuna_invierno", "tuercespina", "peste_este", "peste_oeste", "estepas"]
L = S.modulo("losas_bandas", os.path.join(S.B, "losas.py"))
L.AQ, L.OUT, L.MAP, L.RECTS = AQ, AQ, os.path.join(V, "mapas"), RECTS
L.MM = {z: (0, os.path.basename(rz["zonas"][z]["mapa"]), rz["zonas"][z]["rect"]) for z in ZON}
L.VECINAS, L.PROPIO = {}, {}
usado, _, tam = L.armar(R, {z: np.array(zm[z]["lienzo"], np.float64) for z in ZON})
rz["losas"][R] = dict(archivo=f"atlas/papel/{R}_losas.jpg", tam=list(tam), zonas=usado)
json.dump(rz, open(os.path.join(AQ, "rects_zona_m.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("listo", {k: v["en_su_mapa"] for k, v in usado.items()})
